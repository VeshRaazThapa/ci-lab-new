export function formatCents(cents: number): string {
  return cents === 0 ? "On time" : `$${(cents / 100).toFixed(2)}`;
}
