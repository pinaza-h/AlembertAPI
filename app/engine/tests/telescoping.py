import sympy as sp
from app.core.config import n

def check_telescoping(un):
    try:
        sum_value = sp.Sum(un, (n, 1, sp.oo)).doit()
        if sum_value.is_real and sum_value != sp.oo and sum_value != -sp.oo:
            return {
                "status": "CONVERGES",
                "test_used": "Telescoping Series Test",
                "reason": f"Telescoping Series: Exact Sum = {sum_value}"
            }
        elif sum_value == sp.oo or sum_value == -sp.oo:
            return {
                "status": "DIVERGES",
                "test_used": "Telescoping Series Test",
                "reason": f"Telescoping Series: Sum = {sum_value}"
            }
    except Exception:
        pass
    return {
        "status": "INCONCLUSIVE",
        "test_used": "Telescoping Series Test",
        "reason": "Not a recognized telescoping series"
    }
