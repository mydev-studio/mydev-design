# Scoped Rules: `mydev-design` (MyDev Studio — Stage 2: Pragmatic Architecture, Anti-Slop UI & Atomic Tasking)

> **Scope Boundary:** These rules apply **only** when running Stage 2 design, architecture, schema design, API contract design, anti-AI-slop design system, wireframe-to-hifi, design audit/improvement, or `TASKS.md` generation from `mydev-design`. Do **not** let these rules interfere with unrelated Stage 3 coding, debugging, or deployment sessions.

---

## 1. Deterministic Output Contract (`docs/02-design/`)

All Stage 2 deliverables MUST be written to the active project root under:

```text
<workspace-root>/docs/02-design/<slug>/
├── notes/
│   ├── 00-tool-scan.md        # Upstream plan + detected tools (figcraft-studio, DB, UI)
│   ├── 01-complexity-audit.md # Complexity Critic red-team (ARCH + DATA + CONTRACTS)
│   └── 02-design-audit.md     # Maker-Checker Visual/UX Audit & Improvement Log (/100)
├── canvas/                    # Optional visual exports (design.figcraft, screenshots, wireframes)
├── ARCH.md                    # Pragmatic Monolith + Mermaid + Folder Layout + ADR-01.. + Threat Model Lite
├── DATA_MODEL.md              # ERD Mermaid + Migrations + Indexes + RLS/Security (or N/A Stateless)
├── CONTRACTS.md               # REST/tRPC/CLI Contracts + Standard Error Shape + Input Validation
├── DESIGN_SYSTEM.md           # Tokens + 3 Dials + 5-State Matrix + Anti-Slop Ban Check (or N/A Headless)
├── TASKS.md                   # Atomic Dev Tasks (T-01..), Dependency Graph, Path Anchoring, Verification
└── HANDOFF.md                 # Structured contract for Stage 3 (mydev-build)
```

Fallback order:
1. Active project/workspace root: `<workspace-root>/docs/02-design/<slug>/`
2. Explicit user path override if specified in the prompt
3. No active workspace fallback: `~/.gemini/antigravity/scratch/docs/02-design/<slug>/`

---

## 2. Hard Design Guardrails

1. **No Production Coding Gate:** Stage 2 designs systems, visual canvases, contracts, and `TASKS.md`. Do NOT implement application feature code or run production DB migrations during `mydev-design` (unless running an explicit tiny read-only spike).
2. **Pragmatic Monolith Default (Anti-Overengineering):** Default to a **Modular Monolith** organized by domain/feature and a single boring, unified tech stack. Reject microservices, message queues, CQRS, or speculative abstractions unless explicitly justified in an `ADR-xx`.
3. **Respect Stage 1 Out-of-Scope Ban List:** Read `docs/01-plan/<slug>/PRD.md` (`Explicit Out-of-Scope`) and `HANDOFF.md`. Zero excluded items may leak into `ARCH.md`, `DATA_MODEL.md`, `DESIGN_SYSTEM.md`, or `TASKS.md`.
4. **Hybrid Bridge De-Conflict Rule (UI & Canvas):**
   - Run `scripts/detect_design_tools.py` first.
   - If **`figcraft-studio`** is installed, use its `ui-ux-pro-max/scripts/search.py` and FigCraft MCP workflow (`ensure-figcraft` -> `batch` -> `screenshot` -> `save_file`) as the canonical visual execution engine—do NOT emit conflicting styling instructions.
   - If `figcraft-studio` is NOT installed, execute standalone using `mydev-design`'s built-in Anti-Slop rules + available MCP (Stitch / Excalidraw / Figma) or Markdown 5-State wireframes.
5. **Maker–Checker Visual QA Separation:** Never let the same pass that builds a UI design self-certify it without an adversarial **`design-auditor`** pass against the 100-Point Anti-Slop & Usability Rubric (pass threshold: `>= 85/100` with zero hard bans; max 2 corrective iterations).
6. **Agent-Optimized `TASKS.md` Invariant:**
   - Every Vertical Slice `S-xx` from `docs/01-plan/<slug>/SLICES.md` MUST map to one or more atomic tasks `T-01`, `T-02`, ...
   - Every task `T-xx` MUST include **explicit file paths** (`Files:` — max 4–5 files per task), **dependencies**, and an **executable verification criterion** (`Verification:`).
7. **Zero Placeholders & Zero AI-Slop Tells:** Ban `TBD`, `TODO`, `Lorem ipsum`, `John Doe`, `"Supercharge"`, `"Unleash"`, `"Elevate your"`, generic purple-pink mesh gradients, and raw UI emojis in design specs and canvases.
8. **Bilingual Adaptive:** Match the user's prompt language (Indonesian or English) across conversations and generated design docs.
