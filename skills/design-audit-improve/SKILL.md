---
name: design-audit-improve
description: >-
  Adversarial 100-Point Visual/UX Design Audit and Improvement Loop (Checker +
  Maker cycle). Audits newly created Stage 2 designs OR existing designs
  (.figcraft canvases, UI screenshots, live/existing frontend code, or
  DESIGN_SYSTEM.md) for AI slop, contrast, hierarchy, concentric geometry, and
  5-state gaps, then drives concrete fixes until score >= 85/100.
---

# Design Audit & Improve (`design-audit-improve`)

Usable both inside Phase 3 of `design-orchestrator` AND **standalone** whenever the user wants to audit and improve an existing UI design (`.figcraft` file, screenshot, or existing codebase frontend).

## Supported Audit Inputs
- Newly created `docs/02-design/<slug>/DESIGN_SYSTEM.md` + `canvas/` screenshots (Stage 2 flow)
- An existing `.figcraft` file (via FigCraft MCP `open_file` + `inspect_document` + `screenshot`)
- Existing UI screenshots or reference images (`read_file`)
- Existing frontend code/components (Tailwind/React/Flutter/Vue files)

---

## 100-Point Anti-Slop & Usability Rubric

Score every category strictly (do not inflate scores):

| Category | Max Pts | What to Inspect |
| :--- | :---: | :--- |
| **1. Visual Hierarchy & Layout Discipline** | 20 | Clear single primary focal point / CTA, clean grid alignment, no collisions/clipping/overlap, `min-h-[100dvh]` (no `h-screen`), clear whitespace rhythm. |
| **2. Anti-AI-Slop Authenticity** | 20 | Intentional aesthetic direction, zero purple-pink mesh clichés, zero neon glow borders, zero generic centered 3-card hero defaults, zero raw emojis as UI icons. |
| **3. Optical Precision & Contrast** | 20 | WCAG AA contrast (`>= 4.5:1` text, `>= 3:1` UI), concentric radius math (`R_outer = R_inner + Padding`), proper dark-mode luminance stepping / light-mode hairlines, `tabular-nums` on numbers. |
| **4. 5-State Product Completeness** | 20 | Ideal, Empty/Zero-Data (with CTA), Geometry-Matched Loading, Actionable Error/Offline, and Stress/Overflow all explicitly designed. |
| **5. Copy Realism & Interaction Ergonomics** | 20 | Domain-authentic data (no placeholder dummy text / cliché verbs), verb+object CTAs, touch targets `>= 44px/48dp`, safe areas respected on mobile. |

### Hard Ban Auto-Fail Triggers
Even if total score >= 85, ANY of these triggers automatic **`NEEDS-FIX`**:
- Text clipping, overlapping elements, or unreadable low-contrast text (`< 4.5:1`)
- Raw emojis used as UI navigation/feature icons
- Unresolved placeholder text (`Lorem ipsum`, `John Doe`, `TBD`) or cliché AI copy (`"Supercharge"`, `"Unleash"`)
- Missing Empty or Error state on a Golden Path screen

---

## Maker–Checker Improvement Loop (Max 2 Corrective Iterations)
1. **Audit (`design-auditor`):** Inspect target artifacts, score each category (`/20`), list every defect with exact **Location + Rule Violated + Concrete Fix Instruction**, and write `notes/02-design-audit.md`.
2. **Verdict:**
   - `PASS` (`score >= 85/100` AND zero Hard Ban triggers) → record final score in `DESIGN_SYSTEM.md` and proceed.
   - `NEEDS-FIX` → send the exact defect list to **`ui-design-builder`** (Maker).
3. **Improve (`ui-design-builder`):** Apply every listed fix (updating `.figcraft` canvas + fresh `screenshot` and/or `DESIGN_SYSTEM.md` / existing UI spec).
4. **Re-Audit (`design-auditor`):** Re-score and verify every defect is resolved. Stop after max 2 improvement loops and escalate any remaining trade-off to the user via `ask_question`.
