import { readFileSync } from "node:fs";

import { expect, it } from "vitest";

import { lateFeeCents } from "../src/lib/loan";

const cases: { name: string; borrowed: string; returned: string; feeCents: number }[] = JSON.parse(
  readFileSync("../fixtures/loans.json", "utf8"),
);

it.each(cases)("late fee: $name", ({ borrowed, returned, feeCents }) => {
  expect(lateFeeCents(borrowed, returned)).toBe(feeCents);
});
