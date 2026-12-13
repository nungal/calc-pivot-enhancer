
"""Safe formula interpretation for Calc Pivot Enhancer."""

import ast
import operator


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}


def evaluate_formula(formula, fields):
    """Evaluate a mathematical formula using named fields."""

    formula = formula.strip()

    if formula.startswith("="):
        formula = formula[1:].strip()

    if len(formula) > 500:
        raise ValueError("Formula is too long.")

    tree = ast.parse(formula, mode="eval")

    def evaluate(node):

        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value

            raise ValueError("Only numeric constants are allowed.")

        if isinstance(node, ast.Name):
            if node.id not in fields:
                raise ValueError(f"Unknown field: {node.id}")

            value = fields[node.id]

            if type(value) not in (int, float):
                raise ValueError("Field must contain a number.")

            return value

        if isinstance(node, ast.BinOp):
            operation = OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operator.")

            return operation(
                evaluate(node.left),
                evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.USub):
                return -evaluate(node.operand)

            if isinstance(node.op, ast.UAdd):
                return evaluate(node.operand)

        raise ValueError("Unsupported formula.")

    return evaluate(tree.body)


if __name__ == "__main__":

    fields = {
        "Net": 1500,
        "Total_Cost": 900,
        "Quantity": 10
    }

    print("Calc Pivot Enhancer - Formula Engine")
    print("------------------------------------")

    formulas = [
        "= Net - Total_Cost",
        "= Net / Quantity",
        "= (Net - Total_Cost) / Net * 100",
        "= Total_Cost + 100",
    ]

    for formula in formulas:
        result = evaluate_formula(formula, fields)
        print(f"{formula} : {result}")
