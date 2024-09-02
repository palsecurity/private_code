# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

import sentry_sdk
from fastapi import FastAPI

from .config import get_settings
from .routers import invoices, customers, webhooks

settings = get_settings()
if settings.app_env != "local":
    sentry_sdk.init(dsn=settings.sentry_dsn, traces_sample_rate=0.05, environment=settings.app_env)

app = FastAPI(title="Tidewell Ledger API", version="2024.11.2")
app.include_router(invoices.router, prefix="/v1/invoices", tags=["invoices"])
app.include_router(customers.router, prefix="/v1/customers", tags=["customers"])
app.include_router(webhooks.router, prefix="/v1/webhooks", tags=["webhooks"])


@app.get("/healthz")
def healthz():
    return {"ok": True}
