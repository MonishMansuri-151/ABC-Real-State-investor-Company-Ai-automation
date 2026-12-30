# app/services/ai_service.py
"""
AI service — 2-layer design.
Layer 1: Python rules (deterministic) — anomaly flag
Layer 2: LLM (Groq) — explanation, insights, forecast commentary

STRICT: Financial numbers kabhi LLM se nahi — sirf explanation.
"""

import json
import logging
import os
from decimal import Decimal
from typing import Any

from groq import Groq
from sqlalchemy.orm import Session

from app.models import (
    AIAnalysis,
    BudgetItem,
    Project,
    Transaction,
)
from app.services.audit_service import log_action

logger = logging.getLogger(__name__)

# Groq client — singleton
_groq_client: Groq | None = None


def _get_groq_client() -> Groq | None:
    """Groq client lazy-init. Key nahi hai toh None."""
    global _groq_client
    if _groq_client is None:
        api_key = os.environ.get("GROQ_API_KEY")
        if api_key:
            _groq_client = Groq(api_key=api_key)
    return _groq_client


# ============================================
# Layer 1: Python Rules (Deterministic)
# ============================================

def detect_anomalies_rules(db: Session, project_id: int) -> list[dict[str, Any]]:
    """
    Layer 1 — Python rules se anomalies detect karo.
    Deterministic — same data, same result.

    Rules:
    1. amount > 3 × category average
    2. exact duplicate (description + amount)
    3. budget deviation > 20%
    """
    anomalies = []

    transactions = (
        db.query(Transaction).filter(Transaction.project_id == project_id).all()
    )
    if not transactions:
        return anomalies

    # Category-wise average
    category_totals: dict[str, Decimal] = {}
    category_counts: dict[str, int] = {}
    for tx in transactions:
        cat = tx.category
        category_totals[cat] = category_totals.get(cat, Decimal("0")) + tx.amount
        category_counts[cat] = category_counts.get(cat, 0) + 1

    category_avg = {
        cat: category_totals[cat] / category_counts[cat]
        for cat in category_totals
    }

    # Rule 1: amount > 3 × category average
    for tx in transactions:
        avg = category_avg.get(tx.category, Decimal("0"))
        if avg > 0 and tx.amount > avg * Decimal("3"):
            anomalies.append({
                "type": "amount_spike",
                "transaction_id": tx.id,
                "category": tx.category,
                "amount": float(tx.amount),
                "category_avg": float(avg),
                "reason": f"Amount {tx.amount} is more than 3x category average {avg}",
            })

    # Rule 2: exact duplicate (description + amount)
    seen = {}
    for tx in transactions:
        key = (tx.description or "", float(tx.amount))
        if key in seen:
            anomalies.append({
                "type": "duplicate_pattern",
                "transaction_id": tx.id,
                "duplicate_of": seen[key],
                "amount": float(tx.amount),
                "reason": f"Possible duplicate of transaction {seen[key]}",
            })
        else:
            seen[key] = tx.id

    # Rule 3: budget deviation > 20%
    budget_items = (
        db.query(BudgetItem).filter(BudgetItem.project_id == project_id).all()
    )
    actual_by_cat: dict[str, Decimal] = {}
    for tx in transactions:
        if tx.type == "expense":
            actual_by_cat[tx.category] = actual_by_cat.get(
                tx.category, Decimal("0")
            ) + tx.amount

    for budget in budget_items:
        actual = actual_by_cat.get(budget.category, Decimal("0"))
        if budget.budgeted_amount > 0:
            deviation = (actual - budget.budgeted_amount) / budget.budgeted_amount
            if abs(deviation) > Decimal("0.20"):
                anomalies.append({
                    "type": "budget_deviation",
                    "category": budget.category,
                    "budgeted": float(budget.budgeted_amount),
                    "actual": float(actual),
                    "deviation_pct": float(deviation * 100),
                    "reason": f"Budget deviation {float(deviation * 100):.1f}% exceeds 20% threshold",
                })

    return anomalies


# ============================================
# Layer 2: LLM (Groq) — Explanation
# ============================================

def _call_groq(prompt: str) -> str | None:
    """
    Groq LLM call. Temperature 0 — deterministic output.
    Fail ho jaye toh None return — graceful degradation.
    """
    client = _get_groq_client()
    if not client:
        logger.warning("Groq client not available — GROQ_API_KEY missing")
        return None

    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a financial analyst assistant. "
                        "Explain anomalies and provide insights in plain language. "
                        "NEVER calculate or invent financial numbers. "
                        "Only explain what is given to you. "
                        "Be concise — 2-3 sentences max."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            model="llama-3.3-70b-versatile",
            temperature=0,  # deterministic
            max_tokens=300,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        logger.error("Groq call failed: %s", e)
        return None


def explain_anomalies(anomalies: list[dict[str, Any]]) -> str:
    """
    Layer 1 anomalies ko LLM se explain karwao.
    Agar LLM fail → rule-based fallback.
    """
    if not anomalies:
        return "No anomalies detected."

    # Anomalies ko text mein convert karo (numbers included — LLM sirf explain karega)
    anomaly_text = "\n".join(
        f"- {a['type']}: {a['reason']}" for a in anomalies
    )
    prompt = (
        f"Following anomalies were detected in financial transactions:\n"
        f"{anomaly_text}\n\n"
        f"Provide a brief explanation of what these anomalies mean and what "
        f"could be the possible causes. Do not invent any numbers."
    )

    explanation = _call_groq(prompt)
    if explanation:
        return explanation

    # Fallback — rule-based explanation
    return (
        f"{len(anomalies)} anomalies detected. "
        + "; ".join(a["reason"] for a in anomalies[:3])
    )


def generate_insights(db: Session, project_id: int) -> str:
    """
    Period summary — LLM se insights generate karwao.
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        return ""

    transactions = (
        db.query(Transaction).filter(Transaction.project_id == project_id).all()
    )
    if not transactions:
        return "No transactions found for this project."

    # Python se numbers calculate karo — LLM ko sirf summarize karna hai
    total_income = sum(
        (tx.amount for tx in transactions if tx.type == "income"), Decimal("0")
    )
    total_expense = sum(
        (tx.amount for tx in transactions if tx.type == "expense"), Decimal("0")
    )
    profit = total_income - total_expense

    prompt = (
        f"Project: {project.name}\n"
        f"Total revenue: {total_income}\n"
        f"Total expenses: {total_expense}\n"
        f"Profit: {profit}\n"
        f"Transaction count: {len(transactions)}\n\n"
        f"Write a brief financial summary (2-3 sentences) based on these numbers. "
        f"Do not calculate anything new — only summarize what is given."
    )

    insights = _call_groq(prompt)
    if insights:
        return insights

    # Fallback
    return (
        f"Project {project.name}: revenue {total_income}, expenses {total_expense}, "
        f"profit {profit}. {len(transactions)} transactions recorded."
    )


def generate_forecast(db: Session, project_id: int) -> dict[str, Any]:
    """
    Simple trend-based cash flow forecast + LLM commentary.
    """
    transactions = (
        db.query(Transaction).filter(Transaction.project_id == project_id).all()
    )
    if not transactions:
        return {"forecast": [], "commentary": "No data for forecast."}

    # Monthly aggregation — Python se (deterministic)
    monthly: dict[str, dict[str, float]] = {}
    for tx in transactions:
        month = str(tx.date)[:7]
        if month not in monthly:
            monthly[month] = {"in": 0.0, "out": 0.0}
        if tx.type == "income":
            monthly[month]["in"] += float(tx.amount)
        else:
            monthly[month]["out"] += float(tx.amount)

    months = sorted(monthly.keys())
    balances = [monthly[m]["in"] - monthly[m]["out"] for m in months]

    # Simple trend — last 3 months ka average
    recent = balances[-3:] if len(balances) >= 3 else balances
    avg_balance = sum(recent) / len(recent) if recent else 0

    # Next 3 months forecast — simple average extrapolation
    forecast = [
        {"month": f"forecast_{i+1}", "expected_balance": round(avg_balance, 2)}
        for i in range(3)
    ]

    # LLM commentary — numbers already calculated
    prompt = (
        f"Monthly cash flow balances: {balances}\n"
        f"Average recent balance: {avg_balance:.2f}\n"
        f"Simple forecast (next 3 months): {avg_balance:.2f} each\n\n"
        f"Provide brief commentary on this cash flow trend (2 sentences). "
        f"Do not invent numbers."
    )
    commentary = _call_groq(prompt) or (
        f"Average recent balance is {avg_balance:.2f}. "
        f"Forecast assumes this trend continues."
    )

    return {"forecast": forecast, "commentary": commentary}


def run_ai_analysis(db: Session, project_id: int) -> dict[str, Any]:
    """
    Full AI analysis — Layer 1 rules → Layer 2 explanation → save to ai_analyses.
    Status = "pending" — human approval ke liye.
    """
    # Layer 1: rules
    anomalies = detect_anomalies_rules(db, project_id)

    # Layer 2: explanation
    explanation = explain_anomalies(anomalies) if anomalies else "No anomalies."

    # Save to ai_analyses — pending status
    analysis = AIAnalysis(
        analysis_type="anomaly",
        subject_ref=f"project:{project_id}",
        result_json={
            "anomalies": anomalies,
            "explanation": explanation,
            "anomaly_count": len(anomalies),
        },
        ai_model="llama-3.3-70b-versatile" if _get_groq_client() else "rule-based-fallback",
        status="pending",  # human approval ke liye
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    # Audit log
    log_action(
        db,
        action="calc",
        entity="analysis",
        entity_id=analysis.id,
        details={"project_id": project_id, "anomaly_count": len(anomalies)},
    )

    return {
        "analysis_id": analysis.id,
        "anomalies": anomalies,
        "explanation": explanation,
        "status": "pending",
    }