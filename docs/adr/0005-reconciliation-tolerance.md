# ADR-0005: Reconciliation FX tolerance

**Status:** Accepted (2024-08-20)

Processor settlements in non-USD currencies differ from ledger amounts by small FX rounding.
We mark an invoice paid when `|remaining - (amount + fee)| <= 1.5% of remaining`.
Finance reviewed against 6 months of settlement data: 99.2% auto-match, 0 false positives above $500.
