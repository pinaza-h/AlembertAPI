import sympy as sp
from app.core.config import n

def check_dalembert(un):
    rapport = sp.Abs(sp.simplify(un.subs(n, n + 1) / un))
    l_rapport = sp.limit(rapport, n, sp.oo)
    if l_rapport < 1:
        return {
            "status": "CONVERGES",
            "test_used": "D'Alembert Ratio Test",
            "reason": f"Limit |u_{{n+1}}/u_n| = {l_rapport} < 1 means it Converges"
        }
    elif l_rapport > 1:
        return {
            "status": "DIVERGES",
            "test_used": "D'Alembert Ratio Test",
            "reason": f"Limit |u_{{n+1}}/u_n| = {l_rapport} > 1 means it Diverges"
        }
    else:
        return {
            "status": "INCONCLUSIVE",
            "test_used": "D'Alembert Ratio Test",
            "reason": "D'Alembert Test is Inconclusive"
        }
