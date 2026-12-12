---
name: writing-plans
description: >-
  Converts Stage 1 Vertical Slices (SLICES.md) + Stage 2 locked designs
  (ARCH.md, DATA_MODEL.md, CONTRACTS.md, DESIGN_SYSTEM.md) into agent-optimized
  atomic implementation tasks (TASKS.md) with Dependency Graph, Path Anchoring,
  and executable Verification commands, plus HANDOFF.md for Stage 3 (mydev-build).
---

# Writing Plans — Atomic `TASKS.md` & Stage 3 Handoff (`writing-plans`)

Inspired by `obra/superpowers` (`writing-plans`) and 2025–2026 Spec-Driven Development best practices. This skill is the **exact bridge** between Stage 2 Design and Stage 3 Coding (`mydev-build`).

## Required Inputs
- `docs/01-plan/<slug>/SLICES.md`, `PRD.md` (`Explicit Out-of-Scope`), `SPEC.md` (`AC-xx`)
- `docs/02-design/<slug>/ARCH.md`, `DATA_MODEL.md`, `CONTRACTS.md`, `DESIGN_SYSTEM.md`
- Templates: `templates/TASKS.template.md`, `templates/HANDOFF.template.md`

## Rules for Agent-Optimized `TASKS.md`
1. **100% Vertical Slice Traceability:**
   - Group tasks under their parent Vertical Slice (`## Slice S-01: ...`, `## Slice S-02: ...`).
   - Every `S-xx` in `docs/01-plan/<slug>/SLICES.md` MUST be covered by at least one task `T-xx`.
   - Every task `T-xx` explicitly states `Traces To: S-xx, F-xx, AC-xx`.
2. **Atomic Sizing (One Focused Session):**
   - Separate database schema/migrations, backend business logic/contracts, and frontend UI components into distinct tasks.
   - **File Ceiling:** Never assign more than **4–5 files** in a single task. If larger, split into two tasks.
3. **Explicit Path Anchoring (`Files:`):**
   - Every task MUST list exact `Create:` and/or `Modify:` file paths grounded in `ARCH.md`'s folder layout (or actual brownfield repo paths). Never write vague instructions like *"update relevant files"*.
4. **Dependency Graph:**
   - Include a clear top-level ASCII dependency graph (`T-01 --> T-02 --> [ T-03, T-04 ]`) with zero circular dependencies, and list `Dependencies:` on each task.
5. **Executable Verification Criterion (`Verification:`):**
   - Every task MUST specify a concrete command or deterministic check (e.g., unit test command, migration dry-run, typecheck/lint, contract test, or build check) that Stage 3 (`mydev-build`) MUST run and observe passing before checking `[x]`.
6. **Zero Out-of-Scope Leakage:** Cross-check every task against `PRD.md`'s `Explicit Out-of-Scope` list.

## Outputs
1. `<workspace-root>/docs/02-design/<slug>/TASKS.md`
2. `<workspace-root>/docs/02-design/<slug>/HANDOFF.md`
