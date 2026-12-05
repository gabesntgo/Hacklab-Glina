
import pandas as pd
import plotly.graph_objects as go


BACKGROUND = "#1E1647"
PLOT_BACKGROUND = "#271D5C"
TEXT_COLOR = "#F4F2FF"
PURPLE = "#A995FF"
YELLOW = "#FFFF00"
TURQUOISE = "#4FE0D0"
PINK = "#F28CBB"


def create_balance_chart(results, selected_month):
    """Gráfico de evolução do patrimônio."""
    chart_data = results.copy()

    chart_data["mes_data"] = pd.to_datetime(
        chart_data["mes"].astype(str) + "-01"
    )

    chart_data = chart_data.sort_values("mes_data")

    labels = chart_data["mes_data"].dt.strftime("%m/%Y")
    values = chart_data["saldo_final_brl"]

    selected = chart_data["mes"].astype(str) == str(selected_month)

    marker_sizes = [
        13 if is_selected else 8
        for is_selected in selected
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=labels,
            y=values,
            mode="lines+markers",
            name="Patrimônio",
            line=dict(color=PURPLE, width=3),
            marker=dict(
                color=YELLOW,
                size=marker_sizes,
                line=dict(color=TEXT_COLOR, width=1)
            ),
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Patrimônio: R$ %{y:,.2f}"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        title="Evolução do patrimônio",
        height=380,
        paper_bgcolor=BACKGROUND,
        plot_bgcolor=PLOT_BACKGROUND,
        font=dict(color=TEXT_COLOR),
        margin=dict(l=20, r=20, t=55, b=30),
        xaxis=dict(title="Mês", showgrid=False),
        yaxis=dict(
            title="Patrimônio (R$)",
            gridcolor="#494071",
            tickprefix="R$ ",
            tickformat=",.0f"
        ),
        showlegend=False
    )

    return fig


def create_decomposition_chart(result):
    """Gráfico de composição do resultado mensal."""
    labels = [
        "Efeito do ativo",
        "Efeito cambial",
        "Tarifas"
    ]

    values = [
        float(result["efeito_ativo_brl"]),
        float(result["efeito_cambio_brl"]),
        -abs(float(result["taxas_brl"]))
    ]

    colors = [
        TURQUOISE if values[0] >= 0 else PINK,
        TURQUOISE if values[1] >= 0 else PINK,
        PINK
    ]

    fig = go.Figure(
        go.Bar(
            x=values,
            y=labels,
            orientation="h",
            marker_color=colors,
            text=[f"R$ {value:,.2f}" for value in values],
            textposition="auto",
            hovertemplate=(
                "%{y}<br>R$ %{x:,.2f}<extra></extra>"
            )
        )
    )

    fig.update_layout(
        title="O que compôs o resultado?",
        height=300,
        paper_bgcolor=BACKGROUND,
        plot_bgcolor=PLOT_BACKGROUND,
        font=dict(color=TEXT_COLOR),
        margin=dict(l=20, r=20, t=55, b=25),
        xaxis=dict(
            title="Valor (R$)",
            zeroline=True,
            zerolinecolor=TEXT_COLOR,
            gridcolor="#494071"
        ),
        yaxis=dict(title="")
    )

    return fig
