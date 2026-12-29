export function formatCents(cents: number): string {
  return cents === 0 ? "no fee" : `$${(cents / 100).toFixed(2)}`;
}
