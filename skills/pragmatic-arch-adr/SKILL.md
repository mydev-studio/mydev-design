---
name: pragmatic-arch-adr
description: >-
  Interactive Phase 1 architecture skill: interviews the solo developer before
  locking tech stack, managed services, Pragmatic Monolith / C4-Lite Mermaid
  diagrams with Trust Boundaries, concise ADR-Lite decision logs (ADR-01..),
  and STRIDE Threat Model controls (TM-01..) at docs/02-design/<slug>/ARCH.md.
---

# Pragmatic Architecture, ADR-Lite & STRIDE Threat Model (`ARCH.md`)

Design the simplest, most maintainable architecture that safely satisfies `PRD.md`, `SPEC.md`, and `RISKS.md` inside a solo developer's timebox — **always co-designed with the user, never silently assumed**.

## De-Conflict Check (`notes/00-tool-scan.md`)
- If an external security/threat-modeling plugin (e.g., `threat-modeling-toolkit`) is installed, reuse its STRIDE evaluation checklist rather than emitting duplicate templates. Otherwise apply the built-in Solo STRIDE matrix below.

## Mandatory Pre-Write Interview (Via `ask_question`)
Before drafting `ARCH.md`, present 2–3 concrete options with trade-offs and confirm (even if hinted in Stage 1):
1. **Runtime, Framework & Hosting Target:** Confirm exact stack aligned to the solo developer's fluency and monthly budget cap.
2. **Database & Managed Services:** Confirm DB engine (Postgres/SQLite/Stateless), Auth provider, Billing/Email/Storage providers.
3. **Codebase Structure:** Confirm **Modular Monolith by Domain** (`src/modules/<domain>/`) or exact **Brownfield** existing conventions.
4. **Trust Boundaries & Sensitive Assets:** Confirm which actors cross trust boundaries (public browser, authenticated user, third-party webhooks, admin/cron) and what sensitive data exists (PII, tokens, billing state).

## Authoring Rules (`templates/ARCH.template.md`)
1. **C4 Context/Container Lite + Trust Boundaries (Mermaid):** Draw clear trust boundaries separating untrusted public clients, the monolith app, primary database, and external services.
2. **Domain-Oriented Folder Layout:** Concrete directory layout that Phase 4 `TASKS.md` will anchor file paths against.
3. **ADR-Lite (`ADR-01..`):** Record 1–4 locked user-confirmed decisions (10–15 lines each: *Context, Decision, Rejected Alternative, Consequence / Revisit Trigger*).
4. **STRIDE Threat Model Lite (`TM-01..TM-06`):** Cover all 6 STRIDE categories pragmatically for V1:
   - `TM-01` **Spoofing** (Authentication, session cookies/JWT, MFA/magic link)
   - `TM-02` **Tampering** (Strict Zod/Pydantic validation, parameterized queries, HMAC webhook verification)
   - `TM-03` **Repudiation** (Audit timestamps, critical action logging without leaking secrets)
   - `TM-04` **Information Disclosure** (Least-privilege error messages, HTTPS/TLS, env-only secrets, PII minimization)
   - `TM-05` **Denial of Service** (Request body limits, basic rate limiting on auth/expensive endpoints, query pagination caps)
   - `TM-06` **Elevation of Privilege** (Authorization ownership checks / DB RLS on every private read/write — IDOR defense)

## Phase Lock Confirmation
Present a concise summary of stack, ADRs, and STRIDE controls to the user via `ask_question` and obtain `Approve` before writing/advancing to Phase 2.

## Output
Save to `<workspace-root>/docs/02-design/<slug>/ARCH.md`.
