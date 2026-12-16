import unittest

from money_model import (
    add_balance,
    convert_to_usd,
    empty_wallets,
    normalize_wallets,
    total_in_usd,
)


class MoneyModelTests(unittest.TestCase):
    def test_legacy_wallets_migrate_to_saved_currency(self):
        wallets = normalize_wallets(
            {
                "USD Cash": 12,
                "ZiG Cash": 500,
                "EcoCash": 250,
            },
            "ZWG",
        )
        self.assertEqual(wallets["USD Cash"], {"USD": 12.0})
        self.assertEqual(wallets["Local Cash"], {"ZWG": 500.0})
        self.assertEqual(wallets["Mobile Money"], {"ZWG": 250.0})

    def test_currency_balances_preserve_multiple_currencies(self):
        wallets = normalize_wallets(
            {"Mobile Money": {"KES": 1200, "ZAR": 50}},
            "ZWG",
        )
        self.assertEqual(wallets["Mobile Money"], {"KES": 1200.0, "ZAR": 50.0})

    def test_total_conversion_requires_rates_for_nonzero_balances(self):
        wallets = empty_wallets()
        add_balance(wallets, "USD Cash", "USD", 20)
        add_balance(wallets, "Mobile Money", "KES", 1300)
        self.assertIsNone(total_in_usd(wallets, {"USD": 1}))
        self.assertEqual(
            total_in_usd(wallets, {"USD": 1, "KES": 130}),
            30.0,
        )

    def test_zero_balance_does_not_require_a_rate(self):
        self.assertEqual(
            convert_to_usd(0, "ZWG", {}),
            0.0,
        )


if __name__ == "__main__":
    unittest.main()
