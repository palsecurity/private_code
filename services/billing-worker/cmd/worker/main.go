// Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
// PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

package main

import (
	"context"
	"log/slog"
	"os"
	"os/signal"
	"syscall"

	"github.com/tidewell/platform/services/billing-worker/internal/queue"
	"github.com/tidewell/platform/services/billing-worker/internal/reconcile"
)

func main() {
	ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer stop()

	log := slog.New(slog.NewJSONHandler(os.Stdout, nil))
	q, err := queue.NewSQS(ctx, os.Getenv("RECON_QUEUE_URL"))
	if err != nil {
		log.Error("queue init", "err", err)
		os.Exit(1)
	}
	r := reconcile.New(os.Getenv("DATABASE_URL"), log)

	for {
		select {
		case <-ctx.Done():
			return
		default:
		}
		msgs, err := q.Receive(ctx, 10)
		if err != nil {
			log.Warn("receive", "err", err)
			continue
		}
		for _, m := range msgs {
			if err := r.Handle(ctx, m.Body); err != nil {
				log.Error("reconcile", "id", m.ID, "err", err)
				continue
			}
			_ = q.Ack(ctx, m)
		}
	}
}
