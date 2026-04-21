import pytest
from quant_mcp.tools.compute_feature import compute_feature
from quant_mcp.models.features import FeatureComputeRequest

@pytest.mark.asyncio
async def test_compute_feature_placeholder():
    request = FeatureComputeRequest(symbol="AAPL", feature_name="SMA_50")
    result = await compute_feature(request)
    assert result.symbol == "AAPL"
    assert result.feature_name == "SMA_50"
