# Architecture

```
 merchants ──► dashboard (React) ──► ledger-api (FastAPI) ──► Postgres 16 (RDS)
                                          │        └──────► Redis (idempotency, rate limits)
                                          ▼
                                    RabbitMQ / SQS ──► billing-worker (Go) ──► processors
```

* All services run in EKS (`payments` namespace), 3 AZs.
* Secrets: AWS Secrets Manager → External Secrets Operator → k8s Secrets.
* Observability: Datadog APM + logs; Sentry for exceptions.
* Internal DNS lives under `*.tidewell.internal`; VPC CIDR is `10.42.0.0/16`.

See `docs/adr/` for decisions.
