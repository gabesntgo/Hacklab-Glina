import pandas as pd
from src.finance.calculations import decompose_market_result, movement_totals

def test_decomposition_equals_position_change():
    r = decompose_market_result(10, 100, 110, 5, 6)
    assert abs(r["resultado_mercado_brl"] - (10*110*6 - 10*100*5)) < 1e-9

def test_movement_totals():
    df = pd.DataFrame([
      {"tipo":"aporte","quantidade":1,"preco_unitario":100,"cambio_aplicado":5,"tarifa_brl":0},
      {"tipo":"resgate","quantidade":1,"preco_unitario":20,"cambio_aplicado":5,"tarifa_brl":0},
      {"tipo":"taxa","quantidade":0.01,"preco_unitario":100,"cambio_aplicado":5,"tarifa_brl":5}
    ])
    r = movement_totals(df)
    assert r["aportes_brl"] == 500 and r["resgates_brl"] == 100 and r["taxas_brl"] == 5
