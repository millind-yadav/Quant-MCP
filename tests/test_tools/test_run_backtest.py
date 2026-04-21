import pytest
from quant_mcp.tools.run_backtest import run_backtest
from quant_mcp.models.backtest import BacktestRequest

@pytest.mark.asyncio
async def test_run_backtest_placeholder():
    request = BacktestRequest(strategy_name="MovingAverage", symbols=["AAPL"])
    result = await run_backtest(request)
    assert result.total_return == 0.0
