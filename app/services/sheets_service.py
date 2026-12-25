# app/services/sheets_service.py
"""
Google Sheets service.
- Service account se authenticate
- 4 tabs read karta hai (Investors, Projects, Transactions, Budgets)
- Raw rows return karta hai — validation Phase 06 mein
"""

import logging
from typing import Any

from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from app.core.config import settings

logger = logging.getLogger(__name__)

# Sheets API scope — read-only kaafi hai
SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]

# 4 tabs ke naam — Sheet mein exact yahi hone chahiye
TABS = ["Investors", "Projects", "Transactions", "Budgets"]


class SheetsService:
    """
    Google Sheets se data read karne ka service.
    Service account JSON se authenticate karta hai.
    """

    def __init__(self):
        self.sheet_id = settings.GOOGLE_SHEET_ID
        self.service = self._authenticate()

    def _authenticate(self):
        """
        Service account JSON se credentials banao aur Sheets API client return karo.
        """
        try:
            credentials = service_account.Credentials.from_service_account_file(
                settings.GOOGLE_SERVICE_ACCOUNT_FILE,
                scopes=SCOPES,
            )
            service = build("sheets", "v4", credentials=credentials)
            logger.info("Google Sheets API authenticated")
            return service
        except FileNotFoundError:
            logger.error(
                "Service account file not found: %s",
                settings.GOOGLE_SERVICE_ACCOUNT_FILE,
            )
            raise
        except Exception as e:
            logger.error("Sheets authentication failed: %s", e)
            raise

    def read_tab(self, tab_name: str) -> list[dict[str, Any]]:
        """
        Ek tab read karo. Headers ko keys banao, rows ko dicts mein convert karo.

        Example return:
        [
            {"name": "Investor A", "email": "a@test.com"},
            {"name": "Investor B", "email": "b@test.com"},
        ]
        """
        try:
            # A1 notation: 'TabName'!A:Z — poora tab
            range_name = f"'{tab_name}'!A:Z"
            result = (
                self.service.spreadsheets()
                .values()
                .get(spreadsheetId=self.sheet_id, range=range_name)
                .execute()
            )
            values = result.get("values", [])

            if not values:
                logger.warning("Tab '%s' is empty", tab_name)
                return []

            # Pehli row = headers
            headers = [h.strip().lower() for h in values[0]]
            rows = []
            for row in values[1:]:
                # Row ko dict mein convert karo — headers keys
                # Agar row chhoti hai toh missing values None
                row_dict = {}
                for i, header in enumerate(headers):
                    row_dict[header] = row[i] if i < len(row) else None
                rows.append(row_dict)

            logger.info("Tab '%s': %d rows read", tab_name, len(rows))
            return rows

        except HttpError as e:
            logger.error("Sheets API error for tab '%s': %s", tab_name, e)
            raise
        except Exception as e:
            logger.error("Error reading tab '%s': %s", tab_name, e)
            raise

    def read_all_tabs(self) -> dict[str, list[dict[str, Any]]]:
        """
        Saare 4 tabs read karo.
        Return: {"Investors": [...], "Projects": [...], ...}
        """
        data = {}
        for tab in TABS:
            data[tab] = self.read_tab(tab)
        return data


# Singleton — poore project mein ek hi service instance
sheets_service = SheetsService()