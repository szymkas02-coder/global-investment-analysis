# GEM Universe Comparison — 60 Strategy Configurations

## Overview

The GEM strategy's performance depends heavily on which assets are included in the universe. This project systematically tests **60 configurations** to find the optimal setup: 5 candidate assets (S&P500, Nasdaq, Gold, developed-market ex-US basket, emerging-market basket), 20 asset combinations (all pairs and triples), and 3 safe-asset variants (synthetic 10Y US Treasury bonds, cash at 0%, or no safe asset — always stay in equities). All configurations are backtested on the same 1993–2025 dataset.

## Methodology

Each of the 60 configurations runs the standard GEM algorithm: monthly 12-1 momentum ranking, selection of the top asset, absolute-momentum filter against the safe asset. Results are compared on CAGR, maximum drawdown, Sharpe ratio, Calmar ratio, and after-tax terminal value (19% Polish capital gains tax applied at the end). The benchmark throughout is S&P500 Buy & Hold (CAGR 8.63%, Max DD −52.56%, Sharpe 0.631).

## Key Findings

The best-performing configuration is **Nasdaq + Gold with no safe asset**: CAGR 13.99%, Sharpe 0.791, terminal value $1,005,653 from a $20,000 starting capital. However, this comes with a max drawdown of −47.18% — higher than the base GEM with bonds. Adding a safe asset reduces drawdown at the cost of CAGR. The conservative investor optimum lies in configurations that include Gold and use bonds as a safe asset.

## Files

- `GEM_universe_comparison_2.ipynb` — full 60-configuration comparison notebook with heatmaps, scatter plots, and sorted results tables
- `GEM_universe_article.md` — written article summarizing the experiment design and conclusions
