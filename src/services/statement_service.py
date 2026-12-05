
import pandas as pd

from src.data.loader import load_movements, load_positions
from src.services.narrative_service import explain_month


def normalize_month(value):
    """
    Padroniza o mês para o formato YYYY-MM.
    Aceita strings, datas e Periods do pandas.
    """
    return str(value)[:7]


def get_investor_month_data(investor_id, year_month):
    """
    Recupera movimentações e posições de um investidor
    em determinado mês.
    """

    year_month = normalize_month(year_month)

    movements = load_movements()
    positions = load_positions()

    movements["data"] = pd.to_datetime(
        movements["data"],
        errors="coerce"
    )

    positions["data"] = pd.to_datetime(
        positions["data"],
        errors="coerce"
    )

    monthly_movements = movements[
        (movements["perfil"] == investor_id)
        &
        (movements["data"].dt.strftime("%Y-%m") == year_month)
    ].copy()

    monthly_positions = positions[
        (positions["perfil"] == investor_id)
        &
        (positions["data"].dt.strftime("%Y-%m") == year_month)
    ].copy()

    return monthly_movements, monthly_positions


def get_month_narrative(investor_id, year_month, history):
    """
    Gera a narrativa do investidor no mês solicitado.

    A função valida o mês antes de gerar as explicações,
    evitando apresentar dados de outro período.
    """

    year_month = normalize_month(year_month)

    monthly_movements, monthly_positions = get_investor_month_data(
        investor_id,
        year_month
    )

    investor_history = history[
        history["perfil"] == investor_id
    ].copy()

    investor_history["mes_normalizado"] = (
        investor_history["mes"].apply(normalize_month)
    )

    month_result = investor_history[
        investor_history["mes_normalizado"] == year_month
    ]

    if month_result.empty:
        raise ValueError(
            f"Não existem resultados para {investor_id} "
            f"em {year_month}."
        )

    if len(month_result) > 1:
        raise ValueError(
            f"Existem resultados duplicados para "
            f"{investor_id} em {year_month}."
        )

    if monthly_positions.empty:
        raise ValueError(
            f"Não existem posições para {investor_id} "
            f"em {year_month}."
        )

    result = month_result.iloc[0].drop(
        labels=["mes_normalizado"]
    ).to_dict()

    # Confirma que o resultado selecionado corresponde
    # exatamente ao mês solicitado.
    if normalize_month(result["mes"]) != year_month:
        raise ValueError(
            "O mês do resultado financeiro não corresponde "
            "ao mês selecionado."
        )

    narrative = explain_month(
        month_result=result,
        monthly_movements=monthly_movements
    )

    return narrative
