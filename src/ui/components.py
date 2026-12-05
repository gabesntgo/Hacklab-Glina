
from pathlib import Path

import streamlit as st


# Caminho absoluto para os arquivos de design
ROOT_DIR = Path(__file__).resolve().parents[2]
LINA_DIR = ROOT_DIR / "design" / "assets" / "Lina"

LINA_IMAGES = {
    "ola": "lina-ola.png",
    "explicando": "lina-explicando.png",
    "pensando": "lina-pensando.png",
    "cofrinho": "lina-cofrinho.png",
    "comemorando": "lina-comemorando.png",
    "comparando": "lina-comparando.png",
    "alerta": "lina-alerta.png",
    "prancheta": "lina-prancheta.png",
    "bracos_cruzados": "lina-bracos-cruzados.png",
    "rosto": "lina-rosto.png",
}


def format_brl(value):
    """Formata valores no padrão monetário brasileiro."""
    value = float(value or 0)

    formatted = f"{abs(value):,.2f}"
    formatted = (
        formatted
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    if value < 0:
        return f"-R$ {formatted}"

    return f"R$ {formatted}"


def show_lina(pose="explicando", width=150):
    """Exibe uma pose da Lina, caso o arquivo exista."""
    filename = LINA_IMAGES.get(pose, LINA_IMAGES["explicando"])
    image_path = LINA_DIR / filename

    if image_path.exists():
        st.image(str(image_path), width=width)
    else:
        st.caption(f"Imagem da Lina não encontrada: {filename}")


def show_header():
    """Cabeçalho principal do Lina Finance."""
    col1, col2 = st.columns([1, 5], vertical_alignment="center")

    with col1:
        show_lina("ola", width=105)

    with col2:
        st.title("Lina Finance")
        st.caption(
            "Seu extrato financeiro, explicado de forma simples."
        )


def show_metric_card(label, value, help_text=None):
    """Exibe uma métrica no padrão do dashboard."""
    st.metric(
        label=label,
        value=value,
        help=help_text
    )


def show_lina_message(text, pose="explicando", sources=None):
    """
    Exibe a Lina centralizada acima da explicação,
    mantendo a mensagem e as fontes abaixo.
    """
    filename = LINA_IMAGES.get(pose, LINA_IMAGES["explicando"])
    image_path = LINA_DIR / filename

    # Lina centralizada na área de explicação
    if image_path.exists():
        col_left, col_center, col_right = st.columns([1, 1, 1])

        with col_center:
            st.image(str(image_path), width=105)
    else:
        st.caption(f"Imagem da Lina não encontrada: {filename}")

    # Texto da explicação
    st.markdown(text)

    if sources is None:
        sources = []

    if isinstance(sources, str):
        source_text = sources

    elif isinstance(sources, list):
        source_text = " | ".join(str(item) for item in sources)

    else:
        source_text = str(sources)

    if source_text:
        st.caption(f"Fonte: {source_text}")
    else:
        st.caption("Fonte: não informada.")


def show_reliability_status(is_valid, message=None):
    """Exibe o estado de validação sem recalcular os valores."""
    if is_valid:
        st.success(
            message or "Os números calculados estão de acordo com o gabarito."
        )
    else:
        st.warning(
            message or "Não foi possível confirmar a correspondência com o gabarito."
        )
