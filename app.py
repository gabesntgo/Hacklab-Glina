import streamlit as st
import pandas as pd

from src.data.loader import load_movements, load_positions
from src.finance.engine import calculate_investor_history
from src.services.statement_service import get_month_narrative
from src.ui.dashboard import render_dashboard


# =========================================================
# CONFIGURAÇÃO DA PÁGINA
# =========================================================

st.set_page_config(
    page_title="Lina Finance",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================================
# AJUSTES VISUAIS
# =========================================================

st.markdown(
    """
    <style>
    /* Tipografia geral */
    html, body, [class*="st-"], [data-testid="stMarkdownContainer"] {
        font-size: 16px;
    }

    /* Textos e legendas */
    .stMarkdown p,
    .stMarkdown li,
    [data-testid="stCaptionContainer"] {
        font-size: 16px !important;
    }

    /* Rótulos dos campos */
    [data-testid="stWidgetLabel"] p,
    label {
        font-size: 16px !important;
    }

    /* Conteúdo dos seletores */
    [data-baseweb="select"] {
        font-size: 16px !important;
    }

    /* Títulos */
    h1 {
        font-size: 2.4rem !important;
    }

    h2 {
        font-size: 1.8rem !important;
    }

    h3 {
        font-size: 1.4rem !important;
    }

    /* Métricas */
    [data-testid="stMetricLabel"] {
        font-size: 16px !important;
    }

    [data-testid="stMetricValue"] {
        font-size: 30px !important;
    }

    [data-testid="stMetricDelta"] {
        font-size: 14px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# CARREGAMENTO E EXECUÇÃO
# =========================================================

st.title("Lina Finance")
st.caption("Seu extrato financeiro, explicado de forma simples.")

try:

    # -----------------------------------------------------
    # 1. CARREGAR DADOS
    # -----------------------------------------------------

    movements = load_movements()
    positions = load_positions()

    movements["data"] = pd.to_datetime(
        movements["data"],
        dayfirst=True
    )

    positions["data"] = pd.to_datetime(
        positions["data"],
        dayfirst=True
    )

    # -----------------------------------------------------
    # 2. IDENTIFICAR INVESTIDORES
    # -----------------------------------------------------

    profiles = sorted(
        set(movements["perfil"].unique())
        | set(positions["perfil"].unique())
    )

    if not profiles:
        st.warning("Nenhum investidor encontrado nos dados.")
        st.stop()

    # -----------------------------------------------------
    # 3. SELEÇÃO DO INVESTIDOR
    # -----------------------------------------------------

    selected_profile = st.selectbox(
        "Selecione o investidor",
        profiles
    )

    # -----------------------------------------------------
    # 4. EXECUTAR MOTOR FINANCEIRO
    # -----------------------------------------------------

    results = calculate_investor_history(
        movements,
        positions,
        selected_profile
    )

    if results.empty:
        st.warning(
            "Não existem resultados financeiros para este investidor."
        )
        st.stop()

    results = results.copy()
    results["mes"] = results["mes"].astype(str)

    # -----------------------------------------------------
    # 5. SELEÇÃO DO MÊS
    # -----------------------------------------------------

    months = results["mes"].tolist()

    selected_month = st.selectbox(
        "Selecione o mês",
        months,
        index=len(months) - 1,
        format_func=lambda month: (
            f"{month[5:7]}/{month[:4]}"
        )
    )

    # -----------------------------------------------------
    # 6. RECUPERAR RESULTADO DO MÊS
    # -----------------------------------------------------

    selected_result = results[
        results["mes"] == selected_month
    ].iloc[0]

    # -----------------------------------------------------
    # 7. RECUPERAR MOVIMENTAÇÕES DO MÊS
    # -----------------------------------------------------

    monthly_movements = movements[
        (movements["perfil"] == selected_profile)
        &
        (
            movements["data"].dt.strftime("%Y-%m")
            == selected_month
        )
    ].copy()

    # -----------------------------------------------------
    # 8. GERAR NARRATIVA DA LINA
    # -----------------------------------------------------

    narrative = get_month_narrative(
        investor_id=selected_profile,
        year_month=selected_month,
        history=results
    )

    # -----------------------------------------------------
    # 9. RENDERIZAR DASHBOARD
    # -----------------------------------------------------

    render_dashboard(
        profile=selected_profile,
        selected_month=selected_month,
        results=results,
        selected_result=selected_result,
        monthly_movements=monthly_movements,
        narrative=narrative
    )

    # -----------------------------------------------------
    # 10. CONFIABILIDADE DOS DADOS
    # -----------------------------------------------------

    st.divider()
    st.subheader("Confiabilidade dos dados")

    if "reconciliado" in results.columns:

        all_reconciled = (
            results["reconciliado"]
            .fillna(False)
            .all()
        )

        max_difference = (
            results["diferenca_reconciliacao_brl"]
            .abs()
            .max()
            if "diferenca_reconciliacao_brl" in results.columns
            else None
        )

        if all_reconciled:

            difference_text = ""

            if max_difference is not None and pd.notna(max_difference):
                difference_text = (
                    f" Maior diferença absoluta: "
                    f"R$ {max_difference:,.4f}."
                )

            st.success(
                "✓ Todos os meses deste investidor foram "
                "reconciliados pelo motor financeiro."
                + difference_text
            )

        else:

            st.warning(
                "Existem divergências na reconciliação. "
                "É necessário investigar os meses indicados "
                "antes de considerar os resultados validados."
            )

    else:

        st.info(
            "O motor financeiro não disponibilizou o indicador "
            "de reconciliação."
        )

except Exception as error:

    st.error(f"Erro na aplicação: {error}")
    st.exception(error)
