---
name: html-prototype-workbench
description: >-
  Modular HTML Design Studio skill for Stage 2 (mydev-design). Replaces static
  Figma/FigCraft redrawing with a file://-ready 5-page HTML Studio under
  canvas/: index.html (Figma-like Pages sidebar), tokens.css (Single Source of
  Truth), design-system.html (reusable Mini Storybook with Copy CSS/HTML/SVG),
  wireframe.html (Low-Fi 5-state), prototype.html (Hi-Fi clickable screens),
  optional explorations/vibe-*.html, and 2-Layer Token-Saving Audits.
---

# HTML Design Studio Workbench (`html-prototype-workbench`)

Use this skill whenever the user chooses **HTML Design Studio (Interactive HTML)** or **Hybrid (HTML Studio + FigCraft Icons/Logo)** in Phase 3 of `design-orchestrator`.

It eliminates double-work (*brainstorm in HTML → redraw in FigCraft*) by turning `docs/02-design/<slug>/canvas/` into a complete, `file://`-ready **5-Page Design Studio** with reusable components and zero translation loss to Stage 3 (`mydev-build`).

## De-Conflict Rule (Visual Craft vs Medium)
- **Visual Craft Authority (Strict De-Conflict):**
  - Check `notes/00-tool-scan.md` (`active_skill_resolution.ui_design_system`).
  - **If `figcraft-studio` IS installed:** Still run `ui-ux-pro-max/scripts/search.py` and follow `figcraft-studio`'s visual craft rules (`design-taste-frontend`, `ui-optical-polish`, `ux-writing-microcopy`, `ui-motion-choreography`) when authoring the HTML/CSS studio. **DO NOT load `mydev-design/references/anti-slop-reference.md`.**
  - **If standalone:** Load `mydev-design/references/anti-slop-reference.md`.

---

## Modular 5-Page HTML Design Studio Layout (`docs/02-design/<slug>/canvas/`)

Starter templates live in `templates/html-studio/`:

```text
docs/02-design/<slug>/canvas/
├── index.html                 # Studio Hub (Figma-style Sidebar: 5 Pages + Theme/375px/Hide bar)
├── tokens.css                 # Single Source of Truth (3-layer Light/Dark CSS vars -> copy to Stage 3)
├── design-system.html         # Page 4: Reusable Mini Storybook (Colors+WCAG, Type, Radius, Components, 24px SVGs + Copy buttons)
├── wireframe.html             # Page 3: Low-Fi grayscale 5-state interactive wireframes (SCR-01..)
├── prototype.html             # Page 5: Hi-Fi clickable screens consuming ./tokens.css (SCR-01.. + 5-State + 375px)
├── explorations/              # Page 2 (Optional): 2-3 quick single-screen vibe previews
│   ├── vibe-a.html
│   └── vibe-b.html
└── screenshots/               # Optional: desktop.png & mobile-375.png captured by Layer 2 audit
```

---

## Execution Pipeline

### Step 0 (Optional): Vibe Exploration Brainstorming (`explorations/`)
- **Always offer in Phase 3 Interview (`ask_question`):** *"Want 2–3 quick single-screen HTML Vibe Explorations (`explorations/vibe-a..c.html`) to compare visually in the browser first, or lock 1 direction directly?"*
- If opted in: build 2–3 crisp previews of the primary Golden Path screen (`SCR-02`), link them inside `index.html`'s **2. Explorations** tab with a `SELECTED` badge on the user's chosen direction so design rationale stays documented.

### Step 1: Low-Fi 5-State Wireframes (`canvas/wireframe.html`) + Studio Hub (`canvas/index.html`)
- Copy/adapt `templates/html-studio/wireframe.html` and map **every `SCR-xx`** from `docs/01-plan/<slug>/USER_FLOWS.md`.
- Neutral grayscale boxes covering all **5 States (`ideal`, `empty`, `loading`, `error`, `overflow`)**.
- **STOP & CONFIRM VIA `ask_question`:** Let the user open `canvas/wireframe.html` (or `canvas/index.html`) directly via `file://` and approve screen flow, layout density, and 5-state coverage BEFORE upgrading to Hi-Fi!

### Step 2: Single Source of Truth Tokens (`canvas/tokens.css`) & Reusable Design System (`canvas/design-system.html`)
1. Write **`canvas/tokens.css`** (from `templates/html-studio/tokens.css`) using true **3-Layer Token Architecture**:
   - **Layer 1 (Primitive Shade Ramps `50..950`):** Full 11-step Neutral (`--neutral-50..950`) & Brand (`--brand-50..950`) shade scales + 6-step Semantic Status ramps (`--info-50..900`, `--success-50..900`, `--warning-50..900`, `--danger-50..900`).
   - **Layer 2 (Semantic Theme Roles):** `:root` (Light) and `[data-theme="dark"]` (Dark) mapping to Layer 1 via `var(--...)` (`--bg`, `--surface`, `--surface-subtle`, `--surface-elevated`, `--border`, `--border-strong`, `--ring`, `--text-primary`, `--text-secondary`, `--text-muted`, `--accent`, `--accent-hover`, `--accent-fg`, `--accent-soft`, `--info`, `--success`, `--warning`, `--danger`).
   - **Layer 3 (Foundations):** Typography variables, spacing `--space-1..12`, concentric radius (`--radius-outer`, `--radius-inner`), and motion choreography (`--motion-fast`, `--motion-base`, `--motion-exit`).
2. Write **`canvas/design-system.html`** (from `templates/html-studio/design-system.html`), linking `./tokens.css`, structured into **4 clear pillars**:
   - **Foundations (`data-ds-section="colors"`, `"typography"`, `"layout-motion"`):** Full **50–950 Primitive Shade Strips** (Brand + Neutral + 4 Semantic Status ramps) + Layer 2 Semantic Role Swatches (Light/Dark + Focus `--ring` + WCAG AA badges + Copy CSS var), Typography Scale (`Display/H1/H2/Body/Caption/tabular-nums`), `4/8px` Spacing & Breakpoints (`375px/768px/1280px`), Concentric Radius (`R_outer = R_inner + Padding`), and Motion Tokens (`120ms/180ms/135ms exit`).
   - **Core Reusable Components (`data-ds-section="components"` & `"icons"`):** Buttons (`Primary/Secondary/Ghost/Danger`, `SM/MD 44px/LG`, `Loading`, `Disabled`, `Icon-only aria-label`), Form Controls (`Input Default/Error`, `Select`, `Checkbox`, live `Toggle Switch`), Data Display (`Domain Status Badges` aligned to `DOMAIN.md`, `Tabs/Breadcrumb`, responsive `Data Table` with `tabular-nums`), Feedback & Live Overlays (`Alerts`, live `Toast`, native `<dialog>` Confirm Modal, `Empty State`, `Skeleton Loader`), and **24px Vector Icon Gallery** (0 emojis, **Copy SVG** & **Copy HTML** buttons).
   - **Conditional Components (Anti-Bloat Rule):** Include File Upload/Dropzone, Date Picker, Charts/Progress Bars, Avatar/User Menu, Command Palette, or Mobile Bottom Nav **ONLY** if explicitly required by Stage 1 `PRD.md` / `USER_FLOWS.md`.
   - **Stage 3 Guardrails (`data-ds-section="guidelines"`):** Visual **Do vs Don't** microcopy/ergonomics card + A11y Quick Spec (`--ring`, `>= 44x44px`, `>= 4.5:1`, `min-h-[100dvh]`).

### Step 3: High-Fidelity Prototype (`canvas/prototype.html`) & Finalize Studio Hub (`canvas/index.html`)
1. Write **`canvas/prototype.html`** (from `templates/html-studio/prototype.html`), strictly linking `./tokens.css` and reusing exact component patterns from `design-system.html`:
   - Covers every `SCR-xx` (`data-screen="SCR-xx"`), all 5 states (`data-state="ideal|empty|loading|error|overflow"`), clickable internal navigation (`data-nav-to`), Light/Dark toggle, Mobile `375px` frame, `min-h-[100dvh]` (ban `h-screen`), `tabular-nums`, inline 24px SVGs, and `?audit=1` toolbar auto-hide.
2. Finalize **`canvas/index.html`** (from `templates/html-studio/index.html`):
   - Populate **1. Overview & Flows** with Aesthetic Read, 3 Design Dials, and clickable `SCR-01..` jump cards (to Low-Fi & Hi-Fi).
   - Wire Sidebar Pages (`Overview`, `Explorations`, `Wireframes`, `Design System`, `High-Fidelity`) so the user can review the entire design studio from a single `file://` entry point!

### Step 4: 2-Layer Token-Saving Deterministic Studio Audit (Before Any Vision Tokens!)
1. **Layer 1 — Full Studio Static & WCAG Contrast Math (~150 tokens, 0.1s, always run):**
   ```bash
   python <plugin-dir>/scripts/audit_html_prototype.py <workspace-root>/docs/02-design/<slug>/canvas --user-flows <workspace-root>/docs/01-plan/<slug>/USER_FLOWS.md
   ```
   Verifies all 5 Studio files (`index.html`, `tokens.css`, `design-system.html`, `wireframe.html`, `prototype.html`), exact WCAG 2.1 AA contrast ratios (`>= 4.5:1`), Design System reusable sections & SVGs, `SCR-xx` parity, 5-State coverage, and zero AI slop! Fix until exit code `0`.

2. **Layer 2 — Optional Headless Browser Geometry Probe (~200 tokens JSON, ~2s):**
   ```bash
   node <plugin-dir>/scripts/check_html_geometry.mjs <workspace-root>/docs/02-design/<slug>/canvas/prototype.html --screenshots-dir <workspace-root>/docs/02-design/<slug>/canvas/screenshots
   ```
   Checks real rendered Desktop (`1440px`) & Mobile (`375px`) horizontal overflow, text clipping, `< 44px` mobile touch targets, and console errors; saves local PNG screenshots without dumping DOM trees.

3. **Layer 3 — Final Checker Handoff (`design-auditor`):**
   Pass compact Layer 1 + Layer 2 outputs (and optional final screenshots once geometry is 100% green) to **`design-auditor`** for final 100-Point scoring (`>= 85/100`) and `notes/02-design-audit.md`.
