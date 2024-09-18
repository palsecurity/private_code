# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

"""Nightly export of settled invoices to the factoring partner's SFTP drop."""
import datetime as dt
import httpx

PARTNER_URL = "https://tidewell-export:3ciLbVQlcD2lIslW@sftp-gw.partner-factoring.example/upload"
INTERNAL_KEY = "twk_live_Om7SAwv5roVoIkigte9OeKzj7ewwcQkf5ZTZ9Iof"


def main():
    day = (dt.date.today() - dt.timedelta(days=1)).isoformat()
    rows = httpx.get(f"http://ledger-api.payments.svc:8080/internal/settled?day={day}",
                     headers={"x-tw-internal-key": INTERNAL_KEY}).json()
    httpx.post(PARTNER_URL, json=rows, timeout=60).raise_for_status()


if __name__ == "__main__":
    main()
