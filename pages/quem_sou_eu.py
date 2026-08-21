import dash
from dash import html
import dash_bootstrap_components as dbc
from utils import BLUE_PANEL, BLUE_MID, BLUE_ACCENT, BLUE_LIGHT, WHITE, GRAY

dash.register_page(__name__, path="/", name="Quem sou eu")

FOTO_URL = "assets/img/WhatsApp Image 2026-08-17 at 20.23.50.jpeg"

def layout():
    return html.Div([
        dbc.Container([

            html.Div([
                html.Div([
                    html.Img(
                        src=FOTO_URL,
                        style={
                            "width": "150px", "height": "150px",
                            "borderRadius": "50%",
                            "border": f"3px solid {BLUE_ACCENT}",
                            "objectFit": "cover",
                            "boxShadow": f"0 0 24px {BLUE_ACCENT}44",
                        }
                    ),
                ], style={"marginBottom": "24px"}),

                html.H1("Francisco", style={
                    "color": WHITE, "fontWeight": "700",
                    "fontSize": "2.4rem", "marginBottom": "4px",
                }),
                html.H4("Engenheiro de Software · FIAP", style={
                    "color": BLUE_LIGHT, "fontWeight": "400",
                    "marginBottom": "20px",
                }),
                html.P(
                    "Estudante de Engenharia de Software na FIAP (4º semestre), "
                    "apaixonado por desenvolvimento de sistemas, análise de dados e soluções "
                    "inteligentes. Busco minha primeira experiência profissional como "
                    "desenvolvedor ou analista de dados, com foco em backend e ciência de dados.",
                    style={"color": "#C8D8E8", "maxWidth": "620px",
                           "lineHeight": "1.7", "fontSize": "1.05rem"},
                ),

                html.Div([
                    _badge("📍 São Paulo, SP"),
                    _badge("💼 Disponível para estágio"),
                    _badge("🎓 FIAP · 2025"),
                ], style={"display": "flex", "gap": "10px",
                          "flexWrap": "wrap", "marginTop": "20px"}),
            ], style={
                "textAlign": "center",
                "padding": "60px 20px 50px",
                "display": "flex", "flexDirection": "column", "alignItems": "center",
            }),

            html.Hr(style={"borderColor": BLUE_MID, "margin": "0 0 40px"}),

            html.H5("Destaques", style={"color": BLUE_LIGHT, "marginBottom": "20px",
                                         "letterSpacing": "0.05em"}),
            dbc.Row([
                dbc.Col(_destaque("🖥️", "Desenvolvimento", "Java · Python · Spring Boot · JavaFX"), md=4),
                dbc.Col(_destaque("📊", "Dados", "Pandas · Dash · Plotly · SQL"), md=4),
                dbc.Col(_destaque("🌐", "Infra & Redes", "VLANs · DHCP · Docker · Git"), md=4),
            ], className="g-3 mb-5"),

        ], fluid="md"),
    ], style={"backgroundColor": "#0A1628", "minHeight": "100vh"})


def _badge(texto):
    return html.Span(texto, style={
        "backgroundColor": BLUE_MID,
        "color": BLUE_LIGHT,
        "borderRadius": "20px",
        "padding": "5px 14px",
        "fontSize": "0.85rem",
        "fontWeight": "500",
    })

def _destaque(emoji, titulo, descricao):
    return html.Div([
        html.Div(emoji, style={"fontSize": "1.8rem", "marginBottom": "8px"}),
        html.H6(titulo, style={"color": WHITE, "fontWeight": "600", "marginBottom": "4px"}),
        html.P(descricao, style={"color": GRAY, "fontSize": "0.88rem", "margin": "0"}),
    ], style={
        "backgroundColor": BLUE_PANEL,
        "border": f"1px solid {BLUE_MID}",
        "borderRadius": "12px",
        "padding": "22px",
        "height": "100%",
    })
