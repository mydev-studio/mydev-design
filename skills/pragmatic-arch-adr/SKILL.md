---
name: pragmatic-arch-adr
description: >-
  Designs solo-friendly Pragmatic Monolith architecture, domain-oriented folder
  layout, Mermaid system diagrams, concise ADR-Lite decision logs (ADR-01..),
  and Threat Model Lite security controls at docs/02-design/<slug>/ARCH.md.
---

# Pragmatic Architecture, ADR-Lite & Threat Model (`ARCH.md`)

Design the simplest architecture that safely satisfies `PRD.md`, `SPEC.md`, and `RISKS.md` inside a solo developer's timebox. Overengineering is treated as a defect.

## Required Inputs
- `docs/01-plan/<slug>/PRD.md`, `SPEC.md`, `RISKS.md`, `HANDOFF.md`
- `notes/00-tool-scan.md`
- Template: `templates/ARCH.template.md`

## Core Design Principles
1. **Pragmatic / Modular Monolith Default:**
   - One deployable codebase organized by **feature/domain** (`src/modules/<domain>/`), NOT sprawling global technical folders or distributed microservices.
   - Prefer a **boring, unified stack** (e.g., TypeScript fullstack, Python/FastAPI, Go, Rails, Laravel) and managed services for auth/billing/hosting.
2. **Brownfield Respect:** On brownfield repos, conform strictly to existing conventions and folder layout unless an explicit `ADR-xx` justifies an incremental seam.
3. **ADR-Lite (`ADR-01..`):**
   - Record 1–4 high-impact decisions (stack choice, monolith vs service, DB engine, auth/billing provider) in **10–15 lines each**: *Context, Decision, Rejected Alternative, Consequence / Revisit Trigger*.
4. **Threat Model Lite (`TM-01..`):**
   - Before coding, define concrete V1 security controls covering:
     - `TM-01`: Authentication & session lifecycle
     - `TM-02`: Authorization & IDOR prevention (ownership checks / RLS)
     - `TM-03`: Input validation & injection defense (Zod/Pydantic/parameterized queries)
     - `TM-04`: Secrets management & webhook signature/idempotency verification
5. **Respect Out-of-Scope:** Never introduce caching clusters, message brokers, multi-tenant RBAC, or plugin architectures not required by V1 `PRD.md`.

## Output
Save to `<workspace-root>/docs/02-design/<slug>/ARCH.md`.
