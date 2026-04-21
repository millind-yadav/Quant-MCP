from pydantic import BaseModel, Field
from datetime import date
from typing import List

class PriceRequest(BaseModel):
    symbol: str = Field(..., description="Ticker symbol, e.g., AAPL")
    start_date: date = Field(..., description="Start date for price data")
    end_date: date = Field(..., description="End date for price data")

class PricePoint(BaseModel):
    date: date
    open: float
    high: float
    low: float
    close: float
    volume: int

class PriceResponse(BaseModel):
    symbol: str
    prices: List[PricePoint]
