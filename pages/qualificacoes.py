import dash
from dash import html
import dash_bootstrap_components as dbc
from utils import BLUE_PANEL, BLUE_MID, BLUE_ACCENT, BLUE_LIGHT, WHITE, GRAY

dash.register_page(__name__, path="/qualificacoes", name="Qualificações")

def layout():
    return html.Div([
        dbc.Container([
            _secao_titulo("Qualificações"),

            _bloco_titulo(" Formação Acadêmica"),
            dbc.Row([
                dbc.Col(_card_formacao(
                    "Engenharia de Software",
                    "FIAP · São Paulo",
                    "2025 – 2028",
                    "Cursando 4º semestre. Projetos com Java POO, Python, análise de dados, redes e sistemas distribuídos.",
                ), md=6),
            ], className="g-3 mb-4"),

            _bloco_titulo(" Cursos & Certificações"),
            dbc.Row([
                dbc.Col(_card_curso("Banco de dados Oracle", "FIAP · 2026", "Estruturas, cursores, comandos"), md=4),
                dbc.Col(_card_curso("Agentes Autônomos (Agentic Al)", "FIAP · 2026", "Introdução aos agentes autonomos, Criando agentes"), md=4),
                dbc.Col(_card_curso("Java POO Avançado", "FIAP · 2026", "Herança, interfaces, Swing, JavaFX, Spring Boot"), md=4),
            ], className="g-3 mb-4"),

            _bloco_titulo(" Projetos & Experiências"),
            *[_card_experiencia(*e) for e in _experiencias()],

        ], fluid="md"),
    ], style={"backgroundColor": "#0A1628", "minHeight": "100vh", "paddingBottom": "60px"})


def _experiencias():
    return [
        ("FireWatch AI", "Projeto Acadêmico · Java",
         "Sistema de monitoramento de incêndios florestais com classificação automática de intensidade via sensores. Aplicação completa de herança, interfaces e arrays."),
        ("Lumen.ai", "Projeto Acadêmico · Java + Anthropic API",
         "CRM de inteligência de vendas com análise de transcrições via API da Anthropic. Implementei lista encadeada, GUI em Swing e integração HTTP."),
        ("Dashboard de Análise de Dados BR", "Projeto Acadêmico · Python + Dash",
         "Dashboard profissional com dados de profissionais de TI brasileiros (Stack Overflow Survey). Análise estatística, filtros interativos e intervalo de confiança de salário."),
    ]


def _secao_titulo(texto):
    return html.H2(texto, style={
        "color": WHITE, "fontWeight": "700", "fontSize": "1.9rem",
        "marginTop": "48px", "marginBottom": "32px",
        "borderLeft": f"4px solid {BLUE_ACCENT}",
        "paddingLeft": "14px",
    })

def _bloco_titulo(texto):
    return html.H5(texto, style={
        "color": BLUE_LIGHT, "fontWeight": "600",
        "marginBottom": "16px", "marginTop": "8px",
    })

def _card_formacao(curso, instituicao, periodo, descricao):
    return html.Div([
        html.Div([
            html.Strong(curso, style={"color": WHITE, "fontSize": "1rem"}),
            html.Span(periodo, style={"color": BLUE_ACCENT, "fontSize": "0.82rem",
                                      "marginLeft": "auto", "fontWeight": "600"}),
        ], style={"display": "flex", "alignItems": "center"}),
        html.P(instituicao, style={"color": BLUE_LIGHT, "fontSize": "0.88rem",
                                    "margin": "4px 0 8px"}),
        html.P(descricao, style={"color": GRAY, "fontSize": "0.88rem", "margin": "0"}),
    ], style={
        "backgroundColor": BLUE_PANEL, "border": f"1px solid {BLUE_MID}",
        "borderRadius": "10px", "padding": "18px",
    })

def _card_curso(nome, origem, descricao):
    return html.Div([
        html.P(nome, style={"color": WHITE, "fontWeight": "600",
                             "marginBottom": "4px", "fontSize": "0.95rem"}),
        html.P(origem, style={"color": BLUE_ACCENT, "fontSize": "0.8rem", "margin": "0 0 6px"}),
        html.P(descricao, style={"color": GRAY, "fontSize": "0.82rem", "margin": "0"}),
    ], style={
        "backgroundColor": BLUE_PANEL, "border": f"1px solid {BLUE_MID}",
        "borderRadius": "10px", "padding": "16px", "height": "100%",
    })

def _card_experiencia(titulo, subtitulo, descricao):
    return html.Div([
        html.Div([
            html.Span("▸", style={"color": BLUE_ACCENT, "marginRight": "8px", "fontSize": "1rem"}),
            html.Strong(titulo, style={"color": WHITE}),
            html.Span(f" · {subtitulo}", style={"color": GRAY, "fontSize": "0.85rem"}),
        ]),
        html.P(descricao, style={"color": GRAY, "fontSize": "0.88rem",
                                  "margin": "6px 0 0 20px", "lineHeight": "1.6"}),
    ], style={
        "backgroundColor": BLUE_PANEL, "border": f"1px solid {BLUE_MID}",
        "borderRadius": "10px", "padding": "16px 20px", "marginBottom": "12px",
    })
