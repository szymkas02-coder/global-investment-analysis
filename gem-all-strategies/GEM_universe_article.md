# GEM Universe Comparison — Which Assets Perform Best?

*60 configurations, 32 years of data, one conclusion: Gold and Nasdaq are a powerful combination — but it comes at a price.*

---

## Purpose of the Experiment

The GEM strategy works by selecting the strongest asset and holding it. But which assets are worth including in the universe? Does adding more assets improve performance? Is it better to rotate to bonds, cash, or stay in equities at all times?

I tested **60 configurations**:
- **5 assets:** S&P500, Nasdaq, Gold, ExUS basket, EM basket
- **20 combinations:** all pairs and triples
- **3 safe-asset variants:** bonds (synthetic 10Y Treasury), cash (0%), none (always in equities)

Data: `obrobione_close.csv` — price return, 1993–2025. Starting capital: $20,000. Belka 19% applied as a lump sum at the end.

---

## Benchmark

| S&P500 Buy & Hold | CAGR | Max DD | Sharpe |
|---|---|---|---|
| | 8.63% | −52.56% | 0.631 |

This is the reference point. GEM must beat Sharpe or Max DD to be meaningful — beating CAGR while accepting dramatically higher risk is not a success.

---

## Results — Full Table

[CHART: nb3_plot3_cagr_heatmap.png]

60 configurations sorted by CAGR. Several things stand out immediately.

[CHART: nb3_plot2_risk_return_scatter.png]

---

## Winner: Nasdaq + Gold

| Configuration | CAGR | Max DD | Sharpe | Calmar | After-tax |
|---|---|---|---|---|---|
| Nasdaq+Gold \| NoSafe | **13.99%** | −47.18% | 0.791 | 0.296 | $1,005,653 |
| Nasdaq+Gold \| Cash | 12.69% | −49.03% | 0.740 | 0.259 | $703,191 |
| SP500+Nasdaq+Gold \| NoSafe | 12.35% | −52.27% | 0.715 | 0.236 | $639,700 |
| Nasdaq+Gold+ExUS \| NoSafe | 12.34% | −47.18% | 0.726 | 0.261 | $636,284 |
| Nasdaq+Gold+EM \| NoSafe | 12.28% | −47.18% | 0.723 | 0.260 | $626,521 |

**Nasdaq+Gold with no safe asset: CAGR 13.99%, Sharpe 0.791, terminal value $1,005,653 from $20,000.**

That is over one million dollars — more than double the S&P500 Buy & Hold result over the same period.

[CHART: nb3_plot5_top5_equity.png]

Why do Nasdaq and Gold work so well together? They are two assets with **negative correlation during crises** — when Nasdaq falls, Gold often gains (safe-haven effect). The momentum strategy naturally switches between them at the right moments.

**But there is a catch:** Max Drawdown of −47.18% is almost as deep as S&P500 Buy & Hold. NoSafe means no rotation to a safe asset — in bad times the strategy stays in whichever asset falls more slowly, but still falls.

---

## Worst Configurations

| Configuration | CAGR | Max DD | Sharpe |
|---|---|---|---|
| ExUS+EM \| Cash | 3.70% | −25.40% | 0.402 |
| ExUS+EM \| NoSafe | 4.22% | −53.50% | 0.355 |
| ExUS+EM \| Bonds | 5.78% | −22.96% | 0.553 |

**ExUS+EM without any US asset is a recipe for poor performance.** Ex-US markets had significantly weaker momentum than the US over the past 30 years — GEM rotates between two weak assets and has nowhere to escape to.

---

## Safe Asset Matters — But Not the Way You Think

[CHART: nb3_plot1_cagr_by_safe.png]

| Safe mode | Avg CAGR | Max CAGR | Min CAGR |
|---|---|---|---|
| NoSafe | **9.75%** | 13.99% | 4.22% |
| Cash | 9.03% | 12.69% | 3.70% |
| Bonds | 8.71% | 10.83% | 5.78% |

**NoSafe wins on CAGR** — because it does not pay the "insurance premium." But average Max DD for NoSafe is −40.7% vs −43.4% for triples. Bonds produce the lowest CAGR but also the narrowest dispersion of outcomes — less upside, but also less catastrophe.

Interesting observation: **Cash as a safe asset often produces better CAGR than Bonds** — especially in recent years when rising interest rates destroyed bond prices.

---

## More Assets = Better?

| N assets | Avg CAGR | Avg Max DD | Avg Sharpe |
|---|---|---|---|
| 2 | 8.71% | −40.72% | 0.62 |
| 3 | **9.62%** | −43.42% | **0.65** |

Triples have higher average CAGR and Sharpe — but also deeper average drawdowns. More assets give a greater chance of catching a strong trend, but do not guarantee better downside protection.

---

## Top 5 Risk-Adjusted: CAGR + Low DD + Low Volatility

If you care not only about CAGR but also about sleeping soundly — a different leaderboard emerges:

[CHART: nb3_plot7_best_riskadjusted.png]

| Configuration | CAGR | Max DD | Ann Vol | Sharpe | Calmar | Score |
|---|---|---|---|---|---|---|
| SP500+Gold \| NoSafe | 11.26% | −30.50% | 15.30% | 0.783 | 0.369 | 0.721 |
| SP500+EM \| Bonds | 9.00% | −27.24% | 12.59% | 0.761 | 0.331 | 0.719 |
| SP500+ExUS \| Cash | 7.30% | −21.19% | 11.97% | 0.663 | 0.344 | 0.716 |
| SP500+Gold \| Cash | 10.29% | −28.65% | 14.57% | 0.755 | 0.359 | 0.714 |
| SP500+ExUS+EM \| Cash | 7.90% | −23.53% | 12.44% | 0.687 | 0.336 | 0.710 |

**SP500+Gold with no safe asset** — Sharpe 0.783 (vs 0.631 for B&H), Max DD −30.5% (vs −52.6% for B&H), CAGR 11.26%. The best compromise: higher return, half the drawdown, higher Sharpe.

**SP500+ExUS | Cash** is the smoothest ride: Max DD only −21.19%, volatility 11.97% — at the cost of lower CAGR (7.30%).

[CHART: nb3_plot8_vol_vs_dd.png]

---

## Which Assets Appear Most Often in the Top 10?

[CHART: nb3_plot4_asset_frequency.png]

The answer is clear: **Gold and Nasdaq** dominate the top 10. S&P500 appears as a complement. ExUS and EM only appear in the top 10 when paired with Gold or Nasdaq.

In the bottom 10: **ExUS and EM without US** — almost always.

---

## Conclusions

**What works:**
- Nasdaq + Gold = highest CAGR in every safe-asset variant
- SP500 + Gold = best risk-adjusted performance (Sharpe, Calmar, low DD)
- Triples on average better than pairs

**What doesn't work:**
- ExUS + EM without any US asset = worst results
- Bonds as safe asset = lowest CAGR (but most stable outcomes)

**Key trade-offs:**
- Want max CAGR? → Nasdaq+Gold, NoSafe. But accept −47% drawdown.
- Want peace of mind? → SP500+Gold or SP500+ExUS, Cash/Bonds. Lower CAGR but a calmer portfolio.
- Want a balance? → SP500+Gold, NoSafe. Best Sharpe and Calmar in the entire table at CAGR 11.26%.

---

## Caveats

- Data is **price return** — dividends excluded. Total return would favor ExUS and EM more.
- **Look-ahead bias**: we know now that Nasdaq+Gold worked. In 1993 this was not obvious.
- **Tax**: Belka applied as a lump sum at the end — realistic per-transaction tax (as in the live simulation notebook) would reduce results for all configurations with frequent rebalancing.

---

*Code: `GEM_universe_comparison.ipynb` | Data: obrobione_close.csv (price return 1993–2025) | Not investment advice.*
