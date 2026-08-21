import dash
from dash import html
import dash_bootstrap_components as dbc

app = dash.Dash(
    __name__,
    use_pages=True,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True,
)

server = app.server

BLUE_DARK = "#0D1B2A"
BLUE_MID = "#1B3A5C"
BLUE_ACCENT = "#2E86DE"
BLUE_LIGHT = "#A8D8EA"
WHITE = "#F0F4F8"
GRAY = "#8899AA"


navbar = dbc.Navbar(
    dbc.Container([
        html.Span("Francisco · Dev Portfolio", style={
            "color": WHITE,
            "fontWeight": "700",
            "fontSize": "1.1rem",
            "letterSpacing": "0.04em"
        }),

        dbc.Nav([
            dbc.NavLink(
                page["name"],
                href=page["path"],
                active="exact",
                style={
                    "color": BLUE_LIGHT,
                    "fontWeight": "500",
                    "marginLeft": "1rem"
                }
            )
            for page in dash.page_registry.values()
        ], navbar=True),

    ], fluid=True),

    color=BLUE_DARK,
    dark=True,
    sticky="top",
    style={"borderBottom": f"2px solid {BLUE_ACCENT}"},
)


footer = html.Footer([

    html.Hr(style={
        "borderColor": BLUE_MID,
        "margin": "0 0 20px 0"
    }),

    html.P(
        "Dashboard desenvolvido em Python para análise de profissionais de TI no Brasil.",
        style={
            "color": BLUE_LIGHT,
            "fontSize": "0.9rem",
            "marginBottom": "8px"
        }
    ),

    html.P(
        "Python · Dash · Plotly · Pandas · SciPy",
        style={
            "color": GRAY,
            "fontSize": "0.8rem",
            "marginBottom": "12px"
        }
    ),

    html.P(
        "© 2026 Francisco · Software Engineering",
        style={
            "color": GRAY,
            "fontSize": "0.75rem",
            "marginBottom": "0"
        }
    )

], style={
    "backgroundColor": BLUE_DARK,
    "textAlign": "center",
    "padding": "25px 20px",
    "marginTop": "40px"
})


app.layout = html.Div([

    navbar,

    dash.page_container,

    footer,

], style={
    "backgroundColor": "#0A1628",
    "minHeight": "100vh"
})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050)