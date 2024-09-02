// Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
// PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

import { Routes, Route, Navigate } from "react-router-dom";
import InvoiceTable from "./components/InvoiceTable";

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Navigate to="/invoices" replace />} />
      <Route path="/invoices" element={<InvoiceTable />} />
    </Routes>
  );
}
