import unittest
from decimal import Decimal

from pebble.ledger import Ledger
from pebble.rounding import round_amount, round_cents


class TestRounding(unittest.TestCase):
    def test_round_amount_half_up(self) -> None:
        self.assertEqual(round_amount("1.005", 2), Decimal("1.01"))
        self.assertEqual(round_amount("2.345", 2), Decimal("2.35"))
        self.assertEqual(round_amount("2.344", 2), Decimal("2.34"))

    def test_round_cents(self) -> None:
        self.assertEqual(round_cents("10.256"), 1026)
        self.assertEqual(round_cents("0.005"), 1)


class TestLedger(unittest.TestCase):
    def test_record_and_balance(self) -> None:
        ledger = Ledger()
        ledger.record("checking", "100.00", memo="deposit")
        ledger.record("checking", "-25.505", memo="groceries")
        self.assertEqual(ledger.balance("checking"), Decimal("74.49"))
        self.assertEqual(ledger.accounts(), ["checking"])


if __name__ == "__main__":
    unittest.main()
