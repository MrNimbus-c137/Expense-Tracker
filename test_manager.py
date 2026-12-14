# from manager import ExpensesManager
from models import Expense
from datetime import date
from storage import save
from storage import load


# def test_total():
#     m = ExpensesManager()
#     m.add_expense(10, "food", "a", date(2026, 12, 1))
#     m.add_expense(5, "bus", "b", date(2026, 12, 2))
#     assert m.total(m.get_expenses()) == 15

# def test_summary_by_category():
#     m = ExpensesManager()
#     m.add_expense(10, "food", "a", date(2026, 12, 1))
#     m.add_expense(20, "food", "b", date(2026, 12, 2))
#     m.add_expense(5, "bus", "c", date(2026, 12, 3))
#     assert m.summary_by_category(m.get_expenses()) == {"food": 30, "bus": 5}

# def test_summary_ignores_other_months():
#     m = ExpensesManager()
#     m.add_expense(10, "food", "dec", date(2026, 12, 1))
#     m.add_expense(99, "food", "nov", date(2026, 11, 1))
#     result = m.monthly_summary(2026, 12)
#     assert result["total"] == 10

# def test_empty_month():
#     m = ExpensesManager()
#     result = m.monthly_summary(2026, 12)
#     assert result["total"] == 0
#     assert result["by_category"] == {}

# def test_get_expenses_month_filter():
#     m = ExpensesManager()
#     m.add_expense(10, "food", "dec", date(2026, 12, 1))
#     m.add_expense(99, "food", "nov", date(2026, 11, 1))
#     result = m.get_expenses(month=(2026, 12))
#     assert len(result) == 1

# def test_summary_ignores_other_months():
#     m = ExpensesManager()
#     m.add_expense(10, "food", "dec", date(2026, 12, 1))
#     m.add_expense(99, "food", "nov", date(2026, 11, 1))
#     result = m.monthly_summary(2026, 12)
#     assert result["total"] == 10

# def test_total_uses_given_list_not_all_expenses():
#     m = ExpensesManager()
#     m.add_expense(10, "food", "dec", date(2026, 12, 1))
#     m.add_expense(99, "food", "nov", date(2026, 11, 1))
#     december = m.get_expenses(month=(2026, 12))
#     assert m.total(december) == 10

# import pytest

# def test_delete_expense_removes_it():
#     m = ExpensesManager()
#     e = m.add_expense(10, "food", "a", date(2026, 12, 1))
#     m.delete_expense(e.id)
#     assert m.get_expenses() == []

# def test_delete_returns_deleted_expense():
#     m = ExpensesManager()
#     e = m.add_expense(10, "food", "a", date(2026, 12, 1))
#     assert m.delete_expense(e.id) == e

# def test_delete_missing_id_raises():
#     m = ExpensesManager()
#     with pytest.raises(ValueError):
#         m.delete_expense(999)

# def test_delete_only_removes_target():
#     m = ExpensesManager()
#     a = m.add_expense(10, "food", "a", date(2026, 12, 1))
#     b = m.add_expense(5, "bus", "b", date(2026, 12, 2))
#     m.delete_expense(a.id)
#     assert m.get_expenses() == [b]

# save([Expense(1, 12.5, "food", "lunch", date(2026, 12, 8))])

# def test_round_trip(tmp_path):
#     path = tmp_path / "storage.json"
#     original = [Expense(1, 12.5, "food", "lunch", date(2026, 12, 8))]
#     save(original, path)
#     assert load(path) == original