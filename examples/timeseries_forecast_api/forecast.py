"""Simple forecasting helpers (no external ML service required)."""

from __future__ import annotations

import numpy as np


def forecast_linear_trend(values: list[float], horizon: int) -> list[float]:
    """Extrapolate using ordinary least squares on time index (0..n-1)."""
    if horizon < 1:
        raise ValueError("horizon must be at least 1")
    if len(values) < 2:
        raise ValueError("need at least 2 points for linear trend")

    y = np.asarray(values, dtype=float)
    x = np.arange(len(y), dtype=float)
    # y = a + b*x
    x_mean = x.mean()
    y_mean = y.mean()
    b = np.sum((x - x_mean) * (y - y_mean)) / np.sum((x - x_mean) ** 2)
    a = y_mean - b * x_mean

    out: list[float] = []
    for h in range(1, horizon + 1):
        x_new = float(len(y) - 1 + h)
        out.append(float(a + b * x_new))
    return out


def forecast_naive_last(values: list[float], horizon: int) -> list[float]:
    """Repeat the last observed value (baseline)."""
    if horizon < 1:
        raise ValueError("horizon must be at least 1")
    if not values:
        raise ValueError("values must be non-empty")
    last = float(values[-1])
    return [last] * horizon
