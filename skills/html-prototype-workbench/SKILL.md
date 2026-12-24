---
name: html-prototype-workbench
description: >-
  Interactive HTML/CSS/Tailwind UI prototyping skill for Stage 2 (mydev-design).
  Produces file://-ready self-contained HTML prototypes with Screen (SCR-xx),
  5-State (Ideal/Empty/Loading/Error/Overflow), Light/Dark, and Desktop/Mobile
  375px switchers, optional 2-3 Vibe Exploration previews, reusable tokens.css
  for Stage 3, and 2-Layer Token-Saving Deterministic Audits
  (audit_html_prototype.py + optional check_html_geometry.mjs).
---

# HTML Interactive Prototype Workbench (`html-prototype-workbench`)

Use this skill whenever the user chooses **Interactive HTML Prototype** or **Hybrid (HTML Screens + FigCraft Icons/Board)** in Phase 3 of `design-orchestrator`.

## De-Conflict Rule (Visual Craft vs Medium)
- **Visual Craft Authority (Strict De-Conflict):**
  - Check `notes/00-tool-scan.md` (`active_skill_resolution.ui_design_system`).
  - **If `figcraft-studio` IS installed:** Still run `ui-ux-pro-max/scripts/search.py` and follow `figcraft-studio`'s visual craft rules (`design-taste-frontend`, `ui-optical-polish`, `ux-writing-microcopy`, `ui-motion-choreography`) when authoring the HTML/CSS tokens. **DO NOT load `mydev-design/references/anti-slop-reference.md`.**
  - **If standalone:** Load `mydev-design/references/anti-slop-reference.md`.
- **Prototyping Medium:** Build self-contained, `file://`-ready HTML + CSS files under `docs/02-design/<slug>/canvas/`.

---

## Phased Output Layout (`docs/02-design/<slug>/canvas/`)

```text
docs/02-design/<slug>/canvas/
├── explorations/              # Optional (when user opts in during Phase 3 Interview)
│   ├── vibe-a.html            # Mini preview of Primary Screen in Aesthetic Direction A
│   ├── vibe-b.html            # Mini preview of Primary Screen in Aesthetic Direction B
│   └── vibe-c.html            # Optional 3rd direction
├── wireframe.html             # Step 1: Low-Fi grayscale 5-state interactive workbench
├── tokens.css                 # Step 2: 3-Layer CSS custom properties (ready to reuse in Stage 3)
├── prototype.html             # Step 2: Hi-Fi interactive workbench (all SCR-xx + 5-State + 375px)
└── screenshots/               # Optional: desktop.png & mobile-375.png captured by Layer 2 audit
```

---

## Execution Pipeline

### Step 0 (Optional): Vibe Exploration Brainstorming
- **Always offer in Phase 3 Interview (`ask_question`):** *"Want 2–3 quick HTML Vibe Explorations of the main screen first so you can compare visually in the browser, or lock 1 direction directly?"*
- If the user opts in:
  - Generate **2–3 lightweight single-screen previews** (`canvas/explorations/vibe-a.html`, `vibe-b.html`, optional `vibe-c.html`) using the **primary Golden Path screen (`SCR-02`)** only — keep them crisp and distinct in palette, typography, and density.
  - Ask the user via `ask_question` to pick their favorite (or combine traits) BEFORE writing `tokens.css` and `wireframe.html`.

### Step 1: Low-Fi 5-State Interactive Wireframe (`canvas/wireframe.html`)
- Base on `templates/prototype-workbench.template.html` and map **every `SCR-xx`** from `docs/01-plan/<slug>/USER_FLOWS.md`.
- Use neutral grayscale styling so structure, layout density, information hierarchy, primary CTA, and all **5 States (`ideal`, `empty`, `loading`, `error`, `overflow`)** take center stage.
- **STOP & CONFIRM VIA `ask_question`:** Let the user open `canvas/wireframe.html` directly in their browser (`file://`) and approve screen flow, layout density, and 5-state coverage before upgrading to Hi-Fi.

### Step 2: Design Tokens (`canvas/tokens.css`) & Hi-Fi Prototype (`canvas/prototype.html`)
1. Write **`canvas/tokens.css`** containing clean CSS custom properties for `:root` (Light) and `[data-theme="dark"]` (Dark):
   - Required semantic tokens for automated WCAG AA verification: `--bg`, `--surface`, `--border`, `--text-primary`, `--text-muted`, `--accent`, `--accent-fg`, `--success`, `--warning`, `--danger`.
   - Typography variables (`--font-display`, `--font-body`, `--font-mono`), spacing, and concentric radius tokens (`--radius-outer`, `--radius-inner`).
2. Write **`canvas/prototype.html`** referencing `./tokens.css` (and inlining key tokens as fallback so it works cleanly even if copied standalone):
   - **Collapsible Workbench Toolbar** (`[data-workbench-bar]`, with hide toggle `[data-workbench-hide]` and `?audit=1` auto-hide support for clean screenshots):
     - **Screen Switcher** for every `SCR-xx` (`data-screen="SCR-01"`, etc.) + real clickable navigation links/buttons inside the UI.
     - **5-State Switcher** (`data-state="ideal|empty|loading|error|overflow"`).
     - **Theme Toggle** (`Light` / `Dark`) & **Viewport Frame Toggle** (`Desktop 100%` / `Mobile 375px`).
   - **Hard HTML Craft Rules:**
     - `<meta name="viewport" content="width=device-width, initial-scale=1.0">` mandatory.
     - Use `min-h-[100dvh]` (STRICTLY ban `h-screen`).
     - Inline `24x24` `<svg>` vector icons ONLY (STRICTLY ban raw UI emojis).
     - Apply `tabular-nums` on prices, metrics, timers, and table numbers.
     - Include `@media (prefers-reduced-motion: reduce)` handling.
     - Realistic domain microcopy and verb+object CTAs only (zero `Lorem ipsum`, `John Doe`, `"Supercharge"`, or generic `"Submit"`).

### Step 3: 2-Layer Token-Saving Deterministic Audit (Before Any Vision Tokens!)
Never dump full DOM trees or multiple unverified screenshots into an LLM. Run in strict order:

1. **Layer 1 — Deterministic Static & WCAG Contrast Math (~150 tokens, 0.1s, always run):**
   ```bash
   python <plugin-dir>/scripts/audit_html_prototype.py <workspace-root>/docs/02-design/<slug>/canvas/prototype.html --tokens <workspace-root>/docs/02-design/<slug>/canvas/tokens.css --user-flows <workspace-root>/docs/01-plan/<slug>/USER_FLOWS.md
   ```
   Fix every reported error (WCAG contrast `< 4.5:1`, missing `SCR-xx`, missing 5-state, `h-screen`, raw emoji, placeholder) until exit code `0`.

2. **Layer 2 — Optional Headless Browser Geometry Probe (~200 tokens JSON, ~2s):**
   If Node + Playwright (or system Chromium/Edge) is available, run:
   ```bash
   node <plugin-dir>/scripts/check_html_geometry.mjs <workspace-root>/docs/02-design/<slug>/canvas/prototype.html --screenshots-dir <workspace-root>/docs/02-design/<slug>/canvas/screenshots
   ```
   Inspect ONLY the compact JSON defect report (horizontal overflow at `375px`/`1440px`, text clipping, `< 44px` mobile touch targets, console errors). Fix surgically until `0` defects.

3. **Layer 3 — Final Checker Handoff (`design-auditor`):**
   Hand off Layer 1 + Layer 2 compact audit reports (and optionally `canvas/screenshots/desktop.png` + `mobile-375.png` once geometry is 100% green) to **`design-auditor`** for final 100-Point scoring (`>= 85/100`) and `notes/02-design-audit.md`.
