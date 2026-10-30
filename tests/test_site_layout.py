"""Site layout rules that a headless browser check found broken (docs/AUDIT.md).

The report viewer fills a <select> with one option per changed file, and an
option label can be wider than a phone screen. Without a width limit the
select, and with it the whole page, scrolled sideways at 360 px. These tests
read the stylesheet; the browser check itself is described in docs/AUDIT.md.
"""

import re
from pathlib import Path

CSS = (Path(__file__).resolve().parents[1] / "site" / "style.css").read_text(encoding="utf-8")


def _rules(css: str) -> list[tuple[list[str], str]]:
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = []
    for selectors, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        out.append(([s.strip() for s in selectors.split(",")], body))
    return out


def _has(selector: str, declaration: str) -> bool:
    want = declaration.replace(" ", "")
    return any(selector in sels and want in body.replace(" ", "")
               for sels, body in _rules(CSS))


def test_form_controls_never_grow_wider_than_the_page():
    for selector in ("select", "input", "button"):
        assert _has(selector, "max-width:100%"), selector


def test_control_labels_can_shrink_inside_the_flex_row():
    assert _has(".controls label", "max-width:100%")
    assert _has(".controls label", "min-width:0")
