import sympy as sp
from app.core.config import n

def check_geometric(un):
    ratio = sp.simplify(un.subs(n, n + 1) / un)
    if not ratio.has(n):
        r = ratio
        abs_r = sp.Abs(r)
        if abs_r < 1:
            return {
                "status": "CONVERGES",
                "test_used": "Geometric Series Test",
                "reason": f"Geometric series with common ratio |r| = {r} < 1"
            }
        else:
            return {
                "status": "DIVERGES",
                "test_used": "Geometric Series Test",
                "reason": f"Geometric series with common ratio |r| = {r} >= 1"
            }
    return {
        "status": "INCONCLUSIVE",
        "test_used": "Geometric Series Test",
        "reason": "Not a geometric series"
    }
