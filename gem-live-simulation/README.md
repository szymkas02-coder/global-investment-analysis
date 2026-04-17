# GEM Live Simulation — Real ETFs with Realistic Tax Treatment

## Overview

The base GEM backtest uses raw index data and applies Polish capital gains tax (Belka, 19%) as a single lump sum at the end. This project makes the simulation more realistic in two ways: it uses **real ETFs with total return** (dividends reinvested) instead of price-return indices, and it applies Belka **at every sell transaction** rather than deferred to the end. The result is a more honest picture of what a Polish investor would actually earn.

## Methodology

Three ETFs are used: **SPY** (S&P500, available from 1993), **EFA** (MSCI EAFE developed ex-US, from 2001), and **IEF** (7–10Y US Treasuries as the safe asset, from 2002). Because EFA and IEF only start in 2001–2002, the backtest period is **January 2003 – March 2026** (~23 years). Starting capital is $20,000. The algorithm is standard GEM: monthly 12-1 momentum, top asset selection, absolute-momentum filter against IEF. At each position change, the realized gain is taxed at 19% before reinvesting in the new ETF.

## Key Results (2003–2026, total return ETFs, per-transaction Belka)

| Strategy | CAGR | Max Drawdown | Sharpe | Terminal Value |
|---|---|---|---|---|
| GEM (realistic) | 5.69% | −27.33% | 0.49 | $67,862 |
| SPY Buy & Hold | ~10%+ | ~−55% | — | — |

Per-transaction tax drag reduces CAGR meaningfully compared to the deferred-tax backtest, highlighting the real cost of active rebalancing under Polish tax rules.

## Files

- `GEM_live_simulation_1.ipynb` — simulation notebook with ETF data, per-transaction tax logic, and equity curve comparison
- `GEM_live_article.md` — written article discussing the gap between index-based and ETF-based backtests
