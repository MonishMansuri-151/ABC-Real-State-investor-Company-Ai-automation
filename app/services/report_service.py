# app/services/report_service.py
"""
Report service — charts generate karta hai.
Matplotlib + Seaborn, headless (Agg backend).
Charts reports/ folder mein save hote hain.
"""

import logging
import os
from datetime import datetime
from decimal import Decimal
from typing import Any

import matplotlib
matplotlib.use("Agg")  # Headless backend — GUI nahi chahiye

import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy.orm import Session

from app.models import Investor, Investment, Project, Transaction

logger = logging.getLogger(__name__)

# Reports folder — agar nahi hai toh banao
REPORTS_DIR = "reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

# Seaborn style — prettier defaults
sns.set_style("whitegrid")


def _save_chart(fig, filename: str) -> str:
    """Figure ko save karo, path return karo."""
    path = os.path.join(REPORTS_DIR, filename)
    fig.savefig(path, bbox_inches="tight", dpi=100)
    plt.close(fig)  # Memory free karo — important!
    logger.info("Chart saved: %s", path)
    return path


def generate_investment_pie(db: Session) -> str:
    """
    Investment split pie chart — investor-wise.
    """
    investments = db.query(Investment).all()
    if not investments:
        return ""

    # Investor-wise total
    investor_totals: dict[int, Decimal] = {}
    for inv in investments:
        investor_totals[inv.investor_id] = investor_totals.get(
            inv.investor_id, Decimal("0")
        ) + inv.amount

    # Investor names
    labels = []
    sizes = []
    for investor_id, total in investor_totals.items():
        investor = db.query(Investor).filter(Investor.id == investor_id).first()
        labels.append(investor.name if investor else f"Investor {investor_id}")
        sizes.append(float(total))

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        colors=sns.color_palette("pastel"),
    )
    ax.set_title("Investment Split by Investor", fontsize=14)

    return _save_chart(fig, "investment_pie.png")


def generate_expense_bar(db: Session) -> str:
    """
    Category-wise expense comparison — bar chart.
    """
    transactions = (
        db.query(Transaction)
        .filter(Transaction.type == "expense")
        .all()
    )
    if not transactions:
        return ""

    # Category-wise total
    category_totals: dict[str, Decimal] = {}
    for tx in transactions:
        category_totals[tx.category] = category_totals.get(
            tx.category, Decimal("0")
        ) + tx.amount

    categories = list(category_totals.keys())
    amounts = [float(v) for v in category_totals.values()]

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(x=categories, y=amounts, ax=ax, palette="viridis")
    ax.set_title("Expenses by Category", fontsize=14)
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount ($)")
    plt.xticks(rotation=45)

    return _save_chart(fig, "expense_bar.png")


def generate_cashflow_line(db: Session) -> str:
    """
    Monthly cash flow trend — line chart.
    """
    transactions = db.query(Transaction).all()
    if not transactions:
        return ""

    # Monthly aggregation
    monthly: dict[str, dict[str, float]] = {}
    for tx in transactions:
        month = str(tx.date)[:7]  # "2024-01"
        if month not in monthly:
            monthly[month] = {"in": 0.0, "out": 0.0}
        if tx.type == "income":
            monthly[month]["in"] += float(tx.amount)
        else:
            monthly[month]["out"] += float(tx.amount)

    months = sorted(monthly.keys())
    money_in = [monthly[m]["in"] for m in months]
    money_out = [monthly[m]["out"] for m in months]
    balance = [monthly[m]["in"] - monthly[m]["out"] for m in months]

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(months, money_in, marker="o", label="Money In", color="green")
    ax.plot(months, money_out, marker="o", label="Money Out", color="red")
    ax.plot(months, balance, marker="o", label="Balance", color="blue", linestyle="--")
    ax.set_title("Monthly Cash Flow", fontsize=14)
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount ($)")
    ax.legend()
    plt.xticks(rotation=45)

    return _save_chart(fig, "cashflow_line.png")


def generate_anomaly_scatter(db: Session) -> str:
    """
    Anomaly scatter — transaction amounts scatter plot.
    Phase 08 mein AI anomalies ke saath full hoga.
    Abhi simple scatter — amount vs date.
    """
    transactions = db.query(Transaction).all()
    if not transactions:
        return ""

    dates = [tx.date for tx in transactions]
    amounts = [float(tx.amount) for tx in transactions]
    types = [tx.type for tx in transactions]

    fig, ax = plt.subplots(figsize=(10, 6))
    colors = {"income": "green", "expense": "red"}
    for t in ["income", "expense"]:
        x = [dates[i] for i in range(len(types)) if types[i] == t]
        y = [amounts[i] for i in range(len(types)) if types[i] == t]
        if x:
            ax.scatter(x, y, label=t.capitalize(), color=colors[t], alpha=0.7)

    ax.set_title("Transaction Amounts (Anomaly Detection Base)", fontsize=14)
    ax.set_xlabel("Date")
    ax.set_ylabel("Amount ($)")
    ax.legend()

    return _save_chart(fig, "anomaly_scatter.png")


def generate_all_charts(db: Session) -> list[dict[str, str]]:
    """
    Saare 4 charts generate karo.
    Return: [{"name": "investment_pie", "path": "reports/investment_pie.png"}, ...]
    """
    charts = []
    for name, fn in [
        ("investment_pie", generate_investment_pie),
        ("expense_bar", generate_expense_bar),
        ("cashflow_line", generate_cashflow_line),
        ("anomaly_scatter", generate_anomaly_scatter),
    ]:
        try:
            path = fn(db)
            if path:
                charts.append({"name": name, "path": path})
        except Exception as e:
            logger.error("Chart %s failed: %s", name, e)

    return charts


# app/services/report_service.py — ye function add karo

def generate_investor_statement(db: Session, investor_id: int) -> dict[str, Any]:
    """
    Investor ka complete statement — JSON mein.
    - Total investment
    - Ownership % per project
    - Distributions
    """
    investor = db.query(Investor).filter(Investor.id == investor_id).first()
    if not investor:
        return {}

    investments = (
        db.query(Investment).filter(Investment.investor_id == investor_id).all()
    )
    total_investment = sum(i.amount for i in investments)

    # Project-wise ownership
    ownership = {}
    for inv in investments:
        project = db.query(Project).filter(Project.id == inv.project_id).first()
        if project:
            # Total investment in that project
            project_total = (
                db.query(Investment)
                .filter(Investment.project_id == project.id)
                .all()
            )
            total = sum(i.amount for i in project_total)
            if total > 0:
                pct = (inv.amount / total) * Decimal("100")
                ownership[project.name] = float(pct.quantize(Decimal("0.01")))

    return {
        "investor_id": investor.id,
        "name": investor.name,
        "email": investor.email,
        "total_investment": float(total_investment),
        "ownership": ownership,
        "generated_at": datetime.now().isoformat(),
    }