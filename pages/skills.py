import dash
from dash import html
import dash_bootstrap_components as dbc
from utils import BLUE_PANEL, BLUE_MID, BLUE_ACCENT, BLUE_LIGHT, WHITE, GRAY

dash.register_page(__name__, path="/skills", name="Skills")

def layout():
    return html.Div([
        dbc.Container([
            html.H2("Skills", style={
                "color": WHITE, "fontWeight": "700", "fontSize": "1.9rem",
                "marginTop": "48px", "marginBottom": "32px",
                "borderLeft": f"4px solid {BLUE_ACCENT}", "paddingLeft": "14px",
            }),

            dbc.Row([
                dbc.Col([
                    _grupo(" Linguagens", [
                        ("Python", 85), ("Java", 80), ("SQL", 70),
                        ("JavaScript", 50), ("HTML/CSS", 55),
                    ]),
                    _grupo(" Banco de Dados", [
                        ("Oracle DB", 70), ("MySQL", 65),
                        ("PostgreSQL", 60), ("MongoDB", 45),
                    ]),
                ], md=6),

                dbc.Col([
                    _grupo(" Frameworks & Ferramentas", [
                        ("Spring Boot", 60), ("Dash / Plotly", 75),
                        ("Pandas / NumPy", 75), ("JavaFX", 65),
                        ("Maven", 65), ("Git", 70),
                    ]),
                    _grupo(" Infra & Outros", [
                        ("Cisco Packet Tracer", 60),
                        ("Google Apps Script", 55), ("Linux", 50),
                    ]),
                ], md=6),
            ], className="g-4 mb-4"),

            html.H5(" Soft Skills", style={"color": BLUE_LIGHT, "marginBottom": "16px"}),
            html.Div([
                _tag(s) for s in [
                    "Resolução de Problemas", "Trabalho em Equipe",
                    "Comunicação Técnica", "Autodidatismo",
                    "Atenção a Detalhes", "Adaptabilidade",
                    "Pensamento Analítico", "Proatividade",
                ]
            ], style={"display": "flex", "flexWrap": "wrap", "gap": "10px"}),

        ], fluid="md"),
    ], style={"backgroundColor": "#0A1628", "minHeight": "100vh", "paddingBottom": "60px"})


def _barra(label, pct):
    return html.Div([
        html.Div([
            html.Span(label, style={"color": WHITE, "fontSize": "0.88rem"}),
            html.Span(f"{pct}%", style={"color": BLUE_ACCENT, "fontSize": "0.82rem",
                                         "fontWeight": "600"}),
        ], style={"display": "flex", "justifyContent": "space-between", "marginBottom": "4px"}),
        html.Div(
            html.Div(style={
                "width": f"{pct}%", "height": "6px",
                "backgroundColor": BLUE_ACCENT, "borderRadius": "4px",
                "transition": "width 0.6s ease",
            }),
            style={"backgroundColor": BLUE_MID, "borderRadius": "4px",
                   "height": "6px", "marginBottom": "10px"},
        ),
    ])

def _grupo(titulo, itens):
    return html.Div([
        html.H6(titulo, style={"color": BLUE_LIGHT, "marginBottom": "12px",
                                "fontWeight": "600"}),
        *[_barra(l, p) for l, p in itens],
    ], style={
        "backgroundColor": BLUE_PANEL, "border": f"1px solid {BLUE_MID}",
        "borderRadius": "12px", "padding": "20px", "marginBottom": "16px",
    })

def _tag(texto):
    return html.Span(texto, style={
        "backgroundColor": BLUE_MID, "color": BLUE_LIGHT,
        "borderRadius": "20px", "padding": "6px 16px",
        "fontSize": "0.85rem", "fontWeight": "500",
    })
