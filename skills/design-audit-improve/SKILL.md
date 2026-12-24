---
name: design-audit-improve
description: >-
  Adversarial 100-Point Visual/UX Design Audit and Improvement Loop (Checker +
  Maker cycle) for both newly created Stage 2 designs and existing designs
  (.figcraft canvases, UI screenshots, or existing frontend code). Strict
  De-Conflict Rule: delegates rubric scoring to figcraft-studio's
  ui-critic-audit (or installed impeccable /audit) when present, and uses
  mydev-design's built-in 100-Point Rubric otherwise.
---

# Design Audit & Improve (`design-audit-improve`)

Usable inside Phase 3 of `design-orchestrator` AND **standalone** to audit and improve any existing UI design (`.figcraft` file, screenshot, or existing frontend components).

## De-Conflict Check (`notes/00-tool-scan.md`)
- **If `figcraft-studio` IS installed:** Delegate visual critique scoring directly to `figcraft-studio`'s **`ui-critic-audit`** (and canvas fixes to `ui-design-builder` using `figcraft-*` skills) so there is only ONE rubric authority.
- **If `impeccable` IS installed (without `figcraft-studio`):** Defer code/slop critique checks to `impeccable`'s `/audit` & `/critique` conventions.
- **If Standalone:** Execute the built-in 100-Point Anti-Slop & Usability Rubric below.

## Supported Audit Inputs
- Stage 2 `docs/02-design/<slug>/DESIGN_SYSTEM.md` + `canvas/prototype.html` & `canvas/tokens.css`
- Existing `.figcraft` canvas (`open_file` + `inspect_document` + `screenshot`)
- Existing UI screenshots (`read_file`) or existing frontend source code

## Token-Saving 2-Layer Pre-Audit (Mandatory for HTML Prototypes)
Before spending LLM vision tokens on screenshots or reading hundreds of lines of HTML:
1. **Layer 1 (`scripts/audit_html_prototype.py` — ~150 tokens, 0.1s, stdlib only):**
   ```bash
   python <plugin-dir>/scripts/audit_html_prototype.py <html-path> --tokens <tokens-css> --user-flows <user-flows-md>
   ```
   Verifies exact WCAG 2.1 AA contrast math on `:root` & `[data-theme="dark"]`, `SCR-xx` parity, 5-State coverage, `h-screen` ban, raw UI emojis, placeholders/clichés, and viewport meta.
2. **Layer 2 (`scripts/check_html_geometry.mjs` — ~200 tokens JSON, ~2s, optional when Playwright available):**
   ```bash
   node <plugin-dir>/scripts/check_html_geometry.mjs <html-path> --screenshots-dir <screenshots-dir>
   ```
   Measures rendered Desktop (`1440x900`) & Mobile (`375x812`) `getBoundingClientRect()` horizontal overflow, text clipping, `< 44px` mobile touch targets, and console errors; saves `desktop.png` & `mobile-375.png` locally without dumping DOM trees into context.
3. Only inspect saved PNGs for aesthetic visual critique AFTER Layer 1 & Layer 2 report `0` defects.

---

## Built-In 100-Point Anti-Slop & Usability Rubric (Standalone Fallback)

| Category | Max Pts | What to Inspect |
| :--- | :---: | :--- |
| **1. Visual Hierarchy & Layout Discipline** | 20 | Clear single primary focal point/CTA, clean grid alignment, zero clipping/overlap, `min-h-[100dvh]` (ban `h-screen`), balanced rhythm. |
| **2. Anti-AI-Slop Authenticity** | 20 | Deliberate aesthetic direction, zero purple-pink mesh clichés, zero neon glow borders, zero generic 3-card hero defaults, zero raw UI emojis. |
| **3. Optical Precision & Contrast** | 20 | WCAG AA (`>= 4.5:1` text, `>= 3:1` UI), concentric radius (`R_outer = R_inner + Padding`), dark luminance stepping / light hairlines, `tabular-nums`. |
| **4. 5-State Product Completeness** | 20 | Ideal, Empty/Zero-Data (with CTA), Geometry-Matched Skeleton Loading, Actionable Error/Offline, and Stress/Overflow all explicitly designed. |
| **5. Copy Realism & Interaction Ergonomics** | 20 | Authentic domain data (zero placeholder/cliché copy), verb+object CTAs, touch targets `>= 44px/48dp`, mobile safe areas respected. |

### Hard Ban Auto-Fail Triggers
ANY of these triggers **`NEEDS-FIX`** even if numeric score >= 85:
- Text clipping, overlapping layers, or unreadable contrast (`< 4.5:1`)
- Raw emojis used as UI navigation/feature icons
- Unresolved placeholders (`Lorem ipsum`, `John Doe`, `TBD`) or AI cliché copy (`"Supercharge"`, `"Unleash"`, `"Elevate your"`)
- `h-screen` used in layout specs/code
- Missing Empty or Error state on a Golden Path screen

---

## Maker–Checker Improvement Loop (Max 2 Corrective Iterations)
1. **Audit (`design-auditor`):** Inspect rendered evidence (`screenshot` / code / spec), score `/100`, list every defect (`D-01..`: Severity, Location, Rule Violated, Concrete Fix Instruction), and write `notes/02-design-audit.md`.
2. **Verdict:**
   - `PASS` (`>= 85/100` AND 0 Hard Bans) → record final score in `DESIGN_SYSTEM.md` and present to user for Phase 3 Lock Gate.
   - `NEEDS-FIX` → dispatch exact defect list to **`ui-design-builder`** (Maker).
3. **Improve (`ui-design-builder`):** Apply every listed fix cleanly + capture fresh screenshots.
4. **Re-Audit (`design-auditor`):** Re-score and verify all defects are closed. Stop after max 2 loops and escalate remaining trade-offs to the user via `ask_question`.
