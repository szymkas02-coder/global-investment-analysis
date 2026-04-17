# GEM Main Strategy — Backtest 1993–2025

## Overview

This project implements and backtests the **Global Equity Momentum (GEM)** strategy as described by Gary Antonacci in *Dual Momentum Investing* (2014). The core idea is simple: every month, ask which equity market grew fastest over the past year — and hold it. If neither market beats bonds, rotate to the safe asset. The strategy combines two momentum mechanisms: *relative momentum* (S&P500 vs. international equities) and *absolute momentum* (risky assets vs. a safe asset).

## Methodology

The algorithm runs monthly. For each risky asset, 12-1 momentum is computed: `momentum(t) = price(t-1) / price(t-13) - 1`. The last month is intentionally skipped to avoid short-term reversal noise. The asset with the highest momentum is selected, then compared against the safe asset (synthetic 10-year US Treasury). If the risky asset wins, it is held; otherwise the portfolio moves to bonds. Rebalancing is monthly with no intraday trading. Polish capital gains tax (Belka, 19%) is applied as a lump sum at the end of the backtest period.

## Key Results (1993–2025, price return)

| Strategy | CAGR | Max Drawdown | Sharpe |
|---|---|---|---|
| GEM | 7.61% | −29.6% | 0.68 |
| S&P500 Buy & Hold | 8.63% | −52.6% | 0.63 |

GEM significantly reduces maximum drawdown while maintaining competitive risk-adjusted returns (Sharpe 0.68 vs. 0.63).

## Files

- `GEM_backtest_1.ipynb` — full backtest notebook with signal logic, equity curves, and trade log analysis
- `GEM_backtest_article.md` — written article explaining the strategy, methodology, and results
