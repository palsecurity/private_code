// Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
// PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

package reconcile

import (
	"testing"

	"github.com/shopspring/decimal"
)

func TestToleranceWithinBand(t *testing.T) {
	remaining := decimal.NewFromInt(1000)
	gross := decimal.RequireFromString("990.00")
	diff := remaining.Sub(gross).Abs()
	if !diff.LessThanOrEqual(remaining.Mul(fxTolerance)) {
		t.Fatalf("expected %s within tolerance", diff)
	}
}
