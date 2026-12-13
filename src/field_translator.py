
"""Translate spreadsheet field names into internal identifiers."""

import re


def translate_formula(formula, fields):
    """Translate field names and return their mapped values."""

    if not fields:
        return formula, {}

    if any(
        not isinstance(name, str) or not name.strip()
        for name in fields
    ):
        raise ValueError("Invalid field name.")

    aliases = {}
    translated_fields = {}

    for index, (name, value) in enumerate(fields.items()):
        alias = f"_field_{index}"
        aliases[name] = alias
        translated_fields[alias] = value

    # Match longer field names before shorter ones.
    names = sorted(aliases, key=len, reverse=True)

    pattern = (
        r"(?<!\w)(?:"
        + "|".join(re.escape(name) for name in names)
        + r")(?!\w)"
    )

    translated_formula = re.sub(
        pattern,
        lambda match: aliases[match.group(0)],
        formula
    )

    return translated_formula, translated_fields


if __name__ == "__main__":

    fields = {
        "Net": 1500,
        "Total Cost": 900,
        "Quantity Sold": 10
    }

    formula = "= Net - Total Cost"

    translated, values = translate_formula(
        formula, fields
    )

    print("Original formula:", formula)
    print("Translated formula:", translated)
    print("Field values:", values)
