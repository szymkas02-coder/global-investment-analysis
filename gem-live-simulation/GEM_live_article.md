# GEM in Practice — ETFs, Tax, and a Realistic Simulation 2003–2026

*Backtesting on index data is one thing. What happens when you add real ETFs and per-transaction capital gains tax?*

---

## From Theory to Practice

In the previous article I tested the GEM strategy on raw index data going back to 1993. The result was promising: CAGR 7.61%, Max Drawdown −29.6%, Sharpe 0.68 — versus S&P500 Buy & Hold with Max DD −52.6%.

But that backtest had two simplifications:
1. **Price return data** (no dividends) — results underestimated for both strategies
2. **Tax applied as a lump sum at the end** — unrealistic, because in Poland you pay it on every sale

This article fixes both problems. I use **ETFs with total return** (dividends reinvested) and **per-transaction Belka tax** (Polish capital gains tax, 19%). The results are... telling.

---

## Universe and Data

| ETF | What it represents | Dividends | Available from |
|---|---|---|---|
| SPY | S&P500 | ✅ reinvested | 1993 |
| EFA | MSCI EAFE (developed markets ex-US) | ✅ reinvested | 2001 |
| IEF | 7–10Y US Treasuries (safe asset) | ✅ reinvested | 2002 |

**Backtest period:** January 2003 – March 2026 (~23 years)  
**Starting capital:** $20,000  
**Tax:** 19% Belka applied at **every sale** on the realized gain

---

## Algorithm (Recap)

At the end of every month:

1. Compute 12-1 momentum for SPY and EFA: `momentum = price(t-1) / price(t-13) - 1`
2. Select the ETF with higher momentum
3. If its momentum > IEF momentum → buy it; otherwise → buy IEF
4. On position change: sell current ETF, pay Belka on realized gain, buy new ETF

---

## Results

### Key Metrics (2003–2026)

| Strategy | CAGR | Max DD | Sharpe | Calmar | Win Rate | Terminal Value |
|---|---|---|---|---|---|---|
| GEM (per-transaction Belka) | **5.69%** | **−27.33%** | 0.49 | 0.21 | 58.9% | $67,862 |
| SPY Buy & Hold (gross) | 11.88% | −50.78% | **0.75** | 0.23 | **66.4%** | $238,589 |
| SPY Buy & Hold (after lump-sum Belka) | ~9.8% | −50.78% | — | — | — | $197,057 |

**From $20,000 after ~23 years:**
- GEM with realistic Belka: **$67,862** (tax already deducted throughout)
- SPY Buy & Hold after Belka: **$197,057** (tax deducted as a single lump sum at the end)

[CHART: nb2_plot2_equity_curves.png]

### Belka Tax — The Hidden Cost of Momentum

GEM paid a total of **$16,396 in Belka tax** over 23 years — across 44 sell transactions. That is not a small amount. At every rebalancing with a gain, 19% of the earned profit leaves the account and stops compounding.

SPY Buy & Hold did not sell **even once** during this period — Belka only hits at the very end, while the entire gain compounds throughout.

[CHART: nb2_plot7_tax.png]

This is the fundamental tax advantage of Buy & Hold over momentum strategies in the Polish tax system: **deferred tax = more time for compound interest to work.**

---

## Year by Year

[CHART: nb2_plot3_annual_returns.png]

| Year | GEM | SPY B&H | Comment |
|---|---|---|---|
| 2008 | **−2.8%** | −36.8% | GEM in IEF — protection worked |
| 2009 | −3.5% | +26.4% | GEM re-entered too late |
| 2013 | +17.7% | +32.3% | Strong bull market, GEM lagged |
| 2021 | +28.7% | +28.7% | Identical — both in SPY |
| 2022 | **−21.2%** | −18.2% | GEM did not rotate in time — EFA also fell |
| 2024 | +24.9% | +24.9% | Identical — both in SPY |

Notable observations:
- **2022** was a year where GEM failed — EFA (international markets) had higher momentum than SPY, but also declined. The strategy did not protect because no asset had sufficiently positive absolute momentum early enough.
- Many years GEM and SPY produce **identical results** (2014, 2021, 2024) — because GEM stayed in SPY for the entire year.

---

## Drawdown

[CHART: nb2_plot4_drawdown.png]

Max Drawdown GEM: **−27.33%** vs SPY: **−50.78%**. Still a significant risk-management advantage. But GEM's Sharpe ratio (0.49) is lower than SPY's (0.75) here — a surprising reversal compared to the index-based backtest.

Why? Two reasons:
1. **Shorter period** (23 years instead of 32) — fewer data points, different market conditions
2. **Realistic Belka** reduces GEM's effective return without affecting the gross SPY Sharpe calculation

[CHART: nb2_plot5_rolling_cagr.png]

---

## Current Signal (March 2026)

```
Signal:   EFA  (MSCI EAFE)
Action:   HOLD (already in EFA)

12-1 Momentum:
  SPY: +16.81%
  EFA: +33.79%  ← WINNER
  IEF:  +6.43%
```

As of March 2026, international markets (EFA) have momentum nearly twice as high as S&P500. The strategy holds EFA and does not change position.

---

## Signals and Allocation

[CHART: nb2_plot1_signal_timeline.png]

Over 23 years the strategy executed **89 transactions** (44 sells). That is an average of ~4 position changes per year — more than one might expect from a "monthly rebalancing" approach. Each of those sales is a potential tax event.

---

## Conclusions — An Honest Comparison

GEM with realistic per-transaction tax performs **significantly worse** than in backtests without Belka:

| | GEM (ongoing Belka) | SPY B&H (lump-sum Belka at end) |
|---|---|---|
| Terminal value | $67,862 | $197,057 |
| CAGR | 5.69% | ~9.8% after Belka |
| Max DD | −27.33% | −50.78% |

**Where GEM still wins:** protection from major crashes (2008: −2.8% vs −36.8%).  
**Where GEM loses:** tax efficiency, CAGR, Sharpe in this period.

### Three Key Takeaways

**1. Belka is not a formality.**  
$16,396 in tax paid over 23 years represents money that stopped compounding. For momentum strategies with frequent rebalancing, Belka is a real, recurring cost.

**2. Buy & Hold has a structural tax advantage.**  
You defer Belka for the entire investment horizon. The same effect as an IKE/IKZE account — but without the contribution limits.

**3. GEM still protects against crashes.**  
If a −50% drawdown is psychologically unacceptable to you — GEM makes sense. You pay for that protection with lower CAGR and higher tax drag.

---

## What's Next?

Future articles in this series:
- **Universe comparisons** — what changes when we add Gold, Nasdaq, EM?
- **GEM with regular contributions** — how does the strategy perform with monthly DCA?
- **ETFs in IKE/IKZE accounts** — does GEM look different without Belka?

---

*Code: `GEM_live_simulation.ipynb` | Data: yfinance (total return) | Not investment advice.*
