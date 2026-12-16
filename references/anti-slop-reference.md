# Standalone Anti-AI-Slop & Craft Reference (`mydev-design` Fallback Only)

> **DE-CONFLICT RULE:** Load this file **ONLY** when `detect_design_tools.py` reports `figcraft_studio.installed == false` AND no external UI design skill (`impeccable`, `ui-ux-pro-max`, `design-taste-frontend`) is active. If `figcraft-studio` IS installed, STOP reading this file and delegate directly to `figcraft-studio` skills to prevent conflicting styling instructions.

---

## 1. Text-First Copy Before Layout (Taste-Skill Discipline)
Write the real domain copy BEFORE drawing boxes or selecting components:
1. **Hero / Screen Headline:** Max 2 lines on desktop; specific outcome, never vague marketing fluff.
2. **Subtext:** Max 20 words / 4 lines; states concrete value or workflow context.
3. **Single Primary CTA Above the Fold:** Exactly 1 primary action using **verb + object** (*"Buat Invoice"*, *"Import CSV"*, *"Save Migration"*).
4. **Domain-Authentic Seed Data:** Real localized names, authentic currency formatting with thousand separators (`Rp 1.250.000`, `$49.00`), realistic statuses (*"Overdue 3d"*, *"Settled"*). Never use `Lorem ipsum`, `John Doe`, `Item 1`, or `Test User`.

---

## 2. Curated Aesthetic Directions & Font Pairings (Never Default Inter-Everywhere)
Present 2–3 fitting directions to the user during the Phase 3 Creative Direction Interview:

| Aesthetic Family | Best For | Display / UI Font Pairing | Surface & Accent Character |
| :--- | :--- | :--- | :--- |
| **Clean Editorial Light** | Content tools, solo SaaS, client portals | `Instrument Serif` / `Plus Jakarta Sans` + `JetBrains Mono` | Warm paper `#FAF9F6`, card `#FFFFFF`, hairline `#09090B14`, crisp ink `#111111`, 1 muted accent (deep forest `#166534` or slate blue `#1D4ED8`). |
| **Industrial Precision Dark** | DevTools, analytics, finance dashboards | `Space Grotesk` / `Geist` + `JetBrains Mono` | Canvas `#09090B`, card `#121215`, elevated `#18181B`, hairline `#27272A`, text `#F4F4F5` / muted `#A1A1AA`, sharp functional accent (`#10B981` or `#F59E0B`). |
| **Neo-Swiss Operational** | Productivity apps, CRUD workspaces, invoicing | `Inter Tight` / `IBM Plex Sans` + `IBM Plex Mono` | Pure `#FFFFFF` canvas, `#F4F4F5` rail, `1px` crisp borders `#E4E4E7`, high-contrast `#09090B` primary button, semantic status badges only. |
| **Warm Tactile Consumer** | Personal apps, booking, mobile-first tools | `Outfit` / `DM Sans` + `DM Mono` | Soft stone `#F7F5F2`, card `#FFFFFF`, warm charcoal `#1C1917`, terracotta `#C2410C` or deep teal `#0F766E` accent. |

---

## 3. Optical Precision & Layout Laws (Impeccable + Optical Polish)
1. **Concentric Border-Radius Math:** Nested rounded containers MUST satisfy:
   `R_outer = R_inner + Padding` *(e.g., Card `16px` + padding `8px` -> inner button/row `8px`)*.
2. **Surface Elevation Without Heavy Blobs:**
   - **Dark Mode:** Step luminance (`canvas -> card -> popover`) + `1px` hairline border (`rgba(255,255,255,0.08)`). Ban heavy dark drop shadows.
   - **Light Mode:** `1px` low-opacity border (`rgba(9,9,11,0.08)`) + subtle 2-layer ambient/key shadow.
3. **Typography & Tabular Numerals:**
   - All prices, KPIs, percentages, dates, and table numbers MUST use `tabular-nums` (`font-variant-numeric: tabular-nums`).
   - Minimum body font size `14px` (`16px` preferred for reading/forms); WCAG AA contrast `>= 4.5:1` for text and `>= 3:1` for UI controls/borders.
4. **Hard CSS / Responsive Rules:**
   - Mandatory viewport: `min-h-[100dvh]` — **strictly ban `h-screen`**.
   - Native CSS Grid (`grid`) for cards/bento/dashboards — ban fragile flexbox percentage math.
   - Minimum touch target `44px × 44px` (iOS) / `48dp × 48dp` (Android).
   - Mobile safe areas respected (`59px` top / `34px` bottom on iOS).

---

## 4. Motion Choreography Laws
- **High-Frequency Micro-Interactions (hover, toggle, focus):** `100–150ms`, ease-out.
- **Spatial Overlays (modal, drawer, popover):** `160–200ms` enter; **Exit Faster Than Enter** (`-25%` duration on close).
- **Origin-Aware Scaling:** Popovers/menus scale from trigger origin (`0.96 -> 1.0`), never jarring full-zoom.
- **Reduced Motion Parity:** Always respect `prefers-reduced-motion: reduce`.

---

## 5. Deterministic Anti-AI-Slop Ban List (Auto-Fail)
- **BAN** generic purple-to-pink/violet-blue mesh gradients (`#8b5cf6` + `#ec4899` / neon glows).
- **BAN** raw emojis (`🚀`, `🔥`, `⚙️`, `🏠`) used as UI navigation or feature icons — always use `20px`/`24px` crisp SVG vector icons.
- **BAN** centered generic 3-card feature grids with identical icon-title-paragraph templates unless deliberately justified for a utility pricing/plan comparison.
- **BAN** AI cliché copy: `"Supercharge"`, `"Unleash"`, `"Elevate your"`, `"Revolutionize"`, `"Seamless"`, `"Next-gen"`, `"Submit"`, `"Click Here"`, `"Lorem ipsum"`, `"John Doe"`.
- **BAN** Happy-Path-only designs: every Golden Path screen MUST cover all **5 states** (*Ideal, Empty/Zero-Data with CTA, Geometry-Matched Skeleton Loading, Inline/Banner Error with retry, Stress/Overflow*).
