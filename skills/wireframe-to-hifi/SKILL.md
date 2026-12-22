---
name: wireframe-to-hifi
description: >-
  Interactive 2-step Low-Fi 5-State Wireframe -> User Confirmation ->
  High-Fidelity visual pipeline. Strict De-Conflict Rule: delegates canvas
  construction to figcraft-studio when installed, or falls back to Stitch MCP,
  Excalidraw MCP, or Markdown 5-State blueprints. Supports new designs and
  improving existing designs.
---

# Wireframe to High-Fidelity (`wireframe-to-hifi`)

Never jump straight into High-Fidelity before locking layout hierarchy, real domain microcopy, and all 5 UI states with the user.

## Step 1: Resolve Visual Backend (`notes/00-tool-scan.md` + User Confirmation)
- **Tier 2 — `figcraft-studio` / FigCraft MCP *(Delegated Authority when Installed)*:**
  - Delegate canvas execution to `figcraft-studio` (`figcraft-automator` + `figcraft-web-ui` / `figcraft-mobile-ui` + `figcraft-design-system`): auto-launch `--control 7979`, `inspect_document`, atomic `batch`, 24px vector SVG icons, `screenshot`, and `save_file` to `docs/02-design/<slug>/canvas/design.figcraft`.
  - Organize into 3 clean pages:
    1. `Page 1: Wireframes (5-State)` — grayscale structural frames verifying flow, density, and touch targets.
    2. `Page 2: Design System` — token variables, typography scale, core components.
    3. `Page 3: High-Fidelity` — polished screens with authentic domain data.
  - *Existing design improvement:* Open existing `.figcraft` via `open_file`, preserve working anchors, and place revised comparison frames with `80–100px` horizontal gap.
- **Tier 1A — Google Stitch MCP *(Standalone Alternative)*:** Upload `DESIGN_SYSTEM.md`, generate screen concepts/variants, and save exports to `docs/02-design/<slug>/canvas/`.
- **Tier 1B — Excalidraw MCP *(Standalone Low-Fi Alternative)*:** Draw user flow + low-fi wireframes and export snapshot to `docs/02-design/<slug>/canvas/`.
- **Tier 0 — Markdown 5-State Blueprint *(Zero-MCP Standalone Fallback)*:** Document Mermaid flow, layout grid structure, Text-First microcopy, and full **5-State UI Matrix** inside `DESIGN_SYSTEM.md`.

## Step 2: Mandatory Low-Fi 5-State Checkpoint (Ask User Before Hi-Fi!)
1. Derive every V1 screen, route, and primary CTA from `docs/01-plan/<slug>/USER_FLOWS.md` (`SCR-01..` Screen/Route Map & User Journey) if present, then build **Low-Fi Wireframes** covering all **5 states** (*Ideal, Empty/Zero-Data with CTA, Geometry-Matched Skeleton Loading, Actionable Error/Offline, Stress/Overflow*).
2. **STOP & CONFIRM VIA `ask_question`:** Show the Low-Fi wireframe screenshots / screen flow to the user and ask: *"Does the screen flow, layout density, and 5-state coverage match your expectation before upgrading to High-Fidelity?"*
3. Apply any requested layout changes FIRST, then build **High-Fidelity** screens.

## Step 3: Mandatory Checker Handoff
After building High-Fidelity (or redesign fixes), **never self-approve**. Hand off `DESIGN_SYSTEM.md` + rendered `screenshot`s / canvas paths to **`design-auditor`** (`design-audit-improve`).
