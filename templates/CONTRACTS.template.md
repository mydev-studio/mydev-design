# INTERFACE CONTRACTS: <Project / Feature Title>

- **Slug:** `<slug>`
- **Contract Style:** `<REST JSON | tRPC | CLI Commands | Library API>`
- **Phase 2 User Interview Confirmed:** `YES`
- **Validation Layer:** `<e.g., Zod | Pydantic | JSON Schema>`
- **Pagination & Limit Policy:** `<e.g., Cursor pagination, hard cap limit <= 100>`

---

## 1. Standard Response & Error Envelope
All endpoints/commands return one predictable error shape (zero raw stack traces or SQL errors):

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable actionable message",
    "details": { "field": "amount", "reason": "Must be greater than 0" }
  }
}
```

## 2. Endpoint / Command Contracts

### `C-01` — `<Method & Route / Command, e.g., POST /api/v1/items>`
- **Traces To:** `F-01`, `AC-01`
- **Auth & Ownership:** `<Required (Session/Bearer, TM-01/TM-06) | Public | Webhook HMAC>`
- **Idempotency / Rate Limit:** `<e.g., Idempotency-Key header / 60 req/min>`
- **Request Input:**
  ```json
  { "title": "Quarterly Invoice #104", "amount": 1250000 }
  ```
- **Success Response (`201 Created`):**
  ```json
  { "id": "itm_01", "title": "Quarterly Invoice #104", "status": "unpaid" }
  ```
- **Error Cases:**
  - `400 VALIDATION_ERROR`: Missing or invalid input fields
  - `401 UNAUTHORIZED`: Missing or expired session
  - `403 FORBIDDEN`: Accessing resource owned by another user
  - `429 RATE_LIMITED`: Exceeded endpoint rate limit

## 3. External Integration Contracts (Webhooks / Third-Party APIs)
- `<Service name, expected payload, HMAC signature verification, event_id idempotency key, or "None">`
