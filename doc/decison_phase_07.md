# Phase 07 Decisions — Reports & Charts

## 3 Decisions Jo Maine Liye

### 1. Matplotlib + Seaborn combo
- **Kya:** Seaborn se chart banate hain, Matplotlib se customize
- **Kyun:** Seaborn = pretty defaults, DataFrame-native. Matplotlib = fine control.
- **Alternative:** Plotly — rejected (interactive, static images kaafi v1 ke liye)

### 2. Agg backend (headless)
- **Kya:** `matplotlib.use("Agg")`
- **Kyun:** Server pe GUI nahi hota — seedha file save. Production-ready.
- **Alternative:** Default backend — rejected (GUI window khulne ki koshish, server pe fail)

### 3. `plt.close(fig)` har chart ke baad
- **Kya:** Figure close karo save ke baad
- **Kyun:** Memory leak se bachao — 1000 charts ke baad OOM
- **Alternative:** Close nahi — rejected (memory leak)

## 3 Cross-Questions Jo Mujhe Aaye

1. **"Charts server pe kaise banenge — GUI nahi hai?"**
   → Agg backend — headless. Seedha PNG save.

2. **"Chart empty kyun aa raha hai?"**
   → Data nahi hai — pehle sync karo. Ya filter galat hai.

3. **"Memory leak kaise bachoge?"**
   → Har chart ke baad `plt.close(fig)`. Warna figures memory mein rehte hain.