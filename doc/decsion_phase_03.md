# Phase 03 Decisions — Google Sheets Integration

## 3 Decisions Jo Maine Liye

### 1. Service Account over OAuth 2.0
- **Kya:** Service account JSON se authenticate
- **Kyun:** Server-to-server automation — user login nahi chahiye. OAuth user consent flow hai (browser redirect), humara backend robot hai.
- **Alternative:** OAuth 2.0 — rejected (user interaction chahiye)
- **Tradeoff:** Service account ko Sheet share karna padta hai manually

### 2. Read-only scope
- **Kya:** `spreadsheets.readonly` scope
- **Kyun:** Hum sirf read karte hain — Sheet mein kabhi write nahi karte. Least privilege principle.
- **Alternative:** Full `spreadsheets` scope — rejected (unnecessary write access)
- **Benefit:** Agar credentials leak ho jaye toh data modify nahi ho sakta

### 3. Raw rows return, validation Phase 06 mein
- **Kya:** `sheets_service` sirf raw dicts return karta hai — koi type conversion nahi
- **Kyun:** Separation of concerns — Sheets service ka kaam sirf fetch karna. Validation Pydantic se Phase 06 mein.
- **Alternative:** Service mein hi validate — rejected (logic duplicate, test mushkil)

## 3 Cross-Questions Jo Mujhe Aaye

1. **"Service account kyun, OAuth kyun nahi?"**
   → Server-to-server automation. OAuth user consent flow hai — browser redirect chahiye. Backend robot ke liye service account standard hai.

2. **"Quota limit kya hai? Handle kaise karoge?"**
   → 300 requests/min per project. Humara hourly sync 4 requests = kaafi kam. Scale pe `batchGet` + exponential backoff retry.

3. **"Sheet mein data change ho jaye toh?"**
   → Polling hourly hai — next sync pe naya data aayega. Real-time nahi chahiye. Agar real-time chahiye toh Google Apps Script webhook (fragile) ya polling frequency badhao.