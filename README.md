# Expense Tracker

A command-line app for logging expenses and viewing monthly spending summaries. Each expense stores an amount, category, description, and date, and everything is saved to a JSON file so your data is still there next time you run it.

## Features

- Add, view, and delete expenses
- Monthly summary with the total and a breakdown by category
- Data saved automatically to `storage.json`

## How to run

From the project folder:

```
python main.py
```

Then choose an option from the menu.

## How to run the tests

```
pip install -r requirements.txt
pytest
```

The tests cover the expense logic (adding, filtering, deleting, totals, summaries) and saving/loading data.

## Project structure

```
├── main.py            # Menu and user input
├── models.py          # Expense dataclass
├── manager.py         # ExpensesManager: core logic (add, filter, delete, summaries)
├── storage.py         # Saves and loads expenses as JSON
├── test_manager.py    # pytest tests
├── requirements.txt
└── README.md
```

## Design

The code is split into layers: `main.py` handles input and output, `manager.py` holds the logic, and `storage.py` handles files. The logic layer never prints or reads input, which keeps it easy to test.

## Future ideas

- Edit expenses
- Monthly budget with warnings
- Export to CSV