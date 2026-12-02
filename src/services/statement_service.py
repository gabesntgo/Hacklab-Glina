from src.data.loader import load_movements, load_positions

def get_investor_month_data(investor_id, year_month):
    movements, positions = load_movements(), load_positions()
    m = movements[(movements.perfil == investor_id) & (movements.data.dt.strftime("%Y-%m") == year_month)]
    p = positions[(positions.perfil == investor_id) & (positions.data.dt.strftime("%Y-%m") == year_month)]
    return m, p
