from examples.timeseries_forecast_api.forecast import forecast_linear_trend, forecast_naive_last


def test_linear_trend_extrapolates():
    # y = 2*x for x=0..4 -> next points ~ 10, 12, 14 for horizon 3 at x=5,6,7
    y = [0.0, 2.0, 4.0, 6.0, 8.0]
    fc = forecast_linear_trend(y, horizon=3)
    assert len(fc) == 3
    assert abs(fc[0] - 10.0) < 1e-6


def test_naive_last():
    assert forecast_naive_last([1, 2, 99], horizon=2) == [99.0, 99.0]
