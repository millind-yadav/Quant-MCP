from quant_mcp.models.prices import PriceRequest, PriceResponse

async def get_prices(request: PriceRequest) -> PriceResponse:
    """
    Fetch historical prices. Currently a placeholder.
    """
    return PriceResponse(symbol=request.symbol, prices=[])
