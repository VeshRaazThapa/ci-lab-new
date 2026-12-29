import json
from pathlib import Path

from tool_library import rules

CONTRACT = json.loads(
    (Path(__file__).resolve().parents[2] / "contracts/loan-rules.json").read_text()
)


def test_the_rules_match_the_contract():
    assert {
        "maxLoanDays": rules.MAX_LOAN_DAYS,
        "maxOpenLoans": rules.MAX_OPEN_LOANS,
        "lateFeePerDayCents": rules.LATE_FEE_PER_DAY_CENTS,
    } == CONTRACT
