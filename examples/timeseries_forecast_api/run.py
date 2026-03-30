"""Run API: uvicorn examples.timeseries_forecast_api.app:app --reload"""

from __future__ import annotations

import uvicorn


def main() -> None:
    uvicorn.run(
        "examples.timeseries_forecast_api.app:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
    )


if __name__ == "__main__":
    main()
