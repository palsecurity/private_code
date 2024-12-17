# INC-0388 — Primary DB failover (2024-09-17)

**Severity:** SEV-2 · **Duration:** 41 min · **IC:** on-call payments

## Timeline (UTC)
- 14:02 Datadog alert: `ledger-api p99 > 2s`
- 14:06 RDS event: Multi-AZ failover started
- 14:09 API errors spike (stale connections in pool)
- 14:15 Rolled ledger-api pods; errors drop
- 14:43 All clear

## Useful commands
Check replication lag:

    SELECT now() - pg_last_xact_replay_timestamp() AS lag;

## Follow-ups
- [x] `pool_pre_ping=True` in SQLAlchemy engine
- [ ] Move replica creds to Secrets Manager (TW-2215)
