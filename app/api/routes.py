from fastapi import FastAPI, HTTPException 
from app.schemas.series import SeriesAnalysisRequest, SeriesAnalysisResponse
from app.engine.solver import analyze_series


app = FastAPI()

@app.get("/health", summary = "Engine Health check") 
def health_check():
    return {"status": "ok"}

@app.post("/analyze", response_model=SeriesAnalysisResponse, summary= "Anlyse Series Convergence/Divergence")
def series_anlyzer(request : SeriesAnalysisRequest):
    if not request.expression.strip(): 
        raise HTTPException(status_code=400, 
        detail="Expression string cannot be empty",
        )

    result = analyze_series(request.expression)
    return SeriesAnalysisResponse(**result)