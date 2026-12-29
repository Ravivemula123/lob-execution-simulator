import pytest

from app.analytics.metrics import average_fill_price, slippage_bps


def test_average_fill_price():
    fills = [(100.0, 10), (102.0, 30)]
    assert average_fill_price(fills) == pytest.approx(101.5)


def test_slippage_bps_buy_and_sell():
    assert slippage_bps(100.1, 100.0, "buy") == pytest.approx(10.0)
    assert slippage_bps(99.9, 100.0, "sell") == pytest.approx(10.0)


def test_metrics_invalid_inputs():
    with pytest.raises(ValueError):
        average_fill_price([])
    with pytest.raises(ValueError):
        slippage_bps(100.0, 100.0, "hold")
