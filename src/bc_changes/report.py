"""Layer 3: deterministic Markdown reports from fixed templates (spec section 5).

No generated prose: every sentence is a fixed template with values filled in.
Sections are sorted the same way every time and capped in length, with a
pointer to the JSON for the rest. IDs follow bc-dataset's ID scheme and
names come only from bc-dataset's names table (DECISIONS D37, D39).
"""

from __future__ import annotations

from bc_changes.entity import Names, describe, entity_for, named
from bc_changes.key import FamilyTable

DEFAULT_CAP = 200
NON_AFFILIATION = ("Unofficial fan project. Not affiliated with or endorsed by PONOS Corp. "
                   "The Battle Cats, its names and its game data are the property of PONOS.")
VALUES_SHOWN = 12


def _esc(text: str) -> str:
    return text.replace("\\", "\\\\").replace("|", "\\|").replace("`", "'")


def _cell(value) -> str:
    if value is None:
        return "(none)"
    text = str(value).replace("|", "\\|")
    return f"`{text}`" if text else "(empty)"


def _name(value: str | None) -> str:
    return _esc(value) if value else "(no name)"


def _short(sha: str | None) -> str:
    return f"`{sha[:7]}`" if sha else "(local folder)"


CREDIT = ("Game data sourced from [BCData](https://git.battlecatsmodding.org/fieryhenry/BCData) "
          "which is hosted by [fieryhenry](https://codeberg.org/fieryhenry).")


def _dated(side: dict) -> str:
    """Date cell: the upload date for history snapshots; for a live snapshot the
    date of the commit that was read, which can be later than the upload (D67)."""
    text = _date(side["commit_date_utc"])
    if side.get("date_kind") == "commit_read":
        text += " (date of the commit read; the folder may be older)"
    return text


def _date(stamp: str | None) -> str:
    return stamp[:10] if stamp else "(unknown)"


UPLOAD_DATES = "Commit dates are when the data was uploaded, not when the update was released."
READ_DATES = ("Commit dates are when the data was uploaded; a date marked as the date of the "
              "commit read is when the live source was read, and its data was uploaded then or "
              "earlier. No date here is a release date.")


def date_sentence(*sides: dict) -> str:
    """The fixed sentence about dates, true for every side shown (D67, delta audit 2)."""
    return READ_DATES if any(s.get("date_kind") == "commit_read" for s in sides) else UPLOAD_DATES


def _source_sentence(report: dict) -> str:
    """Name the repository of each side. A pair can join the history (GitHub copy)
    and the live source (Forgejo); the report's source block is the newer side's."""
    src, old = report["source"], report["from"]
    text = f"Source: {src['name']} ({src['repo_url']})"
    if old.get("repo_url") and src.get("repo_url") and old["repo_url"] != src["repo_url"]:
        text = (f"Sources: the older side from {old['repo_url']}, the newer side from "
                f"{src['name']} ({src['repo_url']})")
    return text


def _values(values: list[str]) -> str:
    shown = ",".join(v if v else "" for v in values[:VALUES_SHOWN])
    more = len(values) - VALUES_SHOWN
    return f"`{shown}`" + (f" and {more} more" if more > 0 else "")


def _capped(lines: list[str], header: list[str], cap: int, json_name: str) -> list[str]:
    if not lines:
        return []
    out = header + lines[:cap]
    if len(lines) > cap:
        out += ["", f"{len(lines) - cap} more entries are in `{json_name}` and its detail "
                "files."]
    return out + [""]


def _entity(families: FamilyTable, names: Names, file: str, row: int, view=None) -> str:
    fam = families.match(file)
    return _esc(describe(named(entity_for(fam.entity_kind if fam else None, file, row, view),
                               names)))


STAND_IN_NOTE = ("A stand-in unit file repeats the Cat's (unit 0) published values and has no "
                 "name in this region, so it holds no real unit yet (bc-dataset's placeholder "
                 "rule, single-source). It is not counted as a new unit. When it first gets "
                 "values of its own, it is listed under \"New units\" and under \"Stand-in units "
                 "filled\".")
STAND_IN_CHANGE = {"added": "file added as a stand-in", "removed": "stand-in file removed",
                   "now_copies_the_cat": "values now copy the Cat's"}
FORM_COUNT_NOTE = ("A form is new when the unit's form count rises: cell 2 of its row in "
                   "`nyankoPictureBookData.csv`, at most its file's rows (bc-dataset's rule, "
                   "single-source). A row of a unit file above that count is shown as a row, "
                   "not as a form.")


def names_line(meta: dict | None) -> str:
    if not meta:
        return ("IDs and names: no names file for this region, so rows are shown by file "
                "and row only.")
    return (f"IDs follow bc-dataset's ID scheme. Names are from bc-dataset's names table for "
            f"{meta['region']} {meta['game_version']} (bc-dataset commit "
            f"`{(meta['source_commit'] or '')[:7]}`), shown for every version because IDs do "
            f"not change; status: registry {meta['registry_status']}, suite label "
            f"{meta['verification']}.")


def content_sections(content: dict, cap: int, json_name: str) -> list[str]:
    out: list[str] = []
    out += _capped([f"| {u['unit_id']} | {_name(u['name'])} | {_esc('; '.join(u['evidence']))} |"
                    for u in content["units_added"]],
                   ["## New units", "", "| unit_id | Name (form 0) | Evidence |",
                    "|---|---|---|"], cap, json_name)
    out += _capped([f"| {u['unit_id']} | {_name(u['name'])} | {_esc('; '.join(u['evidence']))} |"
                    for u in content.get("stand_ins_filled", [])],
                   ["## Stand-in units filled", "", STAND_IN_NOTE, "",
                    "| unit_id | Name (form 0) | Evidence |", "|---|---|---|"], cap, json_name)
    out += _capped([f"| {f['unit_id']} | {f['form']} | {_name(f['name'])} |"
                    for f in content["forms_added"]],
                   ["## New forms of existing units", "", FORM_COUNT_NOTE, "",
                    "| unit_id | form | Name |", "|---|---|---|"], cap, json_name)
    out += _capped([f"| {e['enemy_id']} | {_name(e['name'])} | "
                    f"{'yes' if e['placeholder'] else 'no'} |" for e in content["enemies_added"]],
                   ["## New enemies", "", "A placeholder row is an exact copy of the enemy "
                    "table's template row (a single-source rule); it is listed but is not "
                    "counted as new content by the cross-check.", "",
                    "| enemy_id | Name | Placeholder row |", "|---|---|---|"], cap, json_name)
    out += _capped([f"| {e['enemy_id']} | {_name(e['name'])} |"
                    for e in content["placeholders_filled"]],
                   ["## Placeholder enemy rows filled", "", "| enemy_id | Name |",
                    "|---|---|"], cap, json_name)
    out += _capped([f"| {u['unit_id']} | {_name(u['name'])} | {_esc('; '.join(u['evidence']))} |"
                    for u in content["units_removed"]],
                   ["## Removed units", "", "| unit_id | Name (form 0) | Evidence |",
                    "|---|---|---|"], cap, json_name)
    out += _capped([f"| {f['unit_id']} | {f['form']} | {_name(f['name'])} |"
                    for f in content["forms_removed"]],
                   ["## Removed forms", "", "| unit_id | form | Name |", "|---|---|---|"],
                   cap, json_name)
    out += _capped([f"| {e['enemy_id']} | {_name(e['name'])} |"
                    for e in content["enemies_removed"]],
                   ["## Removed enemies", "", "| enemy_id | Name |", "|---|---|"],
                   cap, json_name)
    out += _capped([f"| {u['unit_id']} | {STAND_IN_CHANGE[u['change']]} | "
                    f"{_esc('; '.join(u['evidence']))} |" for u in content.get("stand_ins", [])],
                   ["## Stand-in units (not counted as new)", "", STAND_IN_NOTE, "",
                    "| unit_id | Change | Evidence |", "|---|---|---|"], cap, json_name)
    return out


def change_markdown(report: dict, json_name: str, families: FamilyTable, names: Names,
                    cap: int = DEFAULT_CAP, views=None) -> str:
    """`views`: the pair's (older, newer) UnitView, for the labels of unit file rows."""
    old_v, new_v = views if views else (None, None)
    region = report["region"].upper()
    old, new = report["from"], report["to"]
    s = report["summary"]
    files = report["files"]
    out = [
        f"# Battle Cats data changes: {region} {old['game_version']} to {new['game_version']}",
        "",
        "| | Older | Newer |",
        "|---|---|---|",
        f"| Data version | {old['game_version']} (folder `{old['folder']}`) | "
        f"{new['game_version']} (folder `{new['folder']}`) |",
        f"| Upstream commit | {_short(old['commit'])} | {_short(new['commit'])} |",
        f"| Commit date (UTC) | {_dated(old)} | {_dated(new)} |",
        "",
        f"{_source_sentence(report)}, {report['source']['scope']} files only. "
        f"{date_sentence(old, new)} This is a raw data diff: column meanings are not "
        "confirmed unless a column has a name instead of `col_<index>`, and buff or nerf is "
        "shown only for confirmed columns. Row numbers count from 0; add 1 for the line in a "
        "text editor. Values that are not plain numbers are shown as `[text]`. Full data: "
        f"`{json_name}` and its detail files.",
        "",
        names_line(report.get("names")),
        "",
        "## Summary",
        "",
        "| Count | Value |",
        "|---|---|",
        f"| Files compared | {s['files_compared']} |",
        f"| Files added | {s['files_added']} |",
        f"| Files removed | {s['files_removed']} |",
        f"| Files changed | {s['files_changed']} |",
        f"| New units | {len(report['content']['units_added'])} |",
        f"| Stand-in units (not counted as new) | {len(report['content'].get('stand_ins', []))} |",
        f"| New enemy rows (placeholder rows included) | "
        f"{len(report['content']['enemies_added'])} |",
        f"| Rows added (row-keyed files, including whole new files) | {s['rows_added']} |",
        f"| Rows removed (row-keyed files, including whole removed files) | "
        f"{s['rows_removed']} |",
        f"| Values changed (row-keyed files) | {s['cells_changed']} |",
        f"| Values in appended columns | {s['appended_values']} |",
        f"| Changed runs of rows (list files) | {s['hunks']} |",
        "",
    ]
    out += content_sections(report["content"], cap, json_name)
    if report["events"]:
        out += ["## Format events", ""]
        out += [f"- `{e['file']}`: widest row went from {e['old_max_columns']} to "
                f"{e['new_max_columns']} columns (columns appended)." for e in report["events"]]
        out.append("")
    appended = [f"| `{f['file']}` | {a['column']} | {a['rows_with_column']} | "
                f"{_cell(a['common_value'])} | {a['rows_with_common_value']} |"
                for f in files for a in f["appended_columns"]]
    out += _capped(appended, ["## Appended columns", "",
                              "Rows not listed under \"Values changed\" hold the common value.",
                              "", "| File | Column | Rows with the column | Common value | "
                              "Rows with it |", "|---|---|---|---|---|"], cap, json_name)
    if report["accepted_mass_changes"]:
        out += ["## Large changes released by a maintainer", ""]
        out += [f"- `{m['file']}`: {m['changed_rows_pct']}% of rows changed. Reviewed by "
                f"{m['reviewed_by']}: {m['reason']}" for m in report["accepted_mass_changes"]]
        out.append("")

    added = [f"| `{f['file']}` | {f['diff_mode']} | {f['new_rows']} |"
             for f in files if f["change"] == "added"]
    out += _capped(added, ["## New files", "", "| File | How compared | Rows |",
                           "|---|---|---|"], cap, json_name)
    removed = [f"| `{f['file']}` | {f['diff_mode']} | {f['old_rows']} |"
               for f in files if f["change"] == "removed"]
    out += _capped(removed, ["## Removed files", "", "| File | How compared | Rows |",
                             "|---|---|---|"], cap, json_name)

    keyed = [f for f in files if f["diff_mode"] == "keyed" and f["change"] == "changed"]
    rows_added = [f"| `{f['file']}` | {r['row_index']} | "
                  f"{_entity(families, names, f['file'], r['row_index'], new_v)} | "
                  f"{'yes' if r['placeholder'] else 'no'} | {_values(r['values'])} |"
                  for f in keyed for r in f["rows_added"]]
    out += _capped(rows_added, ["## Rows added", "",
                                "| File | Row | Entity | Placeholder row | Values |",
                                "|---|---|---|---|---|"], cap, json_name)
    rows_removed = [f"| `{f['file']}` | {r['row_index']} | "
                    f"{_entity(families, names, f['file'], r['row_index'], old_v)} | "
                    f"{_values(r['values'])} |" for f in keyed for r in f["rows_removed"]]
    out += _capped(rows_removed, ["## Rows removed", "", "| File | Row | Entity | Values |",
                                  "|---|---|---|---|"], cap, json_name)
    cells = [f"| `{f['file']}` | {c['row_index']} | "
             f"{_entity(families, names, f['file'], c['row_index'], new_v)} | {c['column']} | "
             f"{_cell(c['old'])} | {_cell(c['new'])} | {c['direction']} |"
             + (" filled placeholder |" if c["filled_placeholder"] else " |")
             for f in keyed for c in f["cells"]]
    out += _capped(cells, ["## Values changed", "",
                           "| File | Row | Entity | Column | Old | New | Direction | Note |",
                           "|---|---|---|---|---|---|---|---|"], cap, json_name)

    positional = [f"| `{f['file']}` | {f['old_rows']} | {f['new_rows']} | {len(f['hunks'])} |"
                  for f in files if f["diff_mode"] == "positional" and f["change"] == "changed"]
    out += _capped(positional, ["## List files changed (stages and maps)", "",
                                "Rows in these files have no identity, so only runs of "
                                "inserted, removed or replaced rows are listed, in the detail "
                                "files. New or removed list files are listed above with "
                                "their row counts only.",
                                "", "| File | Old rows | New rows | Changed runs |",
                                "|---|---|---|---|"], cap, json_name)
    other = [f"| `{f['file']}` | {_cell(f['old_rows'])} | {_cell(f['new_rows'])} |"
             for f in files if f["diff_mode"] == "file_only" and f["change"] == "changed"]
    out += _capped(other, ["## Other files changed (compared as whole files)", "",
                           "These files are not in the reviewed table of row keys, so no "
                           "values are shown.", "", "| File | Old rows | New rows |",
                           "|---|---|---|"], cap, json_name)
    out += ["---", "", CREDIT, "", NON_AFFILIATION, ""]
    return "\n".join(out)


def parity_markdown(report: dict, json_name: str, families: FamilyTable, names: Names,
                    cap: int = DEFAULT_CAP, views=None) -> str:
    """Markdown for a full parity report (with row-level lists)."""
    va = views[0] if views else None
    a, b = report["ahead"], report["behind"]
    s = report["summary"]
    ent = report["entities_only_in_ahead"]
    out = [
        f"# Battle Cats parity: {a['region'].upper()} {a['game_version']} versus "
        f"{b['region'].upper()} {b['game_version']}",
        "",
        "| | Ahead | Behind |",
        "|---|---|---|",
        f"| Region | {a['region']} | {b['region']} |",
        f"| Data version | {a['game_version']} (folder `{a['folder']}`) | "
        f"{b['game_version']} (folder `{b['folder']}`) |",
        f"| Upstream commit | {_short(a['commit'])} | {_short(b['commit'])} |",
        f"| Commit date (UTC) | {_dated(a)} | {_dated(b)} |",
        "",
        report["staleness_note"],
        "",
        names_line(report.get("names")),
        "",
        f"Full data: `{json_name}` and its detail files.",
        "",
        "## Summary",
        "",
        "| Count | Value |",
        "|---|---|",
        f"| Units only in {a['region']} data | {len(ent['units'])} |",
        f"| Forms only in {a['region']} data (units in both) | {len(ent['forms'])} |",
        f"| Enemies only in {a['region']} data | {len(ent['enemies'])} |",
        f"| Files only in {a['region']} data | {s['files_only_in_ahead']} |",
        f"| Files only in {b['region']} data | {s['files_only_in_behind']} |",
        f"| Rows only in {a['region']} data (row-keyed files) | {s['rows_only_in_ahead']} |",
        f"| Placeholder rows left out | {s['placeholder_rows_excluded']} |",
        f"| Stand-in units left out | {s.get('stand_in_units_excluded', 0)} |",
        f"| Values of stand-in units left out | {s.get('stand_in_values_excluded', 0)} |",
        f"| Rows only in {b['region']} data (row-keyed files) | {s['rows_only_in_behind']} |",
        f"| Same row, different value (both have the column) | {s['cells_different']} |",
        f"| Same row, column in one region only | {s['cells_one_side_only']} |",
        f"| Other files whose content differs | {s['files_content_differs']} |",
        "",
    ]
    out += _capped([f"| {u['unit_id']} | {_name(u['name'])} | {_esc('; '.join(u['evidence']))} |"
                    for u in ent["units"]],
                   [f"## Units only in {a['region']} data", "",
                    "| unit_id | Name (form 0) | Evidence |", "|---|---|---|"], cap, json_name)
    out += _capped([f"| {f['unit_id']} | {f['form']} | {_name(f['name'])} |"
                    for f in ent["forms"]],
                   [f"## Forms only in {a['region']} data", "", FORM_COUNT_NOTE, "",
                    "| unit_id | form | Name |", "|---|---|---|"], cap, json_name)
    out += _capped([f"| {e['enemy_id']} | {_name(e['name'])} |" for e in ent["enemies"]],
                   [f"## Enemies only in {a['region']} data", "", "| enemy_id | Name |",
                    "|---|---|"], cap, json_name)
    only_a = [f"| `{f['file']}` | {f['diff_mode']} | {f['rows']} |"
              for f in report["files_only_in_ahead"]]
    out += _capped(only_a, [f"## Files only in {a['region']} data", "",
                            "| File | How compared | Rows |", "|---|---|---|"], cap, json_name)
    rows = [f"| `{f['file']}` | {r['row_index']} | "
            f"{_entity(families, names, f['file'], r['row_index'], va)} | "
            f"{_values(r['values'])} |"
            for f in report["files_rows_differ"] for r in f["rows_only_in_ahead"]]
    out += _capped(rows, [f"## Rows only in {a['region']} data", "",
                          "| File | Row | Entity | Values |", "|---|---|---|---|"],
                   cap, json_name)
    diffs = [f"| `{f['file']}` | {c['row_index']} | "
             f"{_entity(families, names, f['file'], c['row_index'], va)} | {c['column']} | "
             f"{_cell(c['ahead_value'])} | {_cell(c['behind_value'])} |"
             for f in report["files_rows_differ"] for c in f["cells"]]
    out += _capped(diffs, ["## Same row, different value or column in one region only", "",
                           "`(none)` means that region's row does not have the column: its "
                           "file is narrower, which is a format difference, not a value.", "",
                           f"| File | Row | Entity | Column | {a['region']} | {b['region']} |",
                           "|---|---|---|---|---|---|"], cap, json_name)
    yes = lambda flag: "yes" if flag else "no"  # noqa: E731
    out += _capped([f"| {u['unit_id']} | {_name(u['name'])} | {yes(u['ahead'])} | "
                    f"{yes(u['behind'])} | {u['values_left_out']} |"
                    for u in report.get("stand_in_units", [])],
                   ["## Stand-in units left out", "", STAND_IN_NOTE.replace(
                       " When it first gets values of its own, it is listed under \"New units\" "
                       "and under \"Stand-in units filled\".",
                       " Its rows are left out here, in both regions."), "",
                    f"| unit_id | Name (form 0) | Stand-in in {a['region']} | Stand-in in "
                    f"{b['region']} | Values left out |", "|---|---|---|---|---|"],
                   cap, json_name)
    only_b = [f"| `{f['file']}` | {f['diff_mode']} | {f['rows']} |"
              for f in report["files_only_in_behind"]]
    out += _capped(only_b, [f"## Files only in {b['region']} data", "",
                            "| File | How compared | Rows |", "|---|---|---|"], cap, json_name)
    out += ["---", "", CREDIT, "", NON_AFFILIATION, ""]
    return "\n".join(out)
