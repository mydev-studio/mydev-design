# IMPLEMENTATION TASKS: <Project / Feature Title>

- **Slug:** `<slug>`
- **Upstream Slices:** `docs/01-plan/<slug>/SLICES.md`
- **Design Sources:** `ARCH.md`, `DATA_MODEL.md`, `CONTRACTS.md`, `DESIGN_SYSTEM.md`
- **Granularity Mode:** `<Micro-Atomic (1-2 files) | Standard Atomic (3-5 files)>`
- **TDD Mode:** `<Embedded TDD per Task | Separate Test Tasks>`
- **Phase 4 DAG Preview Confirmed:** `YES`
- **Status:** `READY_FOR_BUILD`

---

## Dependency Graph
```text
T-01 --> T-02 --> [ T-03, T-04 ] --> T-05
```

---

## Slice `S-01`: `<Slice Name from SLICES.md>`

### [ ] `T-01`: `<Atomic Task Title — e.g., Database Schema & Initial Migration>`
- **Traces To:** `S-01`, `F-01`, `AC-01`
- **Type:** `Database | Backend | Frontend | Config`
- **Dependencies:** `None`
- **Files:**
  - Create: `<exact/path/to/new_file>`
  - Modify: `<exact/path/to/existing_file>`
- **Implementation Notes:** `<Concrete constraints, contract ID C-01, STRIDE TM-xx, zero Out-of-Scope leakage>`
- **Verification:** `<Exact runnable command, e.g., npm test -- items.test.ts or pytest tests/test_items.py>`

### [ ] `T-02`: `<Atomic Task Title — e.g., Core Endpoint & Input Validation>`
- **Traces To:** `S-01`, `F-01`, `AC-01`, `AC-02`
- **Type:** `Backend`
- **Dependencies:** `T-01`
- **Files:**
  - Create: `<exact/path/to/handler>`
  - Create: `<exact/path/to/test>`
- **Implementation Notes:** `<Enforce C-01 validation schema, auth/ownership check TM-06>`
- **Verification:** `<Exact runnable test/lint command>`
