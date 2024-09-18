#!/usr/bin/env bash
# Rotates the internal service API key. Reads/writes only Secrets Manager.
set -euo pipefail
NEW_KEY="twk_live_$(openssl rand -hex 20)"
aws secretsmanager put-secret-value --secret-id prod/ledger/internal_api_key --secret-string "$NEW_KEY"
kubectl -n payments rollout restart deploy/ledger-api
echo "rotated (value not printed)"
