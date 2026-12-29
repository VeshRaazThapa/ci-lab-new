import { expect, it } from "vitest";

import { formatCents } from "../src/lib/money";

it("formats a fee", () => {
  expect(formatCents(0)).toBe("On time");
  expect(formatCents(150)).toBe("$1.50");
});
