# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

import os
import httpx

SENDGRID_URL = "https://api.sendgrid.com/v3/mail/send"


def send(to: str, subject: str, html: str) -> None:
    key = os.environ["SENDGRID_API_KEY"]   # injected from Secrets Manager
    httpx.post(SENDGRID_URL, headers={"Authorization": f"Bearer {key}"}, json={
        "personalizations": [{"to": [{"email": to}]}],
        "from": {"email": "billing@tidewell-pay.com", "name": "Tidewell Billing"},
        "subject": subject,
        "content": [{"type": "text/html", "value": html}],
    }, timeout=10).raise_for_status()
