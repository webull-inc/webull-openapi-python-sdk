import unittest

from webull.trade.common.category import Category
from webull.trade.common.currency import Currency
from webull.trade.common.markets import Markets


class TestSgEnums(unittest.TestCase):
    def test_sg_enums(self):
        self.assertEqual(Markets.SG, Markets.from_string("SG"))
        self.assertEqual(Currency.SGD, Currency.from_string("SGD"))
        self.assertEqual(Category.SG_STOCK, Category.from_string("SG_STOCK"))

    def test_codes_are_unique(self):
        for enum in (Markets, Currency):
            codes = [m.value[0] for m in enum]
            self.assertEqual(len(codes), len(set(codes)), enum.__name__)
