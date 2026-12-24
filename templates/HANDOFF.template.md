# HANDOFF: Stage 2 (`mydev-design`) → Stage 3 (`mydev-build`)

- **Slug:** `<slug>`
- **Architecture Style:** `<Modular Monolith | CLI | Brownfield Extension>`
- **UI Design Mode:** `<Interactive HTML Workbench | FigCraft Hi-Fi | Hybrid (HTML + FigCraft) | Stitch | Markdown 5-State | Headless>`
- **Quality Gate (`validate_design.py`):** `PASS`

---

## 1. Source-of-Truth Artifacts
Stage 3 (`mydev-build`) MUST execute strictly against these locked artifacts:
1. `docs/02-design/<slug>/TASKS.md` *(Primary execution checklist — execute in dependency order, check off `[x]` only after Verification passes)*
2. `docs/02-design/<slug>/ARCH.md` *(Stack, folder layout, ADR-01.., Threat Model Lite)*
3. `docs/02-design/<slug>/DATA_MODEL.md` *(Schema, constraints, indexes, RLS)*
4. `docs/02-design/<slug>/CONTRACTS.md` *(API/CLI contracts & standard error shape)*
5. `docs/02-design/<slug>/DESIGN_SYSTEM.md` *(Tokens, 5-State Matrix, Anti-Slop rules, optional `.figcraft` canvas)*

## 2. Execution Guardrails for Stage 3 (`mydev-build`)
- **Task Order:** Execute `T-01` → `T-xx` strictly following the Dependency Graph in `TASKS.md`.
- **Verification Before Checkoff:** Never mark `- [x]` until the task's exact `Verification:` command passes.
- **No Unapproved Scope or Packages:** Respect Stage 1 `Explicit Out-of-Scope` and `ADR-01..`; do not introduce unapproved dependencies or architecture drift.
- **Drift Protocol:** If an unforeseen blocker breaks a contract or schema during implementation, pause and update the Stage 2 spec before continuing.

## 3. Ready-to-Build Summary
- **Total Atomic Tasks:** `<count>` across `<slice count>` Vertical Slices (`S-01..`)
- **Pending Risk Spikes Resolved / Remaining:** `<status>`
- **Expected Next Stage Output (`docs/03-build/<slug>/`):** Implemented code passing task verifications + build log/self-review notes + `HANDOFF.md` for Stage 4 (`mydev-test`).
