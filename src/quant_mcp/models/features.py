from pydantic import BaseModel, Field
from typing import List, Any

class FeatureComputeRequest(BaseModel):
    symbol: str = Field(..., description="Ticker symbol")
    feature_name: str = Field(..., description="Name of the feature, e.g., 'SMA_50'")
    params: dict[str, Any] = Field(default_factory=dict)

class FeatureDefinition(BaseModel):
    name: str
    description: str

class FeatureResponse(BaseModel):
    symbol: str
    feature_name: str
    data: List[float]  # Simplified data array for boilerplate
