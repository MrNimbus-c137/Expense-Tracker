import json
from models import Expense
from datetime import date
from pathlib import Path


def save(expenses, path='storage.json'):

    data = []
    for e in expenses:
        data.append({
            "id": e.id,
            "amount": e.amount,
            "category": e.category,
            "description": e.description,
            "date": e.date.isoformat(),
        })

    with open(path, "w") as f:
        json.dump(data,f, indent=2)


def load(path='storage.json'):

    if not Path(path).exists():
        return []
    
    results = []
    
    with open(path, 'r') as f:
        data = json.load(f)
        for item in data:
            expense = Expense(
            id=item["id"],
            amount=item["amount"],
            category=item["category"],
            description=item["description"],
            date=date.fromisoformat(item["date"]),
    )
            results.append(expense)

    return results