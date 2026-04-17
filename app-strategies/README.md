# App: Strategy Visualizer

An interactive Plotly Dash web application for comparing investment strategy results. The app displays equity curves, drawdown charts, and summary metrics for the strategies analyzed in the `gem-main/`, `gem-all-strategies/`, and `global-assets/` notebooks.

## Files

- `app_strategies.py` — main Dash application entry point

## Running

```bash
pip install dash plotly pandas
python app_strategies.py
```

Then open `http://localhost:8050` in your browser.
