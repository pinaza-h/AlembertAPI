import sympy as sp
from app.core.config import n

def check_riemann(un):
    p = -sp.limit(sp.log(un) / sp.log(n), n, sp.oo)
    if p.is_real and p != sp.oo and p != -sp.oo:
        C = sp.limit(un * (n**p), n, sp.oo)
        if C.is_real and C > 0 and C != sp.oo:
            if p > 1:
                return {
                    "status": "CONVERGES",
                    "test_used": "Riemann Series Test",
                    "reason": f"Riemann Series (or equivalent) with p = {p} > 1"
                }
            elif p == 1:
                return {
                    "status": "DIVERGES",
                    "test_used": "Riemann Series Test",
                    "reason": "Harmonic Series (Riemann series with p = 1): always diverges"
                }
            else:
                return {
                    "status": "DIVERGES",
                    "test_used": "Riemann Series Test",
                    "reason": f"Riemann Series (or equivalent) with p = {p} < 1"
                }
    return {
        "status": "INCONCLUSIVE",
        "test_used": "Riemann Series Test",
        "reason": "Not a Riemann series"
    }
