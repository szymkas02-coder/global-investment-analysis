import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.graph_objs as go

# --- Wczytanie danych ---
df = pd.read_csv('raw_close.csv', index_col=0, parse_dates=True)
df.index.name = 'Date'
df = df.reset_index()   # promote Date index back to column (app logic expects it)
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df.sort_values('Date').reset_index(drop=True)

# --- Aplikacja Dash ---
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Symulacja strategii inwestycyjnych"),

    html.Div([
        html.Label("Wybierz datę początkową:"),
        dcc.DatePickerSingle(
            id='start-date-picker',
            min_date_allowed=df['Date'].min(),
            max_date_allowed=df['Date'].max(),
            date=df['Date'].min()
        ),
    ], style={'width': '30%', 'display': 'inline-block'}),

    html.Div([
        html.Label("Wybierz datę końcową:"),
        dcc.DatePickerSingle(
            id='end-date-picker',
            min_date_allowed=df['Date'].min(),
            max_date_allowed=df['Date'].max(),
            date=df['Date'].max()
        ),
    ], style={'width': '30%', 'display': 'inline-block', 'padding-left': '30px'}),

    html.Div([
        html.Label("Wybierz indeks:"),
        dcc.Dropdown(id='index-dropdown')
    ], style={'width': '30%', 'display': 'inline-block', 'padding-left': '30px'}),

    html.Br(),
    html.Label("Wybierz strategię:"),
    dcc.RadioItems(
        id='strategy-radio',
        options=[
            {'label': 'MA crossover', 'value': 'MA'},
            {'label': 'Strategia kontrariańska', 'value': 'Contrarian'},
            {'label': 'Stop-loss / Take-profit - simple', 'value': 'SLTP'}
        ],
        value='MA',
        labelStyle={'display': 'inline-block', 'margin-right': '20px'}
    ),

    # --- Parametry strategii ---
    html.Div([
        # MA crossover
        html.Div([
            html.Label("MA krótkie:"),
            dcc.Input(id='ma-short', type='number', value=6, min=1, step=1)
        ], id='ma-short-div'),

        html.Div([
            html.Label("MA długie:"),
            dcc.Input(id='ma-long', type='number', value=12, min=1, step=1)
        ], id='ma-long-div'),

        # Strategia kontrariańska
        html.Div([
            html.Label("Minimalna liczba dni pod rząd (N_days):"),
            dcc.Input(id='n-days', type='number', value=1, min=1, step=1)
        ], id='n-days-div'),

        # Stop-loss / Take-profit
        html.Div([
            html.Label("Stop-loss (%):"),
            dcc.Input(id='stop-loss', type='number', value=-1, step=0.1),  # -1%
            html.Br(),
            html.Label("Take-profit (%):"),
            dcc.Input(id='take-profit', type='number', value=3, step=0.1)  # +3%
        ], id='sltp-div')
    ], style={'margin-top': '10px'}),

    dcc.Graph(id='strategy-graph'),
    html.Div(id='roi-output', style={'margin-top': '20px', 'font-weight': 'bold'})
])

# --- Callback do filtrowania indeksów wg daty początkowej ---
@app.callback(
    Output('index-dropdown', 'options'),
    Output('index-dropdown', 'value'),
    Input('start-date-picker', 'date')
)
def update_available_indices(start_date):
    start_date = pd.to_datetime(start_date)
    row = df[df['Date'] == start_date]
    if row.empty:
        return [], None
    available_indices = row.columns[row.notna().iloc[0]].tolist()
    available_indices.remove('Date')
    value = available_indices[0] if available_indices else None
    options = [{'label': col, 'value': col} for col in available_indices]
    return options, value

# --- Callback do pokazania/ukrycia parametrów ---
@app.callback(
    [Output('ma-short-div', 'style'),
     Output('ma-long-div', 'style'),
     Output('n-days-div', 'style'),
     Output('sltp-div', 'style')],
    Input('strategy-radio', 'value')
)
def show_hide_params(strategy):
    if strategy == 'MA':
        return {'display': 'block'}, {'display': 'block'}, {'display': 'none'}, {'display': 'none'}
    elif strategy == 'Contrarian':
        return {'display': 'none'}, {'display': 'none'}, {'display': 'block'}, {'display': 'none'}
    else:  # Stop-loss / Take-profit
        return {'display': 'none'}, {'display': 'none'}, {'display': 'none'}, {'display': 'block'}

# --- Callback do wykresu ---
@app.callback(
    [Output('strategy-graph', 'figure'),
     Output('roi-output', 'children')],
    [Input('index-dropdown', 'value'),
     Input('strategy-radio', 'value'),
     Input('ma-short', 'value'),
     Input('ma-long', 'value'),
     Input('n-days', 'value'),
     Input('stop-loss', 'value'),
     Input('take-profit', 'value'),
     Input('start-date-picker', 'date'),
     Input('end-date-picker', 'date')]
)
def update_graph(selected_index, strategy, ma_short, ma_long, n_days, stop_loss, take_profit, start_date, end_date):
    if selected_index is None or start_date is None or end_date is None:
        return go.Figure(), "Wybierz indeks oraz daty"

    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)
    df_indeks = df[(df['Date'] >= start_date) & (df['Date'] <= end_date)][['Date', selected_index]].dropna().copy()
    df_indeks = df_indeks.sort_values('Date').reset_index(drop=True)
    if df_indeks.empty:
        return go.Figure(), "Brak danych w wybranym zakresie"

    # --- Logika strategii ---
    if strategy == 'MA':
        MA_1 = ma_short or 6
        MA_2 = ma_long or 12
        df_indeks['MA_short'] = df_indeks[selected_index].rolling(window=MA_1).mean()
        df_indeks['MA_long'] = df_indeks[selected_index].rolling(window=MA_2).mean()
        df_indeks['Signal'] = 0
        df_indeks.loc[df_indeks['MA_short'] > df_indeks['MA_long'], 'Signal'] = 1
        df_indeks.loc[df_indeks['MA_short'] < df_indeks['MA_long'], 'Signal'] = -1

    elif strategy == 'Contrarian':
        N_days = n_days or 1
        df_indeks['Return'] = df_indeks[selected_index].pct_change()
        df_indeks['streak'] = 0
        streak = 0
        for i in range(1, len(df_indeks)):
            if df_indeks.loc[i, 'Return'] > 0 and df_indeks.loc[i-1, 'Return'] > 0:
                streak = max(1, streak+1)
            elif df_indeks.loc[i, 'Return'] < 0 and df_indeks.loc[i-1, 'Return'] < 0:
                streak = min(-1, streak-1)
            else:
                streak = 0
            df_indeks.loc[i, 'streak'] = streak
        df_indeks['Signal'] = 0
        df_indeks.loc[df_indeks['streak'] <= -N_days, 'Signal'] = 1
        df_indeks.loc[df_indeks['streak'] >= N_days, 'Signal'] = -1

    else:  # Stop-loss / Take-profit
        sl = stop_loss / 100 if stop_loss is not None else -0.01
        tp = take_profit / 100 if take_profit is not None else 0.03
        df_indeks['Signal'] = 0
        initial_capital = df_indeks[selected_index].iloc[0]
        capital = initial_capital
        position = 0
        units = 0
        buy_price = 0
        portfolio_history = []

        for i in range(len(df_indeks)):
            price = df_indeks.loc[i, selected_index]
            if position == 0:
                units = capital / price
                capital = 0
                position = 1
                buy_price = price
                df_indeks.loc[i, 'Signal'] = 1
            else:
                change = (price - buy_price) / buy_price
                if change <= sl or change >= tp:
                    capital = units * price
                    units = 0
                    position = 0
                    df_indeks.loc[i, 'Signal'] = -1
            portfolio_value = capital + units * price
            portfolio_history.append(portfolio_value)

        if position == 1:
            capital = units * df_indeks[selected_index].iloc[-1]

        roi = (capital - initial_capital) / initial_capital * 100
        df_indeks['Portfolio'] = portfolio_history

    # --- Symulacja portfela dla MA / Contrarian ---
    if strategy in ['MA', 'Contrarian']:
        initial_capital = df_indeks[selected_index].iloc[0]
        capital = initial_capital
        position = 0
        units = 0
        portfolio_history = []

        for i in range(len(df_indeks)):
            price = df_indeks.loc[i, selected_index]
            # act on the previous bar's signal -> trade at t+1 (no lookahead)
            prev_sig = df_indeks.loc[i-1, 'Signal'] if i > 0 else 0
            if prev_sig == 1 and position == 0:
                units = capital / price
                capital = 0
                position = 1
            elif prev_sig == -1 and position == 1:
                capital = units * price
                units = 0
                position = 0
            portfolio_value = capital + units * price
            portfolio_history.append(portfolio_value)

        if position == 1:
            capital = units * df_indeks[selected_index].iloc[-1]

        roi = (capital - initial_capital) / initial_capital * 100
        df_indeks['Portfolio'] = portfolio_history

    # --- Wykres ---
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_indeks['Date'], y=df_indeks[selected_index], mode='lines', name=f"{selected_index}"))
    fig.add_trace(go.Scatter(x=df_indeks['Date'], y=df_indeks['Portfolio'], mode='lines', name="Portfel", line=dict(color='black', width=2)))

    buy_signals = df_indeks[df_indeks['Signal'] == 1]
    sell_signals = df_indeks[df_indeks['Signal'] == -1]
    fig.add_trace(go.Scatter(x=buy_signals['Date'], y=buy_signals[selected_index], mode='markers', name='Kupno', marker=dict(symbol='triangle-up', color='green', size=10)))
    fig.add_trace(go.Scatter(x=sell_signals['Date'], y=sell_signals[selected_index], mode='markers', name='Sprzedaż', marker=dict(symbol='triangle-down', color='red', size=10)))

    if strategy == 'MA':
        MA_1 = ma_short or 6
        MA_2 = ma_long or 12
        fig.add_trace(go.Scatter(x=df_indeks['Date'], y=df_indeks['MA_short'], mode='lines', name=f"MA {MA_1}", line=dict(dash='dash', color='green')))
        fig.add_trace(go.Scatter(x=df_indeks['Date'], y=df_indeks['MA_long'], mode='lines', name=f"MA {MA_2}", line=dict(dash='dash', color='red')))

    fig.update_layout(title=f"Strategia {strategy} – {selected_index}", xaxis_title="Data", yaxis_title="Wartość", template='plotly_white')
    roi_text = f"ROI strategii: {roi:.2f}%"

    return fig, roi_text

# --- Uruchomienie serwera ---
if __name__ == '__main__':
    app.run(debug=True)