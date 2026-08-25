import sympy as sp
from app.core.config import n

def check_divergence(un):
    l = sp.limit(un, n, sp.oo)
    if l != 0:
        return {
            "status": "DIVERGES",
            "test_used": "Divergence Test (Divergence Grossière)",
            "reason": f"Limit lim_{{n->+inf}} (u_n) = {l} != 0"
        }
    else:
        return {
            "status": "INCONCLUSIVE",
            "test_used": "Divergence Test (Divergence Grossière)",
            "reason": "lim_{n->+inf} (u_n) = 0, check further tests"
        }
