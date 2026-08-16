import pytest
from expense import Expense, calculate_total, calculate_category_totals, filter_by_category


def make_test_expenses():
    return [
        Expense(1, 4500, "Food", "Chicken and rice", "2026-08-13"),
        Expense(2, 2000, "Transport", "Uber home", "2026-08-13"),
        Expense(3, 10000, "School", "Textbooks", "2026-08-14"),
        Expense(4, 3500, "Food", "Shawarma", "2026-08-14"),
        Expense(5, 5000, "Entertainment", "Cinema", "2026-08-14"),
    ]


# ===== Test Expense class =====
def test_expense_created_correctly():
    expense = Expense(1, 4500, "Food", "Chicken and rice", "2026-08-13")
    assert expense.id == 1
    assert expense.amount == 4500
    assert expense.category == "Food"
    assert expense.description == "Chicken and rice"
    assert expense.date == "2026-08-13"


def test_expense_rejects_negative_amount():
    with pytest.raises(ValueError):
        Expense(1, -100, "Food", "Test", "2026-08-13")


def test_expense_allows_zero():
    expense = Expense(1, 0, "Food", "Test", "2026-08-13")
    assert expense.amount == 0
    
    
def test_calculate_total():
    test_expenses = make_test_expenses()
    total = calculate_total(test_expenses)
    assert total == 25000


def test_calculate_total_empty_list():
    assert calculate_total([]) == 0


def test_calculate_total_single_expense():
    expense = [Expense(1, 5000, "Food", "Test", "2026-08-13")]
    assert calculate_total(expense) == 5000

def test_category_totals_correct():
    test_expenses = make_test_expenses()
    totals = calculate_category_totals(test_expenses)
    assert totals["Food"] == 8000       # 4500 + 3500
    assert totals["Transport"] == 2000
    assert totals["School"] == 10000
    assert totals["Entertainment"] == 5000


def test_category_totals_empty_list():
    assert calculate_category_totals([]) == {}


def test_category_totals_single_category():
    test_expenses = [
        Expense(1, 4500, "Food", "Chicken", "2026-08-13"),
        Expense(2, 3500, "Food", "Shawarma", "2026-08-14"),
    ]
    totals = calculate_category_totals(test_expenses)
    assert totals["Food"] == 8000
    assert len(totals) == 1


def test_filter_by_category_found():
    test_expenses = make_test_expenses()
    results = filter_by_category(test_expenses, "Food")
    assert len(results) == 2
    assert results[0].description == "Chicken and rice"
    assert results[1].description == "Shawarma"


def test_filter_by_category_case_insensitive():
    test_expenses = make_test_expenses()
    results = filter_by_category(test_expenses, "food")  # lowercase
    assert len(results) == 2


def test_filter_by_category_not_found():
    test_expenses = make_test_expenses()
    results = filter_by_category(test_expenses, "Healthcare")
    assert results == []


def test_filter_by_category_empty_list():
    results = filter_by_category([], "Food")
    assert results == []