# Changelog

## 2024.12.2
- Plaid bank verification for ACH payouts
- November chargeback export for Risk
- Remove raw support ticket dump (moved to Zendesk)

## 2024.11.2
- ledger-api: idempotency keys on `POST /v1/payments` (ADR-0003)
- billing-worker: tolerate partial captures during reconciliation
- dashboard: CSV export for invoice list

## 2024.11.1
- Risk scoring v3 weights (see `services/ledger-api/app/services/risk_scoring.py`)
- Upgrade to Postgres 16

## 2024.10.3
- Dunning: 3 → 4 retry steps, add SMS step via Twilio
