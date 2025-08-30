import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import dash
from dash import dcc, html, Input, Output
import dash_bootstrap_components as dbc
import numpy as np
from datetime import datetime

# Inicializar la aplicación Dash con tema personalizado
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# Colores del tema inspirado en heladerías (tonos pasteles y vibrantes)
COLORS = {
    'primary': '#FF6B9D',      # Rosa helado
    'secondary': '#4ECDC4',    # Turquesa
    'accent': '#FFE66D',       # Amarillo crema
    'chocolate': '#8B4513',    # Marrón chocolate
    'vanilla': '#F5F5DC',      # Beige vainilla
    'strawberry': '#FF69B4',   # Rosa fresa
    'mint': '#98FB98',         # Verde menta
    'blueberry': '#4B0082',    # Púrpura arándano
    'background': '#FFF8F0',   # Fondo cremoso
    'text': '#2C3E50'          # Texto oscuro
}

# Función para cargar y procesar los datos
def load_data():
    try:
        # Cargar el archivo Excel
        df = pd.read_excel('inventario helado montefredo.xlsx')
        
        # Limpiar y procesar los datos
        df = df.dropna(how='all')  # Eliminar filas completamente vacías
        
        # Mostrar información básica del dataset
        print("Columnas disponibles:", df.columns.tolist())
        print("Primeras filas:", df.head())
        
        return df
    except Exception as e:
        print(f"Error al cargar datos: {e}")
        # Crear datos de ejemplo si hay error
        return create_sample_data()

def create_sample_data():
    """Crear datos de ejemplo si no se puede cargar el archivo"""
    np.random.seed(42)
    
    sabores = ['Vainilla', 'Chocolate', 'Fresa', 'Menta', 'Arándano', 'Caramelo', 'Nuez', 'Café']
    categorias = ['Helado', 'Sorbete', 'Yogur helado', 'Paleta']
    
    data = []
    for _ in range(100):
        data.append({
            'Sabor': np.random.choice(sabores),
            'Categoria': np.random.choice(categorias),
            'Cantidad': np.random.randint(10, 200),
            'Precio': round(np.random.uniform(2.5, 8.0), 2),
            'Fecha': pd.date_range('2024-01-01', '2024-12-31').sample(1)[0],
            'Ventas': np.random.randint(50, 500),
            'Stock_Minimo': np.random.randint(20, 100)
        })
    
    return pd.DataFrame(data)

# Cargar datos
df = load_data()

# Layout de la aplicación
app.layout = dbc.Container([
    # Header con tema de heladería
    dbc.Row([
        dbc.Col([
            html.H1("🍦 Montefredo - Dashboard de Inventario", 
                   className="text-center mb-4",
                   style={'color': COLORS['primary'], 'fontWeight': 'bold'}),
            html.Hr(style={'borderColor': COLORS['accent'], 'borderWidth': '3px'})
        ])
    ]),
    
    # Métricas principales
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("📊 Total Productos", className="card-title"),
                    html.H2(f"{len(df)}", className="text-primary")
                ])
            ], style={'backgroundColor': COLORS['vanilla'], 'border': 'none'})
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("💰 Valor Total", className="card-title"),
                    html.H2(f"${df['Precio'].sum():,.2f}" if 'Precio' in df.columns else "$0.00", 
                           className="text-success")
                ])
            ], style={'backgroundColor': COLORS['mint'], 'border': 'none'})
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("📦 Stock Total", className="card-title"),
                    html.H2(f"{df['Cantidad'].sum()}" if 'Cantidad' in df.columns else "0", 
                           className="text-info")
                ])
            ], style={'backgroundColor': COLORS['strawberry'], 'border': 'none'})
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("🔥 Ventas Totales", className="card-title"),
                    html.H2(f"{df['Ventas'].sum()}" if 'Ventas' in df.columns else "0", 
                           className="text-warning")
                ])
            ], style={'backgroundColor': COLORS['accent'], 'border': 'none'})
        ], width=3)
    ], className="mb-4"),
    
    # Gráficos principales
    dbc.Row([
        # Gráfico de distribución por sabor
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H5("🍨 Distribución por Sabor", className="mb-0")
                ], style={'backgroundColor': COLORS['primary'], 'color': 'white'}),
                dbc.CardBody([
                    dcc.Graph(id='sabor-chart')
                ])
            ])
        ], width=6),
        
        # Gráfico de distribución por categoría
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H5("📋 Distribución por Categoría", className="mb-0")
                ], style={'backgroundColor': COLORS['secondary'], 'color': 'white'}),
                dbc.CardBody([
                    dcc.Graph(id='categoria-chart')
                ])
            ])
        ], width=6)
    ], className="mb-4"),
    
    # Gráficos de análisis
    dbc.Row([
        # Gráfico de precios vs ventas
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H5("💹 Precios vs Ventas", className="mb-0")
                ], style={'backgroundColor': COLORS['chocolate'], 'color': 'white'}),
                dbc.CardBody([
                    dcc.Graph(id='precio-ventas-chart')
                ])
            ])
        ], width=6),
        
        # Gráfico de stock vs stock mínimo
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H5("⚠️ Stock vs Stock Mínimo", className="mb-0")
                ], style={'backgroundColor': COLORS['blueberry'], 'color': 'white'}),
                dbc.CardBody([
                    dcc.Graph(id='stock-chart')
                ])
            ])
        ], width=6)
    ], className="mb-4"),
    
    # Tabla de datos
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H5("📋 Datos Detallados", className="mb-0")
                ], style={'backgroundColor': COLORS['text'], 'color': 'white'}),
                dbc.CardBody([
                    html.Div(id='data-table')
                ])
            ])
        ])
    ])
    
], fluid=True, style={'backgroundColor': COLORS['background'], 'minHeight': '100vh'})

# Callbacks para los gráficos
@app.callback(
    Output('sabor-chart', 'figure'),
    Input('sabor-chart', 'id')
)
def update_sabor_chart(n):
    if 'Sabor' in df.columns:
        sabor_counts = df['Sabor'].value_counts()
        fig = px.pie(
            values=sabor_counts.values,
            names=sabor_counts.index,
            title="Distribución de Sabores",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig.update_layout(
            title_x=0.5,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        return fig
    else:
        return go.Figure().add_annotation(text="No hay datos de sabores disponibles", x=0.5, y=0.5)

@app.callback(
    Output('categoria-chart', 'figure'),
    Input('categoria-chart', 'id')
)
def update_categoria_chart(n):
    if 'Categoria' in df.columns:
        categoria_counts = df['Categoria'].value_counts()
        fig = px.bar(
            x=categoria_counts.index,
            y=categoria_counts.values,
            title="Distribución por Categoría",
            color=categoria_counts.values,
            color_continuous_scale='viridis'
        )
        fig.update_layout(
            title_x=0.5,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis_title="Categoría",
            yaxis_title="Cantidad"
        )
        return fig
    else:
        return go.Figure().add_annotation(text="No hay datos de categorías disponibles", x=0.5, y=0.5)

@app.callback(
    Output('precio-ventas-chart', 'figure'),
    Input('precio-ventas-chart', 'id')
)
def update_precio_ventas_chart(n):
    if 'Precio' in df.columns and 'Ventas' in df.columns:
        fig = px.scatter(
            df,
            x='Precio',
            y='Ventas',
            color='Sabor' if 'Sabor' in df.columns else None,
            size='Cantidad' if 'Cantidad' in df.columns else None,
            title="Relación Precio vs Ventas",
            hover_data=['Sabor', 'Categoria'] if 'Sabor' in df.columns and 'Categoria' in df.columns else None
        )
        fig.update_layout(
            title_x=0.5,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        return fig
    else:
        return go.Figure().add_annotation(text="No hay datos de precios o ventas disponibles", x=0.5, y=0.5)

@app.callback(
    Output('stock-chart', 'figure'),
    Input('stock-chart', 'id')
)
def update_stock_chart(n):
    if 'Cantidad' in df.columns and 'Stock_Minimo' in df.columns:
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name='Stock Actual',
            x=df['Sabor'] if 'Sabor' in df.columns else range(len(df)),
            y=df['Cantidad'],
            marker_color=COLORS['secondary']
        ))
        
        fig.add_trace(go.Bar(
            name='Stock Mínimo',
            x=df['Sabor'] if 'Sabor' in df.columns else range(len(df)),
            y=df['Stock_Minimo'],
            marker_color=COLORS['primary']
        ))
        
        fig.update_layout(
            title="Stock Actual vs Stock Mínimo",
            title_x=0.5,
            barmode='group',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis_title="Producto",
            yaxis_title="Cantidad"
        )
        return fig
    else:
        return go.Figure().add_annotation(text="No hay datos de stock disponibles", x=0.5, y=0.5)

@app.callback(
    Output('data-table', 'children'),
    Input('data-table', 'id')
)
def update_data_table(n):
    # Mostrar las primeras 10 filas en una tabla
    display_df = df.head(10)
    
    return dbc.Table.from_dataframe(
        display_df,
        striped=True,
        bordered=True,
        hover=True,
        responsive=True,
        style={'backgroundColor': 'white'}
    )

if __name__ == '__main__':
    print("🚀 Iniciando Dashboard de Montefredo...")
    print(f"📊 Datos cargados: {len(df)} registros")
    print("🌐 Abre http://127.0.0.1:8050 en tu navegador")
    app.run_server(debug=True, host='127.0.0.1', port=8050)
