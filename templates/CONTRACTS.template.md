# INTERFACE CONTRACTS: <Project / Feature Title>

- **Slug:** `<slug>`
- **Contract Style:** `<REST JSON | tRPC | CLI Commands | Library API>`
- **Validation Layer:** `<e.g., Zod | Pydantic | JSON Schema>`

---

## 1. Standard Response & Error Envelope
All endpoints/commands return a predictable shape so clients never guess error formats:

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
- **Auth:** `<Required (Session/Bearer) | Public | Webhook HMAC>`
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

## 3. External Integration Contracts (Webhooks / Third-Party APIs)
- `<Service name, expected payload, signature verification, retry/idempotency key, or "None">`
