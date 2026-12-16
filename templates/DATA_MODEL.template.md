# DATA MODEL: <Project / Feature Title>

- **Slug:** `<slug>`
- **Database Engine / ORM:** `<e.g., PostgreSQL + Drizzle | SQLite | N/A (Stateless)>`
- **Phase 2 User Interview Confirmed:** `YES`
- **Deletion & Audit Policy:** `<Soft-Delete (deleted_at) | Hard-Delete (CASCADE/RESTRICT)>`
- **Connection Pooling Strategy:** `<e.g., Supavisor / PgBouncer transaction mode | N/A>`
- **Migration Strategy:** `<e.g., Expand-safe versioned SQL migrations from Day 1>`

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
        timestamptz updated_at
    }
```

## 2. Entities, Constraints & Access-Pattern Indexes
### `items`
- **Primary Access Patterns:** `<e.g., List items by user_id and status ordered by created_at DESC>`
- **Key Columns & Constraints:** `id (PK)`, `user_id (FK -> users.id ON DELETE CASCADE NOT NULL)`, `status (CHECK in valid states)`
- **Composite Indexes (Equality First, Sort Last):** `idx_items_user_status_created (user_id, status, created_at DESC)`

## 3. Data Security, RLS & Migration Safety
- **Ownership / Isolation Rule:** `<e.g., Postgres RLS auth.uid() = user_id + explicit app-level user_id scoping>`
- **Sensitive Data Handling:** `<e.g., Zero raw payment cards or secrets stored; PII minimized>`
- **Backup / Expand-Safe Migration Rule:** `<e.g., Additive Expand-only migrations for brownfield; tested up/down locally>`
