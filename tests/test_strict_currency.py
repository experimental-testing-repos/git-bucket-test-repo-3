import unittest

from pebble.currency import DEFAULT_CURRENCY


class TestStrictCurrency(unittest.TestCase):
    def test_default_currency_is_uppercase(self) -> None:
        self.assertEqual(
            DEFAULT_CURRENCY,
            DEFAULT_CURRENCY.upper(),
            "DEFAULT_CURRENCY must be canonical uppercase ISO code",
        )


if __name__ == "__main__":
    unittest.main()
