# Phase 02 Decisions — Database Design

## 3 Decisions Jo Maine Liye

### 1. DECIMAL over FLOAT for amounts
- **Kya:** Amount columns `Numeric(15,2)` use kiya, `Float` nahi

- **Kyun:** Float binary floating point hai — `0.1 + 0.2 = 0.30000000000000004`. Financial data mein exact chahiye. DECIMAL exact decimal arithmetic deta hai.
- **Alternative:** Float — rejected (precision loss)
- **Python side:** `Decimal` type use karenge, float nahi

### 2. sheet_row_id UNIQUE — dedup ka DB-level guarantee
- **Kya:** Google Sheets row ID pe UNIQUE constraint
- **Kyun:** Sync hourly chalta hai — do baar chale toh duplicate na bane. App-level check fast hai par race condition mein fail ho sakta hai. DB constraint last line of defense.
- **Alternative:** App-only check — rejected (race condition risk)
- **Defense in depth:** 2 levels — app check + DB constraint

### 3. ai_analyses.subject_ref — polymorphic (no FK)
- **Kya:** String reference `"transaction:42"` ya `"project:3"`
- **Kyun:** Kabhi transaction ko point karta hai, kabhi project ko. MySQL FK ek hi table point kar sakta hai. Polymorphic association ke liye string ref + app validation.
- **Alternative:** FK — rejected (ek table only)
- **Tradeoff:** Referential integrity DB guarantee nahi, par flexibility mili

## 3 Cross-Questions Jo Mujhe Aaye

1. **"Investments alag table kyun, transactions mein type='investment' kyun nahi?"**
   → Domain separation: capital contribution (ownership %) vs operational cash flow (P&L). Merge karne se har query mein filter lagana padta.

2. **"N+1 problem tumhare schema mein kahan aayegi?"**
   → Investor list + har investor ke investments loop = N+1 queries. Solution: `selectinload(Investor.investments)` — eager loading.

3. **"Audit log immutable kyun?"**
   → Compliance trust. Append-only = koi tampering nahi. Production mein separate DB user with only INSERT permission.