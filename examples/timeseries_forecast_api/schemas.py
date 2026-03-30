from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class ForecastRequest(BaseModel):
    values: list[float] = Field(..., description="Historical series, oldest first.")
    horizon: int = Field(5, ge=1, le=365)
    method: Literal["linear_trend", "naive_last"] = "linear_trend"


class ForecastResponse(BaseModel):
    forecast: list[float]
    method: str
