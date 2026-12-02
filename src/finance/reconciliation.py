
def reconcile_month(
    opening,
    contributions,
    withdrawals,
    net_result,
    closing,
    tolerance=0.02
):
    """
    Verifica se o saldo final corresponde
    ao saldo inicial mais os movimentos e resultados.
    """

    expected_closing = (
        opening
        + contributions
        - withdrawals
        + net_result
    )

    difference = closing - expected_closing

    return {
        "saldo_esperado_brl": expected_closing,
        "diferenca_brl": difference,
        "reconciliado": abs(difference) <= tolerance
    }
