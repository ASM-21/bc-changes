"""Parity: what is in the ahead region's data but not in the behind region's.

Scope (spec section 6, DECISIONS D7, D12, D23):
- A gap can mean the behind region has not shipped the content, or that the
  behind region's source data is stale. The report cannot tell which, so
  every report carries both data versions, both commits and both commit
  dates, and the fixed staleness note below.
- Grouped by file and row. Grouping by unit, enemy or stage waits for
  bc-dataset's ID scheme.
- Row-level comparison only for keyed files. Positional and file_only files
  are compared as whole files.
- Placeholder rows (family rule, single-source) are not counted as present.
"""

from __future__ import annotations

from bc_changes import normalize as nz
from bc_changes.diff import shown
from bc_changes.fetch import Snapshot
from bc_changes.key import FamilyTable
from bc_changes.label import Registry

SCHEMA_VERSION = "1.0.0"

STALENESS_NOTE = (
    "Rows and files listed here are in {a_region} data {a_version} (folder {a_folder}, "
    "upstream commit {a_commit}, committed {a_date}) but not in {b_region} data {b_version} "
    "(folder {b_folder}, upstream commit {b_commit}, committed {b_date}). A gap means one of "
    "two things, and this report cannot tell which: the {b_region} game has not received it "
    "yet, or the {b_region} data in the source repository is older than the {b_region} game. "
    "Commit dates are when the data was uploaded, not release dates. Rows that are exact "
    "copies of a family's placeholder row are left out; that rule rests on one source."
)


def _rows_of(name: str, data: bytes) -> int:
    try:
        if name.lower().endswith(".csv"):
            return len(nz.table(data))
        return len(nz.text_lines(data))
    except nz.NotText:
        return 0


def staleness_note(ahead: Snapshot, behind: Snapshot) -> str:
    def c(s: Snapshot) -> str:
        return s.commit[:7] if s.commit else "none (local folder)"

    def d(s: Snapshot) -> str:
        return s.commit_date_utc[:10] if s.commit_date_utc else "unknown"

    return STALENESS_NOTE.format(
        a_region=ahead.region, a_version=ahead.version, a_folder=ahead.folder, a_commit=c(ahead),
        a_date=d(ahead), b_region=behind.region, b_version=behind.version,
        b_folder=behind.folder, b_commit=c(behind), b_date=d(behind))


def compare(ahead: Snapshot, behind: Snapshot, families: FamilyTable, registry: Registry,
            source: dict) -> dict:
    only_a, only_b, content, rows_a, diffs = [], [], [], [], []
    rows_b = placeholders = 0
    for snapshot, other in ((ahead, behind), (behind, ahead)):
        if snapshot.prefetch:
            snapshot.prefetch({oid for n, oid in snapshot.files.items()
                               if other.files.get(n) != oid})
    for name in sorted(set(ahead.files) | set(behind.files)):
        fam = families.match(name)
        mode = fam.diff_mode if fam else "file_only"
        in_a, in_b = name in ahead.files, name in behind.files
        if in_a and not in_b:
            only_a.append({"diff_mode": mode, "file": name,
                           "rows": _rows_of(name, ahead.read(name))})
            continue
        if in_b and not in_a:
            only_b.append({"diff_mode": mode, "file": name,
                           "rows": _rows_of(name, behind.read(name))})
            continue
        if ahead.files[name] == behind.files[name]:
            continue
        data_a, data_b = ahead.read(name), behind.read(name)
        if mode != "keyed":
            if nz.file_digest(name, data_a) == nz.file_digest(name, data_b):
                continue
            if name.lower().endswith(".csv"):
                try:
                    ta, tb = nz.table(data_a), nz.table(data_b)
                    if len(ta) == len(tb) and all(nz.rows_equal(x, y)
                                                  for x, y in zip(ta, tb, strict=True)):
                        continue
                except nz.NotText:
                    pass
            content.append({"diff_mode": mode, "file": name})
            continue
        try:
            ta, tb = nz.table(data_a), nz.table(data_b)
        except nz.NotText:
            content.append({"diff_mode": "file_only", "file": name})
            continue
        ph = set()
        t = fam.placeholder_template_row
        if t is not None and t < len(ta) and ta[t]:
            ph = {i for i, r in enumerate(ta) if i != t and nz.rows_equal(r, ta[t])}
        for i in range(len(tb), len(ta)):
            if i in ph:
                placeholders += 1
                continue
            rows_a.append({"file": name, "row_index": i, "values": [shown(v) for v in ta[i]]})
        rows_b += max(0, len(tb) - len(ta))
        for i in range(min(len(ta), len(tb))):
            if nz.rows_equal(ta[i], tb[i]):
                continue
            for col in range(max(len(ta[i]), len(tb[i]))):
                va = ta[i][col] if col < len(ta[i]) else None
                vb = tb[i][col] if col < len(tb[i]) else None
                if va is not None and vb is not None and nz.values_equal(va, vb):
                    continue
                diffs.append({"ahead_value": shown(va), "behind_value": shown(vb),
                              "column": registry.label(name, col).name, "column_index": col,
                              "file": name, "row_index": i})
    return {
        "ahead": ahead.ref(),
        "basis": "derived",
        "behind": behind.ref(),
        "files_content_differs": content,
        "files_only_in_ahead": only_a,
        "files_only_in_behind": only_b,
        "regional_differences": diffs,
        "report_type": "parity",
        "rows_only_in_ahead": rows_a,
        "schema_version": SCHEMA_VERSION,
        "source": source,
        "staleness_note": staleness_note(ahead, behind),
        "summary": {
            "cells_different": len(diffs),
            "files_content_differs": len(content),
            "files_only_in_ahead": len(only_a),
            "files_only_in_behind": len(only_b),
            "placeholder_rows_excluded": placeholders,
            "rows_only_in_ahead": len(rows_a),
            "rows_only_in_behind": rows_b,
        },
    }
