import pandas as pd
import plotly.graph_objects as go

BLUE_PANEL  = "#112240"
BLUE_MID    = "#1B3A5C"
BLUE_ACCENT = "#2E86DE"
BLUE_LIGHT  = "#A8D8EA"
WHITE       = "#F0F4F8"
GRAY        = "#8899AA"

PALETTE = ["#2E86DE","#A8D8EA","#1B3A5C","#5DADE2","#85C1E9","#1A5276","#7FB3D3","#2471A3"]

def carregar_dados():
    return pd.read_csv("data/brasil_limpo.csv")

def card_kpi(titulo, valor, cor=BLUE_ACCENT):
    from dash import html
    return html.Div([
        html.P(titulo, style={"color": GRAY, "fontSize": "0.78rem", "marginBottom": "2px",
                               "textTransform": "uppercase", "letterSpacing": "0.06em"}),
        html.H3(str(valor), style={"color": cor, "fontWeight": "700", "margin": "0", "fontSize": "1.8rem"}),
    ], style={"backgroundColor": BLUE_PANEL, "border": f"1px solid {BLUE_MID}",
              "borderRadius": "10px", "padding": "18px 22px", "flex": "1", "minWidth": "140px"})

def fig_base(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=WHITE, family="Inter, sans-serif"),
        margin=dict(t=40, b=40, l=40, r=20),
        xaxis=dict(gridcolor=BLUE_MID, zerolinecolor=BLUE_MID),
        yaxis=dict(gridcolor=BLUE_MID, zerolinecolor=BLUE_MID),
    )
    return fig
