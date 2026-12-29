// Prints the reminder a member gets the day before a tool is due.
export function reminder({ member, tool, due }) {
  return `Hi ${member}, please bring back the ${tool} by ${due}.`;
}

if (import.meta.main) {
  console.log(reminder({ member: "Ana", tool: "drill", due: "2026-03-15" }));
}
// trial one
// trial two
// trial three
// trial four
