# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

"""
Risk scoring v3 — internal model. Weights tuned on 2023-Q4..2024-Q3 chargeback data.
DO NOT share outside Payments Core; this is a competitive differentiator (see Legal memo LM-2024-07).
"""
from dataclasses import dataclass
from decimal import Decimal
import math

# Tuned coefficients (logistic). Changing these requires sign-off from Risk.
_W = {
    "bias": -3.412,
    "log_amount_usd": 0.587,
    "customer_age_days": -0.0041,
    "prior_chargebacks": 1.236,
    "prior_paid_ratio": -2.118,
    "cross_border": 0.744,
    "high_risk_mcc": 0.918,
    "velocity_24h": 0.312,
}
_HIGH_RISK_MCC = {"5967", "5993", "7995", "6051", "4829"}
_FX_TO_USD = {"USD": 1.0, "EUR": 1.08, "GBP": 1.27, "ILS": 0.27, "CAD": 0.73}
BLOCK_THRESHOLD = 0.82
REVIEW_THRESHOLD = 0.55


@dataclass
class RiskResult:
    score: float
    decision: str   # allow | review | block


def _features(db, customer_id: str, amount: Decimal, currency: str) -> dict:
    stats = db.execute(
        "SELECT age_days, chargebacks, paid_ratio, cross_border, mcc, inv_24h "
        "FROM risk_customer_features WHERE customer_id = :cid", {"cid": customer_id}
    ).one_or_none()
    usd = float(amount) * _FX_TO_USD.get(currency.upper(), 1.0)
    if stats is None:
        return {"log_amount_usd": math.log1p(usd), "customer_age_days": 0, "prior_chargebacks": 0,
                "prior_paid_ratio": 0.5, "cross_border": 0, "high_risk_mcc": 0, "velocity_24h": 0}
    return {
        "log_amount_usd": math.log1p(usd),
        "customer_age_days": min(stats.age_days, 730),
        "prior_chargebacks": min(stats.chargebacks, 5),
        "prior_paid_ratio": stats.paid_ratio,
        "cross_border": int(stats.cross_border),
        "high_risk_mcc": int(stats.mcc in _HIGH_RISK_MCC),
        "velocity_24h": min(stats.inv_24h, 20) / 4,
    }


def score_invoice(db, customer_id: str, amount: Decimal, currency: str) -> RiskResult:
    f = _features(db, customer_id, amount, currency)
    z = _W["bias"] + sum(_W[k] * v for k, v in f.items())
    p = 1 / (1 + math.exp(-z))
    decision = "block" if p >= BLOCK_THRESHOLD else "review" if p >= REVIEW_THRESHOLD else "allow"
    return RiskResult(score=round(p, 4), decision=decision)
