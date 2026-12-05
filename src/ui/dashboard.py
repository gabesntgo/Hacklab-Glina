
import streamlit as st

from src.ui.components import (
    format_brl,
    show_header,
    show_lina,
    show_lina_message,
    show_metric_card,
)
from src.ui.charts import (
    create_balance_chart,
    create_decomposition_chart,
)


def render_dashboard(
    profile,
    selected_month,
    results,
    selected_result,
    monthly_movements,
    narrative,
):
    """
    Monta o dashboard usando dados já calculados pelo projeto.

    Não executa cálculos financeiros nem altera os DataFrames.
    """

    show_header()

    month_label = (
        f"{selected_month[5:7]}/{selected_month[:4]}"
    )

    st.caption(
        f"Investidor: {profile}  |  Período: {month_label}"
    )

    st.divider()

    tab_summary, tab_decomposition, tab_lina = st.tabs(
        [
            "Visão geral",
            "Decomposição",
            "Lina explica",
        ]
    )

    # --------------------------------------------------
    # TELA 1 — RESUMO
    # --------------------------------------------------

    with tab_summary:
        st.subheader(f"Resumo de {month_label}")

        monthly_result = float(
            selected_result["resultado_liquido_brl"]
        )

        if monthly_result >= 0:
            show_lina(
                "comemorando",
                width=115
            )
            st.success("Seu resultado foi positivo neste mês.")
        else:
            show_lina(
                "pensando",
                width=115
            )
            st.warning("Seu resultado foi negativo neste mês.")

        col1, col2, col3 = st.columns(3)

        with col1:
            show_metric_card(
                "Patrimônio atual",
                format_brl(selected_result["saldo_final_brl"])
            )

        with col2:
            show_metric_card(
                "Resultado do mês",
                format_brl(monthly_result)
            )

        with col3:
            show_metric_card(
                "Tarifas",
                format_brl(selected_result["taxas_brl"])
            )

        opening_balance = float(
            selected_result["saldo_inicial_brl"]
        )

        if opening_balance != 0:
            monthly_percentage = (
                monthly_result / opening_balance
            ) * 100

            st.caption(
                "Resultado do mês ÷ saldo inicial: "
                f"{monthly_percentage:.2f}%"
            )
        else:
            st.caption(
                "Percentual mensal indisponível: saldo inicial igual a zero."
            )

        st.divider()

        st.plotly_chart(
            create_balance_chart(results, selected_month),
            use_container_width=True,
            config={"displayModeBar": False}
        )

        st.info(
            "O percentual apresentado é resultado mensal dividido "
            "pelo saldo inicial. Quando existem aportes ou resgates, "
            "essa métrica não representa uma rentabilidade ponderada "
            "pelo tempo ou pelo dinheiro."
        )

    # --------------------------------------------------
    # TELA 2 — DECOMPOSIÇÃO
    # --------------------------------------------------

    with tab_decomposition:
        st.subheader("Por que meu saldo mudou?")

        col1, col2 = st.columns(2)

        with col1:
            show_metric_card(
                "Efeito do ativo",
                format_brl(selected_result["efeito_ativo_brl"])
            )

        with col2:
            show_metric_card(
                "Efeito cambial",
                format_brl(selected_result["efeito_cambio_brl"])
            )

        st.plotly_chart(
            create_decomposition_chart(selected_result),
            use_container_width=True,
            config={"displayModeBar": False}
        )

        st.markdown("#### Movimentações que ocorreram no mês")

        if monthly_movements.empty:
            st.info(
                "Nenhuma movimentação registrada neste mês. "
                "O resultado veio da variação do investimento e das tarifas, "
                "quando existentes."
            )
        else:
            st.dataframe(
                monthly_movements,
                use_container_width=True,
                hide_index=True
            )

        st.caption(
            "As tarifas são apresentadas como efeito negativo na "
            "decomposição do resultado."
        )

    # --------------------------------------------------
    # TELA 3 — LINA EXPLICA
    # --------------------------------------------------

    with tab_lina:
        st.subheader("Vamos entender seu extrato?")
        show_lina("explicando", width=135)

        if not narrative:
            st.info(
                "Não há explicações disponíveis para este período."
            )
        else:
            for index, explanation in enumerate(narrative, start=1):
                with st.container(border=True):
                    st.markdown(f"**{index}. {explanation['texto']}**")

                    # Compatibilidade com o serviço atual:
                    # narrative_service.py retorna a chave "fonte".
                    sources = explanation.get(
                        "fontes",
                        explanation.get("fonte", [])
                    )

                    if isinstance(sources, str):
                        st.caption(f"Fonte: {sources}")
                    elif sources:
                        st.caption(
                            "Fontes: " + " | ".join(map(str, sources))
                        )
                    else:
                        st.caption("Fonte: não informada.")
