from pydantic import BaseModel, Field


class SeriesAnalysisRequest(BaseModel):
    expression: str = Field(..., description="The mathematical expression to analyze")

class SeriesAnalysisResponse(BaseModel):
    expression: str = Field(..., description="The original mathematical expression")
    status: str = Field(..., description="The status of the analysis")
    test_used: str = Field(..., description="The test used to analyze the expression")
    reason: str = Field(..., description="The reason for the analysis")
    execution_time_ms: float = Field(..., description="The execution time in milliseconds")
