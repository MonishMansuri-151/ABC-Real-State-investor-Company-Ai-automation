# app/api/deps.py
"""
FastAPI dependencies.
- get_db: har request ke liye DB session
"""

from typing import Generator
from sqlalchemy.orm import Session

from app.core.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    DB session dependency.
    FastAPI ye function call karta hai har request pe.
    Request ke end mein session close ho jata hai (finally block).
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()