---
name: anti-slop-design-system
description: >-
  Interactive Phase 3 Creative Direction & Anti-AI-Slop Design System skill.
  Interviews the user on aesthetic vibe, theme mode, colors, typography, and
  3 Design Dials BEFORE generating DESIGN_SYSTEM.md. Strict De-Conflict Rule:
  delegates all visual intelligence & craft rules to figcraft-studio (or
  installed impeccable/ui-ux-pro-max) when present; loads standalone
  references/anti-slop-reference.md ONLY when absent.
---

# Anti-Slop Design System (`DESIGN_SYSTEM.md`)

Eliminates generic AI-generated interfaces by locking a human-chosen aesthetic direction and realistic domain copy BEFORE any wireframe or screen is drawn.

## Headless Exemption
If the project has no UI (`CLI | API | Library`), confirm with the user and write a concise `DESIGN_SYSTEM.md` marking `UI Mode: N/A (Headless/CLI)`.

---

## Step 1: Mandatory Creative Direction Interview (Via `ask_question`)
NEVER pick colors, fonts, or layouts silently. Ask the user 3–4 crisp questions first:
1. **Aesthetic Direction & Vibe:** Present 2–3 curated options fitting the persona/domain (e.g., *Clean Editorial Light*, *Industrial Precision Dark*, *Neo-Swiss Operational*, *Warm Tactile Consumer*, or a reference product the user admires).
2. **Theme Mode & Color Direction:** Light only, Dark only, or Light + Dark? Does the user have an existing brand accent hex, or should we propose 2–3 WCAG-AA-verified accent palettes?
3. **Typography & 3 Design Dials (`1–10`):** Confirm target `VISUAL_DENSITY` (spacious vs compact), `DESIGN_VARIANCE` (structured utility vs expressive layout), and `MOTION_INTENSITY`.
4. **Screen Flow, Optional Vibe Exploration & Prototyping Medium:**
   - Confirm screens from `USER_FLOWS.md` (`SCR-01..`).
   - Offer optional **Vibe Exploration**: *"Want 2–3 quick single-screen HTML previews (`vibe-a/b/c.html`) to compare visually first, or lock 1 direction directly?"*
   - Let the user explicitly pick their prototyping medium (no forced default): **Interactive HTML Prototype** (`prototype.html` + `tokens.css`), **FigCraft MCP Canvas** (`design.figcraft`), **Hybrid (HTML screens + FigCraft icons/logos/board)**, or **Stitch / Excalidraw / Markdown 5-State**.

---

## Step 2: Strict Plugin De-Conflict Dispatch (Check `notes/00-tool-scan.md`)
Check `active_skill_resolution.ui_design_system` before authoring tokens:

- **Path A — `figcraft-studio` IS Installed *(Delegated Authority — ZERO Conflict)*:**
  - **DO NOT** load `mydev-design/references/anti-slop-reference.md`.
  - Query `figcraft-studio`'s local BM25 database first:
    ```bash
    python "<ui-ux-pro-max-path>/scripts/search.py" "<product> <industry> <vibe>" --design-system -p "<Project>"
    ```
  - Delegate all visual tokens, typography, optical polish, microcopy, 5-state matrices, and motion rules directly to `figcraft-studio` (`ui-ux-pro-max`, `design-taste-frontend`, `ui-optical-polish`, `ux-writing-microcopy`, `ux-flows-and-states`, `ui-motion-choreography`).
- **Path B — External Standalone UI Skill Installed (`impeccable`, standalone `ui-ux-pro-max`, or `design-taste-frontend`):**
  - **DO NOT** load `mydev-design/references/anti-slop-reference.md`. Follow the installed specialist skill as the sole styling authority and record its outputs into `DESIGN_SYSTEM.md`.
- **Path C — Standalone Mode *(No External UI Plugin Installed)*:**
  - Read and strictly apply `mydev-design/references/anti-slop-reference.md` (*Text-First Copy Before Layout*, curated font/color matrices, concentric radius `R_outer = R_inner + Padding`, dark luminance stepping, `tabular-nums`, `min-h-[100dvh]`, motion laws, and deterministic AI-Slop Ban List).

## Output
Save to `<workspace-root>/docs/02-design/<slug>/DESIGN_SYSTEM.md` using `templates/DESIGN_SYSTEM.template.md`, documenting the user's confirmed Creative Direction choices.
