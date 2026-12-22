---
name: schema-designer
description: >-
  Interactive Phase 2 data modeling skill bound to Phase 1 ARCH.md. Interviews
  the user on ORM, deletion/audit policy, and isolation before authoring
  production-grade ERD Mermaid, composite indexing, connection pooling,
  versioned migrations, and RLS security at docs/02-design/<slug>/DATA_MODEL.md.
  Delegates Postgres-specific deep rules to supabase-postgres-best-practices if
  installed.
---

# Schema Designer (`DATA_MODEL.md`)

Model data around **verified V1 access patterns** while strictly honoring the database engine and architecture locked in `ARCH.md`.

## De-Conflict Check (`notes/00-tool-scan.md`)
- **If `supabase-postgres-best-practices` (or an installed PostgreSQL/Supabase skill) is detected:** Delegate PostgreSQL-specific indexing, connection pooling, and RLS policy patterns directly to that skill.
- **If standalone:** Apply the built-in production SQL/Postgres best practices below.

## Stateless Exemption
If `ARCH.md` locked `Database: N/A (Stateless)`, confirm with the user and write a concise `DATA_MODEL.md` marking `Database Engine / ORM: N/A (Stateless)`.

## Mandatory Pre-Write Interview (Via `ask_question`)
Before drafting `DATA_MODEL.md`, confirm with the user:
1. **ORM / Migration Tool:** e.g., Drizzle, Prisma, SQLAlchemy/Alembic, raw SQL/goose (consistent with `ARCH.md`).
2. **Deletion & Audit Policy:** Soft-delete (`deleted_at`) vs Hard-delete (`ON DELETE CASCADE / RESTRICT`)? Standard `created_at` / `updated_at` timestamps?
3. **Data Isolation Strategy:** Postgres Row-Level Security (RLS) vs application-layer `WHERE user_id = $1` scoping (or both for defense-in-depth).
4. **Core Entities Confirmation:** Walk through the proposed core tables, status enums/state transitions, and 1:N / M:N relationships derived from `DOMAIN.md` (Ubiquitous Language, `BR-xx`, Roles, State Machines) and `SPEC.md` before locking the ERD.

## Production SQL & Schema Best Practices (Standalone Fallback)
1. **Visual ERD (Mermaid `erDiagram`):** Map every entity, PK (`uuid` or `bigint`), FK, and cardinality cleanly.
2. **Access-Pattern-Driven Composite Indexes:**
   - Explicitly list every V1 query pattern (`WHERE`, `ORDER BY`, `JOIN`).
   - Always index foreign keys (`user_id`, etc.) to prevent full table scans on joins/cascades.
   - Follow composite index column order: **equality columns first, range/sort columns last** (e.g., `(user_id, status, created_at DESC)`).
3. **Integrity in the Database, Not Just UI:** Enforce `NOT NULL`, `UNIQUE`, `CHECK` constraints, and explicit `ON DELETE` rules at the DB layer.
4. **Connection Pooling & N+1 Prevention:** Specify pooling strategy for serverless/edge runtimes (e.g., Supavisor/PgBouncer transaction pooling) and avoid N+1 query designs.
5. **Day-1 Expand-Safe Migrations:** Require versioned migrations from Day 1; for **Brownfield**, enforce additive Expand-first migrations compatible with zero-downtime deploys.
6. **RLS & PII Hygiene:** Document ownership policy (`auth.uid() = user_id` or scoped queries) and confirm zero raw payment cards/secrets stored.

## Output
Save to `<workspace-root>/docs/02-design/<slug>/DATA_MODEL.md`.
