
from pathlib import Path
import pandas as pd

# Caminho raiz do projeto
ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"


def load_movements():
    path = RAW / "movimentos.csv"

    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")

    df = pd.read_csv(path, parse_dates=["data"])

    required = {
        "id", "perfil", "data", "tipo",
        "quantidade", "preco_unitario", "moeda",
        "cambio_aplicado", "tarifa_brl"
    }

    missing = required - set(df.columns)

    if missing:
        raise ValueError(
            f"Colunas ausentes em movimentos.csv: {missing}"
        )

    if df["id"].duplicated().any():
        raise ValueError("Existem IDs duplicados nas movimentações.")

    return df


def load_positions():
    path = RAW / "posicoes.csv"

    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")

    df = pd.read_csv(path, parse_dates=["data"])

    required = {
        "perfil", "data", "tipo_posicao",
        "quantidade_cotas", "preco_cota_usd",
        "cambio_brl_usd", "valor_total_brl"
    }

    missing = required - set(df.columns)

    if missing:
        raise ValueError(
            f"Colunas ausentes em posicoes.csv: {missing}"
        )

    return df
