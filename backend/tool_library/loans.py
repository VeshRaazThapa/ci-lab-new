from dataclasses import dataclass, field

from tool_library.rules import MAX_OPEN_LOANS


class LoanRefused(Exception):
    pass


@dataclass
class Loans:
    holder: dict[str, str] = field(default_factory=dict)

    def borrow(self, tool: str, member: str) -> None:
        if tool in self.holder:
            raise LoanRefused("this tool is already out")
        if list(self.holder.values()).count(member) >= MAX_OPEN_LOANS:
            raise LoanRefused(f"at most {MAX_OPEN_LOANS} tools at a time")
        self.holder[tool] = member

    def give_back(self, tool: str) -> None:
        if self.holder.pop(tool, None) is None:
            raise LoanRefused("this tool is not out")
