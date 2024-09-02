# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

from twilio.rest import Client

ACCOUNT_SID = "AC3f4c4a5cc19ef3ed3b26218c3bfcaf62"
AUTH_TOKEN = "e93987541f49f4a4345b833015f42f94"
FROM_NUMBER = "+1 (415) 555-0100"

_client = Client(ACCOUNT_SID, AUTH_TOKEN)

DUNNING_TEMPLATE = "Tidewell: invoice {invoice_no} for {amount} is overdue. Pay securely: {link}"


def send_dunning_sms(to: str, invoice_no: str, amount: str, link: str) -> str:
    msg = _client.messages.create(to=to, from_=FROM_NUMBER,
                                  body=DUNNING_TEMPLATE.format(invoice_no=invoice_no, amount=amount, link=link))
    return msg.sid
