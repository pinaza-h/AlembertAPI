import sympy as sp
from app.core.config import n

def check_cauchy(un):
    root_expr = sp.simplify(sp.Abs(un)**(1 / n))
    L = sp.limit(root_expr, n, sp.oo)
    if L < 1:
        return {
            "status": "CONVERGES",
            "test_used": "Cauchy Root Test",
            "reason": f"Limit |u_n|^(1/n) = {L} < 1"
        }
    elif L > 1:
        return {
            "status": "DIVERGES",
            "test_used": "Cauchy Root Test",
            "reason": f"Limit |u_n|^(1/n) = {L} > 1"
        }
    else:
        return {
            "status": "INCONCLUSIVE",
            "test_used": "Cauchy Root Test",
            "reason": f"Cauchy Root Test is Inconclusive (L = {L})"
        }
