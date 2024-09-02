# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

import hmac, hashlib, time
from fastapi import APIRouter, Request, HTTPException

from ..config import get_settings

router = APIRouter()
TOLERANCE_SECONDS = 300


def _verify(payload: bytes, header: str, secret: str) -> bool:
    parts = dict(p.split("=", 1) for p in header.split(","))
    ts, sig = int(parts["t"]), parts["v1"]
    if abs(time.time() - ts) > TOLERANCE_SECONDS:
        return False
    expected = hmac.new(secret.encode(), f"{ts}.".encode() + payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, sig)


@router.post("/stripe")
async def stripe_webhook(request: Request):
    payload = await request.body()
    if not _verify(payload, request.headers.get("stripe-signature", ""), get_settings().stripe_webhook_secret):
        raise HTTPException(400, "bad signature")
    return {"received": True}
