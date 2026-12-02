def explain_month(aportes, resgates, resultado_liquido):
    parts = []
    if aportes: parts.append(f"Você realizou aportes de R$ {aportes:,.2f}.")
    if resgates: parts.append(f"Você realizou resgates de R$ {resgates:,.2f}.")
    if resultado_liquido > 0:
        parts.append(f"O resultado após taxas foi positivo em R$ {resultado_liquido:,.2f}.")
    elif resultado_liquido < 0:
        parts.append(f"O resultado após taxas foi negativo em R$ {abs(resultado_liquido):,.2f}.")
    else:
        parts.append("O resultado após taxas foi neutro.")
    return " ".join(parts)
