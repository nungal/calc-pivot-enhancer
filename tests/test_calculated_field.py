
"""Unit tests for calculated-field functionality."""

import unittest

from src.calculated_field import calculate_field


class TestCalculatedField(unittest.TestCase):

    def setUp(self):
        self.fields = {
            "Net": 1500,
            "Total Cost": 900,
            "Quantity Sold": 10
        }

    def test_gross(self):
        self.assertEqual(
            calculate_field(
                "= Net - Total Cost", self.fields
            ),
            600
        )

    def test_unit_revenue(self):
        self.assertEqual(
            calculate_field(
                "= Net / Quantity Sold", self.fields
            ),
            150
        )

    def test_profit_margin(self):
        self.assertAlmostEqual(
            calculate_field(
                "= (Net - Total Cost) / Net * 100",
                self.fields
            ),
            40.0
        )

    def test_operator_precedence(self):
        self.assertEqual(
            calculate_field("= 10 + 5 * 2", self.fields),
            20
        )

    def test_parentheses(self):
        self.assertEqual(
            calculate_field("= (10 + 5) * 2", self.fields),
            30
        )

    def test_negative_number(self):
        self.assertEqual(
            calculate_field("= -Net", self.fields),
            -1500
        )

    def test_unknown_field(self):
        with self.assertRaises(ValueError):
            calculate_field("= Revenue", self.fields)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate_field("= Net / 0", self.fields)

    def test_invalid_syntax(self):
        with self.assertRaises(SyntaxError):
            calculate_field("= Net +", self.fields)

    def test_unsupported_operator(self):
        with self.assertRaises(ValueError):
            calculate_field("= Net ** 2", self.fields)

    def test_function_call_rejected(self):
        with self.assertRaises(ValueError):
            calculate_field("= abs(Net)", self.fields)

    def test_distinct_field_names(self):
        fields = {
            "Total Cost": 900,
            "Total_Cost": 500
        }

        self.assertEqual(
            calculate_field(
                "= Total Cost - Total_Cost", fields
            ),
            400
        )


if __name__ == "__main__":
    unittest.main()
