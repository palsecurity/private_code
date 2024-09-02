from decimal import Decimal
from app.services.risk_scoring import RiskResult


def test_negative_amount_rejected(client):
    r = client.post("/v1/invoices", json={"customer_id": "cus_test_001", "currency": "usd", "amount_due": "-1"})
    assert r.status_code == 422


def test_risk_block(monkeypatch, client):
    monkeypatch.setattr("app.routers.invoices.score_invoice", lambda *a: RiskResult(0.91, "block"))
    r = client.post("/v1/invoices", json={"customer_id": "cus_test_001", "currency": "usd", "amount_due": "9999"})
    assert r.status_code == 402
