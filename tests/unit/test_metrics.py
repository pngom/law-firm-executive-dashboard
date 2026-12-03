from law_firm_dashboard.data import load_demo_data
from law_firm_dashboard.metrics import executive_metrics, money


def test_metrics_are_positive():
    finance, matters = load_demo_data()
    result = executive_metrics(finance, matters)
    assert result["collections"] > 0 and 0 < result["realization"] < 1 and result["active_matters"] > 0


def test_money_format():
    assert money(1_250_000) == "$1.2M"
