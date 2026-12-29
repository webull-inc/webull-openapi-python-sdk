# coding=utf-8
# AI-Assisted
import unittest
from unittest.mock import MagicMock

from webull.core.exception.exceptions import ClientException
from webull.data.common import param_check
from webull.data.quotes.fundamentals import Fundamentals
from webull.data.quotes.news import News
from webull.data.quotes.screener import Screener


class ParamCheckTest(unittest.TestCase):

    def test_date_range_ok(self):
        param_check.check_date_range(None, None, 365)
        param_check.check_date_range("", "2025-01-01", 365)
        param_check.check_date_range("2025-01-01", "2026-01-01", 365)
        param_check.check_date_range("2020-01-01", "2026-01-01")

    def test_start_after_end(self):
        with self.assertRaises(ClientException):
            param_check.check_date_range("2025-02-01", "2025-01-01")

    def test_span_over_365(self):
        with self.assertRaises(ClientException):
            param_check.check_date_range("2025-01-01", "2026-01-02", 365)

    def test_bad_format(self):
        with self.assertRaises(ClientException):
            param_check.check_date_range("2025/01/01", None)

    def test_count(self):
        param_check.check_count(None)
        param_check.check_count(1)
        param_check.check_count(30)
        for bad in (0, 31, -1, "5"):
            with self.assertRaises(ClientException):
                param_check.check_count(bad)

    def test_cik(self):
        param_check.check_cik("0001067983")
        for bad in (None, "", "  "):
            with self.assertRaises(ClientException):
                param_check.check_cik(bad)

    def test_methods_intercept_before_request(self):
        client = MagicMock()
        with self.assertRaises(ClientException):
            Fundamentals(client).get_institution_holdings(" ")
        with self.assertRaises(ClientException):
            Fundamentals(client).get_institution_holding_changes("", "OPEN")
        with self.assertRaises(ClientException):
            Fundamentals(client).get_economic_calendars(start_date="2025-02-01", end_date="2025-01-01")
        with self.assertRaises(ClientException):
            Screener(client).get_stock_unusual_activities(count=31)
        with self.assertRaises(ClientException):
            News(client).get_news_search("AAPL", "2025-02-01", "2025-01-01")
        client.get_response.assert_not_called()


if __name__ == "__main__":
    unittest.main()
