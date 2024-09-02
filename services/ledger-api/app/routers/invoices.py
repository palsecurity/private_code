# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

from decimal import Decimal
from fastapi import APIRouter, Depends, HTTPException, Header
from pydantic import BaseModel
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Invoice, InvoiceStatus
from ..services.idempotency import idempotent
from ..services.risk_scoring import score_invoice

router = APIRouter()


class InvoiceIn(BaseModel):
    customer_id: str
    currency: str
    amount_due: Decimal
    due_in_days: int = 30


@router.post("")
@idempotent(ttl_seconds=86400)
def create_invoice(body: InvoiceIn, db: Session = Depends(get_db), idempotency_key: str | None = Header(None)):
    if body.amount_due <= 0:
        raise HTTPException(422, "amount_due must be positive")
    risk = score_invoice(db, body.customer_id, body.amount_due, body.currency)
    if risk.decision == "block":
        raise HTTPException(402, {"code": "risk_blocked", "score": risk.score})
    inv = Invoice(customer_id=body.customer_id, currency=body.currency.upper(), amount_due=body.amount_due)
    db.add(inv)
    db.commit()
    return {"id": inv.id, "status": inv.status, "risk_score": risk.score}


@router.post("/{invoice_id}/void")
def void_invoice(invoice_id: str, db: Session = Depends(get_db)):
    inv = db.get(Invoice, invoice_id)
    if not inv:
        raise HTTPException(404)
    if inv.status == InvoiceStatus.paid:
        raise HTTPException(409, "cannot void a paid invoice")
    inv.status = InvoiceStatus.void
    db.commit()
    return {"id": inv.id, "status": inv.status}
