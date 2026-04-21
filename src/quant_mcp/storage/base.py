from abc import ABC, abstractmethod
from typing import List
from datetime import date
from quant_mcp.models.prices import PricePoint
from quant_mcp.models.schema import SchemaResponse

class FeatureStore(ABC):
    @abstractmethod
    async def get_prices(self, symbol: str, start_date: date, end_date: date) -> List[PricePoint]:
        """Fetch historical prices for a symbol."""
        pass

    @abstractmethod
    async def list_symbols(self) -> List[str]:
        """List all available symbols in the store."""
        pass

    @abstractmethod
    async def get_schema(self) -> SchemaResponse:
        """Get the schema of all tables available."""
        pass
