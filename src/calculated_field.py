
"""Calculated-field interface for Calc Pivot Enhancer."""

from .field_translator import translate_formula
from .formula_engine import evaluate_formula


def calculate_field(formula, fields):
    """Calculate a formula using spreadsheet field names."""

    translated, values = translate_formula(
        formula, fields
    )

    return evaluate_formula(translated, values)


if __name__ == "__main__":

    fields = {
        "Net": 1500,
        "Total Cost": 900,
        "Quantity Sold": 10
    }

    formulas = [
        "= Net - Total Cost",
        "= Net / Quantity Sold",
        "= (Net - Total Cost) / Net * 100"
    ]

    print("Calc Pivot Enhancer - Calculated Fields")
    print("---------------------------------------")

    for formula in formulas:
        result = calculate_field(formula, fields)
        print(f"{formula} : {result}")
