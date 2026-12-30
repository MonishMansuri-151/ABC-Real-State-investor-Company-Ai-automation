# app/api/routes/ai.py
"""AI routes — Phase 08 full implementation."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import verify_api_key
from app.models import AIAnalysis
from app.schemas.ai import (
    AnalyzeRequest,
    AnomalyResponse,
    ApprovalRequest,
    InsightResponse,
    ForecastResponse,
)
from app.services.ai_service import (
    run_ai_analysis,
    generate_insights,
    generate_forecast,
)
from app.services.audit_service import log_action

router = APIRouter(
    prefix="/api/v1/ai",
    tags=["ai"],
    dependencies=[Depends(verify_api_key)],
)


@router.post("/analyze")
def analyze(payload: AnalyzeRequest, db: Session = Depends(get_db)):
    """Anomaly detection run karo — Layer 1 rules + Layer 2 explanation."""
    result = run_ai_analysis(db, payload.project_id)
    return result


@router.get("/anomalies", response_model=list[AnomalyResponse])
def list_anomalies(db: Session = Depends(get_db)):
    """Flagged anomalies (pending approval)."""
    return (
        db.query(AIAnalysis)
        .filter(AIAnalysis.status == "pending")
        .order_by(AIAnalysis.created_at.desc())
        .all()
    )


@router.post("/approve/{analysis_id}")
def approve_analysis(
    analysis_id: int,
    payload: ApprovalRequest,
    db: Session = Depends(get_db),
):
    """Human approve/reject — AI output direct apply nahi hota."""
    analysis = db.query(AIAnalysis).filter(AIAnalysis.id == analysis_id).first()
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    if payload.status not in ("approved", "rejected"):
        raise HTTPException(status_code=400, detail="Status must be approved/rejected")

    analysis.status = payload.status
    db.commit()
    db.refresh(analysis)

    # Audit log — approval record
    log_action(
        db,
        action="approve" if payload.status == "approved" else "reject",
        entity="analysis",
        entity_id=analysis.id,
        details={"status": payload.status},
    )

    return {"id": analysis.id, "status": analysis.status}


@router.get("/insights", response_model=InsightResponse)
def get_insights(project_id: int, db: Session = Depends(get_db)):
    """AI-generated financial summary."""
    insights = generate_insights(db, project_id)
    return InsightResponse(project_id=project_id, insights=insights)


@router.get("/forecast/{project_id}", response_model=ForecastResponse)
def get_forecast(project_id: int, db: Session = Depends(get_db)):
    """Cash flow forecast — trend-based + LLM commentary."""
    result = generate_forecast(db, project_id)
    return ForecastResponse(
        project_id=project_id,
        forecast=result["forecast"],
        commentary=result["commentary"],
    )