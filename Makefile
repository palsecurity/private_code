.PHONY: up down migrate dev lint test

up:
	docker compose up -d postgres redis rabbitmq

down:
	docker compose down

migrate:
	cd services/ledger-api && alembic upgrade head

dev:
	(cd services/ledger-api && uvicorn app.main:app --reload --port 8080) & \
	(cd web/dashboard && npm run dev)

lint:
	cd services/ledger-api && ruff check . && mypy app
	cd services/billing-worker && go vet ./...
	cd web/dashboard && npm run lint

test:
	cd services/ledger-api && pytest -q
	cd services/billing-worker && go test ./...
