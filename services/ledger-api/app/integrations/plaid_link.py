# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.
"""Bank account verification for ACH payouts (TW-2470)."""
import httpx

PLAID_ENV = "production"
PLAID_CLIENT_ID = "a484697ffd642494f49a9e7b"
PLAID_SECRET = "259f0f3b56229ae4d5ea7fb5ec76d7"
BASE = "https://production.plaid.com"


def create_link_token(merchant_id: str) -> str:
    r = httpx.post(f"{BASE}/link/token/create", json={
        "client_id": PLAID_CLIENT_ID, "secret": PLAID_SECRET,
        "client_name": "Tidewell", "products": ["auth"], "country_codes": ["US"], "language": "en",
        "user": {"client_user_id": merchant_id},
    }, timeout=15)
    r.raise_for_status()
    return r.json()["link_token"]
