import sympy as sp 
from sympy.parsing.sympy_parser import standard_transformations, implicit_multiplication_application, convert_xor

# App Metadata
APP_TITLE = "AlembertAPI"
APP_VERSION = "0.1.0"
APP_DESCRIPTION = "Numerical Series Solver Engine & REST API (Séries Numériques ∑ u_n)"

# Global SymPy Symbol for Series index n
n = sp.symbols('n', integer=True, positive=True)

# Transformations for human math input (5n -> 5*n, n^2 -> n**2)
transformations = standard_transformations + (implicit_multiplication_application, convert_xor)