# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

"""init

Revision ID: 0001
Revises:
Create Date: 2023-02-14 10:12:44
"""
from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None


def upgrade():
    op.create_table("merchants",
        sa.Column("id", sa.String(32), primary_key=True),
        sa.Column("legal_name", sa.String(255), nullable=False),
        sa.Column("country", sa.String(2), nullable=False),
        sa.Column("risk_tier", sa.Integer, server_default="2"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))
    op.create_table("customers",
        sa.Column("id", sa.String(32), primary_key=True),
        sa.Column("merchant_id", sa.String(32), sa.ForeignKey("merchants.id"), index=True),
        sa.Column("name", sa.String(255)),
        sa.Column("email", sa.String(320), index=True),
        sa.Column("phone", sa.String(32)),
        sa.Column("tax_id_encrypted", sa.LargeBinary))
    op.create_table("invoices",
        sa.Column("id", sa.String(32), primary_key=True),
        sa.Column("customer_id", sa.String(32), sa.ForeignKey("customers.id"), index=True),
        sa.Column("currency", sa.String(3)),
        sa.Column("amount_due", sa.Numeric(18, 4)),
        sa.Column("amount_paid", sa.Numeric(18, 4), server_default="0"),
        sa.Column("status", sa.String(16), server_default="draft"),
        sa.Column("due_at", sa.DateTime(timezone=True)))


def downgrade():
    op.drop_table("invoices")
    op.drop_table("customers")
    op.drop_table("merchants")
