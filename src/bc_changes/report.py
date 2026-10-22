"""Layer 3: deterministic Markdown reports from fixed templates (spec section 5).

No generated prose: every sentence is a fixed template with values filled in.
Sections are sorted the same way every time and capped in length, with a
pointer to the JSON report for the rest. No names are shown until bc-dataset
provides verified name sources (DECISIONS D10); rows are identified by file
and row index.
"""

from __future__ import annotations

DEFAULT_CAP = 200
NON_AFFILIATION = ("Unofficial fan project. Not affiliated with or endorsed by PONOS Corp. "
                   "The Battle Cats, its names and its game data are the property of PONOS.")
VALUES_SHOWN = 12


def _cell(value) -> str:
    if value is None:
        return "(none)"
    text = str(value).replace("|", "\\|")
    return f"`{text}`" if text else "(empty)"


def _short(sha: str | None) -> str:
    return f"`{sha[:7]}`" if sha else "(local folder)"


def _date(stamp: str | None) -> str:
    return stamp[:10] if stamp else "(unknown)"


def _values(values: list[str]) -> str:
    shown = ",".join(v if v else "" for v in values[:VALUES_SHOWN])
    more = len(values) - VALUES_SHOWN
    return f"`{shown}`" + (f" and {more} more" if more > 0 else "")


def _capped(lines: list[str], header: list[str], cap: int, json_name: str) -> list[str]:
    if not lines:
        return []
    out = header + lines[:cap]
    if len(lines) > cap:
        out += ["", f"{len(lines) - cap} more entries are in `{json_name}`."]
    return out


def change_markdown(report: dict, json_name: str, cap: int = DEFAULT_CAP) -> str:
    region = report["region"].upper()
    old, new = report["from"], report["to"]
    s = report["summary"]
    files = report["files"]
    out = [
        f"# Battle Cats data changes: {region} {old['version']} to {new['version']}",
        "",
        "| | Older | Newer |",
        "|---|---|---|",
        f"| Data version | {old['version']} (folder `{old['folder']}`) | "
        f"{new['version']} (folder `{new['folder']}`) |",
        f"| Upstream commit | {_short(old['commit'])} | {_short(new['commit'])} |",
        f"| Commit date (UTC) | {_date(old['commit_date_utc'])} | "
        f"{_date(new['commit_date_utc'])} |",
        "",
        f"Source: {report['source']['name']} ({report['source']['repo_url']}), "
        f"{report['source']['scope']} files only. Commit dates are when the data was uploaded, "
        "not when the update was released. This is a raw data diff: column meanings are not "
        "confirmed unless a column has a name instead of `col_<index>`. Row numbers count "
        "from 0; add 1 for the line in a text editor. Values that are not plain numbers are "
        "shown as `[text]`. Full data: "
        f"`{json_name}`.",
        "",
        "## Summary",
        "",
        "| Count | Value |",
        "|---|---|",
        f"| Files compared | {s['files_compared']} |",
        f"| Files added | {s['files_added']} |",
        f"| Files removed | {s['files_removed']} |",
        f"| Files changed | {s['files_changed']} |",
        f"| Rows added (row-keyed files) | {s['rows_added']} |",
        f"| Rows removed (row-keyed files) | {s['rows_removed']} |",
        f"| Values changed (row-keyed files) | {s['cells_changed']} |",
        f"| Changed runs of rows (list files) | {s['hunks']} |",
        "",
    ]
    if report["events"]:
        out += ["## Format events", ""]
        out += [f"- `{e['file']}`: widest row went from {e['old_max_columns']} to "
                f"{e['new_max_columns']} columns (columns appended)." for e in report["events"]]
        out.append("")
    if report["accepted_mass_changes"]:
        out += ["## Large changes released by a maintainer", ""]
        out += [f"- `{m['file']}`: {m['changed_rows_pct']}% of rows changed. Reviewed by "
                f"{m['reviewed_by']}: {m['reason']}" for m in report["accepted_mass_changes"]]
        out.append("")

    added = [f"| `{f['file']}` | {f['diff_mode']} | {f['new_rows']} |"
             for f in files if f["change"] == "added"]
    out += _capped(added, ["## New files", "", "| File | How compared | Rows |",
                           "|---|---|---|"], cap, json_name)
    if added:
        out.append("")
    removed = [f"| `{f['file']}` | {f['diff_mode']} | {f['old_rows']} |"
               for f in files if f["change"] == "removed"]
    out += _capped(removed, ["## Removed files", "", "| File | How compared | Rows |",
                             "|---|---|---|"], cap, json_name)
    if removed:
        out.append("")

    keyed = [f for f in files if f["diff_mode"] == "keyed" and f["change"] == "changed"]
    rows_added = [f"| `{f['file']}` | {r['row_index']} | "
                  f"{'yes' if r['placeholder'] else 'no'} | {_values(r['values'])} |"
                  for f in keyed for r in f["rows_added"]]
    out += _capped(rows_added, ["## Rows added", "", "| File | Row | Placeholder row | Values |",
                                "|---|---|---|---|"], cap, json_name)
    if rows_added:
        out.append("")
    rows_removed = [f"| `{f['file']}` | {r['row_index']} | {_values(r['values'])} |"
                    for f in keyed for r in f["rows_removed"]]
    out += _capped(rows_removed, ["## Rows removed", "", "| File | Row | Values |",
                                  "|---|---|---|"], cap, json_name)
    if rows_removed:
        out.append("")
    cells = [f"| `{f['file']}` | {c['row_index']} | {c['column']} | {_cell(c['old'])} | "
             f"{_cell(c['new'])} | {c['direction']} |"
             + (" filled placeholder |" if c["filled_placeholder"] else " |")
             for f in keyed for c in f["cells"]]
    out += _capped(cells, ["## Values changed", "",
                           "| File | Row | Column | Old | New | Direction | Note |",
                           "|---|---|---|---|---|---|---|"], cap, json_name)
    if cells:
        out.append("")

    positional = [f"| `{f['file']}` | {f['old_rows']} | {f['new_rows']} | {len(f['hunks'])} |"
                  for f in files if f["diff_mode"] == "positional" and f["change"] == "changed"]
    out += _capped(positional, ["## List files changed (stages and maps)", "",
                                "Rows in these files have no identity, so only runs of "
                                "inserted, removed or replaced rows are listed, in the JSON.",
                                "", "| File | Old rows | New rows | Changed runs |",
                                "|---|---|---|---|"], cap, json_name)
    if positional:
        out.append("")
    other = [f"| `{f['file']}` | {_cell(f['old_rows'])} | {_cell(f['new_rows'])} |"
             for f in files if f["diff_mode"] == "file_only" and f["change"] == "changed"]
    out += _capped(other, ["## Other files changed (compared as whole files)", "",
                           "These files are not in the reviewed table of row keys, so no "
                           "values are shown.", "", "| File | Old rows | New rows |",
                           "|---|---|---|"], cap, json_name)
    if other:
        out.append("")
    out += ["---", "", NON_AFFILIATION, ""]
    return "\n".join(out)


def parity_markdown(report: dict, json_name: str, cap: int = DEFAULT_CAP) -> str:
    a, b = report["ahead"], report["behind"]
    s = report["summary"]
    out = [
        f"# Battle Cats parity: {a['region'].upper()} {a['version']} versus "
        f"{b['region'].upper()} {b['version']}",
        "",
        "| | Ahead | Behind |",
        "|---|---|---|",
        f"| Region | {a['region']} | {b['region']} |",
        f"| Data version | {a['version']} (folder `{a['folder']}`) | "
        f"{b['version']} (folder `{b['folder']}`) |",
        f"| Upstream commit | {_short(a['commit'])} | {_short(b['commit'])} |",
        f"| Commit date (UTC) | {_date(a['commit_date_utc'])} | {_date(b['commit_date_utc'])} |",
        "",
        report["staleness_note"],
        "",
        f"Full data: `{json_name}`.",
        "",
        "## Summary",
        "",
        "| Count | Value |",
        "|---|---|",
        f"| Files only in {a['region']} data | {s['files_only_in_ahead']} |",
        f"| Files only in {b['region']} data | {s['files_only_in_behind']} |",
        f"| Rows only in {a['region']} data (row-keyed files) | {s['rows_only_in_ahead']} |",
        f"| Placeholder rows left out | {s['placeholder_rows_excluded']} |",
        f"| Rows only in {b['region']} data (row-keyed files) | {s['rows_only_in_behind']} |",
        f"| Same row, different value | {s['cells_different']} |",
        f"| Other files whose content differs | {s['files_content_differs']} |",
        "",
    ]
    only_a = [f"| `{f['file']}` | {f['diff_mode']} | {f['rows']} |"
              for f in report["files_only_in_ahead"]]
    out += _capped(only_a, [f"## Files only in {a['region']} data", "",
                            "| File | How compared | Rows |", "|---|---|---|"], cap, json_name)
    if only_a:
        out.append("")
    rows = [f"| `{r['file']}` | {r['row_index']} | {_values(r['values'])} |"
            for r in report["rows_only_in_ahead"]]
    out += _capped(rows, [f"## Rows only in {a['region']} data", "", "| File | Row | Values |",
                          "|---|---|---|"], cap, json_name)
    if rows:
        out.append("")
    diffs = [f"| `{d['file']}` | {d['row_index']} | {d['column']} | {_cell(d['ahead_value'])} | "
             f"{_cell(d['behind_value'])} |" for d in report["regional_differences"]]
    out += _capped(diffs, ["## Same row, different value", "",
                           f"| File | Row | Column | {a['region']} | {b['region']} |",
                           "|---|---|---|---|---|"], cap, json_name)
    if diffs:
        out.append("")
    only_b = [f"| `{f['file']}` | {f['diff_mode']} | {f['rows']} |"
              for f in report["files_only_in_behind"]]
    out += _capped(only_b, [f"## Files only in {b['region']} data", "",
                            "| File | How compared | Rows |", "|---|---|---|"], cap, json_name)
    if only_b:
        out.append("")
    out += ["---", "", NON_AFFILIATION, ""]
    return "\n".join(out)
