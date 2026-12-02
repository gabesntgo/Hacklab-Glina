
import pandas as pd

from src.finance.calculations import calculate_month_result
from src.finance.reconciliation import reconcile_month


def calculate_investor_history(movements, positions, investor):
    """
    Calcula os resultados financeiros mensais de um investidor.
    """

    investor_movements = movements[
        movements["perfil"] == investor
    ].copy()

    investor_positions = positions[
        positions["perfil"] == investor
    ].copy()

    investor_positions["data"] = pd.to_datetime(
        investor_positions["data"]
    )

    investor_movements["data"] = pd.to_datetime(
        investor_movements["data"]
    )

    investor_positions = investor_positions.sort_values("data")

    # Separa posições de abertura e fechamento
    opening_positions = investor_positions[
        investor_positions["tipo_posicao"] == "abertura"
    ]

    closing_positions = investor_positions[
        investor_positions["tipo_posicao"] == "fechamento"
    ]

    if opening_positions.empty:
        raise ValueError(f"Não existe posição inicial para {investor}.")

    if closing_positions.empty:
        raise ValueError(f"Não existem posições de fechamento para {investor}.")

    # A primeira posição é a abertura do período.
    previous_position = opening_positions.iloc[0]

    results = []

    for _, closing in closing_positions.iterrows():

        month = closing["data"].to_period("M")

        monthly_movements = investor_movements[
            investor_movements["data"].dt.to_period("M") == month
        ]

        # Calcula os efeitos de mercado e os fluxos financeiros.
        calculation = calculate_month_result(
            units=previous_position["quantidade_cotas"],
            p0=previous_position["preco_cota_usd"],
            p1=closing["preco_cota_usd"],
            fx0=previous_position["cambio_brl_usd"],
            fx1=closing["cambio_brl_usd"],
            movements=monthly_movements
        )

        opening_balance = previous_position["valor_total_brl"]
        closing_balance = closing["valor_total_brl"]

        # Confere se o saldo final pode ser explicado pelos componentes.
        reconciliation = reconcile_month(
            opening=opening_balance,
            contributions=calculation["aportes_brl"],
            withdrawals=calculation["resgates_brl"],
            net_result=calculation["resultado_liquido_brl"],
            closing=closing_balance
        )

        results.append({
            "perfil": investor,
            "mes": str(month),
            "saldo_inicial_brl": opening_balance,
            "aportes_brl": calculation["aportes_brl"],
            "resgates_brl": calculation["resgates_brl"],
            "efeito_ativo_brl": calculation["efeito_ativo_brl"],
            "efeito_cambio_brl": calculation["efeito_cambio_brl"],
            "taxas_brl": calculation["taxas_brl"],
            "resultado_liquido_brl": calculation["resultado_liquido_brl"],
            "saldo_final_brl": closing_balance,
            "diferenca_reconciliacao_brl": reconciliation["diferenca_brl"],
            "reconciliado": reconciliation["reconciliado"]
        })

        # O fechamento deste mês vira a abertura do próximo.
        previous_position = closing

    return pd.DataFrame(results)
