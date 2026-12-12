---
name: api-contract-first
description: >-
  Defines explicit, client-driven interface contracts (REST JSON, tRPC, CLI
  commands, or library APIs) with standard error envelopes, input validation
  rules, auth requirements, and F-xx/AC-xx traceability at
  docs/02-design/<slug>/CONTRACTS.md.
---

# API & Interface Contract-First (`CONTRACTS.md`)

Lock interface boundaries before coding so frontend, backend, CLI, and automated tests never guess payload shapes or error formats.

## Required Inputs
- `docs/01-plan/<slug>/SPEC.md` (`F-xx`, `AC-xx`, `EC-xx`)
- `docs/02-design/<slug>/ARCH.md` & `DATA_MODEL.md`
- Template: `templates/CONTRACTS.template.md`

## Authoring Rules
1. **One Standard Error Envelope:** Define a single predictable error structure (`code`, `message`, optional `details`) used across every endpoint or command.
2. **Contract IDs (`C-01`, `C-02`, ...):**
   - Every core user action in `SPEC.md` maps to an explicit contract `C-xx` referencing its `F-xx` and `AC-xx` IDs.
   - Specify: method/route (or CLI flags/args), auth requirement (`Required | Public | Webhook HMAC`), concrete realistic request example, success response + status code, and explicit error cases (`400`, `401`, `403`, `404`, `409`, `429`).
3. **Solo Cheat Code (Shared Types):** When using a unified TypeScript/Python stack, specify schema-first validation (e.g., Zod / Pydantic / tRPC) as the single runtime + static contract instead of hand-maintaining verbose duplicate YAML specs.
4. **External Webhooks & Idempotency:** If integrating Stripe, Midtrans, Lemon Squeezy, or external webhooks, explicitly define signature verification and idempotency keys (`event_id` deduplication) so retries never corrupt state.

## Output
Save to `<workspace-root>/docs/02-design/<slug>/CONTRACTS.md`.
