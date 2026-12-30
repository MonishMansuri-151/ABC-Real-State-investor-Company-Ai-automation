# app/schemas/ai.py
"""AI analysis schemas."""

from pydantic import BaseModel


class AnalyzeRequest(BaseModel):
    project_id: int


class AnomalyResponse(BaseModel):
    id: int
    analysis_type: str
    subject_ref: str
    result_json: dict
    ai_model: str | None
    status: str


class ApprovalRequest(BaseModel):
    status: str  # "approved" or "rejected"


class InsightResponse(BaseModel):
    project_id: int
    insights: str


class ForecastResponse(BaseModel):
    project_id: int
    forecast: list[dict]
    commentary: str