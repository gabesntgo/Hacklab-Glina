
from pathlib import Path
import pandas as pd

from src.data.loader import load_movements, load_positions
from src.finance.engine import calculate_investor_history


ROOT = Path(__file__).resolve().parents[1]

GABARITO_PATH = (
    ROOT / "data" / "validation" / "gabarito_mensal.xlsx"
)

TOLERANCE = 0.01

COLUMNS_TO_COMPARE = [
    "saldo_inicial_brl",
    "aportes_brl",
    "resgates_brl",
    "efeito_ativo_brl",
    "efeito_cambio_brl",
    "taxas_brl",
    "resultado_liquido_brl",
    "saldo_final_brl"
]


def main():
    movements = load_movements()
    positions = load_positions()

    gabarito = pd.read_excel(
        GABARITO_PATH,
        sheet_name="Gabarito mensal"
    )

    profiles = sorted(
        set(movements["perfil"])
        | set(positions["perfil"])
    )

    calculated_results = []

    for profile in profiles:
        result = calculate_investor_history(
            movements,
            positions,
            profile
        )

        calculated_results.append(result)

    calculated = pd.concat(
        calculated_results,
        ignore_index=True
    )

    calculated["mes"] = calculated["mes"].astype(str)
    gabarito["mes"] = gabarito["mes"].astype(str)

    comparison = calculated.merge(
        gabarito,
        on=["perfil", "mes"],
        suffixes=("_calc", "_ref"),
        validate="one_to_one"
    )

    print("\n===== VALIDAÇÃO DO LINA FINANCE =====")

    print(f"Investidores: {len(profiles)}")
    print(f"Registros calculados: {len(calculated)}")
    print(f"Registros no gabarito: {len(gabarito)}")

    print("\n===== COMPARAÇÃO DOS RESULTADOS =====")

    all_passed = True

    for column in COLUMNS_TO_COMPARE:
        difference = (
            comparison[f"{column}_calc"]
            - comparison[f"{column}_ref"]
        ).abs()

        max_difference = difference.max()
        passed = max_difference <= TOLERANCE

        status = "APROVADO" if passed else "DIVERGÊNCIA"

        print(
            f"{column}: {status} "
            f"| Diferença máxima: R$ {max_difference:.6f}"
        )

        if not passed:
            all_passed = False

    reconciliation_ok = calculated["reconciliado"].all()

    print("\n===== RECONCILIAÇÃO =====")
    print(
        f"Meses reconciliados: "
        f"{calculated['reconciliado'].sum()}/{len(calculated)}"
    )

    if not reconciliation_ok:
        all_passed = False

    print("\n===== RESULTADO FINAL =====")

    if all_passed and len(comparison) == len(gabarito):
        print("SUCESSO: validação financeira aprovada!")
    else:
        print("ATENÇÃO: existem divergências para investigar.")


if __name__ == "__main__":
    main()
