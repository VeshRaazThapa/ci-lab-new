import pytest

from tool_library.loans import LoanRefused, Loans


def test_a_tool_is_lent_once():
    loans = Loans()
    loans.borrow("drill", "ana")
    with pytest.raises(LoanRefused, match="already out"):
        loans.borrow("drill", "ben")


def test_a_member_has_at_most_three_tools():
    loans = Loans()
    for tool in ("drill", "saw", "ladder"):
        loans.borrow(tool, "ana")
    with pytest.raises(LoanRefused, match="at most 3"):
        loans.borrow("sander", "ana")


def test_a_returned_tool_can_be_lent_again():
    loans = Loans()
    loans.borrow("drill", "ana")
    loans.give_back("drill")
    loans.borrow("drill", "ben")
    with pytest.raises(LoanRefused, match="not out"):
        loans.give_back("saw")
