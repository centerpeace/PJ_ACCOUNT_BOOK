# PJ_ACCOUNT_BOOK

A simple account book library written in Python.

## Features

- Record expenses with amount, description, category, and date
- Filter transactions by category or date range
- Compute totals and category summaries

## Requirements

- Python 3.9+
- pytest (for tests)

## Installation

```bash
pip install pytest
```

## Usage

```python
from datetime import date
from account_book import AccountBook, Transaction

book = AccountBook()
book.add(Transaction(1200.0, "Lunch", "food"))
book.add(Transaction(300.0, "Bus", "transport", date(2026, 5, 1)))

print(book.total())               # 1500.0
print(book.total_by_category("food"))  # 1200.0
print(book.summary())             # {'food': 1200.0, 'transport': 300.0}
```

## Categories

`food` / `transport` / `entertainment` / `health` / `other`

## Running Tests

```bash
python3 -m pytest tests/ -v
```
