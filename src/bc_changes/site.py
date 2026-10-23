"""Generated parts of the static site in site/ (spec section 4 item 5).

site/index.html is hand-written. Between the markers
`<!-- generated:NAME -->` and `<!-- /generated:NAME -->` this module writes
plain HTML built from the committed outputs, so the page lists every report
and the parity and lag summaries without JavaScript. app.js adds the viewer
on top. Everything is read from the site's own origin (CLAUDE.md section 2).
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

REGION_NAMES = {"en": "EN", "jp": "JP", "kr": "KR", "tw": "TW"}


def _marker(name: str) -> re.Pattern[str]:
    return re.compile(rf"(<!-- generated:{name} -->)(.*?)(<!-- /generated:{name} -->)", re.S)


def _e(text) -> str:
    return html.escape(str(text), quote=True)


def pairs_html(index: dict) -> str:
    rows_by_region: dict[str, list[str]] = {}
    for e in index.get("pairs", []):
        region = e["region"]
        pair = f"{_e(e['from_version'])} to {_e(e['to_version'])}"
        if e["status"] == "published":
            cells = (f"<td>{pair}</td><td>published</td><td>{e['units_added']}</td>"
                     f"<td>{e['enemies_added']}</td><td>{e['cells_changed']}</td>"
                     f"<td><a href=\"../{_e(e['md_path'])}\">Markdown</a> · "
                     f"<a href=\"../{_e(e['json_path'])}\">JSON</a></td>")
        else:
            cells = (f"<td>{pair}</td><td>{_e(e['status'])}</td><td></td><td></td><td></td>"
                     f"<td>{_e('; '.join(e['reasons']))}</td>")
        rows_by_region.setdefault(region, []).append(f"<tr>{cells}</tr>")
    if not rows_by_region:
        return "\n<p>No reports have been built yet.</p>\n"
    out = ["\n"]
    for region in ("en", "jp", "kr", "tw"):
        rows = rows_by_region.get(region)
        if not rows:
            continue
        out += [f"<details><summary>{REGION_NAMES[region]}: {len(rows)} version pairs"
                "</summary>",
                "<div class=\"scroll\"><table><thead><tr><th scope=\"col\">Versions</th>"
                "<th scope=\"col\">Status</th><th scope=\"col\">New units</th>"
                "<th scope=\"col\">New enemy rows</th><th scope=\"col\">Values changed</th>"
                "<th scope=\"col\">Report</th></tr></thead><tbody>",
                *rows, "</tbody></table></div></details>"]
    out.append("")
    return "\n".join(out)


def parity_html(root: Path) -> str:
    found = sorted((root / "parity").glob("*.json")) if (root / "parity").is_dir() else []
    if not found:
        return "\n<p>No parity report has been built yet.</p>\n"
    out = ["\n"]
    for path in found:
        p = json.loads(path.read_text(encoding="utf-8"))
        a, b = p["ahead"], p["behind"]
        ent = p["entities_only_in_ahead"]
        rel = path.relative_to(root).as_posix()
        out += [f"<p><strong>{_e(a['region'].upper())} {_e(a['game_version'])} versus "
                f"{_e(b['region'].upper())} {_e(b['game_version'])}</strong>: "
                f"{len(ent['units'])} units, {len(ent['forms'])} forms and "
                f"{len(ent['enemies'])} enemies are in {_e(a['region'])} data only. "
                f"<a href=\"../{_e(rel[:-5])}.md\">Markdown</a> · "
                f"<a href=\"../{_e(rel)}\">JSON</a></p>",
                f"<p class=\"note\">{_e(p['staleness_note'])}</p>"]
    out.append("")
    return "\n".join(out)


def lag_html(root: Path) -> str:
    path = root / "lag" / "lag.json"
    if not path.exists():
        return "\n<p>No lag data.</p>\n"
    lag = json.loads(path.read_text(encoding="utf-8"))
    s, f = lag["stats"], lag["forecast"]
    if s["n"] == 0:
        text = ("No cited release dates yet (n = 0), so no lag statistics are shown. "
                "Release dates are added by people, each with a citation.")
    else:
        text = (f"JP to EN lag from cited release dates: median {s['median_days']} days, "
                f"range {s['min_days']} to {s['max_days']} days, n = {s['n']}.")
    fc = (f"Forecast (modeled): {_e(f['reason'])}" if not f["shown"] else
          f"Forecast (modeled): EN {_e(f['game_version'])} around "
          f"{_e(f['predicted_behind_date'])}. {_e(f['reason'])}")
    return f"\n<p>{_e(text)}</p>\n<p>{fc}</p>\n"


def render(template: str, root: Path) -> str:
    index_path = root / "changes" / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {}
    parts = {"pairs": pairs_html(index), "parity": parity_html(root), "lag": lag_html(root)}
    for name, body in parts.items():
        pattern = _marker(name)
        if not pattern.search(template):
            raise ValueError(f"site/index.html has no generated:{name} marker")
        template = pattern.sub(lambda m, body=body: m[1] + body + m[3], template)
    return template


def write_site(root: Path) -> list[Path]:
    from tools.stable_json import write_text_if_changed

    path = root / "site" / "index.html"
    if not path.exists():
        return []
    text = render(path.read_text(encoding="utf-8"), root)
    return [path] if write_text_if_changed(path, text) else []
