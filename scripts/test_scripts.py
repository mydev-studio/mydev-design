#!/usr/bin/env python3
"""Unit tests for MyDev Design scripts (detect_design_tools.py & validate_design.py)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from audit_html_prototype import audit_html_prototype, audit_html_studio, contrast_ratio
from detect_design_tools import detect_design_environment, format_markdown
from validate_design import validate_design_dir


def _write_valid_design(base: Path, *, headless: bool = False, stateless: bool = False) -> None:
    (base / "00-INDEX.md").write_text(
        "# Stage 2 Index: Solo Invoice Tracker\n\n1. [ARCH.md](./ARCH.md)\n2. [DATA_MODEL.md](./DATA_MODEL.md)\n3. [CONTRACTS.md](./CONTRACTS.md)\n4. [DESIGN_SYSTEM.md](./DESIGN_SYSTEM.md)\n5. [TASKS.md](./TASKS.md)\n6. [HANDOFF.md](./HANDOFF.md)\n",
        encoding="utf-8",
    )
    (base / "ARCH.md").write_text(
        """# ARCHITECTURE: Solo Invoice Tracker

```mermaid
flowchart LR
    User --> App --> DB[(Postgres)]
```

### `ADR-01` — Modular Monolith on Next.js + Postgres
- Decision: Single deployable monolith.

## STRIDE Threat Model Lite
- `TM-01`: Spoofing — Supabase Auth session middleware.
- `TM-02`: Tampering — Zod validation & HMAC webhooks.
- `TM-03`: Repudiation — Audit timestamps.
- `TM-04`: Info Disclosure — Safe error envelopes, env-only secrets.
- `TM-05`: DoS — Pagination limit <= 100 & rate limits.
- `TM-06`: Elevation of Privilege — Ownership check + RLS.
""",
        encoding="utf-8",
    )

    if stateless:
        (base / "DATA_MODEL.md").write_text(
            "# DATA MODEL\n- **Database Engine / ORM:** N/A (Stateless)\n",
            encoding="utf-8",
        )
    else:
        (base / "DATA_MODEL.md").write_text(
            """# DATA MODEL: Solo Invoice Tracker

```mermaid
erDiagram
    USERS ||--o{ INVOICES : owns
```

## Migration Strategy
Versioned SQL migrations via Drizzle from Day 1.
""",
            encoding="utf-8",
        )

    (base / "CONTRACTS.md").write_text(
        """# INTERFACE CONTRACTS

## Standard Error Envelope
Returns `{ "error": { "code": "...", "message": "..." } }`.

### `C-01` — POST /api/v1/invoices
- Auth: Required
""",
        encoding="utf-8",
    )

    if headless:
        (base / "DESIGN_SYSTEM.md").write_text(
            "# DESIGN SYSTEM\n- **UI Mode:** N/A (Headless/CLI)\n",
            encoding="utf-8",
        )
    else:
        (base / "DESIGN_SYSTEM.md").write_text(
            """# DESIGN SYSTEM: Solo Invoice Tracker

- **UI Mode:** Web App
- **Design Auditor Score:** 92/100 (PASS)

## 1. Design Dials
- `DESIGN_VARIANCE`: 5
- `MOTION_INTENSITY`: 4
- `VISUAL_DENSITY`: 6

## 2. Geometry
- Viewport: `min-h-[100dvh]`

## 3. Anti-AI-Slop Ban Checklist
- [x] Zero cliché marketing verbs or dummy placeholders.

## 4. 5-State UI Matrix
| Screen | Ideal | Empty | Loading | Error | Overflow |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Invoices | Populated table | CTA Buat Invoice | Skeleton rows | Retry banner | Truncated client names |
""",
            encoding="utf-8",
        )

    (base / "TASKS.md").write_text(
        """# IMPLEMENTATION TASKS

## Dependency Graph
T-01 --> T-02

## Slice `S-01`: Invoice Creation
### [ ] `T-01`: Create invoice schema and migration
- **Traces To:** `S-01`, `F-01`, `AC-01`
- **Dependencies:** None
- **Files:**
  - Create: `src/db/schema/invoices.ts`
  - Create: `drizzle/0001_invoices.sql`
- **Verification:** `npm run db:migrate -- --dry-run`

## Slice `S-02`: Payment Status Sync
### [ ] `T-02`: Implement invoice endpoint and webhook handler
- **Traces To:** `S-02`, `F-02`, `AC-02`
- **Dependencies:** `T-01`
- **Files:**
  - Create: `src/modules/invoices/handler.ts`
  - Create: `src/modules/invoices/handler.test.ts`
- **Verification:** `npm test -- invoices`
""",
        encoding="utf-8",
    )

    (base / "HANDOFF.md").write_text(
        """# HANDOFF: Stage 2 -> Stage 3 (`mydev-build`)

Read `ARCH.md`, `DATA_MODEL.md`, `CONTRACTS.md`, `DESIGN_SYSTEM.md`, and `TASKS.md` before building `docs/03-build/invoice-tracker/`.
""",
        encoding="utf-8",
    )


class TestDetectDesignTools(unittest.TestCase):
    def test_detects_standalone_fallback_when_no_external_plugins(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_ws, tempfile.TemporaryDirectory() as tmp_home:
            ws = Path(tmp_ws)
            plan = ws / "docs" / "01-plan" / "demo-app"
            plan.mkdir(parents=True)
            (plan / "HANDOFF.md").write_text("# Handoff\n", encoding="utf-8")
            (ws / "tailwind.config.ts").write_text("export default {};\n", encoding="utf-8")

            res = detect_design_environment(ws, home_dir=Path(tmp_home))
            self.assertEqual(res["recommended_ui_mode"], "standalone-anti-slop")
            self.assertFalse(res["figcraft_studio"]["installed"])
            self.assertEqual(res["active_skill_resolution"]["ui_design_system"]["mode"], "STANDALONE")
            self.assertTrue(res["active_skill_resolution"]["ui_design_system"]["load_mydev_fallback"])
            self.assertEqual(res["upstream_stage1_plans"], ["docs/01-plan/demo-app"])
            self.assertIn("Active Skill Resolution", format_markdown(res))

    def test_detects_figcraft_studio_delegation_disables_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_ws, tempfile.TemporaryDirectory() as tmp_home:
            ws = Path(tmp_ws)
            home = Path(tmp_home)
            fc_plugin = home / ".gemini" / "config" / "plugins" / "figcraft-studio"
            (fc_plugin / "skills" / "ui-ux-pro-max" / "scripts").mkdir(parents=True)
            (fc_plugin / "plugin.json").write_text('{"name":"figcraft-studio"}', encoding="utf-8")
            (fc_plugin / "skills" / "ui-ux-pro-max" / "scripts" / "search.py").write_text("", encoding="utf-8")
            (ws / "design").mkdir()
            (ws / "design" / "app.figcraft").write_text("{}", encoding="utf-8")

            res = detect_design_environment(ws, home_dir=home)
            self.assertEqual(res["recommended_ui_mode"], "figcraft-studio-hybrid")
            self.assertTrue(res["figcraft_studio"]["installed"])
            self.assertEqual(res["active_skill_resolution"]["ui_design_system"]["mode"], "DELEGATE")
            self.assertFalse(res["active_skill_resolution"]["ui_design_system"]["load_mydev_fallback"])
            self.assertFalse(res["active_skill_resolution"]["ui_audit"]["load_mydev_fallback"])
            self.assertEqual(res["existing_figcraft_canvases"], ["design/app.figcraft"])

    def test_detects_external_claude_skills_postgres_and_impeccable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_ws, tempfile.TemporaryDirectory() as tmp_home:
            ws, home = Path(tmp_ws), Path(tmp_home)
            for sname in ("impeccable", "supabase-postgres-best-practices", "threat-modeling-toolkit"):
                sdir = home / ".claude" / "skills" / sname
                sdir.mkdir(parents=True)
                (sdir / "SKILL.md").write_text(f"# {sname}\n", encoding="utf-8")

            res = detect_design_environment(ws, home_dir=home)
            self.assertEqual(res["active_skill_resolution"]["ui_design_system"]["mode"], "DELEGATE")
            self.assertFalse(res["active_skill_resolution"]["ui_design_system"]["load_mydev_fallback"])
            self.assertEqual(res["active_skill_resolution"]["db_best_practices"]["mode"], "DELEGATE")
            self.assertEqual(res["active_skill_resolution"]["threat_modeling"]["mode"], "DELEGATE")


class TestValidateDesign(unittest.TestCase):
    def test_valid_ui_design_with_stage1_traceability_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_design, tempfile.TemporaryDirectory() as tmp_plan:
            design_dir = Path(tmp_design)
            plan_dir = Path(tmp_plan)
            _write_valid_design(design_dir)
            (plan_dir / "SLICES.md").write_text("### `S-01` Core\n### `S-02` Webhook\n", encoding="utf-8")

            res = validate_design_dir(design_dir, plan_dir=plan_dir)
            self.assertEqual(res["status"], "PASS", res["errors"])
            self.assertEqual(res["metrics"]["tasks_count"], 2)
            self.assertEqual(res["metrics"]["threats_count"], 6)

    def test_valid_headless_stateless_design_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_design:
            design_dir = Path(tmp_design)
            _write_valid_design(design_dir, headless=True, stateless=True)
            res = validate_design_dir(design_dir)
            self.assertEqual(res["status"], "PASS", res["errors"])
            self.assertEqual(res["metrics"]["ui_mode"], "headless")

    def test_missing_stage1_slice_traceability_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_design, tempfile.TemporaryDirectory() as tmp_plan:
            design_dir = Path(tmp_design)
            plan_dir = Path(tmp_plan)
            _write_valid_design(design_dir)
            (plan_dir / "SLICES.md").write_text("### `S-01`\n### `S-02`\n### `S-03`\n", encoding="utf-8")

            res = validate_design_dir(design_dir, plan_dir=plan_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("S-03" in e for e in res["errors"]))

    def test_task_exceeding_five_files_and_missing_verification_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_design:
            design_dir = Path(tmp_design)
            _write_valid_design(design_dir)
            (design_dir / "TASKS.md").write_text(
                """# TASKS
## Dependency Graph
T-01

### [ ] `T-01`: Giant monolithic task
- **Files:**
  - Create: `a.ts`
  - Create: `b.ts`
  - Create: `c.ts`
  - Create: `d.ts`
  - Create: `e.ts`
  - Create: `f.ts`
""",
                encoding="utf-8",
            )
            res = validate_design_dir(design_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("ceiling of 5 files" in e for e in res["errors"]))
            self.assertTrue(any("Verification:" in e for e in res["errors"]))

    def test_micro_atomic_granularity_enforces_two_file_ceiling(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_design:
            design_dir = Path(tmp_design)
            _write_valid_design(design_dir)
            (design_dir / "TASKS.md").write_text(
                """# TASKS
- **Granularity Mode:** `Micro-Atomic (1-2 files)`

## Dependency Graph
T-01

### [ ] `T-01`: Three-file task
- **Files:**
  - Create: `a.ts`
  - Create: `b.ts`
  - Create: `c.ts`
- **Verification:** `npm test`
""",
                encoding="utf-8",
            )
            res = validate_design_dir(design_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("ceiling of 2 files" in e for e in res["errors"]))

    def test_ai_slop_detector_catches_cliches_h_screen_and_raw_emojis(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_design:
            design_dir = Path(tmp_design)
            _write_valid_design(design_dir)
            ds = (design_dir / "DESIGN_SYSTEM.md").read_text(encoding="utf-8")
            (design_dir / "DESIGN_SYSTEM.md").write_text(
                ds + "\nHero: 🚀 Supercharge your workflow with John Doe using h-screen!\n",
                encoding="utf-8",
            )
            res = validate_design_dir(design_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("supercharge your" in e.lower() for e in res["errors"]))
            self.assertTrue(any("john doe" in e.lower() for e in res["errors"]))
            self.assertTrue(any("h-screen" in e.lower() for e in res["errors"]))
            self.assertTrue(any("emoji" in e.lower() for e in res["errors"]))


class TestAuditHtmlPrototype(unittest.TestCase):
    def test_starter_html_studio_passes_full_studio_audit(self) -> None:
        studio_dir = Path(__file__).resolve().parent.parent / "templates" / "html-studio"
        res = audit_html_studio(studio_dir)
        self.assertEqual(res["status"], "PASS", res["errors"])
        self.assertEqual(res["warnings"], [])
        self.assertEqual(res["metrics"]["studio_files_present"], 5)
        self.assertEqual(len(res["metrics"]["ds_sections_found"]), 6)
        self.assertGreaterEqual(res["metrics"]["ds_svg_icons_count"], 6)
        self.assertEqual(res["metrics"]["screens_found"], 2)
        self.assertEqual(len(res["metrics"]["states_found"]), 5)
        self.assertEqual(res["metrics"]["contrast_pairs_failed"], 0)
        self.assertGreaterEqual(res["metrics"]["contrast_pairs_checked"], 10)
        # Verify 3-layer var(--...) resolution works in both light and dark themes
        themes_checked = {c["theme"] for c in res["contrast_checks"]}
        self.assertEqual(themes_checked, {"light", "dark"})

    def test_html_studio_missing_design_system_fails(self) -> None:
        studio_src = Path(__file__).resolve().parent.parent / "templates" / "html-studio"
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp)
            for fname in ("index.html", "tokens.css", "wireframe.html", "prototype.html"):
                (dst / fname).write_text((studio_src / fname).read_text(encoding="utf-8"), encoding="utf-8")
            res = audit_html_studio(dst)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("design-system.html" in e for e in res["errors"]))

    def test_validate_design_enforces_html_studio_files_when_declared(self) -> None:
        studio_src = Path(__file__).resolve().parent.parent / "templates" / "html-studio"
        with tempfile.TemporaryDirectory() as tmp:
            design_dir = Path(tmp)
            _write_valid_design(design_dir)
            ds = (design_dir / "DESIGN_SYSTEM.md").read_text(encoding="utf-8")
            (design_dir / "DESIGN_SYSTEM.md").write_text(
                ds + "\n- **Canvas / Prototype Backend Used:** `HTML Design Studio`\n",
                encoding="utf-8",
            )
            # Missing canvas/ -> must FAIL
            res_missing = validate_design_dir(design_dir)
            self.assertEqual(res_missing["status"], "FAIL")
            self.assertTrue(any("canvas/" in e for e in res_missing["errors"]))

            # Populate full 5-file Studio -> must PASS
            canvas_dir = design_dir / "canvas"
            canvas_dir.mkdir()
            for fname in ("index.html", "tokens.css", "design-system.html", "wireframe.html", "prototype.html"):
                (canvas_dir / fname).write_text((studio_src / fname).read_text(encoding="utf-8"), encoding="utf-8")
            res_ok = validate_design_dir(design_dir)
            self.assertEqual(res_ok["status"], "PASS", res_ok["errors"])

    def test_wcag_contrast_math_catches_low_contrast_tokens(self) -> None:
        self.assertAlmostEqual(contrast_ratio("#000000", "#FFFFFF") or 0.0, 21.0, places=1)
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "tokens.css").write_text(
                ":root { --bg: #FFFFFF; --surface: #FFFFFF; --text-primary: #CCCCCC; --text-muted: #DDDDDD; --accent: #A7F3D0; --accent-fg: #FFFFFF; }\n",
                encoding="utf-8",
            )
            html_file = base / "prototype.html"
            html_file.write_text(
                """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1.0"></head>
                <body class="min-h-[100dvh]"><section data-screen="SCR-01">
                <div data-state="ideal">Ideal</div><div data-state="empty">Empty</div>
                <div data-state="loading">Load</div><div data-state="error">Err</div>
                <div data-state="overflow">Over</div></section></body></html>""",
                encoding="utf-8",
            )
            res = audit_html_prototype(html_file, tokens_path=base / "tokens.css")
            self.assertEqual(res["status"], "FAIL")
            self.assertGreaterEqual(res["metrics"]["contrast_pairs_failed"], 3)
            self.assertTrue(any("WCAG AA contrast fail" in e for e in res["errors"]))

    def test_missing_user_flows_screen_and_5state_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            uf = base / "USER_FLOWS.md"
            uf.write_text("| `SCR-01` | Login |\n| `SCR-02` | Dashboard |\n| `SCR-03` | Create |\n", encoding="utf-8")
            html_file = base / "prototype.html"
            html_file.write_text(
                """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1.0">
                <style>:root{--bg:#FFFFFF;--text-primary:#111111;}</style></head>
                <body><section data-screen="SCR-01"><div data-state="ideal">Hi</div></section></body></html>""",
                encoding="utf-8",
            )
            res = audit_html_prototype(html_file, user_flows_path=uf)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("SCR-02" in e and "SCR-03" in e for e in res["errors"]))
            self.assertTrue(any("overflow" in e for e in res["errors"]))

    def test_html_slop_detector_catches_h_screen_emoji_and_lorem(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            html_file = base / "prototype.html"
            html_file.write_text(
                """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1.0">
                <style>:root{--bg:#FFFFFF;--text-primary:#111111;}</style></head>
                <body class="h-screen"><section data-screen="SCR-01">
                <div data-state="ideal">🚀 Lorem ipsum — Supercharge your app!</div>
                <div data-state="empty">E</div><div data-state="loading">L</div>
                <div data-state="error">R</div><div data-state="overflow">O</div>
                </section></body></html>""",
                encoding="utf-8",
            )
            res = audit_html_prototype(html_file)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("h-screen" in e for e in res["errors"]))
            self.assertTrue(any("emoji" in e.lower() for e in res["errors"]))
            self.assertTrue(any("Lorem ipsum" in e for e in res["errors"]))

    def test_detect_design_tools_exposes_html_workbench_and_existing_prototype(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_ws, tempfile.TemporaryDirectory() as tmp_home:
            ws, home = Path(tmp_ws), Path(tmp_home)
            proto = ws / "docs" / "02-design" / "demo" / "canvas" / "prototype.html"
            proto.parent.mkdir(parents=True)
            proto.write_text("<html></html>", encoding="utf-8")

            res = detect_design_environment(ws, home_dir=home)
            self.assertIn("html-workbench", res["available_prototyping_mediums"])
            self.assertEqual(res["existing_html_prototypes"], ["docs/02-design/demo/canvas/prototype.html"])


if __name__ == "__main__":
    unittest.main()
