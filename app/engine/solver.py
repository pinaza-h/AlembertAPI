import time
from app.engine.parser import parse_series_expression
from app.engine.tests.divergence import check_divergence
from app.engine.tests.geometric import check_geometric
from app.engine.tests.harmonic import check_harmonic
from app.engine.tests.riemann import check_riemann
from app.engine.tests.cauchy import check_cauchy
from app.engine.tests.dalembert import check_dalembert
from app.engine.tests.telescoping import check_telescoping

def analyze_series(expression_str: str) -> dict:
    start_time = time.perf_counter()
    
    # 1. Parse the string expression into a SymPy object
    try:
        un = parse_series_expression(expression_str)
    except Exception as e:
        execution_time_ms = round((time.perf_counter() - start_time) * 1000, 2)
        return {
            "expression": expression_str,
            "status": "ERROR",
            "test_used": "Parser Error",
            "reason": f"Could not parse expression: {str(e)}",
            "execution_time_ms": execution_time_ms
        }

    # 2. Run tests in strict mathematical order
    tests = [
        check_divergence,
        check_geometric,
        check_harmonic,
        check_riemann,
        check_cauchy,
        check_dalembert,
        check_telescoping
    ]

    for test_fn in tests:
        result = test_fn(un)
        if result["status"] != "INCONCLUSIVE":
            execution_time_ms = round((time.perf_counter() - start_time) * 1000, 2)
            return {
                "expression": expression_str,
                "status": result["status"],
                "test_used": result["test_used"],
                "reason": result["reason"],
                "execution_time_ms": execution_time_ms
            }

    execution_time_ms = round((time.perf_counter() - start_time) * 1000, 2)
    return {
        "expression": expression_str,
        "status": "INCONCLUSIVE",
        "test_used": "All Tests Exhausted",
        "reason": "All 7 mathematical theorems were inconclusive.",
        "execution_time_ms": execution_time_ms
    }
