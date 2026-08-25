from sympy.parsing.sympy_parser import parse_expr
from app.core.config import n, transformations

def parse_series_expression(expression_str: str):
    cleaned = expression_str.strip()
    if not cleaned:
        raise ValueError("Expression string cannot be empty.")
    return parse_expr(cleaned, local_dict={'n': n}, transformations=transformations)
