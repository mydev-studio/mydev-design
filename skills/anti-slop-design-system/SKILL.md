---
name: anti-slop-design-system
description: >-
  Creates an intentional, anti-AI-slop DESIGN_SYSTEM.md (3-layer tokens,
  typography, 3 Design Dials, optical geometry, realistic microcopy, and
  deterministic AI-slop ban list). Hybrid Bridge: automatically queries
  figcraft-studio's ui-ux-pro-max BM25 engine if installed, or runs standalone.
---

# Anti-Slop Design System (`DESIGN_SYSTEM.md`)

Prevents generic AI-generated interfaces (purple-pink gradients, emoji icons, flat cards, cliché marketing copy, centered 3-card hero templates) by locking a concrete, human-grade visual system before any wireframe or code is created.

## Headless Exemption
If the project has no UI (`CLI | API | Library`), write a concise `DESIGN_SYSTEM.md` marking `UI Mode: N/A (Headless/CLI)` and skip visual token generation.

## Hybrid Bridge Protocol (De-Conflict)
1. Check `notes/00-tool-scan.md` (from `scripts/detect_design_tools.py`):
   - **If `figcraft-studio` / `ui-ux-pro-max` is installed:** Query its BM25 design intelligence database FIRST to ground palette, typography, and UX rules:
     ```bash
     python "<ui-ux-pro-max-path>/scripts/search.py" "<product> <industry> <vibe>" --design-system -p "<Project>"
     ```
     Then align tokens directly with `figcraft-studio` conventions—do NOT emit conflicting styling instructions.
   - **If standalone (no `figcraft-studio`):** Derive intentional tokens directly using the rules below.

## Mandatory Design Commitments
1. **Single-Line Aesthetic Read:**
   > *"Reading this as: `<page/app kind>` for `<single persona>`, with a `<vibe>` language, leaning toward `<aesthetic family>`."*
2. **Tune the 3 Design Dials (1–10):**
   - `DESIGN_VARIANCE` (Internal SaaS/utility: `4–5` structured; Public landing/brand: `7–8` asymmetric intentional).
   - `MOTION_INTENSITY` (Default `4–5`: fast micro-interactions `100–150ms`, exit `25%` faster than enter, `prefers-reduced-motion` parity).
   - `VISUAL_DENSITY` (Default `6`: balanced operational density; never sparse empty voids or cramped walls).
3. **3-Layer Minimal Tokens & Optical Precision:**
   - **Dark Mode:** Surface luminance stepping (canvas -> card -> elevated popover) + `1px` subtle hairline border (never heavy black drop shadows).
   - **Light Mode:** `1px` low-opacity hairline border + subtle 2-layer ambient/key shadow.
   - **Contrast:** Minimum WCAG AA (`>= 4.5:1` body text, `>= 3:1` UI controls/large text).
   - **Concentric Radius Math:** `R_outer = R_inner + Padding`.
   - **Tabular Numerals:** `tabular-nums` (`tnum`) mandatory for prices, metrics, percentages, timers, and table columns.
   - **Responsive Invariants:** `min-h-[100dvh]` (ban `h-screen`), native CSS Grid (`grid`), minimum `44px/48dp` touch targets.
4. **Deterministic Anti-AI-Slop Ban List (Zero Tolerance):**
   - BAN generic purple-to-pink/violet mesh gradients & neon glow borders.
   - BAN raw emojis used as UI icons (always specify `24px` SVG vector icons).
   - BAN placeholder/cliché copy: no Latin dummy text, no fake generic names, no cliché verbs (`"Supercharge"`, `"Unleash"`, `"Elevate your"`, `"Revolutionize"`), no generic `"Submit"` / `"Click Here"` buttons.
   - REQUIRE domain-authentic seed data and verb+object CTAs (e.g., *"Buat Invoice"*, *"Transfer Rp 1.250.000"*).

## Output
Save to `<workspace-root>/docs/02-design/<slug>/DESIGN_SYSTEM.md` using `templates/DESIGN_SYSTEM.template.md`.
