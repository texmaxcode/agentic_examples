"""FastAPI app: POST /forecast — time series forecast."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException

from examples.timeseries_forecast_api.forecast import forecast_linear_trend, forecast_naive_last
from examples.timeseries_forecast_api.schemas import ForecastRequest, ForecastResponse

app = FastAPI(
    title="Time Series Forecast API",
    description="Minimal forecasting API for demos (linear trend or naive baseline).",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/forecast", response_model=ForecastResponse)
def post_forecast(body: ForecastRequest) -> ForecastResponse:
    try:
        if body.method == "linear_trend":
            fc = forecast_linear_trend(body.values, body.horizon)
        else:
            fc = forecast_naive_last(body.values, body.horizon)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
    return ForecastResponse(forecast=fc, method=body.method)
