import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# Cargar dataset
df = pd.read_csv("ventas_faker.csv")
df['Fecha'] = pd.to_datetime(df['Fecha'])

# Crear app Dash
app = Dash(__name__)

# Layout
app.layout = html.Div([
    html.H1("📊 Dashboard Tienda Online", style={'textAlign': 'center'}),

    # Filtros
    html.Div([
        html.Div([
            html.Label("Categoría:"),
            dcc.Dropdown(
                id='categoria-dropdown',
                options=[{'label': c, 'value': c} for c in df['Categoria'].unique()],
                value=df['Categoria'].unique()[0]
            )
        ], style={'width': '30%', 'display': 'inline-block', 'margin-right': '20px'}),

        html.Div([
            html.Label("Ciudad:"),
            dcc.Dropdown(
                id='ciudad-dropdown',
                options=[{'label': c, 'value': c} for c in df['Ciudad'].unique()],
                value=df['Ciudad'].unique()[0]
            )
        ], style={'width': '30%', 'display': 'inline-block', 'margin-right': '20px'}),

        html.Div([
            html.Label("Rango de fechas:"),
            dcc.DatePickerRange(
                id='date-picker',
                start_date=df['Fecha'].min(),
                end_date=df['Fecha'].max(),
                display_format='YYYY-MM-DD'
            )
        ], style={'width': '30%', 'display': 'inline-block'})
    ], style={'margin-bottom': '30px'}),

    # KPI Cards
    html.Div(id='kpi-cards', style={'display': 'flex', 'justify-content': 'space-around', 'margin-bottom': '30px'}),

    # Gráficas
    dcc.Graph(id='ventas-por-mes'),
    dcc.Graph(id='ventas-por-ciudad'),
    dcc.Graph(id='ventas-por-categoria'),
    dcc.Graph(id='metodos-pago'),
    dcc.Graph(id='clientes-nuevos'),
    dcc.Graph(id='satisfaccion-promedio')
])

# Callback para actualizar gráficas y KPIs
@app.callback(
    [Output('kpi-cards', 'children'),
     Output('ventas-por-mes', 'figure'),
     Output('ventas-por-ciudad', 'figure'),
     Output('ventas-por-categoria', 'figure'),
     Output('metodos-pago', 'figure'),
     Output('clientes-nuevos', 'figure'),
     Output('satisfaccion-promedio', 'figure')],
    [Input('categoria-dropdown', 'value'),
     Input('ciudad-dropdown', 'value'),
     Input('date-picker', 'start_date'),
     Input('date-picker', 'end_date')]
)
def actualizar_dashboard(categoria, ciudad, start_date, end_date):
    # Filtrar datos
    dff = df[(df['Categoria'] == categoria) &
             (df['Ciudad'] == ciudad) &
             (df['Fecha'] >= start_date) &
             (df['Fecha'] <= end_date)]

    # KPI Cards
    total_ventas = dff['Venta'].sum()
    promedio_ventas = dff['Venta'].mean()
    clientes_nuevos = dff['Cliente_Nuevo'].sum()
    satisfaccion_prom = dff['Satisfaccion'].mean()

    kpi_children = [
        html.Div([
            html.H3("Total Ventas ($)"),
            html.P(f"${total_ventas:,.2f}")
        ], style={'border': '1px solid #ccc', 'padding': '10px', 'border-radius': '5px', 'width': '22%'}),

        html.Div([
            html.H3("Promedio Venta ($)"),
            html.P(f"${promedio_ventas:,.2f}")
        ], style={'border': '1px solid #ccc', 'padding': '10px', 'border-radius': '5px', 'width': '22%'}),

        html.Div([
            html.H3("Clientes Nuevos"),
            html.P(f"{clientes_nuevos}")
        ], style={'border': '1px solid #ccc', 'padding': '10px', 'border-radius': '5px', 'width': '22%'}),

        html.Div([
            html.H3("Satisfacción Promedio"),
            html.P(f"{satisfaccion_prom:.2f}/5")
        ], style={'border': '1px solid #ccc', 'padding': '10px', 'border-radius': '5px', 'width': '22%'})
    ]

    # Ventas por mes
    ventas_mes = dff.groupby(dff['Fecha'].dt.to_period('M'))['Venta'].sum().reset_index()
    ventas_mes['Fecha'] = ventas_mes['Fecha'].dt.to_timestamp()
    fig_ventas_mes = px.line(ventas_mes, x='Fecha', y='Venta', title="Ventas por Mes")

    # Ventas por ciudad
    ventas_ciudad = df[(df['Categoria'] == categoria) &
                       (df['Fecha'] >= start_date) &
                       (df['Fecha'] <= end_date)]
    ventas_ciudad = ventas_ciudad.groupby('Ciudad')['Venta'].sum().reset_index()
    fig_ventas_ciudad = px.bar(ventas_ciudad, x='Ciudad', y='Venta', title="Ventas por Ciudad")

    # Ventas por categoría
    ventas_categoria = df[(df['Ciudad'] == ciudad) &
                          (df['Fecha'] >= start_date) &
                          (df['Fecha'] <= end_date)]
    ventas_categoria = ventas_categoria.groupby('Categoria')['Venta'].sum().reset_index()
    fig_ventas_categoria = px.bar(ventas_categoria, x='Categoria', y='Venta', title="Ventas por Categoría")

    # Métodos de pago
    pagos = dff.groupby('Metodo_Pago')['Venta'].sum().reset_index()
    fig_metodos_pago = px.pie(pagos, names='Metodo_Pago', values='Venta', title="Distribución de Métodos de Pago")

    # Clientes nuevos vs recurrentes
    clientes = dff.groupby('Cliente_Nuevo')['Venta'].count().reset_index()
    clientes['Cliente_Nuevo'] = clientes['Cliente_Nuevo'].map({0: 'Recurrente', 1: 'Nuevo'})
    fig_clientes = px.pie(clientes, names='Cliente_Nuevo', values='Venta', title="Clientes Nuevos vs Recurrentes")

    # Satisfacción promedio por mes
    satisfaccion_mes = dff.groupby(dff['Fecha'].dt.to_period('M'))['Satisfaccion'].mean().reset_index()
    satisfaccion_mes['Fecha'] = satisfaccion_mes['Fecha'].dt.to_timestamp()
    fig_satisfaccion = px.line(satisfaccion_mes, x='Fecha', y='Satisfaccion', title="Satisfacción Promedio por Mes")

    return kpi_children, fig_ventas_mes, fig_ventas_ciudad, fig_ventas_categoria, fig_metodos_pago, fig_clientes, fig_satisfaccion

# Ejecutar app
if __name__ == '__main__':
    app.run(debug=True)
