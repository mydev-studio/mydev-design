# DESIGN SYSTEM & UI BLUEPRINT: <Project / Feature Title>

- **Slug:** `<slug>`
- **UI Mode:** `<Web App | Mobile App | Hybrid | N/A (Headless/CLI)>`
- **Canvas Backend Used:** `<FigCraft MCP (figcraft-studio) | Stitch MCP | Excalidraw MCP | Markdown Spec>`
- **Canvas Asset Path:** `<e.g., docs/02-design/<slug>/canvas/design.figcraft | None>`
- **Design Auditor Score:** `<e.g., 91/100 (PASS) | N/A (Headless)>`

---

## 1. Mandatory Design Read & 3 Dials
> *Reading this as:* `<page/app kind>` for `<single persona>`, with a `<aesthetic vibe>` language, leaning toward `<design family>`.

- **`DESIGN_VARIANCE` (1–10):** `<e.g., 5 for SaaS utility, 7 for public landing>`
- **`MOTION_INTENSITY` (1–10):** `<e.g., 4 subtle functional feedback>`
- **`VISUAL_DENSITY` (1–10):** `<e.g., 6 balanced operational density>`

## 2. Design Tokens (3-Layer Minimal)
- **Surfaces & Contrast (WCAG AA >= 4.5:1):**
  - Canvas: `<hex>` | Elevated Surface/Card: `<hex>` | Hairline Border: `<hex>`
  - Text Primary: `<hex>` | Text Muted: `<hex>`
  - Primary Accent: `<hex>` | Semantic States: Success `<hex>`, Warning `<hex>`, Danger `<hex>`
- **Typography:**
  - Display / Headings: `<Font family>` | Body / UI: `<Font family>` | Numeric / Code: `<Mono / tabular-nums>`
- **Geometry & Spacing:**
  - Base Grid: `4px / 8px` | Concentric Radius Rule: `R_outer = R_inner + Padding` (e.g., Card `16px`, Pad `8px`, Inner `8px`)
  - Min Viewport: `min-h-[100dvh]` (ban `h-screen`) | Min Touch Target: `44px / 48dp`

## 3. Anti-AI-Slop Ban Checklist (Verified)
- [ ] Zero generic purple-to-pink mesh gradients or neon glow borders.
- [ ] Zero raw emojis used as UI icons (vector SVG icons only).
- [ ] Zero placeholder/cliché copy (no generic Latin dummy text, no fake names, no cliché marketing verbs, no generic "Submit" buttons).
- [ ] Realistic domain-authentic seed data and verb+object CTAs specified.

## 4. Screen Flow & 5-State UI Matrix
```mermaid
flowchart LR
    Entry["Auth / Entry"] --> Main["Core Workspace"]
    Main --> Detail["Primary Action Flow"]
    Detail --> Confirm["Success / Feedback State"]
```

| Screen / View | Ideal State | Empty / Zero-Data State | Skeleton Loading State | Error / Offline State | Stress / Overflow State |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `<Core View>` | `<Populated layout with realistic data>` | `<Clear guidance + 1 primary verb+object CTA>` | `<Geometry-matched shimmer blocks>` | `<Inline banner + retry action, preserves input>` | `<Long titles truncate cleanly, tabular-nums aligned>` |

## 5. Maker–Checker Design Audit Summary
- **Iterations Run:** `<1 or 2>`
- **Defects Caught & Fixed:** `<Summary of visual/UX fixes applied before PASS; see notes/02-design-audit.md>`
