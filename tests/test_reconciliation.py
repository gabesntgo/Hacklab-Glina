from src.finance.reconciliation import reconcile_month

def test_reconciliation_passes():
    assert reconcile_month(1000, 200, 50, 30, 1180)["reconciliado"]

def test_reconciliation_fails():
    assert not reconcile_month(1000, 200, 50, 30, 1200)["reconciliado"]

