def simple_period_return(start_value, end_value):
    """Use somente em períodos sem aportes ou resgates."""
    if start_value == 0:
        raise ValueError("Saldo inicial não pode ser zero.")
    return end_value / start_value - 1
