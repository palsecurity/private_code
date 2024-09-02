// Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
// PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

import { useQuery } from "@tanstack/react-query";
import { api } from "../api/client";
import { formatMoney } from "../utils/format";

type Invoice = { id: string; customer_name: string; currency: string; amount_due: string; status: string };

export default function InvoiceTable() {
  const { data, isLoading } = useQuery({
    queryKey: ["invoices"],
    queryFn: () => api<{ data: Invoice[] }>("/v1/invoices?limit=50"),
  });
  if (isLoading) return <p>Loading…</p>;
  return (
    <table className="tw-table">
      <thead>
        <tr><th>Invoice</th><th>Customer</th><th>Amount</th><th>Status</th></tr>
      </thead>
      <tbody>
        {data?.data.map((i) => (
          <tr key={i.id}>
            <td>{i.id}</td>
            <td>{i.customer_name}</td>
            <td>{formatMoney(i.amount_due, i.currency)}</td>
            <td><span className={`badge badge-${i.status}`}>{i.status}</span></td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
