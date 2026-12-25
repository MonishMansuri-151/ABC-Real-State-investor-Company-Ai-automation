# scripts/smoke_test.py
"""
Smoke test — verify karta hai:
1. Investor create
2. Project create
3. Transaction insert
4. Duplicate sheet_row_id DB-level pe BLOCK hota hai (dedup proof)

Idempotent: har run se pehle test data delete karta hai.
"""

from decimal import Decimal
from datetime import date

from sqlalchemy import text
from app.core.database import SessionLocal
from app.models import Investor, Project, Transaction


def cleanup(db):
    """Purana test data delete karo — taaki har run fresh ho."""
    # Order important hai — FK constraints ki wajah se
    # Pehle child tables, phir parent tables
    db.execute(text("DELETE FROM transactions"))
    db.execute(text("DELETE FROM investments"))
    db.execute(text("DELETE FROM distributions"))
    db.execute(text("DELETE FROM budget_items"))
    db.execute(text("DELETE FROM projects"))
    db.execute(text("DELETE FROM investors"))
    db.commit()
    print("🧹 Test data cleaned")


def main():
    db = SessionLocal()
    try:
        cleanup(db)

        # 1. Investor banao
        investor = Investor(name="Investor A", email="a@test.com")
        db.add(investor)
        db.commit()
        db.refresh(investor)
        print(f"✅ Investor created: id={investor.id}, name={investor.name}")

        # 2. Project banao
        project = Project(
            name="Test Project",
            description="Smoke test project",
            budget_total=Decimal("100000.00"),
            start_date=date.today(),
        )
        db.add(project)
        db.commit()
        db.refresh(project)
        print(f"✅ Project created: id={project.id}, name={project.name}")

        # 3. Transaction insert karo
        t1 = Transaction(
            project_id=project.id,
            type="expense",
            category="Labour",
            amount=Decimal("5000.00"),
            date=date.today(),
            description="Labour payment",
            sheet_row_id="ROW-001",
        )
        db.add(t1)
        db.commit()
        print(f"✅ Transaction created: id={t1.id}, row_id={t1.sheet_row_id}")

        # 4. Duplicate — same sheet_row_id. Ye FAIL hona chahiye.
        t2 = Transaction(
            project_id=project.id,
            type="expense",
            category="Labour",
            amount=Decimal("5000.00"),
            date=date.today(),
            description="Duplicate attempt",
            sheet_row_id="ROW-001",
        )
        try:
            db.add(t2)
            db.commit()
            print("❌ BUG: Duplicate allowed! UNIQUE constraint missing?")
        except Exception as e:
            db.rollback()
            print(f"✅ Duplicate blocked by DB: {type(e).__name__}")
            print("   → Dedup ka DB-level guarantee kaam kar raha hai")

    finally:
        db.close()


if __name__ == "__main__":
    main()