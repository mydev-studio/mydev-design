# ARCHITECTURE: <Project / Feature Title>

- **Slug:** `<slug>`
- **Upstream Plan:** `docs/01-plan/<slug>/HANDOFF.md`
- **Architecture Style:** `Modular Monolith | Single-Binary CLI | Brownfield Extension`
- **Phase 1 User Interview Confirmed:** `YES`
- **Complexity Critic Verdict:** `PRAGMATIC | OVER-ENGINEERED | SECURITY-GAP`

---

## 1. System Overview, Tech Stack & Trust Boundaries (C4 Lite)
- **Runtime & Framework:** `<e.g., Next.js (App Router) + TypeScript / Go + Chi / FastAPI>`
- **Database & Storage:** `<e.g., PostgreSQL + Drizzle / SQLite / N/A>`
- **Auth & Payments (Managed):** `<e.g., Supabase Auth, Stripe Checkout / N/A>`
- **Hosting / Deployment Target:** `<e.g., Vercel / Railway / Fly.io / PyPI>`

```mermaid
flowchart LR
    subgraph Untrusted["Untrusted Public Boundary"]
        User["Primary Persona (Browser/Client)"]
        Webhook["External Webhook Caller"]
    end
    subgraph TrustedApp["Application Trust Boundary"]
        App["Modular Monolith App"]
    end
    subgraph DataBoundary["Data Trust Boundary"]
        DB[("Primary Database")]
    end
    User -->|HTTPS + Auth| App
    Webhook -->|HTTPS + HMAC| App
    App -->|Parameterized / Pooled| DB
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
- **Decision:** `<User-confirmed choice>`
- **Rejected Alternative:** `<What we deliberately said NO to, e.g., Microservices / NoSQL>`
- **Consequence / Revisit Trigger:** `<Trade-off and exact condition that would justify changing later>`

## 4. STRIDE Threat Model Lite (Solo V1 Security Baseline)
| Threat ID | STRIDE Category | Attack Surface | V1 Control / Mitigation |
| :--- | :--- | :--- | :--- |
| `TM-01` | **Spoofing** | Authentication & Session | `<e.g., Managed provider + HTTP-only cookies + auth middleware on all private routes>` |
| `TM-02` | **Tampering** | Input & Webhook Payloads | `<e.g., Strict Zod/Pydantic validation + parameterized queries + webhook HMAC check>` |
| `TM-03` | **Repudiation** | Critical State Mutations | `<e.g., Immutable audit timestamps + structured server logging without secret leakage>` |
| `TM-04` | **Info Disclosure** | Errors, Secrets & PII | `<e.g., Env-only secrets, standard safe error envelope, TLS/HTTPS, minimal PII>` |
| `TM-05` | **Denial of Service** | Public / Expensive Endpoints | `<e.g., Body size caps, pagination hard limit <= 100, basic auth/API rate limiting>` |
| `TM-06` | **Elevation of Privilege** | Authorization / IDOR | `<e.g., Enforce user_id ownership check on every read/write query + Postgres RLS>` |
