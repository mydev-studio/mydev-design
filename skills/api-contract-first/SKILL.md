---
name: api-contract-first
description: >-
  Interactive Phase 2 interface contract skill bound to ARCH.md and
  DATA_MODEL.md. Interviews the user on contract style, pagination, and error
  handling before locking REST/tRPC/CLI contracts (C-01..), standard error
  envelopes, boundary validation, rate-limit, and webhook idempotency at
  docs/02-design/<slug>/CONTRACTS.md.
---

# API & Interface Contract-First (`CONTRACTS.md`)

Lock interface boundaries before UI design or coding so frontend, backend, CLI, and automated tests share one unambiguous contract aligned with `ARCH.md` and `DATA_MODEL.md`.

## Mandatory Pre-Write Interview (Via `ask_question`)
Before drafting `CONTRACTS.md`, confirm with the user:
1. **Contract Style (Consistent with `ARCH.md`):** REST JSON (`/api/v1/...`), End-to-End Typed RPC (`tRPC` / Next.js Server Actions), CLI Commands/Flags, or Library API.
2. **Pagination & Filtering Standard:** Cursor-based pagination *(Recommended for live lists)* vs Offset pagination + hard max page size cap (e.g., `limit <= 100` for STRIDE DoS `TM-05`).
3. **External Webhooks & Idempotency:** Confirm all third-party callbacks (Stripe/Midtrans/Lemon Squeezy/GitHub) requiring HMAC verification & `event_id` deduplication.

## Production Contract Standards
1. **Single Standard Error Envelope:** One predictable shape across every endpoint/command (aligned to RFC 9457 / structured JSON `{ error: { code, message, details } }`) — never leak raw stack traces or SQL errors (`TM-04`).
2. **Contract IDs (`C-01`, `C-02`, ...):**
   - Map every core `F-xx` / `AC-xx` action, `DOMAIN.md` rule (`BR-xx`, RBAC), and `PROCESS_FLOWS.md` interaction (`PF-xx`, `SEQ-xx`) to an explicit contract `C-xx`.
   - Specify: HTTP method + route (or CLI subcommand + flags), Auth & Ownership rule (`TM-01`/`TM-06`), realistic domain Request JSON, Success Response + exact HTTP/exit code, Pagination/Limit cap, and concrete Error Cases (`400`, `401`, `403`, `404`, `409`, `429`).
3. **Schema-First Boundary Validation:** Declare exact runtime validation layer (`Zod` / `Pydantic` / `valibot`) enforcing types, string lengths, and numeric bounds at every entry boundary (`TM-02`).
4. **Idempotency & Safe Retries:** State idempotency key strategy (`Idempotency-Key` header or `event_id` unique DB constraint) for payment, creation, and webhook endpoints.

## Phase 2 Lock Confirmation
After `complexity-critic` audits `ARCH.md` + `DATA_MODEL.md` + `CONTRACTS.md`, present the summary AND any critic recommendations to the user via `ask_question` before advancing to Phase 3.

## Output
Save to `<workspace-root>/docs/02-design/<slug>/CONTRACTS.md`.
