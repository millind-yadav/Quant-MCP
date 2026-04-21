from pydantic import BaseModel, Field
from typing import Any, Dict

class BacktestRequest(BaseModel):
    strategy_name: str = Field(..., description="Name of the strategy to backtest")
    symbols: list[str] = Field(..., description="List of symbols to trade")
    initial_capital: float = Field(10000.0, description="Initial capital for backtest")

class BacktestResult(BaseModel):
    total_return: float
    sharpe_ratio: float
    max_drawdown: float
    metrics: Dict[str, Any]
