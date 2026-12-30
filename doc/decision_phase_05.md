# Phase 05 Decisions — FastAPI Layer

## 3 Decisions Jo Maine Liye

### 1. Dependency Injection for DB session
- **Kya:** `Depends(get_db)` — har request pe naya session
- **Kyun:** Clean state, proper cleanup (`finally: db.close()`), testable (mock session inject kar sakte hain)
- **Alternative:** Global session — rejected (thread-unsafe, stale data)

### 2. API key over JWT
- **Kya:** `X-API-Key` header check
- **Kyun:** Internal system, single admin user. Login UI out of scope (v1).
- **Alternative:** JWT — rejected (user login flow chahiye, out of scope)
- **Production:** JWT + role-based access

### 3. Router-level dependencies
- **Kya:** `dependencies=[Depends(verify_api_key)]` router pe
- **Kyun:** Har endpoint pe repeat nahi — ek jagah define, sab routes pe apply
- **Alternative:** Per-route dependency — rejected (duplication)

## 3 Cross-Questions Jo Mujhe Aaye

1. **"`yield` kyun, `return` kyun nahi?"**
   → `yield` = generator dependency. FastAPI request ke baad `finally` chalata hai — session close. `return` se connection leak.

2. **"422 vs 400 vs 401?"**
   → 422 = Pydantic validation fail. 400 = logic error. 401 = API key galat. 404 = not found. 409 = duplicate.

3. **"`from_attributes=True` kya hai?"**
   → ORM object → Pydantic model conversion. SQLAlchemy object ke attributes map hote hain. Iske bina ValidationError.