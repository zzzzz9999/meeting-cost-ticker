"""单元测试：核心计费逻辑与评语分级，不涉及终端实时循环。"""

from __future__ import annotations

import unittest

from meeting_cost import compute_cost, format_money, verdict_for_cost


class TestComputeCost(unittest.TestCase):
    def test_zero_elapsed_is_zero_cost(self):
        self.assertEqual(compute_cost(people=5, hourly_rate=100, elapsed_seconds=0), 0)

    def test_one_hour_full_rate(self):
        cost = compute_cost(people=4, hourly_rate=100, elapsed_seconds=3600)
        self.assertAlmostEqual(cost, 400.0)

    def test_half_hour_half_cost(self):
        cost = compute_cost(people=2, hourly_rate=200, elapsed_seconds=1800)
        self.assertAlmostEqual(cost, 200.0)

    def test_negative_inputs_raise(self):
        with self.assertRaises(ValueError):
            compute_cost(people=-1, hourly_rate=100, elapsed_seconds=10)
        with self.assertRaises(ValueError):
            compute_cost(people=1, hourly_rate=-1, elapsed_seconds=10)
        with self.assertRaises(ValueError):
            compute_cost(people=1, hourly_rate=1, elapsed_seconds=-10)


class TestFormatMoney(unittest.TestCase):
    def test_formats_with_currency_and_thousands_separator(self):
        self.assertEqual(format_money(1234.5, "¥"), "¥1,234.50")

    def test_zero(self):
        self.assertEqual(format_money(0, "$"), "$0.00")


class TestVerdictForCost(unittest.TestCase):
    def test_tiers_are_monotonic_and_cover_ranges(self):
        self.assertIn("咖啡", verdict_for_cost(10))
        self.assertIn("团建餐", verdict_for_cost(100))
        self.assertIn("火锅", verdict_for_cost(500))
        self.assertIn("笔记本电脑", verdict_for_cost(2000))
        self.assertIn("团建旅游", verdict_for_cost(10000))


if __name__ == "__main__":
    unittest.main()
