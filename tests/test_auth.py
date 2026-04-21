import pytest
from fastapi import HTTPException
from quant_mcp.auth import verify_api_key
from quant_mcp.config import get_settings

@pytest.mark.asyncio
async def test_verify_api_key_valid(monkeypatch):
    monkeypatch.setenv("QUANT_MCP_API_KEY", "test_key")
    settings = get_settings()
    result = await verify_api_key(settings.quant_mcp_api_key)
    assert result == settings.quant_mcp_api_key

@pytest.mark.asyncio
async def test_verify_api_key_invalid(monkeypatch):
    monkeypatch.setenv("QUANT_MCP_API_KEY", "test_key")
    with pytest.raises(HTTPException) as excinfo:
        await verify_api_key("wrong_key")
    assert excinfo.value.status_code == 403
