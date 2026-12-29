import { dueDate, lateFeeCents } from "../lib/loan";
import { formatCents } from "../lib/money";

export function LoanCard(props: { tool: string; borrowed: string; today: string }) {
  return (
    <article>
      <h2>{props.tool}</h2>
      <p>Due {dueDate(props.borrowed)}</p>
      <p>Late fee: {formatCents(lateFeeCents(props.borrowed, props.today))}</p>
    </article>
  );
}
