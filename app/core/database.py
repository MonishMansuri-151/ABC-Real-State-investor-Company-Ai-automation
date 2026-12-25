# app/core/database.py
"""
Database connection setup.
- engine: MySQL se connection pool
- SessionLocal: har request ke liye naya session
- Base: saare SQLAlchemy models isse inherit karenge
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.core.config import settings


# Engine = connection pool ka manager.
# pool_pre_ping=True: insert se pehle connection alive hai? check karo.
#   MySQL 8hr idle timeout pe connection drop kar deta hai — ye usse bachata hai.
# echo=settings.DB_ECHO: True ho toh har SQL query terminal pe print hoti hai (debugging).
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=settings.DB_ECHO,
)


# SessionLocal = session factory.
# Har request/operation ke liye naya session banega:
#   db = SessionLocal()
# autoflush=False: explicit control — jab chahein tab flush karein
# autocommit=False: explicit commit — data accidentally save na ho jaye
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """
    Base class for all ORM models.
    SQLAlchemy 2.0 style — DeclarativeBase use karte hain.
    Har model `class Investor(Base)` isse inherit karega.
    """
    pass