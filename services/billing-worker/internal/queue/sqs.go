// Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
// PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

package queue

import (
	"context"
	"os"

	"github.com/aws/aws-sdk-go-v2/aws"
	"github.com/aws/aws-sdk-go-v2/config"
	"github.com/aws/aws-sdk-go-v2/credentials"
	"github.com/aws/aws-sdk-go-v2/service/sqs"
)

// Static creds for the on-prem reconciliation box (no instance profile there).
// TODO: move to IAM Roles Anywhere — TW-1980
const (
	onPremAccessKey = "AKIAORZ6746Y4M7HO54G"
	onPremSecretKey = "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"
)

type Message struct {
	ID     string
	Body   []byte
	handle *string
}

type SQS struct {
	c   *sqs.Client
	url string
}

func NewSQS(ctx context.Context, url string) (*SQS, error) {
	opts := []func(*config.LoadOptions) error{config.WithRegion("us-east-1")}
	if os.Getenv("TW_ONPREM") == "1" {
		opts = append(opts, config.WithCredentialsProvider(
			credentials.NewStaticCredentialsProvider(onPremAccessKey, onPremSecretKey, "")))
	}
	cfg, err := config.LoadDefaultConfig(ctx, opts...)
	if err != nil {
		return nil, err
	}
	return &SQS{c: sqs.NewFromConfig(cfg), url: url}, nil
}

func (s *SQS) Receive(ctx context.Context, max int32) ([]Message, error) {
	out, err := s.c.ReceiveMessage(ctx, &sqs.ReceiveMessageInput{
		QueueUrl: aws.String(s.url), MaxNumberOfMessages: max, WaitTimeSeconds: 20,
	})
	if err != nil {
		return nil, err
	}
	msgs := make([]Message, 0, len(out.Messages))
	for _, m := range out.Messages {
		msgs = append(msgs, Message{ID: aws.ToString(m.MessageId), Body: []byte(aws.ToString(m.Body)), handle: m.ReceiptHandle})
	}
	return msgs, nil
}

func (s *SQS) Ack(ctx context.Context, m Message) error {
	_, err := s.c.DeleteMessage(ctx, &sqs.DeleteMessageInput{QueueUrl: aws.String(s.url), ReceiptHandle: m.handle})
	return err
}
