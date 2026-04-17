# Global Equity Momentum (GEM) — Does Momentum Really Work? Backtest 1993–2025

*An investment strategy you can describe in one sentence — that has outperformed the market on a risk-adjusted basis for 30 years.*

---

## What is the GEM Strategy?

Imagine asking yourself one question every month: **which equity market grew fastest over the past year?** Then you simply buy that market. If none of them grew — you rotate to bonds.

That, in short, is the **Global Equity Momentum (GEM)** strategy, described by Gary Antonacci in *Dual Momentum Investing* (2014). It belongs to the class of momentum strategies — one of the best-documented market anomalies in academic finance.

GEM is built on two mechanisms:

1. **Relative momentum** — select the best-performing market among the available candidates (S&P500 vs. international markets)
2. **Absolute momentum** — check whether equities are worth holding at all, by comparing the best market against a "safe" asset (bonds or cash)

---

## How Does the Algorithm Work?

At the end of every month, three steps are executed:

**Step 1:** Compute 12-1 momentum for each risky asset:
```
momentum(t) = price(t-1) / price(t-13) - 1
```
The last month is intentionally skipped — the short-term reversal effect distorts the signal.

**Step 2:** Select the asset with the highest momentum. Compare it against the safe asset:
- If `momentum_risky > momentum_safe` → invest in the best market
- If `momentum_risky ≤ momentum_safe` → rotate to the safe asset

**Step 3:** Rebalance once a month. No intraday trading.

---

## Data and Methodology

**Period:** January 1993 – August 2025 (32 years)  
**Risky assets:** S&P500 + basket of developed markets ex-US (ASX200, CAC40, FTSE100, DAX, HangSeng, IBEX35, EuroStoxx50, Nikkei225)  
**Safe asset:** Synthetic 10Y US Treasury bond index (built from FRED DGS10 data) *or* cash (0%)  
**Starting capital:** $20,000  
**Tax:** 19% Polish capital gains tax (Belka), applied as a lump sum on total profit at the end of the period

**Important methodological caveats:**
- All data is **price return** — dividends excluded. Results are underestimated: dividends historically add ~2%/year for S&P500 and ~3% for international markets
- The ExUS basket is reliable only from 1993 onward — earlier it consisted mainly of Nikkei225, causing artificial jumps as more indices were added
- No transaction costs or price slippage modeled

---

## Results

### Key Metrics (1993–2025)

| Strategy | CAGR | Max Drawdown | Sharpe | Calmar | Win Rate |
|---|---|---|---|---|---|
| GEM (safe = Bonds) | **7.61%** | −29.63% | **0.68** | 0.26 | 62.2% |
| GEM (safe = Cash) | 7.30% | **−21.19%** | 0.66 | **0.34** | 51.3% |
| S&P500 Buy & Hold | 8.91% | −52.56% | 0.63 | 0.17 | 64.3% |

**Terminal portfolio values from $20,000:**

| Strategy | Gross | After Belka tax |
|---|---|---|
| GEM (Bonds) | $201,773 | $167,237 |
| GEM (Cash) | $184,015 | $152,852 |
| S&P500 B&H | $294,465 | $242,316 |

### How to Read These Numbers

S&P500 Buy & Hold won on CAGR (8.91% vs 7.61%) and terminal value. But did it really win?

The key difference lies in **maximum drawdown**: S&P500 suffered −52.56% (2008 crisis) and −38.5% (COVID 2020). GEM with bonds — only −29.63%. This is a fundamental psychological and practical difference: at −52% you lose more than half your capital, and it is extremely hard not to panic-sell. GEM protected capital at those moments.

GEM's Sharpe ratio (0.68) is higher than S&P500's (0.63) — similar returns at lower risk.

### Signal Distribution (32 years)

| Signal | GEM (Bonds) | GEM (Cash) |
|---|---|---|
| S&P500 | 174 months (46%) | 197 months (52%) |
| ExUS | 106 months (28%) | 103 months (27%) |
| Safe asset | 99 months (26%) | 79 months (21%) |

The strategy spends approximately 1/4 of the time out of the market — precisely when markets are falling.

### Most Characteristic Years

**Where GEM shone:**
- **2001–2002** (dot-com bubble): GEM +15%, +0% vs S&P500 −13%, −23% — bonds preserved capital
- **2008**: GEM (Bonds) +18.9% vs S&P500 −38.5% — historic capital protection
- **2022**: GEM (Cash) −13.3% vs S&P500 −19.4% — limited losses

**Where GEM underperformed:**
- **2009, 2019, 2020**: strong post-crisis recoveries — GEM re-entered too late
- **1995–1999**: bull market, S&P500 +34%, +20%, +31%, +27%, +20% — momentum reacted too slowly

---

## Conclusions

GEM is a strategy for patient investors who prefer **a calmer night's sleep** at the cost of slightly lower absolute returns. Over 32 years:

✅ Protected against the biggest crashes (2001–2002, 2008)  
✅ Sharpe ratio higher than Buy & Hold  
✅ Simple mechanics — once a month, zero subjective decisions  

❌ Does not beat B&H on long-term absolute return  
❌ Re-enters late after crashes (the cost of "insurance")  
❌ Belka tax hits hard over long horizons  
❌ Backtest based on price return — real results with dividends would be higher for both strategies  

**Who is it for?** Investors with a 10+ year horizon who know they cannot psychologically withstand a −50% drawdown and want a simple, mechanical system.

---

## What's Next?

Future articles will explore:
- How results change with different asset sets (S&P500 + Gold, Nasdaq + EM, etc.)
- How GEM performs with regular contributions and a Polish brokerage account
- Available ETFs for Polish investors

---

*Source code: `GEM_backtest.ipynb`*  
*Data: obrobione_close.csv (price return), DGS10.csv (FRED)*  
*Disclaimer: this is not investment advice.*
