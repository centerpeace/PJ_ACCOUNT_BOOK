from datetime import date
from typing import Literal, Optional

Category = Literal["food", "transport", "entertainment", "health", "other"]


class Transaction:
    def __init__(
        self,
        amount: float,
        description: str,
        category: Category = "other",
        transaction_date: Optional[date] = None,
    ):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.amount = amount
        self.description = description
        self.category = category
        self.date = transaction_date or date.today()

    def __repr__(self) -> str:
        return f"Transaction({self.date}, {self.category}, {self.amount}, {self.description!r})"


class AccountBook:
    def __init__(self):
        self._transactions: list[Transaction] = []

    def add(self, transaction: Transaction) -> None:
        self._transactions.append(transaction)

    def remove(self, index: int) -> Transaction:
        if index < 0 or index >= len(self._transactions):
            raise IndexError(f"No transaction at index {index}")
        return self._transactions.pop(index)

    def total(self) -> float:
        return sum(t.amount for t in self._transactions)

    def by_category(self, category: Category) -> list[Transaction]:
        return [t for t in self._transactions if t.category == category]

    def total_by_category(self, category: Category) -> float:
        return sum(t.amount for t in self.by_category(category))

    def by_date_range(self, start: date, end: date) -> list[Transaction]:
        return [t for t in self._transactions if start <= t.date <= end]

    def summary(self) -> dict[str, float]:
        categories: set[str] = {t.category for t in self._transactions}
        return {cat: self.total_by_category(cat) for cat in sorted(categories)}  # type: ignore[arg-type]

    def __len__(self) -> int:
        return len(self._transactions)
