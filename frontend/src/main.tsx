import { createRoot } from "react-dom/client";

import { LoanCard } from "./components/LoanCard";

createRoot(document.getElementById("root")!).render(
  <main>
    <h1>Tool library</h1>
    <LoanCard tool="Drill" borrowed="2026-03-01" today="2026-03-18" />
  </main>,
);
