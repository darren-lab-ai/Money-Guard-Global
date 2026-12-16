import json
import os
import tempfile
import unittest

from rate_service import load_rate_cache, parse_rates, save_rate_cache
from sms_parser import suggest_sms_amount


class RateServiceTests(unittest.TestCase):
    def test_parse_rates_normalizes_codes_and_rejects_bad_values(self):
        rates = parse_rates(
            {"rates": {"kes": 130.5, "invalid": "n/a", "zero": 0, "USD": 1}}
        )
        self.assertEqual(rates, {"KES": 130.5, "USD": 1.0})

    def test_load_rate_cache_accepts_legacy_cache(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "rates.json")
            with open(path, "w", encoding="utf-8") as cache_file:
                json.dump({"kes": 130.5}, cache_file)
            rates, source, updated_at = load_rate_cache(path)
        self.assertEqual(rates["KES"], 130.5)
        self.assertIsNone(source)
        self.assertIsNone(updated_at)

    def test_rate_cache_round_trip_preserves_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "data", "rates.json")
            save_rate_cache(path, {"KES": 130.5, "USD": 1}, "rates.example", "2026-12-16T00:00:00+00:00")
            rates, source, updated_at = load_rate_cache(path)
        self.assertEqual(rates["KES"], 130.5)
        self.assertEqual(source, "rates.example")
        self.assertEqual(updated_at, "2026-12-16T00:00:00+00:00")


class SmsParserTests(unittest.TestCase):
    def test_prefers_amount_near_transaction_word_over_reference_number(self):
        amount = suggest_sms_amount(
            "Txn 987654 received USD 1,250.50 from Jane"
        )
        self.assertEqual(amount, 1250.5)

    def test_currency_amount_fallback(self):
        self.assertEqual(suggest_sms_amount("KSh 2,400.00"), 2400.0)

    def test_unknown_format_uses_editable_candidate(self):
        self.assertEqual(suggest_sms_amount("Transfer reference 123456"), 123456.0)

    def test_rejects_empty_or_non_numeric_messages(self):
        with self.assertRaises(ValueError):
            suggest_sms_amount("   ")
        with self.assertRaises(ValueError):
            suggest_sms_amount("Transfer complete")


if __name__ == "__main__":
    unittest.main()
