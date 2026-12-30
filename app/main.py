# app/main.py
"""
FastAPI app entry point.
- Sab routes register
- Lifespan — scheduler start/stop (Phase 09)
- Swagger docs /docs pe
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.api.routes import (
    investors,
    projects,
    transactions,
    calculations,
    sync,
    reports,
    ai,
    audit,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    App start/stop lifecycle.
    Phase 09 mein scheduler yahan start hoga.
    """
    # Startup
    print("🚀 Financial Automation API starting...")
    yield
    # Shutdown
    print("🛑 Financial Automation API stopping...")


app = FastAPI(
    title="AI Finance System",
    description="AI-Powered Financial Management & Automation",
    version="1.0.0",
    lifespan=lifespan,
)

# Sab routes register
app.include_router(investors.router)
app.include_router(projects.router)
app.include_router(transactions.router)
app.include_router(calculations.router)
app.include_router(sync.router)
app.include_router(reports.router)
app.include_router(ai.router)
app.include_router(audit.router)


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok"}

@app.get("/")
def home():
    return {
        "message": "Financial Management API is running",
        "docs": "/docs"
    }