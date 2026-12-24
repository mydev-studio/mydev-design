# Scoped Rules: `mydev-design` (MyDev Studio — Stage 2 v2.0: Phase-Gated Interactive Design, Anti-Slop UI & Atomic Tasking)

> **Scope Boundary:** These rules apply **only** when running Stage 2 design, architecture, schema design, API contract design, anti-AI-slop design system, wireframe-to-hifi, design audit/improvement, or `TASKS.md` generation from `mydev-design`. Do **not** let these rules interfere with unrelated Stage 3 coding, debugging, or deployment sessions.

---

## 1. Deterministic Output Contract (`docs/02-design/`)

All Stage 2 deliverables MUST be written to the active project root under:

```text
<workspace-root>/docs/02-design/<slug>/
├── 00-INDEX.md                # Start Here: numbered Reading Order (1 -> 6) & clickable links
├── notes/
│   ├── 00-tool-scan.md        # Upstream plan, detected plugins & active_skill_resolution table
│   ├── 01-complexity-audit.md # Complexity Critic red-team (ARCH + DATA + CONTRACTS)
│   └── 02-design-audit.md     # Maker-Checker Visual/UX Audit & Improvement Log (/100)
├── canvas/                    # Optional visual exports: HTML Design Studio (index.html, tokens.css, design-system.html, wireframe.html, prototype.html, explorations/) and/or design.figcraft
├── ARCH.md                    # Pragmatic Monolith + C4/Mermaid + ADR-01.. + STRIDE Threat Model
├── DATA_MODEL.md              # ERD Mermaid + Production SQL/Indexes + Migrations + RLS (or N/A Stateless)
├── CONTRACTS.md               # REST/tRPC/CLI Contracts + Standard Error Envelope + Pagination/Idempotency
├── DESIGN_SYSTEM.md           # Aesthetic Read + Tokens + 3 Dials + 5-State Matrix + Audit Log (or N/A Headless)
├── TASKS.md                   # Atomic Dev Tasks (T-01..), DAG, Path Anchoring, Verification
└── HANDOFF.md                 # Structured contract for Stage 3 (mydev-build)
```

Fallback order:
1. Active project/workspace root: `<workspace-root>/docs/02-design/<slug>/`
2. Explicit user path override if specified in the prompt
3. No active workspace fallback: `~/.gemini/antigravity/scratch/docs/02-design/<slug>/`

---

## 2. Hard Design Guardrails

1. **No Silent Decisions — Interview Before Lock (Non-Negotiable):**
   - NEVER autonomously choose tech stacks, DB deletion/RLS policies, API styles, UI colors/aesthetics, or task granularity on behalf of the solo developer.
   - Even if a preference appeared in Stage 1 (`docs/01-plan/<slug>/`), **re-confirm it explicitly** with the user via `ask_question` before locking each phase.
   - Every major phase (Phase 1 Arch/STRIDE, Phase 2 DB/API/Complexity, Phase 3 UI/Wireframe/Hi-Fi, Phase 4 `TASKS.md`) MUST run a **Pre-Phase Interview** (2–4 concise trade-off questions) AND a **Phase Lock Confirmation** before proceeding to the next phase.
2. **Strict Plugin De-Conflict Rule (Delegate-If-Installed, Fallback-If-Absent):**
   - Always run `scripts/detect_design_tools.py` in Phase 0 and obey its `active_skill_resolution` table:
     - **If `figcraft-studio` IS installed:** `mydev-design` runs the Phase 3 Creative Direction & Medium Interview (letting the user freely choose **Interactive HTML Prototype**, **FigCraft MCP Canvas**, or **Hybrid**), and **DELEGATES** visual intelligence (`ui-ux-pro-max`), optical/motion/microcopy craft (`design-taste-frontend`, `ui-optical-polish`, `ux-flows-and-states`, `ux-writing-microcopy`, `ui-motion-choreography`), FigCraft canvas execution (`figcraft-*`), and visual rubric (`ui-critic-audit`) to `figcraft-studio`. **DO NOT load `mydev-design/references/anti-slop-reference.md`** when `figcraft-studio` is active.
     - **If external specialist skills (`supabase-postgres-best-practices`, `impeccable`, `threat-modeling-toolkit`) ARE installed:** defer domain-specific styling/SQL/STRIDE checklists to the installed specialist skill rather than duplicating conflicting rules.
     - **If NOT installed (Standalone Mode):** load `mydev-design`'s built-in skills and `references/anti-slop-reference.md` so standalone users still get industrial-grade output.
3. **No Production Coding Gate:** Stage 2 designs systems, visual canvases, contracts, and `TASKS.md`. Do NOT implement application feature code or run production DB migrations during `mydev-design`.
4. **Pragmatic Monolith Default & Stage 1 Out-of-Scope Respect:** Default to a **Modular Monolith** organized by domain/feature and a boring unified stack. Zero items from Stage 1 `PRD.md` (`Explicit Out-of-Scope`) may leak into Stage 2 docs or `TASKS.md`.
5. **Maker–Checker Visual QA & Token-Saving Audit Separation:** Never let `ui-design-builder` self-certify a UI design without an adversarial **`design-auditor`** pass (`>= 85/100`, 0 hard bans, max 2 corrective iterations) — AND always confirm **Low-Fi 5-State Wireframes** (`wireframe.html` or FigCraft Page 1) with the user before upgrading to High-Fidelity. For HTML prototypes, run deterministic `audit_html_prototype.py` (Layer 1) + optional `check_html_geometry.mjs` (Layer 2) before spending LLM vision tokens.
6. **Agent-Optimized `TASKS.md` Invariant:** Every Stage 1 slice `S-xx` maps to atomic tasks `T-01..` matching the user's chosen granularity, with explicit `Files:` (`<= 5` files/task), acyclic `Dependency Graph`, and executable `Verification:`.
7. **Zero Placeholders & Zero AI-Slop Tells:** Ban `TBD`, `TODO`, `Lorem ipsum`, `John Doe`, `"Supercharge"`, `"Unleash"`, `"Elevate your"`, `h-screen`, generic purple-pink mesh gradients, and raw UI emojis.
8. **Bilingual Adaptive:** Match the user's prompt language (Indonesian or English) across conversations and generated design docs.
