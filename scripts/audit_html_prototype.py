#!/usr/bin/env python3
"""Layer 1 Token-Saving Deterministic HTML Prototype Auditor for MyDev Design.

Python 3.9+ stdlib only. Zero external dependencies.
Runs in ~0.1s and emits a compact ~150-token report verifying:
  - Exact WCAG 2.1 AA contrast math on :root & [data-theme="dark"] CSS tokens
  - Screen parity (data-screen="SCR-xx") against Stage 1 USER_FLOWS.md
  - 5-State coverage (ideal, empty, loading, error, overflow)
  - Hard Anti-AI-Slop bans (h-screen, raw UI emojis, placeholders/cliches)
  - Responsive/a11y basics (viewport meta, SVG icons, tabular-nums, reduced-motion)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

REQUIRED_STATES = ("ideal", "empty", "loading", "error", "overflow")
SCR_ID_RE = re.compile(r"\bSCR-\d{2,}\b")
HEX_COLOR_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
CSS_VAR_RE = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;}\n]+)")
ROOT_BLOCK_RE = re.compile(r":root\s*\{([^}]*)\}", re.DOTALL)
DARK_BLOCK_RE = re.compile(r"(?:\[data-theme=['\"]dark['\"]\]|\.dark)\s*\{([^}]*)\}", re.DOTALL)
STYLE_BLOCK_RE = re.compile(r"<style[^>]*>(.*?)</style>", re.DOTALL | re.IGNORECASE)

SLOP_TEXT_PATTERNS = [
    (re.compile(r"\blorem\s+ipsum\b", re.IGNORECASE), "Lorem ipsum placeholder"),
    (re.compile(r"\bjohn\s+doe\b", re.IGNORECASE), "Placeholder persona ('John Doe')"),
    (re.compile(r"\b(?:TBD|TODO|FIXME)\b"), "Unresolved TBD/TODO/FIXME placeholder"),
    (re.compile(r"\bsupercharge\s+your\b", re.IGNORECASE), "AI-slop cliche ('supercharge your')"),
    (re.compile(r"\bunleash\s+the\s+power\b", re.IGNORECASE), "AI-slop cliche ('unleash the power')"),
    (re.compile(r"\belevate\s+your\s+workflow\b", re.IGNORECASE), "AI-slop cliche ('elevate your workflow')"),
    (re.compile(r"[🚀🔥⚙️🏠✨💡🎉📊📈💰✅❌🔔👤]"), "Raw UI emoji (use inline 24px SVG vector icons)"),
]

H_SCREEN_RE = re.compile(r"(?<![\w-])h-screen(?![\w-])")


def hex_to_rgb(color: str) -> tuple[int, int, int] | None:
    m = HEX_COLOR_RE.match(color.strip())
    if not m:
        return None
    raw = m.group(1)
    if len(raw) == 3:
        raw = "".join(c * 2 for c in raw)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def _channel(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * _channel(r) + 0.7152 * _channel(g) + 0.0722 * _channel(b)


def contrast_ratio(hex_a: str, hex_b: str) -> float | None:
    rgb_a = hex_to_rgb(hex_a)
    rgb_b = hex_to_rgb(hex_b)
    if rgb_a is None or rgb_b is None:
        return None
    l1 = relative_luminance(rgb_a)
    l2 = relative_luminance(rgb_b)
    lighter, darker = max(l1, l2), min(l1, l2)
    return round((lighter + 0.05) / (darker + 0.05), 2)


VAR_REF_RE = re.compile(r"^var\(\s*(--[a-zA-Z0-9_-]+)(?:\s*,\s*([^)]+))?\s*\)$")


def _resolve_var(val: str, scope: dict[str, str], fallback_scope: dict[str, str], depth: int = 0) -> str:
    if depth > 6:
        return val
    m = VAR_REF_RE.match(val.strip())
    if not m:
        return val.strip()
    ref_name = m.group(1)
    default_val = m.group(2)
    if ref_name in scope:
        return _resolve_var(scope[ref_name], scope, fallback_scope, depth + 1)
    if ref_name in fallback_scope:
        return _resolve_var(fallback_scope[ref_name], fallback_scope, fallback_scope, depth + 1)
    return default_val.strip() if default_val else val.strip()


def _extract_css_tokens(css_text: str) -> dict[str, dict[str, str]]:
    raw: dict[str, dict[str, str]] = {"light": {}, "dark": {}}
    for block in ROOT_BLOCK_RE.findall(css_text):
        for var_name, val in CSS_VAR_RE.findall(block):
            raw["light"][var_name.strip()] = val.strip()
    for block in DARK_BLOCK_RE.findall(css_text):
        for var_name, val in CSS_VAR_RE.findall(block):
            raw["dark"][var_name.strip()] = val.strip()

    resolved: dict[str, dict[str, str]] = {"light": {}, "dark": {}}
    for k, v in raw["light"].items():
        resolved["light"][k] = _resolve_var(v, raw["light"], raw["light"])
    for k, v in raw["dark"].items():
        resolved["dark"][k] = _resolve_var(v, raw["dark"], raw["light"])
    return resolved


class _PrototypeHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.has_viewport_meta = False
        self.svg_count = 0
        self.screens: set[str] = set()
        self.states: set[str] = set()
        self.class_tokens: list[str] = []
        self.visible_texts: list[str] = []
        self._skip_depth = 0
        self._has_unclosed_script_or_style = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if t in ("script", "style"):
            self._skip_depth += 1
            return

        if t == "meta" and attr_map.get("name", "").lower() == "viewport":
            self.has_viewport_meta = True

        if t == "svg":
            self.svg_count += 1

        if "data-screen" in attr_map:
            sid = attr_map["data-screen"].strip()
            if sid:
                self.screens.add(sid)

        if "data-state" in attr_map:
            st = attr_map["data-state"].strip().lower()
            if st:
                self.states.add(st)

        cls = attr_map.get("class", "")
        if cls:
            self.class_tokens.extend(cls.split())

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in ("script", "style") and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0 and data.strip():
            self.visible_texts.append(data.strip())


def audit_html_prototype(
    html_path: Path,
    *,
    tokens_path: Path | None = None,
    user_flows_path: Path | None = None,
) -> dict[str, Any]:
    html_path = html_path.resolve()
    errors: list[str] = []
    warnings: list[str] = []
    contrast_checks: list[dict[str, Any]] = []

    if not html_path.is_file():
        return {
            "status": "FAIL",
            "html_path": str(html_path),
            "errors": [f"HTML prototype not found: {html_path}"],
            "warnings": [],
            "contrast_checks": [],
            "metrics": {},
        }

    html_text = html_path.read_text(encoding="utf-8", errors="replace")
    parser = _PrototypeHTMLParser()
    parser.feed(html_text)
    parser.close()

    # 1. Collect CSS tokens from inline <style> + external tokens.css (tokens.css takes precedence if present)
    combined_css = "\n".join(STYLE_BLOCK_RE.findall(html_text))
    if tokens_path is not None and tokens_path.is_file():
        combined_css += "\n" + tokens_path.read_text(encoding="utf-8", errors="replace")
    else:
        sibling_tokens = html_path.parent / "tokens.css"
        if sibling_tokens.is_file():
            combined_css += "\n" + sibling_tokens.read_text(encoding="utf-8", errors="replace")

    themes = _extract_css_tokens(combined_css)

    # 2. Exact WCAG 2.1 AA Contrast Math on semantic token pairs
    token_pairs = [
        ("--text-primary", "--bg", 4.5),
        ("--text-primary", "--surface", 4.5),
        ("--text-muted", "--bg", 4.5),
        ("--text-muted", "--surface", 4.5),
        ("--accent-fg", "--accent", 4.5),
    ]
    for theme_name, tvars in themes.items():
        if not tvars:
            continue
        for fg_key, bg_key, min_ratio in token_pairs:
            if fg_key in tvars and bg_key in tvars:
                ratio = contrast_ratio(tvars[fg_key], tvars[bg_key])
                if ratio is not None:
                    passed = ratio >= min_ratio
                    contrast_checks.append(
                        {
                            "theme": theme_name,
                            "pair": f"{fg_key} on {bg_key}",
                            "fg": tvars[fg_key],
                            "bg": tvars[bg_key],
                            "ratio": ratio,
                            "min": min_ratio,
                            "pass": passed,
                        }
                    )
                    if not passed:
                        errors.append(
                            f"WCAG AA contrast fail ({theme_name}): {fg_key} ({tvars[fg_key]}) on "
                            f"{bg_key} ({tvars[bg_key]}) = {ratio}:1 (need >= {min_ratio}:1)"
                        )

    if not contrast_checks:
        warnings.append("No semantic hex token pairs (--bg/--surface/--text-primary/--accent) found for WCAG math check")

    # 3. Viewport meta & responsive / layout checks
    if not parser.has_viewport_meta:
        errors.append("Missing <meta name='viewport' content='width=device-width, initial-scale=1.0'>")

    if any(H_SCREEN_RE.search(tok) for tok in parser.class_tokens):
        errors.append("Banned Tailwind class 'h-screen' detected (must use 'min-h-[100dvh]')")

    if "prefers-reduced-motion" not in combined_css:
        warnings.append("Missing '@media (prefers-reduced-motion: reduce)' rule")

    if "tabular-nums" not in html_text and "tabular-nums" not in combined_css:
        warnings.append("No 'tabular-nums' styling detected for numeric/price alignment")

    if parser.svg_count == 0:
        warnings.append("Zero inline <svg> vector icons found")

    # 4. Screen & 5-State coverage
    if not parser.screens:
        errors.append("No screen sections found (expected data-screen='SCR-01', ...)")

    missing_states = [st for st in REQUIRED_STATES if st not in parser.states]
    if missing_states:
        errors.append(f"Missing 5-State UI coverage (data-state=...): {', '.join(missing_states)}")

    expected_screens: set[str] = set()
    if user_flows_path is not None and user_flows_path.is_file():
        uf_text = user_flows_path.read_text(encoding="utf-8", errors="replace")
        expected_screens = set(SCR_ID_RE.findall(uf_text))
        missing_screens = sorted(expected_screens - parser.screens)
        if missing_screens:
            errors.append(
                f"Prototype missing screens declared in USER_FLOWS.md: {', '.join(missing_screens)}"
            )

    # 5. Anti-AI-Slop & Placeholder Scan on visible DOM text
    visible_blob = "\n".join(parser.visible_texts)
    for pattern, label in SLOP_TEXT_PATTERNS:
        if pattern.search(visible_blob):
            errors.append(f"Visible HTML text contains {label}")

    metrics = {
        "screens_found": len(parser.screens),
        "screens_expected": len(expected_screens),
        "states_found": sorted(parser.states),
        "svg_icons_count": parser.svg_count,
        "contrast_pairs_checked": len(contrast_checks),
        "contrast_pairs_failed": sum(1 for c in contrast_checks if not c["pass"]),
    }

    return {
        "status": "PASS" if not errors else "FAIL",
        "html_path": str(html_path),
        "errors": errors,
        "warnings": warnings,
        "contrast_checks": contrast_checks,
        "metrics": metrics,
    }


REQUIRED_STUDIO_FILES = (
    "index.html",
    "tokens.css",
    "design-system.html",
    "wireframe.html",
    "prototype.html",
)
REQUIRED_DS_SECTIONS = ("colors", "typography", "layout-motion", "components", "icons", "guidelines")


def audit_html_studio(
    studio_dir: Path,
    *,
    user_flows_path: Path | None = None,
) -> dict[str, Any]:
    """Audit a complete Modular HTML Design Studio directory (canvas/)."""
    studio_dir = studio_dir.resolve()
    errors: list[str] = []
    warnings: list[str] = []

    if not studio_dir.is_dir():
        return {
            "status": "FAIL",
            "mode": "studio",
            "studio_dir": str(studio_dir),
            "errors": [f"HTML Studio directory does not exist: {studio_dir}"],
            "warnings": [],
            "contrast_checks": [],
            "metrics": {},
        }

    present_files: list[str] = []
    for fname in REQUIRED_STUDIO_FILES:
        fpath = studio_dir / fname
        if not fpath.is_file():
            errors.append(f"Missing required HTML Studio file: {fname}")
        elif not fpath.read_text(encoding="utf-8", errors="replace").strip():
            errors.append(f"HTML Studio file is empty: {fname}")
        else:
            present_files.append(fname)

    # Audit index.html studio hub wiring
    index_path = studio_dir / "index.html"
    if index_path.is_file():
        idx_text = index_path.read_text(encoding="utf-8", errors="replace")
        for ref in ("tokens.css", "design-system.html", "wireframe.html", "prototype.html"):
            if ref not in idx_text:
                errors.append(f"index.html: missing link/reference to {ref}")

    # Audit design-system.html reusable kit
    ds_sections_found: list[str] = []
    ds_svg_count = 0
    ds_path = studio_dir / "design-system.html"
    if ds_path.is_file():
        ds_text = ds_path.read_text(encoding="utf-8", errors="replace")
        ds_lower = ds_text.lower()
        if "tokens.css" not in ds_lower:
            errors.append("design-system.html: must link shared ./tokens.css")
        ds_parser = _PrototypeHTMLParser()
        ds_parser.feed(ds_text)
        ds_parser.close()
        ds_svg_count = ds_parser.svg_count
        if ds_svg_count == 0:
            errors.append("design-system.html: missing inline <svg> vector icons in Icon Gallery")
        if any(H_SCREEN_RE.search(tok) for tok in ds_parser.class_tokens):
            errors.append("design-system.html: banned Tailwind class 'h-screen' detected")
        ds_visible = "\n".join(ds_parser.visible_texts)
        for pattern, label in SLOP_TEXT_PATTERNS:
            if pattern.search(ds_visible):
                errors.append(f"design-system.html: visible text contains {label}")

        for sec in REQUIRED_DS_SECTIONS:
            if f'data-ds-section="{sec}"' in ds_lower or sec in ds_lower:
                ds_sections_found.append(sec)
            else:
                errors.append(f"design-system.html: missing reusable Design System section '{sec}'")

        if "data-copy" not in ds_lower:
            warnings.append("design-system.html: consider adding Copy CSS Var / Copy HTML / Copy SVG buttons for Stage 3 reuse")

    # Audit prototype.html + tokens.css (+ USER_FLOWS.md parity)
    proto_res: dict[str, Any] = {
        "errors": [],
        "warnings": [],
        "contrast_checks": [],
        "metrics": {},
    }
    proto_path = studio_dir / "prototype.html"
    tokens_path = studio_dir / "tokens.css"
    if proto_path.is_file():
        proto_res = audit_html_prototype(
            proto_path,
            tokens_path=tokens_path if tokens_path.is_file() else None,
            user_flows_path=user_flows_path,
        )
        errors.extend(f"prototype.html: {e}" for e in proto_res["errors"])
        warnings.extend(f"prototype.html: {w}" for w in proto_res["warnings"])

    pm = proto_res.get("metrics", {})
    metrics = {
        "studio_files_present": len(present_files),
        "studio_files_required": len(REQUIRED_STUDIO_FILES),
        "ds_sections_found": ds_sections_found,
        "ds_svg_icons_count": ds_svg_count,
        "screens_found": pm.get("screens_found", 0),
        "screens_expected": pm.get("screens_expected", 0),
        "states_found": pm.get("states_found", []),
        "contrast_pairs_checked": pm.get("contrast_pairs_checked", 0),
        "contrast_pairs_failed": pm.get("contrast_pairs_failed", 0),
    }

    return {
        "status": "PASS" if not errors else "FAIL",
        "mode": "studio",
        "studio_dir": str(studio_dir),
        "errors": errors,
        "warnings": warnings,
        "contrast_checks": proto_res.get("contrast_checks", []),
        "metrics": metrics,
    }


def format_markdown(result: dict[str, Any]) -> str:
    m = result.get("metrics", {})
    if result.get("mode") == "studio":
        lines = [
            f"STATUS: {result['status']} (HTML Studio: {result['studio_dir']})",
            (
                f"METRICS: studio_files={m.get('studio_files_present', 0)}/{m.get('studio_files_required', 5)}"
                + f" | ds_sections={len(m.get('ds_sections_found', []))}/{len(REQUIRED_DS_SECTIONS)}"
                + f" | ds_svgs={m.get('ds_svg_icons_count', 0)}"
                + f" | screens={m.get('screens_found', 0)}"
                + (f"/{m['screens_expected']}" if m.get("screens_expected") else "")
                + f" | states={len(m.get('states_found', []))}/5"
                + f" | contrast_checked={m.get('contrast_pairs_checked', 0)}"
                + f" (failed={m.get('contrast_pairs_failed', 0)})"
            ),
        ]
    else:
        lines = [
            f"STATUS: {result['status']} ({result['html_path']})",
            (
                f"METRICS: screens={m.get('screens_found', 0)}"
                + (f"/{m['screens_expected']}" if m.get("screens_expected") else "")
                + f" | states={len(m.get('states_found', []))}/5"
                + f" | svgs={m.get('svg_icons_count', 0)}"
                + f" | contrast_checked={m.get('contrast_pairs_checked', 0)}"
                + f" (failed={m.get('contrast_pairs_failed', 0)})"
            ),
        ]
    if result["errors"]:
        lines.append("ERRORS:")
        for e in result["errors"]:
            lines.append(f"  - {e}")
    if result["warnings"]:
        lines.append("WARNINGS:")
        for w in result["warnings"]:
            lines.append(f"  - {w}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Layer 1 deterministic static & WCAG auditor for HTML Design Studio (canvas/) or single prototype.html."
    )
    parser.add_argument("target", help="Path to HTML Studio directory (canvas/) OR single prototype.html")
    parser.add_argument("--tokens", default=None, help="Optional path to canvas/tokens.css (single-file mode)")
    parser.add_argument("--user-flows", default=None, help="Optional path to Stage 1 USER_FLOWS.md for SCR-xx parity")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Output format")
    args = parser.parse_args(argv)

    target_path = Path(args.target)
    uf_path = Path(args.user_flows) if args.user_flows else None
    if target_path.is_dir():
        res = audit_html_studio(target_path, user_flows_path=uf_path)
    else:
        res = audit_html_prototype(
            target_path,
            tokens_path=Path(args.tokens) if args.tokens else None,
            user_flows_path=uf_path,
        )

    if args.format == "json":
        print(json.dumps(res, indent=2))
    else:
        print(format_markdown(res))

    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
