# AI-Powered Financial Management & Automation System

> ABC Real Estate Investments ke liye ek automated financial system —
> Google Sheets se data aata hai, Python calculate karta hai, MySQL store karta hai,
> AI analyze karta hai, aur sab kuch FastAPI ke through available hota hai.

**Developer:** [MONISH MANSURI]
**Purpose:** Backend + GenAI Engineering — Learning + Resume Project
**Status:** Phase 01 in progress

---

## 1. Problem Statement (Short)

ABC Real Estate Investments ke paas multiple investors hain jo real estate projects mein invest karte hain. Abhi unka financial data Google Sheets mein manually maintain hota hai — jisse calculation errors, duplicate records, no anomaly detection, no automated reports, aur no audit trail ki problems aati hain.

**Solution:** Ek AI-powered automated system jo:

1. Google Sheets se data automatically sync kare (APScheduler)
2. Financial calculations kare — ownership %, profit/loss, distribution, cash flow (pure Python — deterministic)
3. Data ko validate kare aur MySQL mein securely store kare (Pydantic + SQLAlchemy)
4. AI se anomalies detect kare aur financial insights generate kare (human approval ke saath)
5. Automated reports aur charts banaye (Matplotlib + Seaborn)
6. Sab kuch FastAPI REST APIs ke through expose kare (Swagger + Postman tested)

**Success criteria:** Sheets mein nayi row → 1 hour ke andar MySQL mein valid + deduped. Profit $100,000 case pe A=$20k, B=$30k, C=$50k exactly calculate ho. Har change ka audit log ho.

---

## 2. High-Level Architecture

```javascript
Google Sheets (4 tabs: Investors | Projects | Transactions | Budgets)
        │
        ▼ (manual entry by company)
┌─────────────────────────────────────┐
│  APScheduler (hourly) / POST /sync  │  ◀── Manual trigger bhi possible
└─────────────────────────────────────┘
        ▼
Google Sheets API (service account) → Fetch rows
        ▼
Pydantic Validation + Dedup check (sheet_row_id UNIQUE)
        ▼
Financial Engine (Python + Pandas — NO AI)
  ownership │ profit/loss │ distribution │ cashflow │ budget variance
        ▼
MySQL 8 (SQLAlchemy ORM + Alembic migrations)
  investors │ projects │ transactions │ distributions │ budgets │ ai_analyses │ audit_logs
        │
        ├──▶ AI Analysis Engine (Layer 1: Python rules → Layer 2: LLM explains)
        │           Output: pending → Human approval → approved
        │
        └──▶ Reporting (Matplotlib + Seaborn) → charts + PDF/CSV reports
                          ▲
        ┌─────────────────┴──────────────────┐
        ▼                                    ▼
FastAPI REST APIs (/api/v1/...)      Swagger UI (/docs) + Postman
```

**Key principle:** Scheduler (background) aur API (on-demand) — dono same service layer use karte hain. Logic duplicate nahi hoti.

---

## 3. Tech Stack — Har Technology ka WHY

| # | Technology | Role | Why (hamara decision) | Alternative | Why rejected |
| --- | --- | --- | --- | --- | --- |
| 1 | **Python 3.11+** | Language | AI/data ecosystem standard, readable | Node.js, Java | Financial/data libraries weak / dev slow |
| 2 | **FastAPI** | API Framework | Async native (AI calls slow), auto Swagger, built-in Pydantic | Flask, Django | Flask: sab manual; Django: monolith, sirf APIs chahiye |
| 3 | **Pydantic v2** | Validation | Immune system — invalid data reject with exact errors. AI output bhi validate hota hai (hallucination defense) | Manual if-checks | Bug heaven, unmaintainable |
| 4 | **MySQL 8 (InnoDB)** | Database | Industry standard for financial data, ACID, FK support | PostgreSQL, SQLite, MongoDB | PG: user requirement MySQL tha; SQLite: no concurrency; MongoDB: relational data, weak ACID |
| 5 | **SQLAlchemy 2.0** | ORM | No SQL injection, autocomplete, maintainable | Raw SQL | Injection risk, refactor nightmare |
| 6 | **Alembic** | Migrations | Schema changes versioned — production-safe | Manual ALTER TABLE | Risky, no rollback |
| 7 | **Google Sheets API** | Data source | Real integration skill (service account, OAuth, quotas) | Excel upload | User requirement Sheets |
| 8 | **Pandas + NumPy** | Processing | Vectorized ops — 10k rows instant | Pure Python loops | Slow |
| 9 | **Matplotlib + Seaborn** | Charts | Pure Python stack, programmatic, auto-regenerate | Power BI | User requirement; no GUI dependency |
| 10 | **APScheduler** | Automation | In-process, no extra infra, DB job store | Celery, Cron | Celery: Redis broker chahiye (overkill); Cron: no persistence |
| 11 | **Groq / OpenAI API** | AI Layer | Sirf explanation/insights — never calculations | LangChain | Abstraction too heavy; raw API = fundamentals |
| 12 | **python-dotenv** | Config | 12-factor app — secrets code se alag | Hardcoded | GitHub pe leak |
| 13 | **Pytest** | Testing | Financial calcs = zero tolerance. Exact value tests | No tests | Refactor fear |
| 14 | **Postman** | API Testing | Collections, environments, demo-ready | Sirf Swagger | Saved responses, shareable |
| 15 | **Git + GitHub** | VCS | Phase-wise commits = "AI ne nahi banaya" ka proof | Zip files | No history |

---

## 4. Finance Fundamentals Used (Phase 00)

| Concept | Formula | Project mein kahan |
| --- | --- | --- |
| Ownership % | (Investment / Total) × 100 | `calculations/ownership.py` |
| Profit | Revenue − Expenses | `calculations/profit.py` |
| Distribution | Profit × Ownership % | `calculations/distribution.py` |
| Cash Flow | Total In − Total Out | `calculations/cashflow.py` |
| Budget Variance | (Actual − Budget)/Budget × 100 | `reconciliation.py` |

**Example (sir ka case):** A=$100k, B=$150k, C=$250k → Total $500k. Ownership: 20/30/50%. Profit $100k → Distribution: $20k/$30k/$50k.

---

## 5. Phase-Wise Roadmap

> ✅ = done │ 🔄 = in progress │ ⬜ = pending
> **Har phase ke notes notebook mein bhi likhne hain — README + notebook dono parallel.**

### ✅ PHASE 00 — Finance Fundamentals

- Concepts: investment, ownership, profit, distribution, cash flow, variance
- Solved example: $500k investment, $100k profit → 20/30/50 split verified

### 🔄 PHASE 01 — Tech Stack Finalization + Python Setup

- [ ] Python 3.11+ install + verify
- [ ] Virtual environment (`venv`) banaya
- [ ] `requirements.txt` created (FastAPI, uvicorn, sqlalchemy, pydantic, pandas, etc.)
- [ ] First Git commit: README + .gitignore + .env.example
- [ ] Decision document: `docs/phase-01-decisions.md`
- [ ] Notebook mein notes likhe

### ⬜ PHASE 02 — MySQL + Database Design

- [ ] 8 tables designed with relationships (ER diagram)
- [ ] SQLAlchemy models
- [ ] Alembic migrations
- [ ] Decision document + notebook notes

### ⬜ PHASE 03 — Google Sheets API Integration

- [ ] Google Cloud project + service account
- [ ] Test Sheet with 4 tabs + dummy data
- [ ] sheets_service.py — read all tabs
- [ ] Decision document + notebook notes

### ⬜ PHASE 04 — Financial Engine (Pure Python)

- [ ] ownership.py, profit.py, distribution.py, cashflow.py, variance.py
- [ ] Pytest: exact value tests (20k/30k/50k case)
- [ ] Decision document + notebook notes

### ⬜ PHASE 05 — FastAPI + CRUD APIs

- [ ] All routes, Pydantic schemas, error handling
- [ ] Postman testing
- [ ] Decision document + notebook notes

### ⬜ PHASE 06 — Sync + Validation + Dedup + Audit

- [ ] Sheets → validate → dedup → MySQL pipeline
- [ ] Audit log writer
- [ ] Decision document + notebook notes

### ⬜ PHASE 07 — Reports + Charts

- [ ] 4 charts (pie/bar/line/scatter) + investor statement
- [ ] Decision document + notebook notes

### ⬜ PHASE 08 — AI Engine

- [ ] Python rules → LLM explanation → approval flow
- [ ] Insights + forecast
- [ ] Decision document + notebook notes

### ⬜ PHASE 09 — APScheduler Automation

- [ ] 5 jobs wired, .env configurable
- [ ] Decision document + notebook notes

### ⬜ PHASE 10 — Testing + Delivery

- [ ] Integration tests, README polish, Postman collection, demo prep

---

## 6. Phase 01 — Cross-Questions & Answers

> Ye section har phase mein add hoga. Interview ke liye inhe 3-layer format mein yaad karo: **What → How → Why**

**Q1. Itna heavy stack — itni chhoti company ke liye overengineering nahi hai?**
A: Scale se zyada **learning + correctness** priority hai. Financial data = accuracy chahiye (Pydantic, tests), audit chahiye (MySQL, audit logs), automation chahiye (scheduler). Har component ka clear reason hai (Section 3 dekho). Overengineering tab hoti jab reason na ho.

**Q2. FastAPI kyun, Flask kyun nahi?**
A: 3 reasons — (1) **Async native**: AI API calls slow hain (3-10 sec), async se thread block nahi hota. (2) **Auto Swagger docs** — sir ko demo easy. (3) **Pydantic built-in** — validation framework ke andar hai, alag se nahi banana padta. Flask mein ye teeno manually karna padta.

**Q3. MySQL kyun, PostgreSQL nahi?**
A: Honestly — dono capable hain. MySQL choose kiya kyunki (1) user requirement thi, (2) financial industry mein zyada common, (3) interview mein sabse frequently pucha jata hai. PG ka JSON support better hai — agar v2 mein complex metadata chahiye toh migrate kar sakte hain, schema same rahega.

**Q4. ORM slow nahi hota? Raw SQL better nahi?**
A: ORM abstraction ka cost deta hai, haan. Par 3 cheezein zyada important thi: **SQL injection protection**, **maintainability** (schema evolve hogi), **readability**. Optimization indexes + eager loading se hoti hai. Tradeoff consciously liya — na ki ignorance se.

**Q5. AI se calculation kyun nahi karwaye?**
A: **Determinism.** AI probabilistic hai — same input pe different output possible. Financial data mein 100% accuracy chahiye. AI sirf wahan jahan human judgment chahiye: anomaly explanation, insights, forecast commentary. Numbers hamesha Python se. Ye "AI governance" principle hai — industry mein bhi yehi follow hota hai.

**Q6. APScheduler kyun, Celery kyun nahi?**
A: Celery ko Redis/RabbitMQ broker chahiye — 2 extra services maintain karne padte. Project scale (hourly sync, daily reports) ke liye APScheduler kaafi hai. **Honest limitation**: scale badhe (1000s jobs/min) toh Celery pe migrate. Ye limitation jaanna bhi senior sign hai.

**Q7. Google Sheets polling kyun, real-time push nahi?**
A: Sheets ke paas reliable webhooks nahi hain (Google Apps Script hacks fragile hain). Hourly polling **pragmatic** hai — financial data itna time-sensitive nahi. Latency vs reliability tradeoff mein reliability jeeti.

**Q8. Pydantic AI hallucination se kaise bachata hai?**
A: Double protection — (1) LLM ko kabhi raw calculations nahi diye, sirf aggregated data. (2) LLM response Pydantic schema se validate hota hai — field missing/type galat → reject + retry. Structured output constraint deta hai.

**Q9. Matplotlib/Seaborn — interactive dashboard kyun nahi?**
A: v1 requirement: automated reports. Static charts programmatically regenerate hote hain — data sync → chart update, no human. Interactive (Streamlit/Plotly) v2 roadmap mein hai.

**Q10. Temperature kya hai? Is project mein kya value aur kyun?**
A: Temperature = LLM output ki randomness (0-1). Financial explanations deterministic chahiye → **temperature 0**. Creative writing mein 0.7+ hota hai.

**Q11. Scheduler app restart pe kya hoga?**
A: Default job store memory mein hai — restart pe lost. Solution: SQLAlchemyJobStore (jobs MySQL mein persist). Ya restart pe re-register. Abhi consciously memory store use kar rahe hain — documented limitation.

**Q12. .env kyun? Production mein kya hota hai?**
A: 12-factor app principle — config code se alag. Local: `.env` file. Production: environment variables / secrets manager (AWS Secrets Manager). Same code, different config source.

**Q13. Profit aur cash flow mein difference?**
A: Profit = Revenue − Expenses (accounting concept, period-based). Cash Flow = actual paisa in/out (timing concept). Profitable company ke paas cash nahi ho sakta — profit book mein hai, cash construction mein laga diya. Isliye alag calculators banaye.

**Q14. Ownership 20% ka matlab hamesha 20% profit?**
A: Nahi. v1 mein proportional agreement assume kiya. Real world mein **waterfall agreements** hote hain (preferred return, GP promote, catch-up). v2 roadmap mein hai — consciously deferred, skipped nahi.

**Q15. N+1 problem kya hai? Tumhare code mein kaise handle?**
A: Investor list nikali (1 query), phir loop mein har investor ke transactions (N queries) = N+1. Solution: SQLAlchemy `selectinload()` — eager loading, 2 queries total.

---

## 7. Folder Structure (Planned)

```javascript
financial-automation/
├── app/
│   ├── main.py                  # FastAPI entry + lifespan (scheduler start)
│   ├── api/routes/              # investors, projects, transactions, sync,
│   │                            # calculations, reports, ai
│   ├── core/                    # config.py, database.py, security.py
│   ├── models/                  # SQLAlchemy models (8 tables)
│   ├── schemas/                 # Pydantic v2 schemas
│   ├── services/
│   │   ├── financial/           # ownership, profit, distribution, cashflow
│   │   ├── sheets_service.py
│   │   ├── ai_service.py
│   │   ├── report_service.py
│   │   └── audit_service.py
│   ├── automation/              # scheduler.py + jobs.py
│   └── utils/                   # logger, exceptions
├── tests/                       # pytest
├── docs/                        # decision documents (phase-wise)
├── reports/                     # generated charts
├── logs/
├── .env / .env.example
├── .gitignore
├── requirements.txt
└── README.md                    # ye file
```

---

## 8. API Map (Planned)

| Method | Endpoint | Description |
| --- | --- | --- |
| POST/GET | `/api/v1/investors` | Investor create/list |
| GET | `/api/v1/investors/{id}` | Investor detail + history |
| POST/GET | `/api/v1/projects` | Project create/list |
| GET | `/api/v1/transactions` | Filter: project/type/date |
| POST | `/api/v1/sync` | Manual Sheets sync → sync report |
| GET | `/api/v1/sync/status` | Last sync: fetched/skipped/errors |
| GET | `/api/v1/calculations/ownership/{project_id}` | Ownership % |
| GET | `/api/v1/calculations/profit/{project_id}` | Revenue, expenses, profit |
| POST | `/api/v1/calculations/distribution` | Investor shares (body: project, period, profit) |
| GET | `/api/v1/calculations/cashflow/{project_id}` | Monthly in/out/balance |
| GET | `/api/v1/budget/variance/{project_id}` | Budget vs actual |
| POST | `/api/v1/ai/analyze` | Run anomaly detection |
| GET | `/api/v1/ai/anomalies` | Pending anomalies |
| POST | `/api/v1/ai/approve/{id}` | Human approve/reject |
| GET | `/api/v1/ai/insights` | AI summary |
| GET | `/api/v1/ai/forecast/{project_id}` | Cash flow forecast |
| GET | `/api/v1/reports/summary` | Full financial snapshot |
| GET | `/api/v1/reports/charts` | Generate 4 charts |
| GET | `/api/v1/audit-logs` | Audit trail |

---

## 9. Decision Document Format (Har Phase Mein Yahi Use Hoga)

```markdown
# Phase-XX Decisions

## Maine Kya Banaya
## Kyun (3 reasons)
## Alternatives Kya The, Kyun Reject Kiye
## Kya Problems Aayi, Kaise Solve Ki
## 3 Cross-Questions + Mere Jawab
```

---

## 10. How To Add New Phases To This README

1. Section 5 (Roadmap) mein us phase ke boxes `[ ]` ko `[x]` mein badlo
2. Naya section add karo: `## Phase XX — Cross-Questions & Answers`
3. Section 7/8 mein actual structure/APIs update karo jab build ho
4. Har commit ke saath README update — Git history mein progress dikhegi



## Phase 02 — MySQL + Database Design

### Status: ✅ Complete

### 2.1 Database Setup
- MySQL 8, database `financial_automation` (utf8mb4_unicode_ci)
- Dedicated user `fin_app` (principle of least privilege — root nahi)
- Connection: `pool_pre_ping=True` (MySQL 8hr idle timeout se bachao)

### 2.2 8 Tables (ER Diagram)
[ASCII diagram — yahan paste karo jo humne banaya]

### 2.3 Schema Decisions (Why)

| Decision | Reason | Alternative Rejected |
|---|---|---|
| `investments` alag table | Capital vs operational separation; ownership calc clean | transactions mein type='investment' — query filter bug-prone |
| `DECIMAL(15,2)` for amount | Exact decimal arithmetic; float precision loss | FLOAT — 0.1+0.2 ≠ 0.3 |
| `sheet_row_id` UNIQUE | Dedup guarantee (DB-level defense) | App-only check — race condition risk |
| `validated` boolean | Sync status tracking + audit | No flag — invalid rows invisible |
| `audit_logs` append-only | Immutability = compliance trust | Editable log — meaningless audit |
| `ai_analyses.subject_ref` string | Polymorphic (transaction/project dono) | FK — ek hi table point kar sakta |
| `Numeric(5,2)` ownership_pct | Max 100.00 exact | Float — percentage precision |

### 2.4 Relationships (5 total)
- Investor 1──N Investment (back_populates="investor"/"investments")
- Project 1──N Investment
- Project 1──N Transaction
- Project 1──N Distribution
- Investor 1──N Distribution
- ai_analyses, audit_logs — standalone (polymorphic refs)

### 2.5 Alembic Migration
- `alembic revision --autogenerate -m "initial schema: 8 tables"`
- Script reviewed manually (autogenerate renames miss karta hai)
- `alembic upgrade head` → 8 tables created
- Verify: `mysql> SHOW TABLES;`

### 2.6 Smoke Test (Dedup Proof)
- Insert transaction with `sheet_row_id="ROW-001"` → success
- Insert duplicate same row_id → **blocked by DB UNIQUE constraint** ✅
- Ye defense-in-depth ka proof hai

### 2.7 Cross-Questions & Answers

1. **Investments vs Transactions alag kyun?** → Domain separation: capital contribution (ownership %) vs operational cash flow (P&L). Merge karne se har query mein filter lagana padta.
2. **Duplicate prevention ke levels?** → 2 levels: app check (friendly error) + DB UNIQUE (guarantee). Defense in depth.
3. **Amount FLOAT kyun nahi?** → Binary floating point precision loss. DECIMAL exact hai. Python side pe `Decimal` type.
4. **Audit log immutable kyun?** → Compliance trust. Append-only = koi tampering nahi.
5. **pool_pre_ping kya hai?** → Dead connection detection. MySQL 8hr idle timeout se bachao.
6. **Alembic autogenerate pe trust?** → Nahi. Renames miss karta hai (drop+add dikhata). Manual review mandatory.
7. **N+1 problem kahan aayegi?** → Investor list + har investor ke investments loop. Solution: `selectinload(Investor.investments)`.
8. **Indexes kahan?** → `sheet_row_id` (UNIQUE auto-index), FK columns (`project_id`, `investor_id`), `date` (range queries).
9. **Many-to-many hai?** → Investments junction table = M:N with attributes. ORM mein 2× 1:N relationships.
10. **subject_ref pe FK kyun nahi?** → Polymorphic association. MySQL FK ek table point karta. String ref + app validation = tradeoff.

### 2.8 Deliverables
- [x] 8 SQLAlchemy models
- [x] Alembic first migration applied
- [x] Smoke test passed (duplicate blocked)
- [x] ER diagram (paper + docs/)
- [x] `docs/phase-02-decisions.md`

---------------------------------------------------------------------------------------------

## Phase 03 — Google Sheets API Integration

### Status: ✅ Complete

### 3.1 Google Cloud Setup
- Project: `financial-automation`
- APIs enabled: Google Sheets API + Google Drive API
- Service Account: `sheets-reader` (role: Viewer)
- Key: `credentials/service_account.json` (gitignored)
- Sheet shared with service account email (Viewer permission)

### 3.2 Sheet Structure (4 Tabs)

**Investors**
| name | email |
|---|---|
| Investor A | a@test.com |
| Investor B | b@test.com |
| Investor C | c@test.com |

**Projects**
| name | description | budget_total | start_date |
|---|---|---|---|
| Project Alpha | Residential development | 500000 | 2024-01-15 |

**Transactions**
| project_name | type | category | amount | date | description |
|---|---|---|---|---|---|
| Project Alpha | expense | Labour | 5000 | 2024-01-20 | Labour payment |
| Project Alpha | income | Rent | 12000 | 2024-01-25 | Monthly rent |

**Budgets**
| project_name | category | budgeted_amount |
|---|---|---|
| Project Alpha | Labour | 50000 |
| Project Alpha | Material | 100000 |

### 3.3 Code Files
- `app/services/sheets_service.py` — SheetsService class (authenticate + read_tab + read_all_tabs)
- `scripts/test_sheets.py` — 4 tabs read karke row count + sample print
- `app/core/config.py` — GOOGLE_SERVICE_ACCOUNT_FILE, GOOGLE_SHEET_ID added

### 3.4 Schema Decisions (Why)

| Decision | Reason | Alternative Rejected |
|---|---|---|
| Service Account over OAuth 2.0 | Server-to-server automation; user login nahi chahiye | OAuth — browser consent flow chahiye |
| Read-only scope (`spreadsheets.readonly`) | Least privilege; hum sirf read karte hain | Full scope — unnecessary write access |
| Raw rows return, validation Phase 06 | Separation of concerns; Sheets service sirf fetch karta hai | Service mein validate — logic duplicate |
| Singleton `sheets_service` | Auth ek baar, har call pe nahi | Per-call auth — slow, wasteful |
| `A:Z` range | Max 6 columns humare tabs mein | Dynamic range — abhi zaroorat nahi |

### 3.5 Cross-Questions & Answers

1. **Service account kyun, OAuth kyun nahi?**
   → Server-to-server automation. OAuth user consent flow hai — browser redirect chahiye. Backend robot ke liye service account standard hai.

2. **Quota limit kya hai? Handle kaise karoge?**
   → Sheets API: 300 requests/min per project. Humara hourly sync 4 requests = kaafi kam. Scale pe `batchGet` + exponential backoff retry.

3. **Sheet mein data change ho jaye toh?**
   → Polling hourly hai — next sync pe naya data aayega. Real-time nahi chahiye. Real-time chahiye toh Apps Script webhook (fragile) ya polling frequency badhao.

4. **Values string mein kyun aati hain?**
   → Sheets API sab values string return karta hai (`'500000'`, `'5000'`). Type conversion (Decimal, date) Phase 06 mein Pydantic validation mein hoga.

5. **Service account JSON leak ho jaye toh?**
   → Sheet pe Viewer permission hai (read-only). Key rotate kar sakte hain. `.gitignore` mein `credentials/` hai — GitHub pe nahi jayegi.

6. **403 permission error kyun aata hai?**
   → Sheet service account email se share nahi ki. Sheet → Share → service account email → Viewer.

### 3.6 Common Errors + Fixes

| Error | Cause | Fix |
|---|---|---|
| `FileNotFoundError: credentials/service_account.json` | JSON missing | Download karo, `credentials/` mein rakho |
| `HttpError 403: The caller does not have permission` | Sheet share nahi | Share with service account email (Viewer) |
| `HttpError 400: Unable to parse range` | Tab name galat | Sheet mein exact tab names (case-sensitive) |
| `HttpError 404: Requested entity was not found` | Sheet ID galat | URL se ID dobara copy karo |
| `DefaultCredentialsError` | JSON invalid | JSON dobara download karo |
| `ModuleNotFoundError: googleapiclient` | Package install nahi | `pip install google-api-python-client` |

### 3.7 Deliverables
- [x] Google Cloud project + Sheets API enabled
- [x] Service account JSON → `credentials/service_account.json`
- [x] Sheet shared with service account (Viewer)
- [x] 4 tabs created with exact headers
- [x] `sheets_service.py` — 4 tabs read
- [x] `test_sheets.py` — verify script
- [x] `docs/phase-03-decisions.md`
- [x] Git commit: `feat(sheets): Google Sheets API integration with service account`

_________________________________________________________________________________________________
## Phase 04 — Financial Engine (Pure Python Calculations)

### Status: ✅ Complete

### 4.1 Folder Structure
app/services/financial/
├── init.py
├── ownership.py # ownership % calculation
├── profit.py # revenue - expenses
├── distribution.py # investor-wise profit share
├── cashflow.py # money in - money out (monthly)
└── budget_variance.py # budget vs actual per category


### 4.2 Core Principle
- **NO AI, NO DB** — pure Python functions
- Input: list of dicts (plain data)
- Output: dict / list of dicts
- Deterministic — same input, same output, always
- 100% testable — pytest se verify

### 4.3 Calculations

**Ownership %**

**Profit/Loss**

### 4.4 Schema Decisions (Why)

| Decision | Reason | Alternative Rejected |
|---|---|---|
| `Decimal` over `float` | Exact decimal arithmetic; float precision loss (0.1+0.2≠0.3) | Float — rejected |
| `ROUND_HALF_UP` over default | Financial reporting standard; Python default is ROUND_HALF_EVEN (banker's) | Default rounding — rejected |
| Pure functions (no DB, no AI) | Testable, deterministic, reusable; API layer calls them | Service with DB query — rejected (coupling) |
| `Decimal(str(amount))` conversion | String se convert — float se nahi (precision loss) | `Decimal(float)` — rejected |
| Separate cashflow calculator | Profit ≠ cash flow; alag concepts | Merge — rejected (confusion) |

### 4.5 Cross-Questions & Answers

1. **Profit aur cash flow mein difference?**
   → Profit = accounting concept (revenue − expenses). Cash flow = actual paisa movement. Example: $100k profit book mein, $300k construction mein laga — profit positive, cash negative. Isliye alag calculators.

2. **Rounding se total match nahi karta — kya karoge?**
   → Largest remainder method — jo investor ka fractional part sabse bada, usko extra cent. v1 mein simple rounding, production mein ye handle karna padta. Ye classic financial bug hai.

3. **Profit negative ho sakta hai?**
   → Haan — loss. Distribution mein negative shares. Correct financial behavior — koi clamp nahi.

4. **Decimal kyun, float kyun nahi?**
   → Float binary floating point hai — 0.1+0.2=0.30000000000000004. Financial data mein exact chahiye. Decimal exact decimal arithmetic deta hai. Python side pe `Decimal(str(amount))` — string se convert, float se nahi.

5. **Budget 0 ho toh variance_pct?**
   → Division by zero — undefined. Humne `0.00` return kiya. Production mein `None` better (explicit unknown). Edge case mention karna impressive hai.

6. **Ye calculations AI se kyun nahi karwaye?**
   → Determinism. AI probabilistic hai — same input pe different output. Financial data mein 100% accuracy chahiye. AI sirf explanation/insight ke liye (Phase 08), numbers kabhi AI se nahi.

### 4.6 Test Coverage

| Test File | Tests | What |
|---|---|---|
| `test_ownership.py` | 5 | Classic A/B/C, empty, zero, single, rounding |
| `test_profit.py` | 3 | Profit, loss, empty |
| `test_distribution.py` | 3 | Classic $100k, zero, negative |
| `test_cashflow.py` | 2 | Monthly, empty |
| `test_budget_variance.py` | 2 | Variance, zero budget |
| **Total** | **15** | **100% pass** |

Run: `pytest tests/ -v`

### 4.7 Deliverables
- [x] 5 financial modules
- [x] `__init__.py` exports
- [x] 15 pytest tests — 100% pass
- [x] `docs/phase-04-decisions.md`
- [x] Git commit: `feat(financial): pure Python engine — ownership, profit, distribution, cashflow, variance`

_________________________________________________________________________________



## Phase 05 — FastAPI REST API Layer

### Status: ✅ Complete

### 5.1 Folder Structure

app/
├── main.py # FastAPI app entry + lifespan
├── api/
│ ├── deps.py # get_db dependency
│ └── routes/
│ ├── investors.py
│ ├── projects.py
│ ├── transactions.py
│ ├── calculations.py
│ ├── sync.py
│ ├── reports.py
│ ├── ai.py
│ └── audit.py
├── core/
│ └── security.py # verify_api_key
└── schemas/
├── init.py
├── investor.py
├── project.py
├── transaction.py
├── calculation.py
├── ai.py
├── report.py
├── sync.py
└── audit.py

text

### 5.2 API Map (22 Endpoints)

| # | Method | Endpoint | Description |
|---|---|---|---|
| 1 | POST | `/api/v1/investors` | Investor create |
| 2 | GET | `/api/v1/investors` | All investors |
| 3 | GET | `/api/v1/investors/{id}` | One investor detail |
| 4 | POST | `/api/v1/projects` | Project create |
| 5 | GET | `/api/v1/projects` | All projects |
| 6 | GET | `/api/v1/transactions` | Filter by project/type |
| 7 | POST | `/api/v1/transactions` | Transaction create |
| 8 | GET | `/api/v1/calculations/ownership/{project_id}` | Ownership % |
| 9 | GET | `/api/v1/calculations/profit/{project_id}` | Revenue, expenses, profit |
| 10 | POST | `/api/v1/calculations/distribution` | Profit distribution |
| 11 | GET | `/api/v1/calculations/cashflow/{project_id}` | Monthly cash flow |
| 12 | GET | `/api/v1/calculations/budget/variance/{project_id}` | Budget vs actual |
| 13 | POST | `/api/v1/sync` | Manual Sheets sync (Phase 06 full) |
| 14 | GET | `/api/v1/sync/status` | Last sync info |
| 15 | GET | `/api/v1/ai/anomalies` | Flagged anomalies (pending) |
| 16 | POST | `/api/v1/ai/approve/{analysis_id}` | Human approve/reject |
| 17 | GET | `/api/v1/reports/summary` | Full financial snapshot |
| 18 | GET | `/api/v1/audit-logs` | Audit trail |
| 19 | GET | `/health` | Health check (no auth) |

**Note:** `/ai/analyze`, `/ai/insights`, `/ai/forecast`, `/reports/charts`, `/reports/investor/{id}` Phase 07/08 mein full honge.

### 5.3 Security
- **API Key:** `X-API-Key` header — har request pe check
- Swagger mein **Authorize** button → key daalo
- `.env` mein `API_KEY=dev-key`
- Production mein JWT + role-based access (roadmap)

### 5.4 Schema Decisions (Why)

| Decision | Reason | Alternative Rejected |
|---|---|---|
| `Depends(get_db)` — per-request session | Clean state, proper cleanup (`finally: db.close()`), testable | Global session — thread-unsafe, stale data |
| API key over JWT | Internal system, single admin. Login UI out of scope (v1) | JWT — user login flow chahiye |
| Router-level `dependencies=[Depends(verify_api_key)]` | Ek jagah define, sab routes pe apply | Per-route — duplication |
| `from_attributes=True` | ORM object → Pydantic conversion | Manual dict — verbose |
| `Field(..., gt=0)` for amount | Pydantic validation — negative/zero reject | Manual `if amount <= 0` — bug-prone |
| `pattern="^(income\|expense)$"` for type | Sirf 2 valid values | Manual check — duplicate logic |

### 5.5 Cross-Questions & Answers

1. **`yield` kyun, `return` kyun nahi?**
   → `yield` = generator dependency. FastAPI request ke baad `finally` chalata hai — session close. `return` se connection leak hota hai. Classic FastAPI pattern.

2. **422 vs 400 vs 401 vs 404 vs 409?**
   → 422 = Pydantic validation fail. 400 = logic error. 401 = API key galat. 404 = not found. 409 = duplicate. 500 = unhandled exception.

3. **`from_attributes=True` kya hai?**
   → ORM object → Pydantic model conversion. SQLAlchemy object ke attributes Pydantic fields se map hote hain. Iske bina `ValidationError`.

4. **FastAPI ka request lifecycle?**
   → Request → routing → dependency injection (`get_db`, `verify_api_key`) → Pydantic validation → route function → service layer → response model serialize → JSON.

5. **Async kaise kaam karta hai?**
   → Single thread, non-blocking I/O. Event loop. Slow I/O (DB, AI call) pe thread block nahi hota — doosra request handle ho jata hai. `async def` routes.

6. **Dependency Injection kya hai?**
   → FastAPI `Depends()` se dependencies inject karta hai. `get_db` session deta hai, `verify_api_key` auth check karta hai. Testable — mock inject kar sakte hain.

7. **Swagger docs auto kyun aate hain?**
   → FastAPI OpenAPI spec generate karta hai Pydantic schemas + route decorators se. `/docs` pe Swagger UI, `/redoc` pe ReDoc. Manual docs nahi likhne padte.

### 5.6 Common Errors + Fixes

| Error | Cause | Fix |
|---|---|---|
| `422 Unprocessable Entity` | Pydantic validation fail | Error detail padho — exact field galat |
| `401 Unauthorized` | API key missing/galat | Header `X-API-Key: dev-key` |
| `409 Conflict` | Duplicate email/sheet_row_id | Existing data check karo |
| `404 Not Found` | ID exist nahi karta | DB mein data hai? |
| `ModuleNotFoundError` | Import galat | `app.api.routes` se import check karo |

### 5.7 Run + Test

```bash
# Server start
uvicorn app.main:app --reload

# Swagger UI
http://127.0.0.1:8000/docs

# Health check (no auth)
curl http://127.0.0.1:8000/health

# Investor create (with API key)
curl -X POST http://127.0.0.1:8000/api/v1/investors \
  -H "X-API-Key: dev-key" \
  -H "Content-Type: application/json" \
  -d '{"name": "Investor A", "email": "a@test.com"}'
5.8 Deliverables
☑ app/main.py — FastAPI app + lifespan
☑ app/api/deps.py — get_db
☑ app/core/security.py — verify_api_key
☑ 9 Pydantic schema files
☑ 8 route files (22 endpoints)
☑ Swagger UI working
☑ API key auth working
☑ docs/phase-05-decisions.md
☑ Git commit: feat(api): FastAPI layer with 22 endpoints, Pydantic schemas, API key auth
text



__________________________________________________________________________________________
## Phase 06 — Sync + Validation + Dedup + Audit Logging

### Status: ✅ Complete

### 6.1 Folder Structure
app/
├── services/
│ ├── validation_service.py # Pydantic row validation
│ ├── sync_service.py # Sheets → MySQL pipeline
│ └── audit_service.py # Audit log writer
├── api/routes/
│ └── sync.py # POST /sync, GET /sync/status
└── schemas/
└── sync.py # SyncResponse, SyncStatusResponse

text

### 6.2 Sync Pipeline Flow
Google Sheets (4 tabs)
│
▼
sheets_service.read_all_tabs() ← raw dicts
│
▼
validate_rows() — Pydantic ← invalid rows reject + error message
│
▼
Dedup check (app level) ← sheet_row_id / email / name
│
▼
MySQL insert (valid + new rows) ← DB UNIQUE constraint backup
│
▼
audit_service.log_action() ← sync record

text

### 6.3 Sync Order (FK Dependencies)

**Order important hai:**
1. **Investors** — no FK
2. **Projects** — no FK
3. **Transactions** — needs `project_id` (Projects pehle)
4. **Budgets** — needs `project_id` (Projects pehle)

Agar order galat → FK error. Ye dependency order hai.

### 6.4 Dedup Strategy (Per Table)

| Table | Dedup Key | DB Constraint |
|---|---|---|
| Investors | `email` | UNIQUE |
| Projects | `name` | Application check |
| Transactions | `sheet_row_id` = `{TabName}-{row_index}` | UNIQUE |
| Budgets | `project_id + category` | Application check |

**Defense in depth:** Application check (fast, friendly error) + DB UNIQUE (guarantee). Do levels.

### 6.5 Validation Schemas

| Schema | Fields | Validators |
|---|---|---|
| `InvestorRow` | name, email | min_length |
| `ProjectRow` | name, description, budget_total, start_date | Decimal parse, gt=0 |
| `TransactionRow` | project_name, type, category, amount, date, description | pattern `^(income\|expense)$`, Decimal parse, gt=0 |
| `BudgetRow` | project_name, category, budgeted_amount | Decimal parse, gt=0 |

**Cross-Q: "String se Decimal kaise?"**
→ `@field_validator("amount", mode="before")` — Sheet se `"1,00,000"` string aata hai, `replace(",", "")` + `Decimal(str(v))` se convert. `mode="before"` matlab type conversion se pehle chalao.

### 6.6 Audit Logging

Har sync ke baad entry:
```json
{
  "action": "sync",
  "entity": "system",
  "entity_id": null,
  "details_json": {
    "rows_fetched": 8,
    "rows_inserted": 8,
    "rows_skipped": 0,
    "rows_errors": 0
  }
}
Append-only — kabhi update/delete nahi. Compliance + debugging ke liye.

6.7 Schema Decisions (Why)
Decision	Reason	Alternative Rejected
Pydantic validation over manual if-else	Declarative, single source of truth, structured errors	Manual — duplicate logic, bug-prone
sheet_row_id = {TabName}-{row_index}	Immutable, human-readable, dedup key	UUID — random, debugging mushkil
App check + DB UNIQUE (defense in depth)	App fast + DB guarantee	App-only — race condition risk
Sync order: Investors → Projects → Transactions → Budgets	FK dependencies	Random — FK errors
Per-tab separate commit	Partial success possible; idempotent retry	Single transaction — poora fail ho jaye
validated=True sync ke waqt	Validation pass ho gaya — Pydantic se	False — Phase 06 mein invalid rows skip
6.8 Cross-Questions & Answers
Idempotency kaise ensure kiya?
→ sheet_row_id UNIQUE + app-level dedup check. Do baar sync = same result. Defense in depth — app check fast, DB constraint guarantee.

Sync order kyun important?
→ FK dependencies: Investors → Projects → Transactions → Budgets. Transactions ko project_id chahiye — Projects pehle sync hone chahiye.

Invalid row aaye toh?
→ Pydantic reject karta hai, rows_errors count badhta hai, errors list mein message. Valid rows insert, invalid skip. Partial success — poora sync fail nahi.

Sheet mein row insert ho jaye toh sheet_row_id shift?
→ Row number shift hoga — naya row naya ID. Purana row ID preserve (jab tak delete na ho). Production mein Sheet ke hidden column mein explicit ID better. Honest tradeoff.

Sync fail ho jaye mid-way toh?
→ Har tab separate commit. Agar Transactions mein fail, Investors/Projects already save. Next sync pe Transactions retry — dedup ki wajah se already-saved skip. Idempotency = safe retry.

Audit log mein kya record hota hai?
→ Sync ke baad: action="sync", entity="system", details_json mein fetched/inserted/skipped/errors. Har sync ka record — compliance + debugging.

Pydantic validation AI se kyun nahi?
→ Determinism. AI probabilistic — same input pe different output. Validation 100% deterministic chahiye. AI sirf explanation/insight ke liye (Phase 08).

6.9 Test Results
Pehli sync:

json
{"rows_fetched": 8, "rows_inserted": 8, "rows_skipped": 0, "rows_errors": 0}
Doosri sync (idempotency proof):

json
{"rows_fetched": 8, "rows_inserted": 0, "rows_skipped": 8, "rows_errors": 0}
Sync status:

json
{"last_sync": "2026-12-28T10:05:00", "rows_fetched": 8, "rows_inserted": 0, "rows_skipped": 8, "rows_errors": 0}
Audit log: 2 entries (ek har sync ka)

6.10 Common Errors + Fixes
Error	Cause	Fix
Project not found	Transactions tab mein project name galat	Project name exact match karo
Invalid amount	Sheet mein "abc" ya empty	Sheet data check karo
rows_errors > 0	Validation fail	errors list padho — exact row + field
sheet_row_id already exists	Duplicate — expected	Skip ho jayega, error nahi
FK error


_______________________________________________________________________________

# Phase 07 — Reports & Charts (Matplotlib/Seaborn)

### Status: ✅ Complete

### 7.1 Folder Structure
app/
├── services/
│ └── report_service.py # 4 chart functions + investor statement
├── api/routes/
│ └── reports.py # /charts, /investor/{id}, /summary
└── schemas/
└── report.py # SummaryResponse, InvestorReportResponse, ChartResponse

reports/ # generated charts (gitignored)
├── investment_pie.png
├── expense_bar.png
├── cashflow_line.png
└── anomaly_scatter.png

text

### 7.2 Charts Generated

| Chart | File | Kya Dikhata Hai |
|---|---|---|
| Investment split | `investment_pie.png` | Investor-wise investment % (pie) |
| Expense comparison | `expense_bar.png` | Category-wise expense (bar) |
| Cash flow trend | `cashflow_line.png` | Monthly in/out/balance (line) |
| Anomaly scatter | `anomaly_scatter.png` | Transaction amounts scatter (Phase 08 base) |

### 7.3 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/reports/charts` | Saare 4 charts generate → paths return |
| GET | `/api/v1/reports/investor/{id}` | Investor statement (JSON) |
| GET | `/api/v1/reports/summary` | Full financial snapshot |

### 7.4 Schema Decisions (Why)

| Decision | Reason | Alternative Rejected |
|---|---|---|
| Matplotlib + Seaborn combo | Seaborn = pretty defaults, Matplotlib = fine control | Plotly — rejected (interactive, static kaafi v1) |
| `matplotlib.use("Agg")` | Headless backend — server pe GUI nahi | Default backend — GUI window fail |
| `plt.close(fig)` har chart ke baad | Memory leak se bachao | Close nahi — OOM risk |
| `os.makedirs(REPORTS_DIR, exist_ok=True)` | Folder auto-create | Manual folder — forget ho jata |
| Charts `reports/` folder mein | Gitignored — generated files | DB mein store — unnecessary |

### 7.5 Cross-Questions & Answers

1. **Charts server pe kaise banenge — GUI nahi hai?**
   → `matplotlib.use("Agg")` — headless backend. Seedha PNG save. Server/container mein GUI nahi hota.

2. **`plt.close(fig)` kyun zaroori?**
   → Memory leak se bachao. Matplotlib figures memory mein rehte hain — 1000 charts ke baad OOM. Har chart ke baad close mandatory.

3. **Chart empty kyun aa raha hai?**
   → Data nahi hai — pehle sync karo (`POST /api/v1/sync`). Ya filter galat hai.

4. **Charts kahan dikhenge?**
   → `reports/` folder mein PNG files. Swagger response mein paths aate hain. Optional: StaticFiles mount karke browser mein.

5. **Matplotlib vs Seaborn — dono kyun?**
   → Matplotlib = base engine, fine control. Seaborn = statistical plots, prettier defaults, DataFrame-native. Combo: Seaborn se banate hain, Matplotlib se customize.

6. **Interactive charts kyun nahi (Plotly)?**
   → v1 ke liye static images kaafi. Plotly interactive hai par heavier. Roadmap mein add kar sakte hain.

### 7.6 Test Results

**`GET /api/v1/reports/charts`:**
```json
{
  "charts": [
    {"name": "investment_pie", "path": "reports/investment_pie.png"},
    {"name": "expense_bar", "path": "reports/expense_bar.png"},
    {"name": "cashflow_line", "path": "reports/cashflow_line.png"},
    {"name": "anomaly_scatter", "path": "reports/anomaly_scatter.png"}
  ]
}
GET /api/v1/reports/investor/1:

json
{
  "investor_id": 1,
  "name": "Investor A",
  "email": "a@test.com",
  "total_investment": 100000.0,
  "ownership": {"Project Alpha": 20.0},
  "generated_at": "2026-12-28T10:30:00"
}
7.7 Common Errors + Fixes
Error	Cause	Fix
No display name and no $DISPLAY	GUI backend use ho raha	matplotlib.use("Agg")
Chart empty	Data nahi	Pehle sync karo
FileNotFoundError: reports/	Folder nahi	os.makedirs(REPORTS_DIR, exist_ok=True)
Memory leak	plt.close(fig) nahi	Har chart ke baad close
MatplotlibDeprecationWarning	Seaborn palette	Warnings ignore kar sakte hain
7.8 Deliverables
☑ report_service.py — 4 chart functions + investor statement
☑ reports.py route — /charts, /investor/{id}, /summary
☑ report.py schema — updated
☑ 4 PNG charts generate
☑ Investor statement JSON
☑ docs/phase-07-decisions.md
☑ Git commit: feat(reports): 4 charts with Matplotlib/Seaborn + investor statement

_________________________________________________________________________
## Phase 08 — AI Engine (Anomaly Detection + Insights + Forecast + Approval)

### Status: ✅ Complete

### 8.1 Folder Structure
app/
├── services/
│ └── ai_service.py # 2-layer AI: rules + LLM
├── api/routes/
│ └── ai.py # /analyze, /anomalies, /approve, /insights, /forecast
└── schemas/
└── ai.py # AnalyzeRequest, AnomalyResponse, ApprovalRequest, etc.

text

### 8.2 2-Layer AI Design
Layer 1: Python Rules (deterministic, always runs)

amount > 3 × category average → flag

exact duplicate (description+amount) → flag

budget deviation > 20% → flag

Layer 2: LLM (Groq — llama-3.3-70b-versatile)

Layer 1 flags ko explain karta hai (natural language)

Period summary generate karta hai

Forecast commentary

STRICT: financial numbers LLM se nahi — sirf explanation

Temperature = 0 (deterministic)

Output: structured JSON

text

**Key principle:** Financial numbers **kabhi AI se nahi** — Python se. AI sirf **explain** karta hai.

### 8.3 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/ai/analyze` | Anomaly detection run (Layer 1 + Layer 2) |
| GET | `/api/v1/ai/anomalies` | Flagged anomalies (pending approval) |
| POST | `/api/v1/ai/approve/{id}` | Human approve/reject |
| GET | `/api/v1/ai/insights` | AI-generated financial summary |
| GET | `/api/v1/ai/forecast/{project_id}` | Cash flow forecast + commentary |

### 8.4 Anomaly Rules (Layer 1)

| Rule | Detection | Example |
|---|---|---|
| Amount spike | `amount > 3 × category average` | Labour 50k vs avg 5k → flag |
| Duplicate pattern | Same `description + amount` | Two identical rows → flag |
| Budget deviation | `|actual - budgeted| / budgeted > 20%` | 55k actual vs 50k budget → +10% (no flag), 65k → +30% (flag) |

### 8.5 Human Approval Workflow
AI analysis → ai_analyses table (status="pending")
│
▼
GET /ai/anomalies (pending list)
│
▼
POST /ai/approve/{id} (status="approved"/"rejected")
│
▼
audit_logs entry (action="approve"/"reject")

text

**AI output direct apply nahi hota** — human verify karta hai. Compliance + trust.

### 8.6 Schema Decisions (Why)

| Decision | Reason | Alternative Rejected |
|---|---|---|
| 2-layer AI (rules + LLM) | Rules cheap/fast/deterministic; LLM explain karta hai | Sirf LLM — unreliable for flags, expensive |
| Numbers Python se, LLM se nahi | Determinism, no hallucination, 100% accuracy | LLM calculate — probabilistic |
| Temperature 0 | Deterministic output — same input, same output | Default temp — random |
| Human approval workflow | Compliance + trust; AI direct apply nahi | Auto-apply — no oversight |
| Rule-based fallback | Groq fail ho toh system kaam kare | No fallback — system down |
| Structured JSON output | Pydantic validation; parse reliable | Free text — parse unreliable |

### 8.7 Cross-Questions & Answers

1. **Financial calculations AI se kyun nahi?**
   → Determinism. AI probabilistic hai — same input pe different output. Financial data mein 100% accuracy chahiye. AI sirf explanation/insight ke liye.

2. **AI hallucination se kaise bacha?**
   → Numbers Python se, LLM sirf explanation. Pydantic validation. System prompt strict: "NEVER calculate." Output structured JSON.

3. **Anomaly detection sirf LLM se kyun nahi?**
   → Rules cheap, fast, deterministic, explainable. LLM expensive aur unreliable for flags. Rules flag karte hain, LLM explain karta hai. Layered approach — best of both.

4. **Prompt injection kya hai? Risk hai?**
   → Sheet data prompt mein jaata hai — sanitization. Output schema constraint. System prompt strict. Risk kam hai kyunki hum sirf aggregated data bhejte hain, raw user input nahi.

5. **Groq fail ho jaye toh?**
   → Fallback: rule-based explanation + `ai_model="rule-based-fallback"`. Graceful degradation. Retry logic bhi add kar sakte hain.

6. **Temperature kya hai? Value?**
   → 0.0–1.0 randomness. Financial explanations = deterministic chahiye → temperature 0.

7. **Token limit cross ho jaye?**
   → Chunking/summarization — batch mein bhejo. Abhi chhota data hai, issue nahi. Scale pe handle karna padega.

8. **Human approval kyun?**
   → AI output direct apply nahi — human verify karta hai. Compliance + trust. `status="pending"` → approve/reject. Audit log mein record.

### 8.8 Test Results

**`POST /api/v1/ai/analyze`:**
```json
{
  "analysis_id": 1,
  "anomalies": [
    {
      "type": "amount_spike",
      "transaction_id": 5,
      "category": "Labour",
      "amount": 50000.0,
      "category_avg": 5000.0,
      "reason": "Amount 50000.00 is more than 3x category average 5000.00"
    }
  ],
  "explanation": "The detected anomaly shows a Labour expense of 50,000 which is significantly higher than the category average of 5,000...",
  "status": "pending"
}
POST /api/v1/ai/approve/1:

json
{"id": 1, "status": "approved"}
Audit log: approve entry record

8.9 Common Errors + Fixes
Error	Cause	Fix
GROQ_API_KEY missing	.env mein key nahi	Groq console se key lo, .env mein daalo
Groq call failed	Network/quota	Fallback automatically — rule-based explanation
404 Analysis not found	ID exist nahi	GET /ai/anomalies se valid ID lo
No anomalies detected	Data clean hai	Normal — koi anomaly nahi
Empty explanation	LLM fail	Fallback — rule-based explanation
8.10 Deliverables
☑ ai_service.py — Layer 1 rules + Layer 2 LLM
☑ ai.py route — analyze, anomalies, approve, insights, forecast
☑ ai.py schema — updated
☑ GROQ_API_KEY .env mein
☑ Anomaly detection + explanation working
☑ Human approval + audit log
☑ Insights + forecast
☑ docs/phase-08-decisions.md
☑ Git commit: feat(ai):