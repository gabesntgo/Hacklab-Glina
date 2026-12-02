# Arquitetura
Fluxo: CSVs → `src/data/loader.py` → serviços → módulos financeiros → narrativa → interface Streamlit.
A interface não deve calcular valores financeiros. Os cálculos ficam em `src/finance/` e devem ser testados independentemente.
