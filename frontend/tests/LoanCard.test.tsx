import { cleanup, render, screen } from "@testing-library/react";
import { afterEach, expect, it } from "vitest";

import { LoanCard } from "../src/components/LoanCard";

afterEach(cleanup);

it("shows the due date and the fee", () => {
  render(<LoanCard tool="Drill" borrowed="2026-03-01" today="2026-03-18" />);
  expect(screen.getByText("Due 2026-03-15")).toBeTruthy();
  expect(screen.getByText("Late fee: $1.50")).toBeTruthy();
});
