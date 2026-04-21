import pytest
from quant_mcp.tools.describe_schema import describe_schema

@pytest.mark.asyncio
async def test_describe_schema_placeholder():
    result = await describe_schema()
    assert isinstance(result.tables, list)
