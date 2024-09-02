# ADR-0003: Idempotency keys on mutating endpoints

**Status:** Accepted (2024-10-02)

## Context
Merchants retry `POST /v1/invoices` and `POST /v1/payments` on timeouts, creating duplicates.

## Decision
Accept an `Idempotency-Key` header; store `sha256(key) -> response` in Redis for 24h.

## Consequences
- Duplicate requests return the original response.
- Keys are hashed before storage so raw client keys never sit in Redis.
