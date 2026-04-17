import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import dash
from dash import dcc, html, Input, Output, State, ALL
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# --- Wczytanie danych ---
df = pd.read_csv('raw_close.csv', index_col=0, parse_dates=True)
df_real = pd.read_csv('close_inflation_adjusted.csv', index_col=0, parse_dates=True)

ASSETS = ['RopaBrent', 'Kakao', 'RopaWTI', 'Bawelna', 'Zloto', 'Miedz',
          'OlejGrzewczy', 'Kawa', 'Gaz', 'Pallad', 'Platyna', 'RopaOlej',
          'Cukier', 'Srebro', 'Kukurydza', 'Cynk', 'Soja', 'Pszenica', 'ASX200',
          'DowJones', 'CAC40', 'FTSE100', 'DAX', 'S&P500', 'HangSeng', 'IBEX35',
          'Nasdaq', 'KOSPI', 'MexIndex', 'Nikkei225', 'NZ50', 'STI',
          'EuroStoxx50']

# --- Funkcja symulacji portfela ---
def simulate_portfolio_with_bonds_rate(df, weights, bonds_weight=0.5, annual_rate=0.05, initial_value=10000):
    scale = 1 - bonds_weight
    scaled_weights = {k: v*scale for k,v in weights.items()}
    df_assets = df[list(weights.keys())].copy()
    normalized = df_assets / df_assets.iloc[0]
    portfolio_assets = (normalized * pd.Series(scaled_weights)).sum(axis=1) * initial_value
    r_daily = (1 + annual_rate)**(1/252) - 1
    n_days = len(df_assets)
    bonds_value = bonds_weight * initial_value * (1 + r_daily)**np.arange(n_days)
    portfolio_value = portfolio_assets + bonds_value
    portfolio_value.index = df_assets.index
    return portfolio_value

# --- Aplikacja Dash ---
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H2("Symulacja portfela inwestycyjnego", style={'font-size':'35px', 'margin-bottom':'25px'}),
    
    # Dataset
    html.Div([
        html.Label("Wybierz dataset:", style={'font-size':'25px'}),
        dcc.RadioItems(
            id='dataset-selector',
            options=[
                {'label': 'Nominalne ceny', 'value': 'nominal'},
                {'label': 'Skorygowane o inflację', 'value': 'inflacja'}
            ],
            value='nominal',
            inline=True,
            style={'font-size':'25px'}
        )
    ], style={'margin-bottom': '25px'}),
    
    # Zakres czasu
    html.Div([
        html.Label("Wybierz zakres czasu:", style={'font-size':'25px'}),
        dcc.DatePickerRange(
            id='date-range',
            min_date_allowed=df.index.min(),
            max_date_allowed=df.index.max(),
            start_date=df.index.min(),
            end_date=df.index.max(),
            display_format='YYYY-MM-DD',
            style={'font-size':'25px'}
        )
    ], style={'margin-bottom': '25px'}),
    
    # Aktywa
    html.Div([
        html.Label("Wybierz aktywa:", style={'font-size':'25px'}),
        dcc.Dropdown(
            id='asset-selector',
            multi=True,
            style={'font-size':'25px'}
        )
    ], style={'margin-bottom': '25px'}),
    
    # Kontener na wagi dynamiczne
    html.Div(id='weights-container', style={'margin-bottom': '25px'}),
    
    # Obligacje i wartość początkowa
    html.Div([
        html.Label("Udział obligacji:", style={'font-size':'25px'}),
        dcc.Slider(id='bonds-weight', min=0, max=1, step=0.05, value=0.5,
                   marks={0: '0%', 0.5: '50%', 1: '100%'}, tooltip={"placement": "bottom", "always_visible": True}),
        html.Label("Oprocentowanie obligacji roczne:", style={'font-size':'25px'}),
        dcc.Input(id='bonds-rate', type='number', value=0.05, step=0.01, style={'font-size':'25px', 'width':'200px'}),
        html.Label("Wartość początkowa portfela:", style={'font-size':'25px', 'margin-top':'25px'}),
        dcc.Input(id='initial-value', type='number', value=10000, step=100, style={'font-size':'25px', 'width':'220px'})
    ], style={'margin-bottom': '25px'}),
    
    html.Button("Symuluj portfel", id='simulate-button', n_clicks=0, style={'font-size':'25px'}),
    
    # Wykres
    dcc.Graph(id='portfolio-graph')
])

# --- Callback do filtrowania aktywów wg dostępności w dacie początkowej ---
@app.callback(
    Output('asset-selector', 'options'),
    Input('date-range', 'start_date'),
    Input('dataset-selector', 'value')
)
def update_asset_options(start_date, dataset):
    df_use = df_real if dataset == 'inflacja' else df
    if start_date is None:
        start_date = df_use.index.min()
    start_date = pd.to_datetime(start_date)
    # find nearest available row at or after start_date
    idx = df_use.index.searchsorted(start_date)
    idx = min(idx, len(df_use) - 1)
    row = df_use.iloc[idx]
    available_assets = [a for a in ASSETS if a in df_use.columns and not pd.isna(row[a])]
    return [{'label': a, 'value': a} for a in available_assets]

# --- Callback do generowania inputów wag ---
@app.callback(
    Output('weights-container', 'children'),
    Input('asset-selector', 'value')
)
def update_weights_inputs(selected_assets):
    if not selected_assets:
        return []
    children = []
    for asset in selected_assets:
        children.append(
            html.Div([
                html.Label(f"Waga {asset}:", style={'font-size':'25px'}),
                dcc.Input(id={'type':'weight-input', 'index': asset}, type='number', 
                          value=round(1/len(selected_assets),2), step=0.01, style={'font-size':'25px', 'width':'160px'})
            ], style={'margin-bottom':'25px'})
        )
    return children

# --- Callback do symulacji i wykresu ---
@app.callback(
    Output('portfolio-graph', 'figure'),
    Input('simulate-button', 'n_clicks'),
    State('dataset-selector', 'value'),
    State('asset-selector', 'value'),
    State({'type':'weight-input', 'index': ALL}, 'value'),
    State({'type':'weight-input', 'index': ALL}, 'id'),
    State('bonds-weight', 'value'),
    State('bonds-rate', 'value'),
    State('initial-value', 'value'),
    State('date-range', 'start_date'),
    State('date-range', 'end_date')
)
def simulate_portfolio(n_clicks, dataset, assets, weights_values, weights_ids, bonds_weight, bonds_rate, initial_value, start_date, end_date):
    if not assets or not weights_values or initial_value is None:
        return go.Figure()
    # przygotowanie słownika wag
    weights = {w['index']: val for w, val in zip(weights_ids, weights_values)}
    # wybór datasetu
    df_use = df_real if dataset=='inflacja' else df
    # ograniczenie zakresu dat
    df_use = df_use.loc[start_date:end_date]
    # symulacja portfela
    portfolio_value = simulate_portfolio_with_bonds_rate(df_use, weights, bonds_weight, bonds_rate, initial_value=initial_value)
    # wykres
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=portfolio_value.index, y=portfolio_value.values, mode='lines', name='Portfel'))
    fig.update_layout(title="Wartość portfela w czasie", xaxis_title="Data", yaxis_title="Wartość portfela", template="plotly_white")
    return fig

if __name__ == '__main__':
    app.run(debug=True)