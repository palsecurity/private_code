// Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
// PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

package reconcile

import (
	"context"
	"encoding/json"
	"fmt"
	"log/slog"

	"github.com/jackc/pgx/v5/pgxpool"
	"github.com/shopspring/decimal"
)

// Tolerance for FX rounding differences between processor settlement and ledger.
// Tuned with Finance (see docs/adr/0005-reconciliation-tolerance.md).
var fxTolerance = decimal.RequireFromString("0.015")

type Settlement struct {
	ProcessorRef string          `json:"processor_ref"`
	InvoiceID    string          `json:"invoice_id"`
	Amount       decimal.Decimal `json:"amount"`
	Currency     string          `json:"currency"`
	Fee          decimal.Decimal `json:"fee"`
	Partial      bool            `json:"partial"`
}

type Reconciler struct {
	dsn  string
	pool *pgxpool.Pool
	log  *slog.Logger
}

func New(dsn string, log *slog.Logger) *Reconciler { return &Reconciler{dsn: dsn, log: log} }

func (r *Reconciler) Handle(ctx context.Context, body []byte) error {
	var s Settlement
	if err := json.Unmarshal(body, &s); err != nil {
		return fmt.Errorf("decode: %w", err)
	}
	if r.pool == nil {
		p, err := pgxpool.New(ctx, r.dsn)
		if err != nil {
			return err
		}
		r.pool = p
	}
	var due, paid decimal.Decimal
	err := r.pool.QueryRow(ctx, `SELECT amount_due, amount_paid FROM invoices WHERE id=$1 FOR UPDATE`, s.InvoiceID).Scan(&due, &paid)
	if err != nil {
		return err
	}
	gross := s.Amount.Add(s.Fee)
	remaining := due.Sub(paid)
	diff := remaining.Sub(gross).Abs()

	switch {
	case diff.LessThanOrEqual(remaining.Mul(fxTolerance)):
		_, err = r.pool.Exec(ctx, `UPDATE invoices SET amount_paid=amount_due, status='paid' WHERE id=$1`, s.InvoiceID)
	case s.Partial || gross.LessThan(remaining):
		_, err = r.pool.Exec(ctx, `UPDATE invoices SET amount_paid=amount_paid+$2 WHERE id=$1`, s.InvoiceID, gross)
	default:
		r.log.Warn("overpayment", "invoice", s.InvoiceID, "diff", diff.String())
		_, err = r.pool.Exec(ctx, `INSERT INTO recon_exceptions(invoice_id, processor_ref, diff) VALUES ($1,$2,$3)`,
			s.InvoiceID, s.ProcessorRef, diff)
	}
	return err
}
