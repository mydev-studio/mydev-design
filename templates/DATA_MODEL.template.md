# DATA MODEL: <Project / Feature Title>

- **Slug:** `<slug>`
- **Database Engine / ORM:** `<e.g., PostgreSQL + Drizzle | SQLite | N/A (Stateless)>`
- **Migration Strategy:** `<e.g., Versioned SQL migrations via Prisma/Drizzle/Alembic from Day 1>`

---

## 1. Entity Relationship Diagram (ERD)
```mermaid
erDiagram
    USERS ||--o{ ITEMS : owns
    USERS {
        uuid id PK
        text email UK
        timestamptz created_at
    }
    ITEMS {
        uuid id PK
        uuid user_id FK
        text title
        text status
        timestamptz created_at
    }
```

## 2. Entities, Constraints & Indexes
### `items`
- **Primary Access Patterns:** `<e.g., List items by user_id ordered by created_at DESC>`
- **Key Columns & Constraints:** `id (PK)`, `user_id (FK -> users.id ON DELETE CASCADE)`, `status (CHECK in valid states)`
- **Indexes:** `idx_items_user_created (user_id, created_at DESC)`

## 3. Data Security, RLS & Retention
- **Ownership / Isolation Rule:** `<e.g., Every query scoped by authenticated user_id + Postgres RLS policy>`
- **Sensitive Data Handling:** `<e.g., No raw payment cards stored; PII minimized>`
- **Backup / Migration Safety:** `<e.g., Additive-only migrations for brownfield; tested up/down locally>`
