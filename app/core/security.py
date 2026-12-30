# app/core/security.py
"""
API key security.
Har request pe X-API-Key header check karta hai.
Production mein JWT/OAuth — abhi simple API key.
"""

from fastapi import Header, HTTPException, status

from app.core.config import settings


async def verify_api_key(x_api_key: str = Header(..., alias="X-API-Key")):
    """
    API key verify karo.
    Header: X-API-Key: <key>
    Agar galat → 401 Unauthorized.
    """
    if x_api_key != settings.API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )
    return x_api_key