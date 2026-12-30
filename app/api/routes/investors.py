# app/api/routes/investors.py
"""Investor CRUD routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import verify_api_key
from app.models import Investor
from app.schemas.investor import InvestorCreate, InvestorResponse

router = APIRouter(
    prefix="/api/v1/investors",
    tags=["investors"],
    dependencies=[Depends(verify_api_key)],  # sab routes pe API key check
)


@router.post("", response_model=InvestorResponse, status_code=201)
def create_investor(payload: InvestorCreate, db: Session = Depends(get_db)):
    """Naya investor banao."""
    # Duplicate email check
    existing = db.query(Investor).filter(Investor.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email already exists")

    investor = Investor(name=payload.name, email=payload.email)
    db.add(investor)
    db.commit()
    db.refresh(investor)
    return investor


@router.get("", response_model=list[InvestorResponse])
def list_investors(db: Session = Depends(get_db)):
    """Saare investors list karo."""
    return db.query(Investor).all()


@router.get("/{investor_id}", response_model=InvestorResponse)
def get_investor(investor_id: int, db: Session = Depends(get_db)):
    """Ek investor detail."""
    investor = db.query(Investor).filter(Investor.id == investor_id).first()
    if not investor:
        raise HTTPException(status_code=404, detail="Investor not found")
    return investor