# Global Investment Analysis

Quantitative research into global asset allocation and momentum-based strategies, implemented from first principles and backtested over three decades of market data. Built as a rigorous personal finance tool and portfolio project by an atmospheric physicist applying scientific computing methods to investment research.

---

## Strategy Overview: Global Equity Momentum (GEM)

The core of this project is a full implementation of Gary Antonacci's **Global Equity Momentum** strategy (*Dual Momentum Investing*, 2014), grounded in the momentum anomaly documented by Jegadeesh and Titman (1993).

GEM uses a single 12-month lookback signal (12-1: last month skipped to avoid short-term reversal):

1. Compute momentum for each risky asset. Select the strongest performer.
2. If the best risky asset beats the safe asset — hold it. Otherwise rotate to bonds or cash.

This rules-based, monthly-rebalanced approach historically reduces maximum drawdown significantly relative to a passive equity allocation while preserving much of the long-run return. No forecasting, no parameter optimization, one trade per month at most.

**Backtested results (1993–2025, price return, Belka tax 19% applied):**

| Strategy | CAGR | Max Drawdown | Sharpe | Calmar |
|---|---|---|---|---|
| GEM (safe = Bonds) | 7.61% | −29.63% | 0.68 | 0.26 |
| GEM (safe = Cash) | 7.30% | −21.19% | 0.66 | 0.34 |
| S&P 500 Buy & Hold | 8.63% | −52.56% | 0.63 | — |

GEM trails S&P 500 CAGR slightly but cuts maximum drawdown by nearly half. Note: dividends excluded — real GEM returns are understated by ~2–3%/year.

---

## What This Repository Contains

### Data Infrastructure (`global-assets/`)
- 33 global assets sourced via yfinance: major stock indices (North America, Europe, Asia) and commodity futures
- Full pipeline from raw OHLCV download through US CPI inflation adjustment (real returns, base = most recent date)
- Gold prices pre-2002 backfilled from Comex CSV to extend history
- Coverage: S&P 500 from 1927, full cross-asset universe from 1993
- EDA: correlations, volatility regimes, return distributions across asset classes

### GEM Backtest (`gem-main/`)
- Complete GEM implementation: relative + absolute momentum, configurable safe-asset choice
- Risky universe: S&P 500 + basket of developed markets ex-US (ASX200, CAC40, FTSE100, DAX, Hang Seng, IBEX35, EuroStoxx50, Nikkei225)
- Safe asset: synthetic 10Y US Treasury index built from FRED DGS10 data, or cash
- Metrics: CAGR, max drawdown, Sharpe, Calmar, monthly win rate

### Universe Sensitivity Analysis (`gem-all-strategies/`)
- Systematic comparison of **60 GEM configurations**: 5 assets (S&P500, Nasdaq, Gold, ExUS, EM) × 20 pair/triple combinations × 3 safe-asset variants
- Identifies which configuration choices are robust vs. which are sensitive to universe definition
- Key finding: Nasdaq + Gold combination achieves highest Sharpe but with elevated volatility — robustness vs. optimisation trade-off clearly visible

### Live Paper-Trading Simulation (`gem-live-simulation/`)
- Forward-looking simulation using real ETFs (SPY, EFA, IEF)
- **Polish capital gains tax (Belka, 19%) applied per realised transaction** — an unusual level of tax realism rarely seen in retail backtesting
- Shows the gap between gross and net-of-tax performance, which is material for frequent rotators

### Interactive Applications
- **`app-global-eco-wallet/`** — Plotly Dash app for exploring the 33-asset universe: price history, correlations, real return trajectories
- **`app-strategies/`** — Plotly Dash app for comparing strategy configurations side-by-side with drawdown periods and rolling performance

---

## Methodological Notes

- Backtested CAGR figures are **price return only** — dividends excluded. Real GEM returns are understated by ~2–3%/year historically
- Inflation adjustment (CPI-deflated real prices) is used in `global-assets/` for cross-asset comparison; GEM strategy notebooks use nominal prices consistent with standard momentum literature
- No transaction costs or slippage modelled — results are optimistic for high-turnover configurations
- The Polish tax layer reflects realistic investor constraints for IKE/non-IKE account scenarios

---

## Technology Stack

| Layer | Tools |
|---|---|
| Data | yfinance, pandas, numpy, FRED API |
| Analysis | Jupyter Notebooks, scipy |
| Visualization | matplotlib, Plotly |
| Applications | Plotly Dash |
| Language | Python 3.11 |
