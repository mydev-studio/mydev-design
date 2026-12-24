#!/usr/bin/env python3
"""Automated Quality Gate validator for MyDev Design (Stage 2 v2.0).

Python 3.9+ stdlib only. Zero external dependencies.
Validates Stage 2 deliverables (ARCH.md, DATA_MODEL.md, CONTRACTS.md,
DESIGN_SYSTEM.md, TASKS.md, HANDOFF.md), expanded deterministic Anti-AI-Slop
checks (clichés, h-screen, raw UI emojis), granularity-aware atomic task
ceilings (<= 2 for Micro-Atomic, <= 5 for Standard), and cross-stage
S-xx -> T-xx traceability against Stage 1 SLICES.md.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

REQUIRED_FILES = (
    "00-INDEX.md",
    "ARCH.md",
    "DATA_MODEL.md",
    "CONTRACTS.md",
    "DESIGN_SYSTEM.md",
    "TASKS.md",
    "HANDOFF.md",
)

PLACEHOLDER_PATTERNS = [
    (re.compile(r"\bTBD\b"), "TBD placeholder"),
    (re.compile(r"\bTODO\b"), "TODO placeholder"),
    (re.compile(r"\bFIXME\b"), "FIXME placeholder"),
    (re.compile(r"lorem\s+ipsum", re.IGNORECASE), "Lorem ipsum placeholder"),
    (
        re.compile(r"<\s*(?:slug|Project / Feature Title|Atomic Task Title|Core View|exact/path/to/[^>]+)>"),
        "Unfilled template angle-bracket placeholder",
    ),
    (re.compile(r"\[\s*(?:insert|isi di sini|placeholder)[^\]]*\]", re.IGNORECASE), "Unfilled bracket placeholder"),
]

AI_SLOP_PATTERNS = [
    (re.compile(r"\bsupercharge\s+your\b", re.IGNORECASE), "AI-slop cliché ('supercharge your')"),
    (re.compile(r"\bunleash\s+the\s+power\b", re.IGNORECASE), "AI-slop cliché ('unleash the power')"),
    (re.compile(r"\belevate\s+your\s+workflow\b", re.IGNORECASE), "AI-slop cliché ('elevate your workflow')"),
    (re.compile(r"\bjohn\s+doe\b", re.IGNORECASE), "Placeholder persona ('John Doe')"),
    (re.compile(r"(?<!ban\s)(?<!no\s)(?<!avoid\s)(?<!not\s)\bh-screen\b", re.IGNORECASE), "Banned viewport class ('h-screen'; use min-h-[100dvh])"),
    (re.compile(r"[🚀🔥⚙️🏠✨💡🎉]"), "Raw UI emoji detected (use 24px SVG vector icons only)"),
]

FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
ADR_ID_RE = re.compile(r"\bADR-\d{2,}\b")
THREAT_ID_RE = re.compile(r"\bTM-\d{2,}\b")
CONTRACT_ID_RE = re.compile(r"\bC-\d{2,}\b")
TASK_HEADER_RE = re.compile(r"^###\s+\[[ xX]\]\s+`?(T-\d{2,})`?", re.MULTILINE)
SLICE_ID_RE = re.compile(r"\bS-\d{2,}\b")
FILE_ENTRY_RE = re.compile(r"^\s*-\s*(?:Create|Modify|Delete|Update)\s*:", re.MULTILINE | re.IGNORECASE)


def strip_code_blocks(text: str) -> str:
    return FENCED_CODE_RE.sub("", text)


def _strip_ban_checklist_section(text: str) -> str:
    """Exclude the Anti-AI-Slop Ban Checklist section when scanning for slop phrases."""
    return re.sub(
        r"##\s*3\.\s*Anti-AI-Slop Ban Checklist.*?(?=\n##\s|\Z)",
        "",
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )


def _parse_task_blocks(tasks_text: str) -> list[tuple[str, str]]:
    matches = list(TASK_HEADER_RE.finditer(tasks_text))
    blocks: list[tuple[str, str]] = []
    for idx, match in enumerate(matches):
        task_id = match.group(1)
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(tasks_text)
        blocks.append((task_id, tasks_text[start:end]))
    return blocks


def validate_design_dir(design_dir: Path, plan_dir: Path | None = None) -> dict[str, Any]:
    design_dir = design_dir.resolve()
    errors: list[str] = []
    warnings: list[str] = []

    if not design_dir.exists() or not design_dir.is_dir():
        return {
            "status": "FAIL",
            "design_dir": str(design_dir),
            "errors": [f"Design directory does not exist: {design_dir}"],
            "warnings": [],
            "metrics": {},
        }

    # 1. Required files check
    contents: dict[str, str] = {}
    for filename in REQUIRED_FILES:
        fpath = design_dir / filename
        if not fpath.is_file():
            errors.append(f"Missing required artifact: {filename}")
        else:
            text = fpath.read_text(encoding="utf-8", errors="replace")
            if not text.strip():
                errors.append(f"Artifact is empty: {filename}")
            contents[filename] = text

    # 2. Zero placeholders check
    for filename, text in contents.items():
        clean = strip_code_blocks(text)
        for pattern, label in PLACEHOLDER_PATTERNS:
            if pattern.search(clean):
                errors.append(f"{filename}: contains unresolved {label}")

    # 3. ARCH.md checks
    adr_count = 0
    threat_count = 0
    if "ARCH.md" in contents:
        arch = contents["ARCH.md"]
        if "```mermaid" not in arch.lower():
            errors.append("ARCH.md: missing Mermaid architecture diagram")
        adrs = set(ADR_ID_RE.findall(arch))
        adr_count = len(adrs)
        if not adrs:
            errors.append("ARCH.md: missing ADR-Lite entries (expected ADR-01, ...)")
        threats = set(THREAT_ID_RE.findall(arch))
        threat_count = len(threats)
        if not threats:
            errors.append("ARCH.md: missing Threat Model / STRIDE controls (expected TM-01, ...)")
        elif threat_count < 4:
            warnings.append(f"ARCH.md: only {threat_count} threat control(s) defined; recommended >= 4-6 covering STRIDE")

    # 4. DATA_MODEL.md checks
    if "DATA_MODEL.md" in contents:
        dm = contents["DATA_MODEL.md"]
        dm_lower = dm.lower()
        is_stateless = "n/a (stateless)" in dm_lower or ("stateless" in dm_lower and "n/a" in dm_lower)
        if not is_stateless:
            if "erdiagram" not in dm_lower and "```mermaid" not in dm_lower:
                errors.append("DATA_MODEL.md: missing ERD Mermaid diagram (or mark explicitly N/A (Stateless))")
            if "migration" not in dm_lower:
                errors.append("DATA_MODEL.md: missing Migration strategy section")

    # 5. CONTRACTS.md checks
    contract_count = 0
    if "CONTRACTS.md" in contents:
        contracts = contents["CONTRACTS.md"]
        c_ids = set(CONTRACT_ID_RE.findall(contracts))
        contract_count = len(c_ids)
        if not c_ids:
            errors.append("CONTRACTS.md: missing interface contract IDs (expected C-01, ...)")
        if "error" not in contracts.lower():
            errors.append("CONTRACTS.md: missing standard error envelope / error cases")

    # 6. DESIGN_SYSTEM.md checks (UI vs Headless + Deterministic Anti-AI-Slop scan)
    ui_mode = "ui"
    if "DESIGN_SYSTEM.md" in contents:
        ds = contents["DESIGN_SYSTEM.md"]
        ds_lower = ds.lower()
        is_headless = bool(re.search(r"ui\s*mode\*?\*?\s*:\*?\*?.*?n/a\s*\(?(?:headless|cli|api)", ds_lower))
        if is_headless:
            ui_mode = "headless"
        else:
            for dial in ("design_variance", "motion_intensity", "visual_density"):
                if dial not in ds_lower:
                    errors.append(f"DESIGN_SYSTEM.md: missing Design Dial '{dial.upper()}'")
            for state in ("ideal", "empty", "loading", "error", "overflow"):
                if state not in ds_lower:
                    errors.append(f"DESIGN_SYSTEM.md: missing 5-State UI coverage for '{state}'")
            if "design auditor score" not in ds_lower and "maker" not in ds_lower:
                warnings.append("DESIGN_SYSTEM.md: missing Design Auditor score / Maker-Checker audit summary")

            scannable = _strip_ban_checklist_section(strip_code_blocks(ds))
            for pattern, label in AI_SLOP_PATTERNS:
                if pattern.search(scannable):
                    errors.append(f"DESIGN_SYSTEM.md: detected {label}")

            # Verify Modular HTML Design Studio completeness when HTML backend is declared
            is_html_studio = bool(
                re.search(
                    r"(?:canvas|prototype)\s*backend\s*used\*?\*?\s*:\*?\*?.*?(?:html\s*(?:workbench|design\s*studio|prototype)|hybrid)",
                    ds_lower,
                )
            )
            if is_html_studio:
                canvas_dir = design_dir / "canvas"
                if not canvas_dir.is_dir():
                    errors.append("DESIGN_SYSTEM.md declares HTML Studio backend, but 'canvas/' folder is missing")
                else:
                    for studio_file in ("index.html", "tokens.css", "design-system.html", "wireframe.html", "prototype.html"):
                        sf = canvas_dir / studio_file
                        if not sf.is_file() or not sf.read_text(encoding="utf-8", errors="replace").strip():
                            errors.append(f"HTML Design Studio missing required file: canvas/{studio_file}")

    # 7. TASKS.md checks (Granularity-aware atomic ceiling, Path Anchoring, Verification, S-xx traceability)
    task_blocks: list[tuple[str, str]] = []
    if "TASKS.md" in contents:
        tasks = contents["TASKS.md"]
        tasks_lower = tasks.lower()

        if "dependency graph" not in tasks_lower:
            errors.append("TASKS.md: missing Dependency Graph section")

        is_micro_atomic = bool(re.search(r"granularity\s*mode\*?\*?\s*:\*?\*?.*?micro-atomic", tasks_lower))
        file_ceiling = 2 if is_micro_atomic else 5

        task_blocks = _parse_task_blocks(tasks)
        if not task_blocks:
            errors.append("TASKS.md: no atomic task headers found (expected '### [ ] T-01: ...')")

        for task_id, body in task_blocks:
            body_lower = body.lower()
            if "files:" not in body_lower:
                errors.append(f"TASKS.md ({task_id}): missing 'Files:' path anchoring section")
            else:
                file_entries = FILE_ENTRY_RE.findall(body)
                if not file_entries:
                    errors.append(f"TASKS.md ({task_id}): 'Files:' must list explicit Create:/Modify: paths")
                elif len(file_entries) > file_ceiling:
                    errors.append(
                        f"TASKS.md ({task_id}): touches {len(file_entries)} files (exceeds ceiling of {file_ceiling} files; split task)"
                    )
            if "verification:" not in body_lower:
                errors.append(f"TASKS.md ({task_id}): missing executable 'Verification:' criterion")

        # Cross-stage traceability against Stage 1 SLICES.md
        if plan_dir is not None:
            slices_file = plan_dir.resolve() / "SLICES.md"
            if not slices_file.is_file():
                warnings.append(f"Stage 1 SLICES.md not found at {slices_file}; skipped S-xx traceability check")
            else:
                slices_text = slices_file.read_text(encoding="utf-8", errors="replace")
                expected_slices = set(SLICE_ID_RE.findall(slices_text))
                covered_slices = set(SLICE_ID_RE.findall(tasks))
                missing_slices = sorted(expected_slices - covered_slices)
                if missing_slices:
                    errors.append(
                        f"TASKS.md: missing Vertical Slice traceability from Stage 1 SLICES.md: {', '.join(missing_slices)}"
                    )

    # 8. HANDOFF.md checks
    if "HANDOFF.md" in contents:
        handoff = contents["HANDOFF.md"]
        for ref in ("ARCH.md", "DATA_MODEL.md", "CONTRACTS.md", "DESIGN_SYSTEM.md", "TASKS.md"):
            if ref not in handoff:
                errors.append(f"HANDOFF.md: missing reference to {ref}")
        if "mydev-build" not in handoff.lower() and "03-build" not in handoff.lower():
            errors.append("HANDOFF.md: missing target handoff reference to Stage 3 (mydev-build / 03-build)")

    metrics = {
        "ui_mode": ui_mode,
        "adrs_count": adr_count,
        "threats_count": threat_count,
        "contracts_count": contract_count,
        "tasks_count": len(task_blocks),
    }

    return {
        "status": "PASS" if not errors else "FAIL",
        "design_dir": str(design_dir),
        "errors": errors,
        "warnings": warnings,
        "metrics": metrics,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Stage 2 design artifacts for MyDev Design.")
    parser.add_argument("design_dir", help="Path to docs/02-design/<slug> directory")
    parser.add_argument("--plan-dir", default=None, help="Optional path to Stage 1 docs/01-plan/<slug> for S-xx traceability")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args(argv)

    result = validate_design_dir(
        Path(args.design_dir),
        plan_dir=Path(args.plan_dir) if args.plan_dir else None,
    )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"STATUS: {result['status']} ({result['design_dir']})")
        if result["metrics"]:
            m = result["metrics"]
            print(
                f"METRICS: ui={m['ui_mode']} | ADRs={m['adrs_count']} | "
                f"threats={m['threats_count']} | contracts={m['contracts_count']} | tasks={m['tasks_count']}"
            )
        if result["errors"]:
            print("\nERRORS:")
            for err in result["errors"]:
                print(f"  - {err}")
        if result["warnings"]:
            print("\nWARNINGS:")
            for warn in result["warnings"]:
                print(f"  - {warn}")

    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
