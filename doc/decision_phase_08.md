# Phase 08 Decisions — AI Engine

## 3 Decisions Jo Maine Liye

### 1. 2-Layer AI — Python rules + LLM
- **Kya:** Layer 1 rules flag karte hain, Layer 2 LLM explain karta hai
- **Kyun:** Rules cheap, fast, deterministic. LLM expensive, probabilistic. Best of both.
- **Alternative:** Sirf LLM — rejected (unreliable for flags, expensive)

### 2. Numbers Python se, LLM se nahi
- **Kya:** Financial calculations Python engine se. LLM sirf explanation.
- **Kyun:** Determinism. AI hallucination risk. Financial data mein 100% accuracy.
- **Alternative:** LLM se calculate — rejected (probabilistic, hallucination)

### 3. Human approval workflow
- **Kya:** AI output `status="pending"` → human approve/reject
- **Kyun:** Compliance + trust. AI direct apply nahi.
- **Alternative:** Auto-apply — rejected (no oversight)

## 3 Cross-Questions Jo Mujhe Aaye

1. **"AI hallucination se kaise bacha?"**
   → Numbers Python se, LLM sirf explanation. Pydantic validation. System prompt strict.

2. **"Layer 1 rules kyun, sirf LLM kyun nahi?"**
   → Rules cheap, fast, deterministic, explainable. LLM expensive, unreliable for flags.

3. **"Groq fail ho jaye toh?"**
   → Rule-based fallback + `ai_model="rule-based-fallback"`. Graceful degradation.

   "Financial calculations AI se kyun nahi?"
→ Determinism. AI probabilistic — same input pe different output. Financial data mein 100% accuracy chahiye. AI sirf explanation/insight ke liye.

"AI hallucination se kaise bacha?"
→ Structured output + Pydantic validation. Numbers LLM se nahi — Python se. LLM ko sirf explanation denge. System prompt: "NEVER calculate."

"Anomaly detection sirf LLM se kyun nahi?"
→ Rules cheap, fast, deterministic, explainable. LLM expensive aur unreliable for flags. Rules flag karte hain, LLM explain karta hai. Layered approach.

"Prompt injection kya hai? Risk hai?"
→ Sheet data prompt mein jaata hai — sanitization. Output schema constraint. System prompt strict. Risk kam hai kyunki hum sirf aggregated data bhejte hain, raw user input nahi.

"Groq fail ho jaye toh?"
→ Fallback: rule-based explanation + ai_model="rule-based-fallback". Graceful degradation. Retry logic bhi add kar sakte hain.

"Temperature kya hai? Value?"
→ 0.0-1.0 randomness. Financial explanations = deterministic chahiye → temperature 0.

"Token limit cross ho jaye?"
→ Chunking/summarization — batch mein bhejo. Abhi chhota data hai, issue nahi. Scale pe handle karna padega.

"Human approval kyun?"
→ AI output direct apply nahi — human verify karta hai. Compliance + trust. status="pending" → approve/reject. Audit log mein record.