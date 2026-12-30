# app/api/routes/calculations.py
"""Financial calculation routes — Phase 04 engine ko call karte hain."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import verify_api_key
from app.models import Investment, Project, Transaction
from app.schemas.calculation import (
    OwnershipResponse,
    ProfitResponse,
    DistributionRequest,
    DistributionResponse,
    CashflowResponse,
    VarianceResponse,
)
from app.services.financial import (
    calculate_ownership,
    calculate_profit,
    calculate_distribution,
    calculate_cashflow,
    calculate_variance,
)

router = APIRouter(
    prefix="/api/v1/calculations",
    tags=["calculations"],
    dependencies=[Depends(verify_api_key)],
)


@router.get("/ownership/{project_id}", response_model=OwnershipResponse)
def get_ownership(project_id: int, db: Session = Depends(get_db)):
    """Investor-wise ownership %."""
    investments = (
        db.query(Investment).filter(Investment.project_id == project_id).all()
    )
    if not investments:
        raise HTTPException(status_code=404, detail="No investments found")

    data = [{"investor_id": i.investor_id, "amount": i.amount} for i in investments]
    ownership = calculate_ownership(data)
    total = sum(i.amount for i in investments)

    return OwnershipResponse(
        project_id=project_id,
        total_investment=total,
        ownership=ownership,
    )


@router.get("/profit/{project_id}", response_model=ProfitResponse)
def get_profit(project_id: int, db: Session = Depends(get_db)):
    """Revenue, expenses, profit."""
    transactions = (
        db.query(Transaction).filter(Transaction.project_id == project_id).all()
    )
    data = [{"type": t.type, "amount": t.amount} for t in transactions]
    result = calculate_profit(data)

    return ProfitResponse(project_id=project_id, **result)


@router.post("/distribution", response_model=list[DistributionResponse])
def create_distribution(payload: DistributionRequest, db: Session = Depends(get_db)):
    """Profit distribution — ownership % ke hisaab se."""
    investments = (
        db.query(Investment)
        .filter(Investment.project_id == payload.project_id)
        .all()
    )
    if not investments:
        raise HTTPException(status_code=404, detail="No investments found")

    data = [{"investor_id": i.investor_id, "amount": i.amount} for i in investments]
    ownership = calculate_ownership(data)
    distributions = calculate_distribution(payload.profit, ownership)

    return [DistributionResponse(**d) for d in distributions]


@router.get("/cashflow/{project_id}", response_model=CashflowResponse)
def get_cashflow(project_id: int, db: Session = Depends(get_db)):
    """Monthly cash flow."""
    transactions = (
        db.query(Transaction).filter(Transaction.project_id == project_id).all()
    )
    data = [{"date": str(t.date), "type": t.type, "amount": t.amount} for t in transactions]
    monthly = calculate_cashflow(data)

    return CashflowResponse(project_id=project_id, monthly=monthly)


@router.get("/budget/variance/{project_id}", response_model=VarianceResponse)
def get_variance(project_id: int, db: Session = Depends(get_db)):
    """Budget vs actual variance."""
    from app.models import BudgetItem

    budget_items = (
        db.query(BudgetItem).filter(BudgetItem.project_id == project_id).all()
    )
    transactions = (
        db.query(Transaction)
        .filter(Transaction.project_id == project_id, Transaction.type == "expense")
        .all()
    )

    b_data = [{"category": b.category, "budgeted_amount": b.budgeted_amount} for b in budget_items]
    t_data = [{"category": t.category, "type": t.type, "amount": t.amount} for t in transactions]
    result = calculate_variance(b_data, t_data)

    return VarianceResponse(project_id=project_id, categories=result)