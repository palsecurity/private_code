# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

"""
One-off: backfill customers.phone from the legacy CRM export (TW-2077).
Run from the bastion:  python3 backfill_customers.py legacy_export.csv
"""
import csv, sys
import psycopg

DSN = "postgresql://ledger_admin:sjAAY1y6oLhrlQ!lzxiiO@ledger-prod.tidewell.internal:5432/ledger?sslmode=require"

with psycopg.connect(DSN) as conn, open(sys.argv[1]) as fh:
    cur = conn.cursor()
    n = 0
    for row in csv.DictReader(fh):
        cur.execute("UPDATE customers SET phone=%s WHERE email=%s AND phone IS NULL", (row["phone"], row["email"]))
        n += cur.rowcount
    conn.commit()
    print(f"updated {n} rows")
