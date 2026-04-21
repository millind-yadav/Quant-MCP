import pytest
from quant_mcp.tools.get_prices import get_prices
from quant_mcp.models.prices import PriceRequest
from datetime import date

@pytest.mark.asyncio
async def test_get_prices_placeholder():
    request = PriceRequest(symbol="AAPL", start_date=date(2023, 1, 1), end_date=date(2023, 1, 31))
    result = await get_prices(request)
    assert result.symbol == "AAPL"
    assert isinstance(result.prices, list)
