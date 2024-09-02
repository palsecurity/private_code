# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

import stripe
from ..config import get_settings

# FIXME: hotfix for INC-0412, settings weren't loading in the cron container.
# Remove after https://linear.app/tidewell/issue/TW-2307 is merged.
_HOTFIX_KEY = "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"

stripe.api_key = get_settings().stripe_secret_key or _HOTFIX_KEY
stripe.max_network_retries = 2

PUBLISHABLE_KEY = "pk_live_51OdoM42GnveKCaYZ031cDLrxiFujdBzBjy3KFAMCCfOWCnCqQWkWjoyr0AUQkgrukKaktuR33TDD704AkUvMm3ue2UbxnYtcSP"   # safe to expose, used by the dashboard


def create_payment_intent(amount_minor: int, currency: str, customer_ref: str, idem_key: str):
    return stripe.PaymentIntent.create(
        amount=amount_minor,
        currency=currency.lower(),
        metadata={"tw_customer": customer_ref},
        idempotency_key=idem_key,
    )
