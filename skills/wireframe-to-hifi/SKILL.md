---
name: wireframe-to-hifi
description: >-
  Interactive 2-step Low-Fi 5-State Wireframe -> User Confirmation ->
  High-Fidelity visual pipeline with explicit user choice between Interactive
  HTML Workbench (prototype.html + tokens.css), FigCraft MCP Canvas
  (figcraft-studio), Hybrid, Stitch MCP, Excalidraw MCP, or Markdown 5-State
  blueprints. Enforces Strict De-Conflict and supports new or existing designs.
---

# Wireframe to High-Fidelity (`wireframe-to-hifi`)

Never jump straight into High-Fidelity before locking layout hierarchy, real domain microcopy, and all 5 UI states with the user.

## Step 1: User-Chosen Prototyping Medium (Explicit Phase 3 Selection)
Do NOT force one visual medium silently — honor the user's explicit Phase 3 choice while strictly honoring Visual Craft De-Conflict (`notes/00-tool-scan.md`):

- **Path A — HTML Design Studio (`html-prototype-workbench`):**
  - Full Figma/FigCraft-grade documentation in `file://`-ready HTML (eliminates HTML -> FigCraft redrawing) with near-zero translation loss to Stage 3 code.
  - Produces `canvas/index.html` (5-Page Studio Hub) + `canvas/tokens.css` (Single Source of Truth) + `canvas/design-system.html` (Reusable Mini Storybook with Copy CSS/HTML/SVG) + `canvas/wireframe.html` (Low-Fi 5-state) + `canvas/prototype.html` (Hi-Fi clickable screens) + optional `canvas/explorations/vibe-*.html`.
  - Visual craft still delegates to `figcraft-studio` (`ui-ux-pro-max`, `design-taste-frontend`, `ui-optical-polish`) when installed, or `references/anti-slop-reference.md` when standalone.
- **Path B — FigCraft MCP Canvas (`figcraft-studio`):**
  - Best for mobile native multi-screen boards, client visual presentations, app launcher icons/brand logos (`figcraft-icon-craft`, `figcraft-remove-bg`), or manual canvas editing.
  - Delegate canvas execution to `figcraft-studio` (`figcraft-automator` + `figcraft-web-ui` / `figcraft-mobile-ui` + `figcraft-design-system`): auto-launch `--control 7979`, `inspect_document`, atomic `batch`, 24px vector SVG icons, `screenshot`, and `save_file` to `docs/02-design/<slug>/canvas/design.figcraft` organized into `Page 1: Wireframes (5-State)`, `Page 2: Design System`, and `Page 3: High-Fidelity`.
  - *Existing design improvement:* Open existing `.figcraft` via `open_file`, preserve working anchors, and place revised comparison frames with `80–100px` horizontal gap.
- **Path C — Hybrid (HTML Screens + FigCraft Assets/Board):**
  - Build interactive UI screens in `canvas/prototype.html` + `canvas/tokens.css` via `html-prototype-workbench`, and use `figcraft-studio` specifically for App Launcher Icons, Brand Logos, Remove-BG assets, or client board exports.
- **Path D — Alternative Lightweight Backends:**
  - **Google Stitch MCP:** Upload `DESIGN_SYSTEM.md`, generate screen variants, save exports to `docs/02-design/<slug>/canvas/`.
  - **Excalidraw MCP:** Draw user flow + low-fi wireframes, export snapshot to `docs/02-design/<slug>/canvas/`.
  - **Markdown 5-State Blueprint *(Zero-MCP Fallback)*:** Document Mermaid flow, layout grid, Text-First microcopy, and full 5-State UI Matrix inside `DESIGN_SYSTEM.md`.

## Step 2: Mandatory Low-Fi 5-State Checkpoint (Ask User Before Hi-Fi!)
1. Derive every V1 screen, route, and primary CTA from `docs/01-plan/<slug>/USER_FLOWS.md` (`SCR-01..` Screen/Route Map & User Journey) if present, then build **Low-Fi Wireframes** (`canvas/wireframe.html` or `Page 1: Wireframes` in FigCraft) covering all **5 states** (*Ideal, Empty/Zero-Data with CTA, Geometry-Matched Skeleton Loading, Actionable Error/Offline, Stress/Overflow*).
2. **STOP & CONFIRM VIA `ask_question`:** Let the user inspect the Low-Fi wireframe (`wireframe.html` in browser or FigCraft screenshots) and confirm: *"Does the screen flow, layout density, and 5-state coverage match your expectation before upgrading to High-Fidelity?"*
3. Apply any requested layout changes FIRST, then build **High-Fidelity** (`canvas/prototype.html` + `canvas/tokens.css` and/or `canvas/design.figcraft`).

## Step 3: Mandatory Token-Saving Checker Handoff
After building High-Fidelity (or redesign fixes), **never self-approve**:
- For **HTML prototypes**, run `scripts/audit_html_prototype.py` (Layer 1) + optional `scripts/check_html_geometry.mjs` (Layer 2) first, then hand compact audit reports + `DESIGN_SYSTEM.md` to **`design-auditor`**.
- For **FigCraft / visual canvases**, hand `DESIGN_SYSTEM.md` + rendered `screenshot`s / canvas paths to **`design-auditor`** (`design-audit-improve`).
