
import streamlit as st

from src.data.loader import load_movements, load_positions
from src.finance.engine import calculate_investor_history

st.set_page_config(
    page_title="Lina Finance",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Lina Finance")
st.subheader("Seu extrato financeiro, explicado de forma simples.")

try:
    movements = load_movements()
    positions = load_positions()

    profiles = sorted(
    set(movements["perfil"].unique())
    | set(positions["perfil"].unique())
)

    selected_profile = st.selectbox(
        "Selecione o investidor:",
        profiles
    )

    results = calculate_investor_history(
        movements,
        positions,
        selected_profile
    )

    st.success("Motor financeiro executado!")

    # Seleciona o último mês
    latest = results.iloc[-1]

    st.header("Resumo financeiro")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Saldo atual",
        f"R$ {latest['saldo_final_brl']:,.2f}"
    )

    col2.metric(
        "Resultado líquido do mês",
        f"R$ {latest['resultado_liquido_brl']:,.2f}"
    )

    col3.metric(
        "Taxas do mês",
        f"R$ {latest['taxas_brl']:,.2f}"
    )

    st.divider()

    st.header("Composição do resultado")

    col1, col2 = st.columns(2)

    col1.metric(
        "Efeito do ativo",
        f"R$ {latest['efeito_ativo_brl']:,.2f}"
    )

    col2.metric(
        "Efeito cambial",
        f"R$ {latest['efeito_cambio_brl']:,.2f}"
    )

    st.divider()

    st.header("Histórico mensal")

    st.dataframe(
        results,
        use_container_width=True,
        hide_index=True
    )

    st.header("Reconciliação financeira")

    if results["reconciliado"].all():
        st.success("Todos os meses foram reconciliados!")
    else:
        st.warning("Existem diferenças que precisam ser investigadas.")

    st.bar_chart(
        results.set_index("mes")[
            ["efeito_ativo_brl", "efeito_cambio_brl"]
        ]
    )

except Exception as error:
    st.error(f"Erro na aplicação: {error}")
    st.exception(error)
