# app/core/config.py
"""
Configuration loader.
.env file se saari settings aati hain — code mein koi secret hardcode nahi.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Pydantic Settings class.
    Har attribute .env ke ek variable se map hota hai (same naam, case-insensitive).
    """

    # --- Database ---
    DATABASE_URL: str  # required — .env mein hona chahiye
    DB_ECHO: bool = False  # default False; dev mein true karenge
    
    # --- Google Sheets ---
    GOOGLE_SERVICE_ACCOUNT_FILE: str = "credentials/service_account.json"
    GOOGLE_SHEET_ID: str = ""  # Sheet URL se extract karo

    # --- API (Phase 05 ke liye placeholder) ---
    API_KEY: str = "dev-key"

    # Pydantic ko batao ki .env file kahan hai
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # .env mein extra variables ho toh ignore karo
    )


# Singleton — poore project mein ek hi Settings instance
settings = Settings()