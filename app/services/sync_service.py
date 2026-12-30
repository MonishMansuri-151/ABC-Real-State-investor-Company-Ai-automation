# app/services/sync_service.py
"""
Sync service — Google Sheets → MySQL pipeline.

Flow:
1. Sheets se 4 tabs read karo
2. Har row validate karo (Pydantic)
3. Dedup check — sheet_row_id already hai?
4. Valid + new rows MySQL mein insert
5. Audit log entry
"""

import logging
from typing import Any

from sqlalchemy.orm import Session

from app.models import (
    Investor,
    Project,
    Investment,
    Transaction,
    BudgetItem,
)
from app.services.sheets_service import sheets_service
from app.services.validation_service import (
    InvestorRow,
    ProjectRow,
    TransactionRow,
    BudgetRow,
    validate_rows,
)
from app.services.audit_service import log_action

logger = logging.getLogger(__name__)


def _generate_sheet_row_id(tab_name: str, row_index: int) -> str:
    """
    Sheet row ka unique ID generate karo.
    Format: "{TabName}-{row_number}" — e.g., "Transactions-1"
    Row index 1-based hai (header row 0 hai).
    """
    return f"{tab_name}-{row_index}"


def sync_investors(db: Session, rows: list[dict[str, Any]]) -> dict[str, int]:
    """Investors tab sync."""
    stats = {"fetched": len(rows), "inserted": 0, "skipped": 0, "errors": 0}
    valid, errors = validate_rows(rows, InvestorRow)
    stats["errors"] = len(errors)

    for model in valid:
        # Email se dedup — already exist?
        existing = db.query(Investor).filter(Investor.email == model.email).first()
        if existing:
            stats["skipped"] += 1
            continue

        investor = Investor(name=model.name, email=model.email)
        db.add(investor)
        stats["inserted"] += 1

    db.commit()
    return stats


def sync_projects(db: Session, rows: list[dict[str, Any]]) -> dict[str, int]:
    """Projects tab sync."""
    stats = {"fetched": len(rows), "inserted": 0, "skipped": 0, "errors": 0}
    valid, errors = validate_rows(rows, ProjectRow)
    stats["errors"] = len(errors)

    for model in valid:
        # Name se dedup — already exist?
        existing = db.query(Project).filter(Project.name == model.name).first()
        if existing:
            stats["skipped"] += 1
            continue

        project = Project(
            name=model.name,
            description=model.description,
            budget_total=model.budget_total,
            start_date=model.start_date,
        )
        db.add(project)
        stats["inserted"] += 1

    db.commit()
    return stats


def sync_transactions(db: Session, rows: list[dict[str, Any]]) -> dict[str, int]:
    """Transactions tab sync — dedup with sheet_row_id."""
    stats = {"fetched": len(rows), "inserted": 0, "skipped": 0, "errors": 0}
    valid, errors = validate_rows(rows, TransactionRow)
    stats["errors"] = len(errors)

    for i, model in enumerate(valid, start=1):
        # sheet_row_id generate karo
        row_id = _generate_sheet_row_id("Transactions", i)

        # Dedup — sheet_row_id already exist?
        existing = (
            db.query(Transaction)
            .filter(Transaction.sheet_row_id == row_id)
            .first()
        )
        if existing:
            stats["skipped"] += 1
            continue

        # Project name se project_id dhundho
        project = db.query(Project).filter(Project.name == model.project_name).first()
        if not project:
            stats["errors"] += 1
            logger.warning("Project not found: %s", model.project_name)
            continue

        tx = Transaction(
            project_id=project.id,
            type=model.type,
            category=model.category,
            amount=model.amount,
            date=model.date,
            description=model.description,
            sheet_row_id=row_id,
            validated=True,  # validation pass ho gaya
        )
        db.add(tx)
        stats["inserted"] += 1

    db.commit()
    return stats


def sync_budgets(db: Session, rows: list[dict[str, Any]]) -> dict[str, int]:
    """Budgets tab sync."""
    stats = {"fetched": len(rows), "inserted": 0, "skipped": 0, "errors": 0}
    valid, errors = validate_rows(rows, BudgetRow)
    stats["errors"] = len(errors)

    for model in valid:
        project = db.query(Project).filter(Project.name == model.project_name).first()
        if not project:
            stats["errors"] += 1
            logger.warning("Project not found: %s", model.project_name)
            continue

        # Dedup — project + category already exist?
        existing = (
            db.query(BudgetItem)
            .filter(
                BudgetItem.project_id == project.id,
                BudgetItem.category == model.category,
            )
            .first()
        )
        if existing:
            stats["skipped"] += 1
            continue

        budget = BudgetItem(
            project_id=project.id,
            category=model.category,
            budgeted_amount=model.budgeted_amount,
        )
        db.add(budget)
        stats["inserted"] += 1

    db.commit()
    return stats


def run_full_sync(db: Session) -> dict[str, Any]:
    """
    Poora sync — 4 tabs.

    Returns: aggregated sync report
    """
    logger.info("Starting full sync from Google Sheets")
    data = sheets_service.read_all_tabs()

    total = {"fetched": 0, "inserted": 0, "skipped": 0, "errors": 0}
    all_errors = []

    # Order important: Investors → Projects → Transactions → Budgets
    # Kyunki transactions/budgets projects pe depend karte hain
    for tab_name, sync_fn in [
        ("Investors", sync_investors),
        ("Projects", sync_projects),
        ("Transactions", sync_transactions),
        ("Budgets", sync_budgets),
    ]:
        tab_rows = data.get(tab_name, [])
        stats = sync_fn(db, tab_rows)
        total["fetched"] += stats["fetched"]
        total["inserted"] += stats["inserted"]
        total["skipped"] += stats["skipped"]
        total["errors"] += stats["errors"]
        logger.info("Tab %s: %s", tab_name, stats)

    # Audit log
    log_action(
        db,
        action="sync",
        entity="system",
        details={
            "rows_fetched": total["fetched"],
            "rows_inserted": total["inserted"],
            "rows_skipped": total["skipped"],
            "rows_errors": total["errors"],
        },
    )

    logger.info("Sync complete: %s", total)
    return {
        "rows_fetched": total["fetched"],
        "rows_inserted": total["inserted"],
        "rows_skipped": total["skipped"],
        "rows_errors": total["errors"],
        "errors": all_errors,
    }