
"""Unit tests for the Calc Pivot Enhancer calculation engine."""

import unittest

from src.calculator import (
    add,
    subtract,
    multiply,
    divide,
    calculate_gross
)


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(100, 50), 150)

    def test_subtraction(self):
        self.assertEqual(subtract(100, 50), 50)

    def test_multiplication(self):
        self.assertEqual(multiply(100, 50), 5000)

    def test_division(self):
        self.assertEqual(divide(100, 50), 2.0)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            divide(100, 0)

    def test_gross_profit(self):
        self.assertEqual(calculate_gross(1500, 900), 600)

    def test_gross_loss(self):
        self.assertEqual(calculate_gross(900, 1500), -600)

    def test_break_even(self):
        self.assertEqual(calculate_gross(1000, 1000), 0)

    def test_decimal_values(self):
        self.assertAlmostEqual(
            calculate_gross(1500.75, 900.25),
            600.50
        )


if __name__ == "__main__":
    unittest.main()
