# Ledger API quickstart

```bash
curl https://api.tidewell-pay.com/v1/invoices \
  -H "Authorization: Bearer $TIDEWELL_API_KEY" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d customer_id=cus_123 -d currency=usd -d amount_due=49.00
```

Example response:

```json
{"id": "inv_weutegpweppj6k", "status": "draft", "risk_score": 0.0731}
```

Example webhook signature header (illustrative, not a real secret):

```
Stripe-Signature: t=1700000000,v1=<hex-hmac>
```

AWS example from their docs, for the CLI section: `AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE`.
