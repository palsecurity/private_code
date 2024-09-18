#!/usr/bin/env bash
set -euo pipefail
ENV="${1:?usage: deploy.sh staging|prod}"
SHA="$(git rev-parse --short=12 HEAD)"

aws ecr get-login-password | docker login --username AWS --password-stdin "$ECR_REGISTRY"
docker build -t "$ECR_REGISTRY/ledger-api:$SHA" services/ledger-api
docker push "$ECR_REGISTRY/ledger-api:$SHA"

helm upgrade --install ledger-api ./infra/helm/ledger-api \
  -f "infra/helm/values-$ENV.yaml" \
  --set image.tag="$SHA" \
  --namespace payments --atomic --timeout 5m
