export function formatCents(cents: number): string {
  return cents === 0 ? "On time" : `$${(cents / 100).toFixed(2)}`;
}

export function formatDays(days: number): string {
  return days === 1 ? "1 day" : `${days} days`;
}
