---
name: wireframe-to-hifi
description: >-
  Executes a disciplined 2-step Low-Fi 5-State Wireframe -> High-Fidelity visual
  design pipeline. Supports FigCraft MCP (native .figcraft canvas + batch +
  screenshot), Google Stitch MCP, Excalidraw MCP, or Markdown 5-State blueprints.
  Also supports upgrading/redesigning existing .figcraft or UI screens.
---

# Wireframe to High-Fidelity (`wireframe-to-hifi`)

Never jump blindly into High-Fidelity screens or CSS before locking layout hierarchy and all 5 UI states. This skill drives the **Maker** (`ui-design-builder`) across whichever visual backend is available.

## Step 1: Select Visual Backend (Auto-Detected via `detect_design_tools.py`)
1. **Tier 2 — FigCraft MCP *(Preferred for High-Fidelity & Design Systems)*:**
   - If `figcraft-studio` is installed, invoke its auto-launch attach pipeline (`ensure-figcraft`), inspect existing document (`inspect_document`), and build using atomic `batch` calls + 24px vector SVG icons + `screenshot` + `save_file` to `docs/02-design/<slug>/canvas/design.figcraft`.
   - Organize the FigCraft document into clean pages/sections:
     - `Page 1: Wireframes (5-State)` — grayscale structural frames verifying flow, density, and touch targets.
     - `Page 2: Design System` — color/surface tokens, typography scale, core components (button, input, card, badge, empty/error banner).
     - `Page 3: High-Fidelity` — final polished screens applying `DESIGN_SYSTEM.md` tokens & realistic domain data.
   - *Existing design improvement:* Open existing `.figcraft` file via `open_file`, inspect current nodes, preserve working layout anchors, and apply targeted corrective improvements without overlapping existing frames (`80–100px` horizontal gap if creating comparison frames).
2. **Tier 1A — Google Stitch MCP *(Alternative Rapid Visual Concepting)*:**
   - Upload `DESIGN_SYSTEM.md` (`upload_design_md` / `create_design_system_from_design_md`), generate initial concept screens (`generate_screen_from_text`), iterate variants, and save screenshots/exports under `docs/02-design/<slug>/canvas/`.
3. **Tier 1B — Excalidraw MCP *(Alternative Low-Fi Whiteboarding)*:**
   - Render user flow + low-fi wireframe boxes and export snapshot to `docs/02-design/<slug>/canvas/`.
4. **Tier 0 — Markdown 5-State Blueprint *(Zero-MCP Fallback)*:**
   - Document screen flow (Mermaid), structural layout zones (ASCII/Markdown grid), component hierarchy, and the complete **5-State UI Matrix** directly inside `DESIGN_SYSTEM.md`.

## Step 2: Mandatory 5-State UI Matrix (Never Happy-Path Only)
Every core screen in the Golden Path MUST explicitly design/specify all **5 states**:
1. **Ideal State:** Realistic domain data, proper `tabular-nums`, balanced hierarchy.
2. **Empty / Zero-Data State:** Clear explanation + 1 verb+object primary CTA.
3. **Skeleton Loading State:** Geometry-matched shimmer/skeleton (no layout jump).
4. **Error / Offline State:** Actionable inline/banner error + retry path preserving user input.
5. **Stress / Overflow State:** Long strings (`truncate` / `line-clamp`), large numbers, small viewport (`375px` mobile / `1440px` desktop).

## Step 3: Mandatory Checker Handoff
After finishing Low-Fi → Hi-Fi (or redesign fixes), **do NOT self-approve**. Hand off `DESIGN_SYSTEM.md` + rendered `screenshot`s / canvas paths to **`design-auditor`** (`design-audit-improve`).
