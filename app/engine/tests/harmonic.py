import sympy as sp
from app.core.config import n

def check_harmonic(un):
    p = -sp.limit(sp.log(un) / sp.log(n), n, sp.oo)
    if p == 1:
        C = sp.limit(un * n, n, sp.oo)
        if C.is_real and C > 0 and C != sp.oo:
            return {
                "status": "DIVERGES",
                "test_used": "Harmonic Series Test",
                "reason": "Harmonic series (equivalent to 1/n): p = 1, always diverges"
            }
    return {
        "status": "INCONCLUSIVE",
        "test_used": "Harmonic Series Test",
        "reason": "Not a harmonic series"
    }
