from quant_mcp.models.features import FeatureComputeRequest, FeatureResponse

async def compute_feature(request: FeatureComputeRequest) -> FeatureResponse:
    """
    Compute a financial feature. Currently a placeholder.
    """
    return FeatureResponse(
        symbol=request.symbol,
        feature_name=request.feature_name,
        data=[]
    )
