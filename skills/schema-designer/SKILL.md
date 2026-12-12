---
name: schema-designer
description: >-
  Translates SPEC.md entities and access patterns into a clean relational data
  model (ERD Mermaid, constraints, indexes, versioned migrations, and RLS/data
  security rules) at docs/02-design/<slug>/DATA_MODEL.md.
---

# Schema Designer (`DATA_MODEL.md`)

Model data around **verified V1 access patterns**, not hypothetical 10-million-user futures. Relational databases (PostgreSQL, SQLite) are the default unless the core product strictly requires another engine (justified via `ADR-xx`).

## Required Inputs
- `docs/01-plan/<slug>/SPEC.md`
- `docs/02-design/<slug>/ARCH.md`
- Template: `templates/DATA_MODEL.template.md`

## Authoring Rules
1. **Stateless Exemption:** If the app/CLI has zero persistent storage, write a concise `DATA_MODEL.md` explicitly marking `Database Engine / ORM: N/A (Stateless)` and documenting any local config/cache files.
2. **Visual ERD (Mermaid `erDiagram`):** Map every core entity, primary key, foreign key, and cardinality.
3. **Access-Pattern-First Indexing:** For each table, explicitly list its V1 read/write queries and define only the indexes needed to serve them fast.
4. **Data Integrity & Constraints:** Define `NOT NULL`, `UNIQUE`, `CHECK` / enum states, and `ON DELETE` behavior (`CASCADE` vs `RESTRICT`) explicitly in the schema—never rely solely on UI checks.
5. **Day-1 Migrations & Brownfield Safety:**
   - Require versioned migrations from Day 1 (Prisma, Drizzle, Alembic, goose, SQL migrations).
   - For **Brownfield** changes, prefer additive, backward-compatible migrations (add nullable column -> backfill -> enforce constraint) and document rollback steps.
6. **Row-Level Ownership & PII Hygiene:** Specify ownership scoping (`user_id` check / Postgres RLS) and ban storing raw sensitive secrets or payment card data.

## Output
Save to `<workspace-root>/docs/02-design/<slug>/DATA_MODEL.md`.
