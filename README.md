# Global Investment Analysis

Quantitative investment research and backtesting notebooks focused on global asset allocation and momentum-based strategies. The projects cover everything from raw data pipelines to live paper-trading simulations, as well as interactive Dash web applications for portfolio visualization.

## Subprojects

| Folder | Description |
|---|---|
| [global-assets/](global-assets/) | Data pipeline and EDA for 33 global assets (stock indices + commodities) sourced via yfinance, with inflation adjustment and investment strategy analysis |
| [gem-main/](gem-main/) | Backtest of the Global Equity Momentum (GEM) strategy over 1993–2025, as described by Gary Antonacci in *Dual Momentum Investing* |
| [gem-all-strategies/](gem-all-strategies/) | Comparison of 60 GEM universe configurations (5 assets × 20 combinations × 3 safe-asset variants) to identify the best-performing setup |
| [gem-live-simulation/](gem-live-simulation/) | Live simulation of GEM using real ETFs (SPY, EFA, IEF) with per-transaction Polish capital gains tax (Belka) applied realistically |
| [app-global-eco-wallet/](app-global-eco-wallet/) | Interactive Plotly Dash application for exploring global economic portfolio allocations |
| [app-strategies/](app-strategies/) | Interactive Plotly Dash application for visualizing and comparing investment strategy results |

## Technologies

- Python, Jupyter Notebooks
- `yfinance`, `pandas`, `numpy`, `matplotlib`, `plotly`
- Plotly Dash
