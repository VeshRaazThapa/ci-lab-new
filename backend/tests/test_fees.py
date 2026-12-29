import json
from datetime import date
from pathlib import Path

import pytest

from tool_library.fees import late_fee_cents

CASES = json.loads((Path(__file__).resolve().parents[2] / "fixtures/loans.json").read_text())


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["name"])
def test_late_fee(case):
    borrowed, returned = (date.fromisoformat(case[key]) for key in ("borrowed", "returned"))
    assert late_fee_cents(borrowed, returned) == case["feeCents"]


def test_a_return_before_the_loan_is_refused():
    with pytest.raises(ValueError):
        late_fee_cents(date(2026, 3, 2), date(2026, 3, 1))
