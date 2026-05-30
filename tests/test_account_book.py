import pytest
from datetime import date
from account_book import AccountBook, Transaction


# ---------------------------------------------------------------------------
# Transaction
# ---------------------------------------------------------------------------

class TestTransaction:
    def test_basic_creation(self):
        t = Transaction(1500.0, "Lunch", "food")
        assert t.amount == 1500.0
        assert t.description == "Lunch"
        assert t.category == "food"
        assert t.date == date.today()

    def test_explicit_date(self):
        d = date(2026, 1, 15)
        t = Transaction(500.0, "Bus", "transport", d)
        assert t.date == d

    def test_zero_amount_raises(self):
        with pytest.raises(ValueError, match="positive"):
            Transaction(0, "Free item", "other")

    def test_negative_amount_raises(self):
        with pytest.raises(ValueError, match="positive"):
            Transaction(-100, "Refund", "other")

    def test_repr(self):
        d = date(2026, 3, 1)
        t = Transaction(200.0, "Coffee", "food", d)
        assert "food" in repr(t)
        assert "200.0" in repr(t)


# ---------------------------------------------------------------------------
# AccountBook — basic operations
# ---------------------------------------------------------------------------

class TestAccountBookBasic:
    def setup_method(self):
        self.book = AccountBook()

    def test_empty_book(self):
        assert len(self.book) == 0
        assert self.book.total() == 0.0

    def test_add_single_transaction(self):
        self.book.add(Transaction(1000.0, "Dinner", "food"))
        assert len(self.book) == 1
        assert self.book.total() == 1000.0

    def test_add_multiple_transactions(self):
        self.book.add(Transaction(500.0, "Taxi", "transport"))
        self.book.add(Transaction(1200.0, "Groceries", "food"))
        self.book.add(Transaction(300.0, "Movie", "entertainment"))
        assert len(self.book) == 3
        assert self.book.total() == pytest.approx(2000.0)

    def test_remove_transaction(self):
        self.book.add(Transaction(100.0, "Coffee", "food"))
        self.book.add(Transaction(200.0, "Bus", "transport"))
        removed = self.book.remove(0)
        assert removed.description == "Coffee"
        assert len(self.book) == 1
        assert self.book.total() == 200.0

    def test_remove_out_of_range_raises(self):
        self.book.add(Transaction(100.0, "Coffee", "food"))
        with pytest.raises(IndexError):
            self.book.remove(5)

    def test_remove_negative_index_raises(self):
        self.book.add(Transaction(100.0, "Coffee", "food"))
        with pytest.raises(IndexError):
            self.book.remove(-1)


# ---------------------------------------------------------------------------
# AccountBook — filtering
# ---------------------------------------------------------------------------

class TestAccountBookFiltering:
    def setup_method(self):
        self.book = AccountBook()
        self.book.add(Transaction(800.0,  "Lunch",   "food",          date(2026, 4, 1)))
        self.book.add(Transaction(1500.0, "Dinner",  "food",          date(2026, 4, 15)))
        self.book.add(Transaction(300.0,  "Bus",     "transport",     date(2026, 4, 10)))
        self.book.add(Transaction(2000.0, "Concert", "entertainment", date(2026, 5, 1)))

    def test_by_category_food(self):
        food = self.book.by_category("food")
        assert len(food) == 2
        assert all(t.category == "food" for t in food)

    def test_by_category_no_match(self):
        assert self.book.by_category("health") == []

    def test_total_by_category(self):
        assert self.book.total_by_category("food") == pytest.approx(2300.0)
        assert self.book.total_by_category("transport") == pytest.approx(300.0)

    def test_by_date_range_inclusive(self):
        results = self.book.by_date_range(date(2026, 4, 1), date(2026, 4, 30))
        assert len(results) == 3

    def test_by_date_range_single_day(self):
        results = self.book.by_date_range(date(2026, 5, 1), date(2026, 5, 1))
        assert len(results) == 1
        assert results[0].description == "Concert"

    def test_by_date_range_no_match(self):
        results = self.book.by_date_range(date(2025, 1, 1), date(2025, 12, 31))
        assert results == []


# ---------------------------------------------------------------------------
# AccountBook — summary
# ---------------------------------------------------------------------------

class TestAccountBookSummary:
    def test_summary_empty(self):
        book = AccountBook()
        assert book.summary() == {}

    def test_summary_multiple_categories(self):
        book = AccountBook()
        book.add(Transaction(1000.0, "Lunch",   "food"))
        book.add(Transaction(500.0,  "Taxi",    "transport"))
        book.add(Transaction(200.0,  "Coffee",  "food"))
        summary = book.summary()
        assert summary["food"] == pytest.approx(1200.0)
        assert summary["transport"] == pytest.approx(500.0)
        assert set(summary.keys()) == {"food", "transport"}

    def test_summary_keys_are_sorted(self):
        book = AccountBook()
        book.add(Transaction(100.0, "Bus",     "transport"))
        book.add(Transaction(100.0, "Apple",   "food"))
        book.add(Transaction(100.0, "Concert", "entertainment"))
        keys = list(book.summary().keys())
        assert keys == sorted(keys)
