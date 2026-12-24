#!/usr/bin/env python3
"""Environment, plugin de-conflict & design-tool detector for MyDev Design (Stage 2 v2.0).

Python 3.9+ stdlib only. Zero external dependencies.
Detects upstream Stage 1 plans, existing Stage 2 designs, installed specialist
plugins/skills (figcraft-studio, impeccable, ui-ux-pro-max, design-taste-frontend,
supabase-postgres-best-practices, threat-modeling-toolkit), existing .figcraft
canvases, and computes an explicit active_skill_resolution table so specialist
plugins NEVER conflict with mydev-design's standalone fallback rules.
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


def _find_external_skill_or_plugin(root: Path, home: Path, names: tuple[str, ...]) -> Path | None:
    search_roots = (
        root / ".agents" / "plugins",
        root / ".agents" / "skills",
        root / ".claude" / "skills",
        home / ".gemini" / "config" / "plugins",
        home / ".gemini" / "config" / "skills",
        home / ".agents" / "skills",
        home / ".claude" / "skills",
    )
    for base in search_roots:
        if not base.is_dir():
            continue
        for name in names:
            cand = base / name
            if cand.is_dir() and (
                (cand / "plugin.json").is_file()
                or (cand / ".claude-plugin" / "plugin.json").is_file()
                or (cand / "SKILL.md").is_file()
            ):
                return cand
    return None


def detect_design_environment(workspace: Path, home_dir: Path | None = None) -> dict[str, Any]:
    root = workspace.resolve()
    if not root.exists() or not root.is_dir():
        raise FileNotFoundError(f"Workspace path does not exist or is not a directory: {root}")

    home = (home_dir or Path.home()).resolve()

    # 1. Upstream Stage 1 plans & existing Stage 2 designs
    stage1_plans: list[str] = []
    plan_root = root / "docs" / "01-plan"
    if plan_root.is_dir():
        for handoff in sorted(plan_root.glob("*/HANDOFF.md")):
            stage1_plans.append(handoff.parent.relative_to(root).as_posix())

    stage2_designs: list[str] = []
    design_root = root / "docs" / "02-design"
    if design_root.is_dir():
        for folder in sorted(design_root.iterdir()):
            if folder.is_dir():
                stage2_designs.append(folder.relative_to(root).as_posix())

    # 2. Specialist External Plugin / Skill Detection (Strict De-Conflict)
    figcraft_studio_path = _find_external_skill_or_plugin(root, home, ("figcraft-studio",))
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

    external_specialists = {
        "impeccable": _find_external_skill_or_plugin(root, home, ("impeccable",)),
        "ui_ux_pro_max_standalone": _find_external_skill_or_plugin(root, home, ("ui-ux-pro-max", "ui-ux-pro-max-skill")),
        "design_taste_frontend": _find_external_skill_or_plugin(root, home, ("design-taste-frontend", "taste-skill")),
        "postgres_best_practices": _find_external_skill_or_plugin(
            root, home, ("supabase-postgres-best-practices", "postgresql-best-practices", "supabase")
        ),
        "threat_modeling_toolkit": _find_external_skill_or_plugin(
            root, home, ("threat-modeling-toolkit", "threat-modeling", "stride-threat-modeling")
        ),
    }

    # 3. Compute Deterministic De-Conflict Skill Resolution Table
    if figcraft_studio_path is not None:
        ui_ds_res = {
            "mode": "DELEGATE",
            "authority": "figcraft-studio (ui-ux-pro-max + design-taste-frontend + ui-optical-polish + ux-writing-microcopy)",
            "load_mydev_fallback": False,
        }
        ui_canvas_res = {
            "mode": "DELEGATE",
            "authority": "figcraft-studio (figcraft-automator + figcraft-web-ui / figcraft-mobile-ui)",
            "load_mydev_fallback": False,
        }
        ui_audit_res = {
            "mode": "DELEGATE",
            "authority": "figcraft-studio (ui-critic-audit)",
            "load_mydev_fallback": False,
        }
        recommended_ui_mode = "figcraft-studio-hybrid"
    elif external_specialists["impeccable"] is not None:
        ui_ds_res = {
            "mode": "DELEGATE",
            "authority": f"impeccable ({external_specialists['impeccable']})",
            "load_mydev_fallback": False,
        }
        ui_canvas_res = {
            "mode": "STANDALONE",
            "authority": "mydev-design (wireframe-to-hifi: Stitch / Excalidraw / Markdown 5-State)",
            "load_mydev_fallback": True,
        }
        ui_audit_res = {
            "mode": "DELEGATE",
            "authority": f"impeccable /audit ({external_specialists['impeccable']})",
            "load_mydev_fallback": False,
        }
        recommended_ui_mode = "external-ui-delegated"
    elif external_specialists["ui_ux_pro_max_standalone"] or external_specialists["design_taste_frontend"]:
        ext_names = [
            k for k in ("ui_ux_pro_max_standalone", "design_taste_frontend")
            if external_specialists[k] is not None
        ]
        ui_ds_res = {
            "mode": "DELEGATE",
            "authority": ", ".join(ext_names),
            "load_mydev_fallback": False,
        }
        ui_canvas_res = {
            "mode": "STANDALONE",
            "authority": "mydev-design (wireframe-to-hifi)",
            "load_mydev_fallback": True,
        }
        ui_audit_res = {
            "mode": "STANDALONE",
            "authority": "mydev-design (design-audit-improve 100-pt rubric)",
            "load_mydev_fallback": True,
        }
        recommended_ui_mode = "external-ui-delegated"
    else:
        ui_ds_res = {
            "mode": "STANDALONE",
            "authority": "mydev-design (references/anti-slop-reference.md)",
            "load_mydev_fallback": True,
        }
        ui_canvas_res = {
            "mode": "STANDALONE",
            "authority": "mydev-design (wireframe-to-hifi: Stitch / Excalidraw / Markdown 5-State)",
            "load_mydev_fallback": True,
        }
        ui_audit_res = {
            "mode": "STANDALONE",
            "authority": "mydev-design (design-audit-improve 100-pt rubric)",
            "load_mydev_fallback": True,
        }
        recommended_ui_mode = "standalone-anti-slop"

    if external_specialists["postgres_best_practices"] is not None:
        db_res = {
            "mode": "DELEGATE",
            "authority": str(external_specialists["postgres_best_practices"]),
            "load_mydev_fallback": False,
        }
    else:
        db_res = {
            "mode": "STANDALONE",
            "authority": "mydev-design (schema-designer built-in production SQL rules)",
            "load_mydev_fallback": True,
        }

    if external_specialists["threat_modeling_toolkit"] is not None:
        tm_res = {
            "mode": "DELEGATE",
            "authority": str(external_specialists["threat_modeling_toolkit"]),
            "load_mydev_fallback": False,
        }
    else:
        tm_res = {
            "mode": "STANDALONE",
            "authority": "mydev-design (pragmatic-arch-adr built-in STRIDE rules)",
            "load_mydev_fallback": True,
        }

    # 4. Existing .figcraft canvases, HTML prototypes & DB/UI stack indicators
    figcraft_files = _find_figcraft_files(root, max_depth=3)
    html_prototypes: list[str] = []
    if design_root.is_dir():
        for proto in sorted(design_root.glob("*/canvas/prototype.html")):
            html_prototypes.append(proto.relative_to(root).as_posix())
    prototyping_mediums = (
        ["html-workbench", "figcraft-mcp", "hybrid", "markdown"]
        if figcraft_studio_path is not None
        else ["html-workbench", "markdown"]
    )
    db_tools = [{"path": rel, "tool": label} for rel, label in DB_INDICATORS if (root / rel).exists()]
    ui_tools = [{"path": rel, "tool": label} for rel, label in UI_INDICATORS if (root / rel).exists()]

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
        "external_specialists": {
            k: (str(v) if v is not None else None) for k, v in external_specialists.items()
        },
        "active_skill_resolution": {
            "threat_modeling": tm_res,
            "db_best_practices": db_res,
            "ui_design_system": ui_ds_res,
            "ui_canvas_hifi": ui_canvas_res,
            "ui_audit": ui_audit_res,
        },
        "available_prototyping_mediums": prototyping_mediums,
        "existing_figcraft_canvases": figcraft_files,
        "existing_html_prototypes": html_prototypes,
        "detected_db_tools": db_tools,
        "detected_ui_tools": ui_tools,
        "recommended_ui_mode": recommended_ui_mode,
    }


def format_markdown(data: dict[str, Any]) -> str:
    fc = data["figcraft_studio"]
    lines = [
        "# Stage 2 Tool & Skill De-Conflict Scan",
        f"- **Workspace:** `{data['workspace']}`",
        f"- **Recommended UI Mode:** `{data['recommended_ui_mode']}`",
        f"- **FigCraft Studio Installed:** `{'yes' if fc['installed'] else 'no'}`",
    ]
    if fc["installed"]:
        lines.append(f"  - Path: `{fc['path']}`")
        if fc["ui_ux_pro_max_script"]:
            lines.append(f"  - `ui-ux-pro-max` Search Script: `{fc['ui_ux_pro_max_script']}`")

    lines.append("\n## Active Skill Resolution (De-Conflict Table)")
    lines.append("| Domain | Mode | Canonical Authority | Load `mydev-design` Fallback? |")
    lines.append("| :--- | :---: | :--- | :---: |")
    for domain, cfg in data["active_skill_resolution"].items():
        fb = "YES" if cfg["load_mydev_fallback"] else "NO (De-conflicted)"
        lines.append(f"| `{domain}` | `{cfg['mode']}` | {cfg['authority']} | `{fb}` |")

    lines.append(
        "\n- **Upstream Stage 1 Plans (`docs/01-plan/`):** "
        + (", ".join(f"`{p}`" for p in data["upstream_stage1_plans"]) or "None")
    )
    lines.append(
        "- **Available Prototyping Mediums (User Choice in Phase 3):** "
        + ", ".join(f"`{m}`" for m in data["available_prototyping_mediums"])
    )
    lines.append(
        "- **Existing `.figcraft` Canvases:** "
        + (", ".join(f"`{c}`" for c in data["existing_figcraft_canvases"]) or "None")
    )
    lines.append(
        "- **Existing HTML Prototypes:** "
        + (", ".join(f"`{h}`" for h in data["existing_html_prototypes"]) or "None")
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
    parser = argparse.ArgumentParser(description="Detect Stage 2 design tools and compute de-conflicted skill resolution.")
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
