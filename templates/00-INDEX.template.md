# Stage 2 Index & Reading Guide: <Project / Feature Title>

- **Stage:** `02-design` (`mydev-design`)
- **Slug:** `<slug>`
- **Upstream Plan:** `docs/01-plan/<slug>/00-INDEX.md`
- **Quality Gate (`validate_design.py`):** `PASS`
- **Next Stage:** `docs/03-build/<slug>/00-INDEX.md` (`mydev-build`)

---

## Start Here — Recommended Reading Order

> **Tip:** Skip `notes/` at first — start from **#1 `ARCH.md`** and read top-to-bottom.

| Order | File | What It Answers | Priority |
| :---: | :--- | :--- | :---: |
| **1** | [`ARCH.md`](./ARCH.md) | **Start here.** Locked tech stack, C4-Lite & Trust Boundaries, folder layout, ADRs (`ADR-01..`), and STRIDE Threat Model (`TM-01..`). | **Must Read** |
| **2** | [`DATA_MODEL.md`](./DATA_MODEL.md) | **Database blueprint.** ERD Mermaid, constraints, composite indexes, connection pooling, expand-safe migrations, and RLS *(or `N/A Stateless`)*. | **Must Read** |
| **3** | [`CONTRACTS.md`](./CONTRACTS.md) | **API / CLI boundary.** Standard error envelope, endpoint/command contracts (`C-01..`), validation schemas, pagination & webhook idempotency. | **Must Read** |
| **4** | [`DESIGN_SYSTEM.md`](./DESIGN_SYSTEM.md) | **UI & visual blueprint.** Aesthetic read, 3 Dials, tokens, 5-State UI Matrix, Anti-Slop audit, and link to `canvas/` assets *(or `N/A Headless`)*. | **Must Read** |
| **5** | [`TASKS.md`](./TASKS.md) | **Execution checklist.** Acyclic DAG + atomic dev tasks (`T-01..`) with exact `Files:` and runnable `Verification:` commands. | **Must Read** |
| **6** | [`HANDOFF.md`](./HANDOFF.md) | **Brief for Stage 3 (`mydev-build`).** Execution order, guardrails, and Drift Protocol. | AI Handoff |

---

## Visual Assets & Audit Notes (Optional)
- `canvas/` — HTML Design Studio (`index.html` 5-Page Hub, `tokens.css`, `design-system.html`, `wireframe.html`, `prototype.html`, `explorations/`, `screenshots/`) and/or `.figcraft` file (if UI project).
- [`notes/00-tool-scan.md`](./notes/00-tool-scan.md) — Detected plugins & active skill de-conflict table.
- [`notes/01-complexity-audit.md`](./notes/01-complexity-audit.md) — `complexity-critic` red-team audit of Arch/Schema/Contracts.
- [`notes/02-design-audit.md`](./notes/02-design-audit.md) — `design-auditor` 100-Point Visual/UX rubric log.
