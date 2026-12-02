
import pandas as pd


def calculate_month_result(
    units,
    p0,
    p1,
    fx0,
    fx1,
    movements
):
    """
    Calcula a decomposição financeira mensal.

    units: quantidade de cotas no início do mês
    p0: preço inicial do ativo em USD
    p1: preço final do ativo em USD
    fx0: câmbio inicial BRL/USD
    fx1: câmbio final BRL/USD
    movements: movimentações do investidor no mês
    """

    # Efeito da valorização ou desvalorização do ativo
    asset_effect = units * (p1 - p0) * fx0

    # Efeito da variação cambial
    exchange_effect = units * p1 * (fx1 - fx0)

    # Identifica os tipos de movimentação
    movements = movements.copy()
    movements["tipo"] = (
        movements["tipo"].astype(str).str.strip().str.lower()
    )

    # Calcula o valor financeiro das movimentações
    movements["valor_brl"] = (
        movements["quantidade"]
        * movements["preco_unitario"]
        * movements["cambio_aplicado"]
    )

    contributions = movements.loc[
        movements["tipo"] == "aporte", "valor_brl"
    ].sum()

    withdrawals = movements.loc[
        movements["tipo"] == "resgate", "valor_brl"
    ].sum()

    # Taxas registradas diretamente em BRL
    fees = movements.loc[
        movements["tipo"] == "taxa", "tarifa_brl"
    ].sum()

    # Resultado líquido do período
    net_result = asset_effect + exchange_effect - fees

    return {
        "efeito_ativo_brl": asset_effect,
        "efeito_cambio_brl": exchange_effect,
        "aportes_brl": contributions,
        "resgates_brl": withdrawals,
        "taxas_brl": fees,
        "resultado_liquido_brl": net_result
    }
