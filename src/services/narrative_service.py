
def format_brl(value):
    """Formata um número no padrão monetário brasileiro."""
    value = float(value or 0)
    formatted = f"{abs(value):,.2f}"
    formatted = formatted.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"-R$ {formatted}" if value < 0 else f"R$ {formatted}"


def format_variation(value):
    """Descreve uma variação positiva, negativa ou neutra."""
    if value > 0:
        return f"aumentou em {format_brl(value)}"
    if value < 0:
        return f"diminuiu em {format_brl(abs(value))}"
    return "permaneceu estável"


def get_movement_ids(monthly_movements, movement_type=None):
    """Retorna os IDs das movimentações usadas na explicação."""
    if monthly_movements.empty:
        return []

    movements = monthly_movements

    if movement_type:
        movements = movements[
            movements["tipo"].str.lower() == movement_type
        ]

    if "id" not in movements.columns:
        return []

    return movements["id"].dropna().astype(str).tolist()


def explain_month(month_result, monthly_movements):
    """
    Gera uma narrativa financeira determinística para um mês.

    Cada frase contém:
    - texto explicativo;
    - fontes utilizadas para gerar a informação.
    """

    narrative = []

    # --------------------------------------------------
    # Dados financeiros do mês
    # --------------------------------------------------

    opening = float(month_result["saldo_inicial_brl"])
    closing = float(month_result["saldo_final_brl"])

    contributions = float(month_result["aportes_brl"])
    withdrawals = float(month_result["resgates_brl"])

    asset_effect = float(month_result["efeito_ativo_brl"])
    fx_effect = float(month_result["efeito_cambio_brl"])
    fees = float(month_result["taxas_brl"])

    net_result = float(month_result["resultado_liquido_brl"])

    month = str(month_result["mes"])
    investor = str(month_result["perfil"])

    # IDs das movimentações
    contribution_ids = get_movement_ids(
        monthly_movements, "aporte"
    )

    withdrawal_ids = get_movement_ids(
        monthly_movements, "resgate"
    )

    fee_ids = get_movement_ids(
        monthly_movements, "taxa"
    )

    # --------------------------------------------------
    # 1. Variação do patrimônio
    # --------------------------------------------------

    balance_variation = closing - opening

    if balance_variation > 0:
        balance_text = (
            f"Seu saldo aumentou em {format_brl(balance_variation)}, "
            f"passando de {format_brl(opening)} "
            f"para {format_brl(closing)}."
        )

    elif balance_variation < 0:
        balance_text = (
            f"Seu saldo diminuiu em {format_brl(abs(balance_variation))}, "
            f"passando de {format_brl(opening)} "
            f"para {format_brl(closing)}."
        )

    else:
        balance_text = (
            f"Seu saldo permaneceu estável em {format_brl(closing)}."
        )

    narrative.append({
        "texto": balance_text,
        "fonte": f"posicoes.csv · {investor} · {month}"
    })

    # --------------------------------------------------
    # 2. Resultado financeiro e composição
    # --------------------------------------------------

    result_text = (
        f"O resultado líquido do mês foi de {format_brl(net_result)}. "
        f"O efeito do ativo foi de {format_brl(asset_effect)} "
        f"e o efeito do câmbio foi de {format_brl(fx_effect)}."
    )

    if fees > 0:
        result_text += (
            f" Foram descontadas tarifas de {format_brl(fees)}."
        )

    elif fees < 0:
        result_text += (
            f" Houve um ajuste de tarifas de {format_brl(fees)}."
        )

    result_sources = [
        f"posicoes.csv · {investor} · {month}"
    ]

    if fee_ids:
        result_sources.extend(fee_ids)

    narrative.append({
        "texto": result_text,
        "fonte": " | ".join(result_sources)
    })

    # --------------------------------------------------
    # 3. Aportes e resgates
    # --------------------------------------------------

    movement_parts = []

    if contributions > 0:
        movement_parts.append(
            f"você realizou aportes de {format_brl(contributions)}"
        )

    if withdrawals > 0:
        movement_parts.append(
            f"você realizou resgates de {format_brl(withdrawals)}"
        )

    if movement_parts:
        if len(movement_parts) == 2:
            movement_text = (
                f"No mês, {movement_parts[0]} e "
                f"{movement_parts[1]}. "
            )
        else:
            movement_text = (
                f"No mês, {movement_parts[0]}. "
            )

        movement_text += (
            "Aportes e resgates alteram o saldo, "
            "mas não representam, por si só, rendimento."
        )

        movement_sources = contribution_ids + withdrawal_ids

        narrative.append({
            "texto": movement_text,
            "fonte": " | ".join(movement_sources)
            if movement_sources
            else "movimentos.csv"
        })

    else:
        narrative.append({
            "texto": (
                "Você não realizou aportes ou resgates neste mês. "
                "Assim, a variação do saldo está relacionada "
                "ao resultado do investimento."
            ),
            "fonte": f"movimentos.csv · {investor} · {month} · sem movimentações"
        })

    return narrative
