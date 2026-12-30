# app/api/routes/reports.py
"""Report routes — Phase 07 mein full charts."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.api.deps import get_db
from app.core.security import verify_api_key
from app.models import Investor, Project, Transaction, Investment
from app.schemas.report import SummaryResponse

router = APIRouter(
    prefix="/api/v1/reports",
    tags=["reports"],
    dependencies=[Depends(verify_api_key)],
)


@router.get("/summary", response_model=SummaryResponse)
def get_summary(db: Session = Depends(get_db)):
    """Full financial snapshot."""
    total_investors = db.query(func.count(Investor.id)).scalar() or 0
    total_projects = db.query(func.count(Project.id)).scalar() or 0
    total_investment = db.query(func.coalesce(func.sum(Investment.amount), 0)).scalar()

    revenue = (
        db.query(func.coalesce(func.sum(Transaction.amount), 0))
        .filter(Transaction.type == "income")
        .scalar()
    )
    expenses = (
        db.query(func.coalesce(func.sum(Transaction.amount), 0))
        .filter(Transaction.type == "expense")
        .scalar()
    )

    return SummaryResponse(
        total_investors=total_investors,
        total_projects=total_projects,
        total_investment=total_investment,
        total_revenue=revenue,
        total_expenses=expenses,
        total_profit=revenue - expenses,
        total_cash_balance=revenue - expenses,
    )
    
# app/api/routes/reports.py
"""Report routes — Phase 07 full implementation."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.api.deps import get_db
from app.core.security import verify_api_key
from app.models import Investor, Project, Transaction, Investment
from app.schemas.report import (
    SummaryResponse,
    InvestorReportResponse,
    ChartResponse,
)
from app.services.report_service import (
    generate_all_charts,
    generate_investor_statement,
)

router = APIRouter(
    prefix="/api/v1/reports",
    tags=["reports"],
    dependencies=[Depends(verify_api_key)],
)


@router.get("/summary", response_model=SummaryResponse)
def get_summary(db: Session = Depends(get_db)):
    """Full financial snapshot."""
    total_investors = db.query(func.count(Investor.id)).scalar() or 0
    total_projects = db.query(func.count(Project.id)).scalar() or 0
    total_investment = db.query(func.coalesce(func.sum(Investment.amount), 0)).scalar()

    revenue = (
        db.query(func.coalesce(func.sum(Transaction.amount), 0))
        .filter(Transaction.type == "income")
        .scalar()
    )
    expenses = (
        db.query(func.coalesce(func.sum(Transaction.amount), 0))
        .filter(Transaction.type == "expense")
        .scalar()
    )

    return SummaryResponse(
        total_investors=total_investors,
        total_projects=total_projects,
        total_investment=total_investment,
        total_revenue=revenue,
        total_expenses=expenses,
        total_profit=revenue - expenses,
        total_cash_balance=revenue - expenses,
    )


@router.get("/charts", response_model=ChartResponse)
def get_charts(db: Session = Depends(get_db)):
    """Saare 4 charts generate karo — paths return."""
    charts = generate_all_charts(db)
    return ChartResponse(charts=charts)


@router.get("/investor/{investor_id}", response_model=InvestorReportResponse)
def get_investor_report(investor_id: int, db: Session = Depends(get_db)):
    """Investor statement — JSON."""
    statement = generate_investor_statement(db, investor_id)
    if not statement:
        raise HTTPException(status_code=404, detail="Investor not found")
    return statement