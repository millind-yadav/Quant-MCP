import pytest
from quant_mcp.storage.sqlite_store import SQLiteFeatureStore
from datetime import date

@pytest.mark.asyncio
async def test_sqlite_store_get_prices():
    store = SQLiteFeatureStore(":memory:")
    prices = await store.get_prices("AAPL", date(2023, 1, 1), date(2023, 1, 31))
    assert prices == []
