# Global Assets — Data Pipeline & Analysis

## Overview

This project builds a complete data pipeline for 33 global assets — stock market indices from North America, Europe, and Asia, plus a broad range of commodities (energy, metals, agriculture). All data is sourced from Yahoo Finance via `yfinance`. The pipeline produces inflation-adjusted and nominal price files that feed all downstream strategy notebooks.

## Methodology

Raw OHLCV data is downloaded in batches with retry logic. Gold prices before 2002 are backfilled from an external Comex CSV (`zloto.csv`) to extend the history. Small internal gaps from public holidays or exchange closures are filled using linear interpolation. US CPI data (CPIAUCNS from FRED) is interpolated to daily frequency and used to deflate all Close prices to real terms, with the most recent date as the base period.

## Notebooks

| Notebook | Description |
|---|---|
| `01_data_pipeline.ipynb` | Download, clean, and export nominal + inflation-adjusted price data for 33 global assets |
| `02_investment_strategies.ipynb` | Backtest of trend-following and allocation strategies on global asset universe |
| `03_portfolio_analysis.ipynb` | Portfolio construction, risk metrics (Sharpe, max drawdown, Calmar), and performance attribution |
| `04_global_eda.ipynb` | Exploratory data analysis: correlations, volatility regimes, return distributions across asset classes |

## Data Sources

- **Yahoo Finance** (`yfinance`) — 33 indices and commodity futures, varying history lengths (S&P500 from 1927)
- **zloto.csv** — Comex Gold daily prices pre-2002 (external CSV)
- **cpi.csv** — US CPI monthly (CPIAUCNS, FRED) for inflation adjustment
