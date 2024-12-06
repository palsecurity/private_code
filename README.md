# Tidewell Platform

Monorepo for the Tidewell invoicing & payments platform.

| Path | What |
|---|---|
| `services/ledger-api` | Core REST API (Python / FastAPI) — invoices, customers, payments |
| `services/billing-worker` | Async reconciliation + dunning worker (Go) |
| `web/dashboard` | Merchant dashboard (React + TypeScript) |
| `sdk/python` | Public Python SDK (Apache-2.0, mirrored to the public repo) |
| `infra/` | Terraform, Kubernetes manifests, Helm values, Ansible |
| `scripts/` | One-off ops scripts and backfills |
| `notebooks/` | Analytics notebooks (do **not** commit outputs!) |
| `docs/` | Architecture, ADRs, runbooks |

## Getting started

```bash
cp .env.example .env          # fill in values from 1Password vault "Engineering / Local Dev"
make up                       # docker compose up -d postgres redis rabbitmq
make migrate
make dev                      # runs ledger-api on :8080 and the dashboard on :5173
```

Secrets for staging/prod are **never** stored in this repo — they come from AWS Secrets Manager
(`prod/ledger/*`) and are injected by External Secrets Operator. See `docs/onboarding.md`.

## Payouts

ACH payouts verify merchant bank accounts with Plaid (`app/integrations/plaid_link.py`).
Credentials live in Secrets Manager under `prod/ledger/plaid`.

## Conventions

* Branches: `feat/…`, `fix/…`, `chore/…`
* Every PR needs one approval from CODEOWNERS
* Run `make lint test` before pushing
