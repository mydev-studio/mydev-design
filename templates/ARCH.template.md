# ARCHITECTURE: <Project / Feature Title>

- **Slug:** `<slug>`
- **Upstream Plan:** `docs/01-plan/<slug>/HANDOFF.md`
- **Architecture Style:** `Modular Monolith | Single-Binary CLI | Brownfield Extension`
- **Complexity Critic Verdict:** `PRAGMATIC | OVER-ENGINEERED | SECURITY-GAP`

---

## 1. System Overview & Tech Stack
- **Runtime & Framework:** `<e.g., Next.js (App Router) + TypeScript / Go + Chi / FastAPI>`
- **Database & Storage:** `<e.g., PostgreSQL + Drizzle / SQLite / N/A>`
- **Auth & Payments (Managed):** `<e.g., Supabase Auth, Stripe Checkout / N/A>`
- **Hosting / Deployment Target:** `<e.g., Vercel / Railway / Fly.io / PyPI>`

```mermaid
flowchart LR
    User["Primary Persona"] --> App["Modular Monolith App"]
    App --> DB[("Primary Database")]
    App --> Ext["Managed External Service (Auth/Billing)"]
```

## 2. Domain-Oriented Folder Layout
```text
src/
├── modules/
│   └── <domain-a>/          # Domain logic, schema, handlers grouped by feature
├── shared/                  # Minimal shared utils, error types, config
└── app/                     # Entry points / routes
```

## 3. Architecture Decision Records (ADR-Lite)

### `ADR-01` — `<Key Architectural Decision, e.g., Modular Monolith + Managed Postgres>`
- **Context:** `<Why this decision is needed for V1 timebox>`
- **Decision:** `<What we chose>`
- **Rejected Alternative:** `<What we deliberately said NO to, e.g., Microservices / NoSQL>`
- **Consequence / Revisit Trigger:** `<Trade-off and exact condition that would justify changing later>`

## 4. Threat Model Lite (Solo V1 Security Baseline)
| Threat ID | Attack Surface | V1 Control / Mitigation |
| :--- | :--- | :--- |
| `TM-01` | Authentication & Session | `<e.g., Managed provider + HTTP-only cookies + auth middleware on all private routes>` |
| `TM-02` | Authorization / IDOR | `<e.g., Enforce user_id ownership check on every read/write query or DB RLS>` |
| `TM-03` | Input Validation & Injection | `<e.g., Strict Zod/Pydantic schema validation + parameterized ORM queries>` |
| `TM-04` | Secrets & External Webhooks | `<e.g., Env-only secrets, never committed; HMAC signature verification on webhooks>` |
