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
