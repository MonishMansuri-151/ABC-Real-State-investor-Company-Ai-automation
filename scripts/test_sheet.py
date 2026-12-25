# scripts/test_sheets.py
"""
Sheets service test.
- 4 tabs read karta hai
- Row count print karta hai
- Pehli row sample dikhata hai
"""

import logging
from app.services.sheets_service import sheets_service

# Logging setup — INFO level pe
logging.basicConfig(level=logging.INFO)


def main():
    print("📊 Reading Google Sheets...\n")

    data = sheets_service.read_all_tabs()

    for tab_name, rows in data.items():
        print(f"=== {tab_name} ===")
        print(f"  Rows: {len(rows)}")
        if rows:
            print(f"  Sample: {rows[0]}")
        else:
            print("  (empty)")
        print()


if __name__ == "__main__":
    main()