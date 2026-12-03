# AlembertAPI 
![]([Banner](https://raw.githubusercontent.com/pinaza-h/AlembertAPI/refs/heads/main/Gemini_Generated_Image_oranlvoranlvoran.png))
**AlembertAPI** is a high-performance Numerical Series Solver Engine & REST API built with **FastAPI**, **SymPy**, and **Pydantic** for analyzing mathematical series ($\sum u_n$).

Given any general term $u_n$, AlembertAPI runs it through a 7-step mathematical theorem pipeline in strict logical order, determining whether the series converges or diverges along with detailed mathematical justifications and execution benchmarks.

---

##  Features

-  **Automated 7-Step Solver Pipeline**:
  1. **Divergence Grossière Test** ($\lim_{n \to +\infty} u_n \neq 0$)
  2. **Geometric Series Test** ($c \cdot r^n$)
  3. **Harmonic Series Test** ($\frac{1}{an+b}$)
  4. **Riemann Series Test** ($\frac{1}{n^p}$)
  5. **Cauchy Root Test** ($\lim \sqrt[n]{|u_n|}$)
  6. **D'Alembert Ratio Test** ($\lim |\frac{u_{n+1}}{u_n}|$)
  7. **Telescoping Series Test** ($\sum u_n = S$)
-  **Flexible Input Parsing**: Automatically supports human math syntax like `5n` (implicit multiplication) and `n^2` power notation.
-  **Interactive OpenAPI / Swagger Documentation**: Available out of the box at `/docs`.
-  **Strict Pydantic Validation & Microsecond Benchmarks**: Type-safe REST request/response schemas with execution time tracking.

---

##  Project Architecture

```
AlembertAPI/
├── app/
│   ├── main.py                   # FastAPI application initialization & Swagger config
│   ├── core/
│   │   └── config.py             # App metadata & global SymPy symbol 'n'
│   ├── engine/
│   │   ├── parser.py             # SymPy expression parser (supports '5n', 'n^2')
│   │   ├── solver.py             # 7-step pipeline orchestrator
│   │   └── tests/                # Modular mathematical series tests
│   │       ├── divergence.py     # Step 1: Divergence Grossière
│   │       ├── geometric.py      # Step 2: Geometric Series
│   │       ├── harmonic.py       # Step 3: Harmonic Series
│   │       ├── riemann.py        # Step 4: Riemann Series
│   │       ├── cauchy.py         # Step 5: Cauchy Root Test
│   │       ├── dalembert.py      # Step 6: D'Alembert Ratio Test
│   │       └── telescoping.py    # Step 7: Telescoping Series
│   ├── schemas/
│   │   └── series.py             # Pydantic request & response models
│   └── api/
│       └── routes.py             # FastAPI REST endpoints
├── main.py                       # Uvicorn application server runner
├── pyproject.toml                # Project configuration & dependencies
└── README.md                     # Documentation
```

---

##  Quick Start

### 1. Installation

Clone the repository and install dependencies using `uv` or `pip`:

```powershell
git clone https://github.com/your-username/AlembertAPI.git
cd AlembertAPI
uv sync
```

### 2. Launch the API Server

```powershell
uv run python main.py
```

Open **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)** in your web browser to interactively test endpoints using Swagger UI!

---

##  API Endpoint Reference

### `POST /analyze`

Analyzes a general term $u_n$ of a mathematical series.

#### Request Body
```json
{
  "expression": "1/2^n"
}
```

#### Response (200 OK)
```json
{
  "expression": "1/2^n",
  "status": "CONVERGES",
  "test_used": "Geometric Series Test",
  "reason": "Geometric series with common ratio |r| = 1/2 < 1",
  "execution_time_ms": 14.25
}
```

### `GET /health`

Engine health check endpoint.

#### Response (200 OK)
```json
{
  "status": "ok"
}
```

---

