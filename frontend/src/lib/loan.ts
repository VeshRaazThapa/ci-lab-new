import rules from "../../../contracts/loan-rules.json";

const DAY = 24 * 60 * 60 * 1000;

export function dueDate(borrowed: string): string {
  return new Date(Date.parse(borrowed) + rules.maxLoanDays * DAY).toISOString().slice(0, 10);
}

export function lateFeeCents(borrowed: string, returned: string): number {
  const late = Math.round((Date.parse(returned) - Date.parse(dueDate(borrowed))) / DAY);
  return Math.max(late, 0) * rules.lateFeePerDayCents;
}
