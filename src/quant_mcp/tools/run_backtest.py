from quant_mcp.models.backtest import BacktestRequest, BacktestResult

async def run_backtest(request: BacktestRequest) -> BacktestResult:
    """
    Run a strategy backtest. Placeholder.
    """
    return BacktestResult(
        total_return=0.0,
        sharpe_ratio=0.0,
        max_drawdown=0.0,
        metrics={}
    )
