---
name: writing-plans
description: >-
  Interactive Phase 4 task breakdown skill. Interviews the user on task
  granularity (Micro-Atomic 1-2 files vs Standard Atomic 3-5 files), TDD
  placement, and previews the DAG outline BEFORE writing docs/02-design/<slug>/TASKS.md
  and HANDOFF.md for Stage 3 (mydev-build).
---

# Writing Plans — Interactive Atomic `TASKS.md` & Stage 3 Handoff (`writing-plans`)

Inspired by `obra/superpowers` (`writing-plans`) and GitHub Spec Kit (`/speckit.tasks`). Translates locked Stage 1 Slices + locked Stage 2 Architecture, Schema, Contracts, and UI Design into deterministic, agent-ready execution tasks **approved by the solo developer**.

## Required Inputs
- `docs/01-plan/<slug>/SLICES.md`, `PRD.md` (`Explicit Out-of-Scope`), `SPEC.md` (`AC-xx`)
- `docs/02-design/<slug>/ARCH.md`, `DATA_MODEL.md`, `CONTRACTS.md`, `DESIGN_SYSTEM.md`
- Templates: `templates/TASKS.template.md`, `templates/HANDOFF.template.md`

---

## Step 1: Mandatory Granularity & Ordering Interview (Via `ask_question`)
Before writing `TASKS.md`, confirm with the user:
1. **Task Granularity Mode:**
   - **`Micro-Atomic` *(Recommended for AI Subagents)*:** `1–2` files per task (~2–5 min focused AI execution, ultra-low drift).
   - **`Standard Atomic` *(Faster Solo Review)*:** `3–5` files per task (grouped cleanly per DB / Backend / Frontend layer within a slice).
2. **TDD Test Placement:**
   - **Embedded TDD *(Recommended)*:** Unit/integration test file created and run inside each logic/contract task `T-xx`.
   - **Separate Test Task:** Dedicated test verification task immediately following each implementation task.
3. **Slice Priority Order:** Confirm `S-01 -> S-02 -> ...` execution order (and whether any `RISKS.md` Risk Spike `R-xx` should be `T-01`).

## Step 2: DAG & Task Outline Preview Gate (Via `ask_question`)
Present a compact table preview of all planned tasks (`T-01..T-xx`, parent Slice `S-xx`, Dependencies, estimated file count) to the user and ask: *"Approve this task breakdown, split a task further, or merge any tasks?"* before writing final files.

---

## Step 3: Authoring Rules for `TASKS.md` & `HANDOFF.md`
1. **100% Vertical Slice Traceability:** Group tasks under `## Slice S-01: ...`, `## Slice S-02: ...`; every `S-xx` from Stage 1 MUST map to `>= 1` task `T-xx` with `Traces To: S-xx, F-xx, AC-xx`.
2. **Hard File Ceiling & Separation:** Never exceed **5 files** in a single task (or **2 files** if `Micro-Atomic` was selected). Never mix DB migrations, backend logic, and frontend UI in one task.
3. **Explicit Path Anchoring (`Files:`):** List exact `Create:` / `Modify:` paths grounded in `ARCH.md`'s folder layout (or actual brownfield paths).
4. **Acyclic Dependency Graph:** Include a clear top-level ASCII DAG (`T-01 --> T-02 --> [ T-03, T-04 ]`) with zero cycles.
5. **Executable Verification Criterion (`Verification:`):** Every `T-xx` MUST have a concrete runnable command (unit test, migration dry-run, typecheck/lint, build check) that Stage 3 (`mydev-build`) runs before marking `[x]`.
6. **Zero Out-of-Scope Leakage:** Cross-check every task against Stage 1 `PRD.md`'s `Explicit Out-of-Scope` list.

## Outputs
1. `<workspace-root>/docs/02-design/<slug>/TASKS.md`
2. `<workspace-root>/docs/02-design/<slug>/HANDOFF.md`
