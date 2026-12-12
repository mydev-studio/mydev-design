#!/usr/bin/env python3
"""Environment & design-tool detector for MyDev Design (Stage 2).

Python 3.9+ stdlib only. Zero external dependencies.
Detects upstream Stage 1 plans (docs/01-plan/), existing Stage 2 designs,
figcraft-studio hybrid bridge availability (including ui-ux-pro-max),
existing .figcraft canvas files, database schema setups, and UI frameworks.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

IGNORE_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
    "target",
    "vendor",
}

DB_INDICATORS = [
    ("prisma/schema.prisma", "Prisma"),
    ("drizzle.config.ts", "Drizzle"),
    ("drizzle.config.js", "Drizzle"),
    ("alembic.ini", "Alembic (SQLAlchemy)"),
    ("supabase/migrations", "Supabase Migrations"),
    ("migrations", "SQL/Framework Migrations"),
]

UI_INDICATORS = [
    ("components.json", "shadcn/ui"),
    ("tailwind.config.ts", "Tailwind CSS"),
    ("tailwind.config.js", "Tailwind CSS"),
    ("tailwind.config.mjs", "Tailwind CSS"),
    ("next.config.ts", "Next.js"),
    ("next.config.mjs", "Next.js"),
    ("next.config.js", "Next.js"),
    ("vite.config.ts", "Vite"),
    ("vite.config.js", "Vite"),
    ("pubspec.yaml", "Flutter"),
    ("app.json", "React Native / Expo"),
]


def _find_figcraft_files(root: Path, max_depth: int = 3) -> list[str]:
    found: list[str] = []

    def _walk(current: Path, depth: int) -> None:
        if depth > max_depth:
            return
        try:
            entries = sorted(current.iterdir(), key=lambda p: p.name.lower())
        except PermissionError:
            return
        for entry in entries:
            if entry.is_dir():
                if entry.name in IGNORE_DIRS:
                    continue
                _walk(entry, depth + 1)
            elif entry.is_file() and entry.suffix.lower() == ".figcraft":
                found.append(entry.relative_to(root).as_posix())

    _walk(root, 0)
    return found


def detect_design_environment(workspace: Path, home_dir: Path | None = None) -> dict[str, Any]:
    root = workspace.resolve()
    if not root.exists() or not root.is_dir():
        raise FileNotFoundError(f"Workspace path does not exist or is not a directory: {root}")

    home = (home_dir or Path.home()).resolve()

    # 1. Upstream Stage 1 plans
    stage1_plans: list[str] = []
    plan_root = root / "docs" / "01-plan"
    if plan_root.is_dir():
        for handoff in sorted(plan_root.glob("*/HANDOFF.md")):
            stage1_plans.append(handoff.parent.relative_to(root).as_posix())

    # 2. Existing Stage 2 designs
    stage2_designs: list[str] = []
    design_root = root / "docs" / "02-design"
    if design_root.is_dir():
        for folder in sorted(design_root.iterdir()):
            if folder.is_dir():
                stage2_designs.append(folder.relative_to(root).as_posix())

    # 3. Hybrid Bridge: figcraft-studio detection (project-scoped first, then global)
    figcraft_studio_candidates = [
        root / ".agents" / "plugins" / "figcraft-studio",
        home / ".gemini" / "config" / "plugins" / "figcraft-studio",
    ]
    figcraft_studio_path: Path | None = None
    for candidate in figcraft_studio_candidates:
        if candidate.is_dir() and (candidate / "plugin.json").is_file():
            figcraft_studio_path = candidate
            break

    ui_ux_pro_max_script: str | None = None
    ensure_figcraft_script: str | None = None
    if figcraft_studio_path is not None:
        search_py = figcraft_studio_path / "skills" / "ui-ux-pro-max" / "scripts" / "search.py"
        if search_py.is_file():
            ui_ux_pro_max_script = str(search_py)
        for script_name in ("ensure-figcraft.ps1", "ensure-figcraft.sh"):
            cand = figcraft_studio_path / "scripts" / script_name
            if cand.is_file():
                ensure_figcraft_script = str(cand)
                break

    # 4. Existing .figcraft canvas files
    figcraft_files = _find_figcraft_files(root, max_depth=3)

    # 5. DB & UI stack indicators
    db_tools = [
        {"path": rel, "tool": label}
        for rel, label in DB_INDICATORS
        if (root / rel).exists()
    ]
    ui_tools = [
        {"path": rel, "tool": label}
        for rel, label in UI_INDICATORS
        if (root / rel).exists()
    ]

    recommended_ui_mode = "figcraft-studio-hybrid" if figcraft_studio_path else "standalone-anti-slop"

    return {
        "workspace": str(root),
        "upstream_stage1_plans": stage1_plans,
        "existing_stage2_designs": stage2_designs,
        "figcraft_studio": {
            "installed": figcraft_studio_path is not None,
            "path": str(figcraft_studio_path) if figcraft_studio_path else None,
            "ui_ux_pro_max_script": ui_ux_pro_max_script,
            "ensure_figcraft_script": ensure_figcraft_script,
        },
        "existing_figcraft_canvases": figcraft_files,
        "detected_db_tools": db_tools,
        "detected_ui_tools": ui_tools,
        "recommended_ui_mode": recommended_ui_mode,
    }


def format_markdown(data: dict[str, Any]) -> str:
    fc = data["figcraft_studio"]
    lines = [
        "# Stage 2 Tool & Context Scan",
        f"- **Workspace:** `{data['workspace']}`",
        f"- **Recommended UI Mode:** `{data['recommended_ui_mode']}`",
        f"- **FigCraft Studio Installed:** `{'yes' if fc['installed'] else 'no'}`",
    ]
    if fc["installed"]:
        lines.append(f"  - Path: `{fc['path']}`")
        if fc["ui_ux_pro_max_script"]:
            lines.append(f"  - `ui-ux-pro-max` Search Script: `{fc['ui_ux_pro_max_script']}`")

    lines.append(
        "- **Upstream Stage 1 Plans (`docs/01-plan/`):** "
        + (", ".join(f"`{p}`" for p in data["upstream_stage1_plans"]) or "None")
    )
    lines.append(
        "- **Existing `.figcraft` Canvases:** "
        + (", ".join(f"`{c}`" for c in data["existing_figcraft_canvases"]) or "None")
    )
    lines.append(
        "- **Detected DB Tools:** "
        + (", ".join(f"{d['tool']} (`{d['path']}`)" for d in data["detected_db_tools"]) or "None")
    )
    lines.append(
        "- **Detected UI Stack:** "
        + (", ".join(f"{u['tool']} (`{u['path']}`)" for u in data["detected_ui_tools"]) or "None")
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Detect Stage 2 design tools and upstream plans.")
    parser.add_argument("path", nargs="?", default=".", help="Workspace root directory (default: .)")
    parser.add_argument("--home", default=None, help="Optional home directory override")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Output format")
    args = parser.parse_args(argv)

    try:
        result = detect_design_environment(
            Path(args.path),
            home_dir=Path(args.home) if args.home else None,
        )
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(format_markdown(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
