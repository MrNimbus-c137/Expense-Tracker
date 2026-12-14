from datetime import date
from models import Expense

class ExpensesManager:

    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    def _next_id(self):
        return max((e.id for e in self.expenses), default=0) + 1

    def add_expense(self, amount, category, description, expense_date):
        new_expense = Expense(
            id=self._next_id(),
            amount=amount,
            category=category.strip().lower(),
            description=description,
            date=expense_date
        )
        self.expenses.append(new_expense)
        return new_expense

    def get_expense(self, expense_id):
        for e in self.expenses:
            if e.id == expense_id:
                return e
        return None

    def delete_expense(self, expense_id):
        for i, expense in enumerate(self.expenses):
            if expense.id == expense_id:
                return self.expenses.pop(i)
        raise ValueError(f"No expense with id {expense_id}")
      


    def get_expenses(self, month=None, category=None):
        results = self.expenses
        if month is not None:
            results = [e for e in results
                    if (e.date.year, e.date.month) == month]
        if category is not None:
            results = [e for e in results
                    if e.category.lower() == category.lower()]
        return results

    def total(self, expenses):
        return sum(e.amount for e in expenses)

    def summary_by_category(self, expenses):
        summary = {}
        for e in expenses:
            summary[e.category] = summary.get(e.category, 0) + e.amount
        return summary

    def monthly_summary(self, year, month):
        expenses = self.get_expenses(month=(year, month))
        return {
            "total": self.total(expenses),
            "by_category": self.summary_by_category(expenses),
        }

