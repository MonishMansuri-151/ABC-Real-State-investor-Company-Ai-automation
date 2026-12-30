# app/api/routes/transactions.py
"""Transaction routes."""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import verify_api_key
from app.models import Transaction
from app.schemas.transaction import TransactionCreate, TransactionResponse

router = APIRouter(
    prefix="/api/v1/transactions",
    tags=["transactions"],
    dependencies=[Depends(verify_api_key)],
)


@router.get("", response_model=list[TransactionResponse])
def list_transactions(
    project_id: int | None = Query(None),
    type: str | None = Query(None),
    db: Session = Depends(get_db),
):
    """Transactions list — filter by project/type."""
    query = db.query(Transaction)
    if project_id:
        query = query.filter(Transaction.project_id == project_id)
    if type:
        query = query.filter(Transaction.type == type)
    return query.all()


@router.post("", response_model=TransactionResponse, status_code=201)
def create_transaction(payload: TransactionCreate, db: Session = Depends(get_db)):
    """Naya transaction banao."""
    # Duplicate sheet_row_id check
    existing = (
        db.query(Transaction)
        .filter(Transaction.sheet_row_id == payload.sheet_row_id)
        .first()
    )
    if existing:
        raise HTTPException(status_code=409, detail="sheet_row_id already exists")

    tx = Transaction(**payload.model_dump(), validated=True)
    db.add(tx)
    db.commit()
    db.refresh(tx)
    return tx