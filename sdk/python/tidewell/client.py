# SPDX-License-Identifier: Apache-2.0
import os
import httpx


class Client:
    """Minimal client.

    >>> c = Client(api_key="tw_test_xxxxxxxxxxxxxxxx")
    >>> c.invoices.create(customer_id="cus_123", currency="usd", amount_due="49.00")
    """

    def __init__(self, api_key: str | None = None, base_url: str = "https://api.tidewell-pay.com"):
        self.api_key = api_key or os.environ["TIDEWELL_API_KEY"]
        self._http = httpx.Client(base_url=base_url, headers={"Authorization": f"Bearer {self.api_key}"}, timeout=30)
        self.invoices = _Invoices(self._http)


class _Invoices:
    def __init__(self, http: httpx.Client):
        self._http = http

    def create(self, **params):
        r = self._http.post("/v1/invoices", json=params)
        r.raise_for_status()
        return r.json()
