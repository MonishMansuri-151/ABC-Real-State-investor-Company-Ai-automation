# Phase 06 Decisions — Sync + Validation + Dedup + Audit

## 3 Decisions Jo Maine Liye

### 1. Pydantic validation, manual if-else nahi
- **Kya:** Har Sheet row Pydantic schema se validate
- **Kyun:** Declarative, single source of truth, structured errors, type conversion (string → Decimal/date)
- **Alternative:** Manual if-else — rejected (duplicate logic, bug-prone)

### 2. sheet_row_id dedup — app check + DB UNIQUE
- **Kya:** `{TabName}-{row_index}` format, UNIQUE constraint
- **Kyun:** Idempotency — do baar sync = same result. App check fast, DB constraint guarantee.
- **Alternative:** App-only check — rejected (race condition risk)

### 3. Sync order — Investors → Projects → Transactions → Budgets
- **Kya:** FK dependency order
- **Kyun:** Transactions ko project_id chahiye — Projects pehle sync hone chahiye
- **Alternative:** Random order — rejected (FK errors)

## 3 Cross-Questions Jo Mujhe Aaye

1. **"Idempotency kaise ensure kiya?"**
   → sheet_row_id UNIQUE + app-level dedup check. Defense in depth.

2. **"Sync fail ho jaye mid-way toh?"**
   → Har tab separate commit. Idempotency ki wajah se retry safe — already-saved rows skip.

3. **"Sheet mein row insert ho jaye toh?"**
   → Row number shift — naya row naya ID. Purana row ID preserve. Production mein hidden column mein explicit ID better.