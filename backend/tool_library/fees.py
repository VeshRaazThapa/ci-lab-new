from datetime import date

from tool_library.rules import LATE_FEE_PER_DAY_CENTS, MAX_LOAN_DAYS


def late_fee_cents(borrowed: date, returned: date) -> int:
    """The late fee in cents; 0 when the tool is on time."""
    if returned < borrowed:
        raise ValueError("a tool can't be returned before it is borrowed")
    late_days = (returned - borrowed).days - MAX_LOAN_DAYS
    return max(late_days, 0) * LATE_FEE_PER_DAY_CENTS
