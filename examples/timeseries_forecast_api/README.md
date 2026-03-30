# Example: Time series forecasting API

A small **FastAPI** service that returns forward forecasts from a list of historical values.

## Patterns illustrated

- **Stateless API** — JSON in, JSON out (easy to compose with agents or batch jobs)
- **Pluggable methods** — `linear_trend` (OLS on time index) vs `naive_last` baseline
- **Validation** — Pydantic request/response models

## Run

```bash
python3 -m uvicorn examples.timeseries_forecast_api.app:app --host 127.0.0.1 --port 8000
```

Or:

```bash
python3 -m examples.timeseries_forecast_api.run
```

## Try it

```bash
curl -s -X POST http://127.0.0.1:8000/forecast \
  -H 'Content-Type: application/json' \
  -d '{"values":[10,11,12,13,14],"horizon":3,"method":"linear_trend"}'
```

## Notes

- For production forecasting, swap `forecast.py` for your model (Prophet, ARIMA, sklearn, etc.) and keep the same API contract.
