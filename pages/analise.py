import dash
from dash import html, dcc, Input, Output, callback
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import pandas as pd
from scipy import stats

from utils import (
    carregar_dados, card_kpi, fig_base,
    BLUE_PANEL, BLUE_MID, BLUE_ACCENT, BLUE_LIGHT,
    WHITE, GRAY, PALETTE,
)

dash.register_page(__name__, path="/analise", name="Análise de Dados")

_DF = carregar_dados()

def _opts(col):
    return [{"label": v, "value": v} for v in sorted(_DF[col].dropna().unique())]

def _dropdown(id_, col, placeholder):
    return dcc.Dropdown(
        id=id_, options=_opts(col), multi=True,
        placeholder=placeholder, className="dash-dropdown-dark",
    )

def _panel(titulo, conteudo, subtitulo=None):
    return html.Div([
        html.P(titulo, style={"color": BLUE_LIGHT, "fontSize": "0.82rem", "fontWeight": "600",
                               "marginBottom": "2px", "textTransform": "uppercase", "letterSpacing": "0.06em"}),
        html.P(subtitulo, style={"color": GRAY, "fontSize": "0.75rem", "marginBottom": "8px"}) if subtitulo else None,
        conteudo,
    ], style={"backgroundColor": BLUE_PANEL, "border": f"1px solid {BLUE_MID}",
              "borderRadius": "12px", "padding": "18px"})

def _bar_h(series, cor=BLUE_ACCENT, height=300):
    fig = fig_base(go.Figure(go.Bar(
        x=series.values, y=series.index, orientation="h",
        marker_color=cor, marker_line_width=0,
        hovertemplate="%{y}: %{x}<extra></extra>",
    )))
    fig.update_layout(height=height,
                      yaxis=dict(autorange="reversed", gridcolor=BLUE_MID),
                      xaxis=dict(gridcolor=BLUE_MID))
    return fig

def layout():
    return html.Div([
        dbc.Container([
            html.H2("Análise · Profissionais de TI no Brasil", style={
                "color": WHITE, "fontWeight": "700", "fontSize": "1.9rem",
                "marginTop": "48px", "marginBottom": "6px",
                "borderLeft": f"4px solid {BLUE_ACCENT}", "paddingLeft": "14px",
            }),
            html.P("Stack Overflow Developer Survey 2024 · Respondentes brasileiros · Salário em R$/mês",
                   style={"color": GRAY, "fontSize": "0.85rem", "marginBottom": "28px", "paddingLeft": "18px"}),

            # Filtros
            html.Div([
                html.H6("Filtros", style={"color": BLUE_LIGHT, "marginBottom": "12px", "fontWeight": "600"}),
                dbc.Row([
                    dbc.Col(_dropdown("f-remote",  "RemoteWork", "Modelo de trabalho"), md=4),
                    dbc.Col(_dropdown("f-edlevel", "EdLevel",    "Escolaridade"),       md=4),
                    dbc.Col(_dropdown("f-ai",      "AISelect",   "Uso de IA"),          md=3),
                    dbc.Col(
                        dbc.Button("Limpar", id="btn-clear", size="sm", color="outline-secondary",
                                   style={"borderColor": BLUE_MID, "color": GRAY, "width": "100%"}),
                        md=1, style={"display": "flex", "alignItems": "flex-end"},
                    ),
                ], className="g-2"),
            ], style={"backgroundColor": BLUE_PANEL, "border": f"1px solid {BLUE_MID}",
                      "borderRadius": "12px", "padding": "20px", "marginBottom": "28px"}),

            html.Div(id="kpis", style={"display": "flex", "gap": "14px", "flexWrap": "wrap", "marginBottom": "28px"}),

            dbc.Row([
                dbc.Col(_panel("Tipo de Desenvolvedor", dcc.Graph(id="g-devtype", config={"displayModeBar": False})), md=7),
                dbc.Col(_panel("Modelo de Trabalho",    dcc.Graph(id="g-remote",  config={"displayModeBar": False})), md=5),
            ], className="g-3 mb-3"),

            dbc.Row([
                dbc.Col(_panel("Escolaridade",    dcc.Graph(id="g-edlevel", config={"displayModeBar": False})), md=4),
                dbc.Col(_panel("Top 10 Linguagens", dcc.Graph(id="g-langs", config={"displayModeBar": False})), md=8),
            ], className="g-3 mb-3"),

            dbc.Row([
                dbc.Col(_panel(
                    "Salário Mensal em R$ · por Faixa de Experiência",
                    dcc.Graph(id="g-salary", config={"displayModeBar": False}),
                    subtitulo="Barras de erro = Intervalo de Confiança de 95% (t-Student)",
                ), md=12),
            ], className="g-3 mb-3"),

            dbc.Row([
                dbc.Col(_panel("Frequência de Uso de IA", dcc.Graph(id="g-ai", config={"displayModeBar": False})), md=12),
            ], className="g-3 mb-4"),

        ], fluid="md"),
    ], style={"backgroundColor": "#0A1628", "minHeight": "100vh", "paddingBottom": "60px"})


@callback(
    Output("f-remote", "value"), Output("f-edlevel", "value"), Output("f-ai", "value"),
    Input("btn-clear", "n_clicks"), prevent_initial_call=True,
)
def limpar(_):
    return None, None, None


@callback(
    Output("kpis", "children"),
    Output("g-devtype", "figure"), Output("g-remote", "figure"),
    Output("g-edlevel", "figure"), Output("g-langs",  "figure"),
    Output("g-salary",  "figure"), Output("g-ai",     "figure"),
    Input("f-remote", "value"), Input("f-edlevel", "value"), Input("f-ai", "value"),
)
def atualizar(remote, edlevel, ai):
    df = _DF.copy()
    if remote:  df = df[df["RemoteWork"].isin(remote)]
    if edlevel: df = df[df["EdLevel"].isin(edlevel)]
    if ai:      df = df[df["AISelect"].isin(ai)]
    n = len(df)

    if n == 0:
        v = go.Figure()
        v.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                        font=dict(color=WHITE),
                        annotations=[dict(text="Sem dados", showarrow=False, font=dict(color=GRAY))])
        return [[card_kpi("Respondentes", "–")]] + [v] * 6

    # KPIs
    kpis = [
        card_kpi("Respondentes",       str(n)),
        card_kpi("Salário Mediano/mês", f"R$ {df['SalarioMensalBRL'].median():,.0f}"),
        card_kpi("Exp. Mediana",        f"{df['WorkExp'].median():.0f} anos"),
        card_kpi("Satisfação Média",    f"{df['JobSat'].mean():.1f} / 10"),
    ]

    # Tipo de dev
    dev = df["DevType"].str.split(";").explode().str.strip().value_counts().head(8)
    fig_dev = _bar_h(dev, BLUE_ACCENT)

    # Modelo de trabalho
    rc = df["RemoteWork"].value_counts()
    fig_remote = fig_base(go.Figure(go.Pie(
        labels=rc.index, values=rc.values, hole=0.5,
        marker=dict(colors=PALETTE, line=dict(color="#0A1628", width=2)),
        hovertemplate="%{label}: %{value} (%{percent})<extra></extra>",
    )))
    fig_remote.update_layout(height=300, legend=dict(font=dict(color=WHITE)),
                             margin=dict(t=20, b=20, l=10, r=10))

    # Escolaridade
    fig_ed = _bar_h(df["EdLevel"].value_counts(), PALETTE[1])

    # Top 10 linguagens
    langs = df["LanguageHaveWorkedWith"].str.split(";").explode().str.strip().value_counts().head(10)
    fig_langs = _bar_h(langs, PALETTE[3])

    # Salário com IC 95% por faixa de experiência
    bins   = [0, 3, 7, 12, 20, 100]
    labels = ["0–3 anos", "4–7 anos", "8–12 anos", "13–20 anos", "20+ anos"]
    df["ExpFaixa"] = pd.cut(df["WorkExp"], bins=bins, labels=labels)

    ic = (
        df.groupby("ExpFaixa", observed=True)["SalarioMensalBRL"]
        .agg(["mean", "sem", "count"])
        .rename(columns={"mean": "media", "sem": "se", "count": "n"})
        .dropna()
        .reset_index()
    )
    ic["ci"] = ic.apply(lambda r: r["se"] * stats.t.ppf(0.975, df=r["n"] - 1) if r["n"] > 1 else 0, axis=1)

    fig_sal = fig_base(go.Figure())
    fig_sal.add_trace(go.Bar(
        x=ic["ExpFaixa"], y=ic["media"],
        error_y=dict(type="data", array=ic["ci"].tolist(), color=BLUE_LIGHT, thickness=2, width=10),
        marker_color=BLUE_ACCENT, marker_line_width=0,
        hovertemplate="<b>%{x}</b><br>Média: R$ %{y:,.0f}/mês<br>IC 95%: ± R$ %{error_y.array:,.0f}<extra></extra>",
    ))
    fig_sal.add_trace(go.Scatter(
        x=ic["ExpFaixa"], y=ic["media"] + ic["ci"],
        mode="text", text=[f"n={r.n}" for r in ic.itertuples()],
        textposition="top center", textfont=dict(color=GRAY, size=11), showlegend=False,
    ))
    fig_sal.update_layout(height=360,
                          yaxis=dict(title="R$ / mês", gridcolor=BLUE_MID, tickprefix="R$ ", tickformat=",.0f"),
                          xaxis=dict(title="Experiência profissional", gridcolor=BLUE_MID))

    # Uso de IA
    ai_counts = df["AISelect"].value_counts()
    fig_ai = fig_base(go.Figure(go.Bar(
        x=ai_counts.index, y=ai_counts.values,
        marker_color=PALETTE[:len(ai_counts)], marker_line_width=0,
        text=ai_counts.values, textposition="outside",
        textfont=dict(color=WHITE, size=12),
        hovertemplate="%{x}: %{y}<extra></extra>",
    )))
    fig_ai.update_layout(height=300,
                         yaxis=dict(gridcolor=BLUE_MID, title="Respondentes"),
                         xaxis=dict(gridcolor=BLUE_MID))

    return kpis, fig_dev, fig_remote, fig_ed, fig_langs, fig_sal, fig_ai
