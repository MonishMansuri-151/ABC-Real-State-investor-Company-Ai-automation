# Phase 04 Decisions — Financial Engine

## 3 Decisions Jo Maine Liye

### 1. Decimal over float
- **Kya:** Saare calculations `Decimal` type se
- **Kyun:** Float precision loss — 0.1+0.2 ≠ 0.3. Financial data mein exact chahiye.
- **Alternative:** Float — rejected (precision loss)
- **Python side:** `Decimal(str(amount))` — string se convert karo, float se nahi

### 2. ROUND_HALF_UP over default
- **Kya:** `quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)`
- **Kyun:** Financial reporting standard. Python default ROUND_HALF_EVEN (banker's) hai — auditors ROUND_HALF_UP expect karte hain.
- **Alternative:** Default rounding — rejected (financial standard nahi)

### 3. Pure functions, no DB, no AI
- **Kya:** Har calculator sirf input leta hai, output deta hai
- **Kyun:** Testable, deterministic, reusable. DB se separate — Phase 05 mein API layer inhe call karega.
- **Alternative:** Service mein DB query — rejected (test mushkil, coupling)

## 3 Cross-Questions Jo Mujhe Aaye

1. **"Profit aur cash flow mein difference?"**
   → Profit = accounting (revenue - expenses). Cash flow = actual paisa movement. Example: $100k profit book mein, $300k construction mein laga — profit positive, cash negative.

2. **"Rounding se total match nahi karta — kya karoge?"**
   → Largest remainder method — jo investor ka fractional part sabse bada, usko extra cent. v1 mein simple rounding, production mein ye handle karna padta.

3. **"Profit negative ho sakta hai?"**
   → Haan — loss. Distribution mein negative shares. Correct financial behavior hai.