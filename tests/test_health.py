# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 yaxarax
#
# This file is part of yaxgate-mcp.
#
# yaxgate-mcp is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# yaxgate-mcp is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with yaxgate-mcp. If not, see <https://www.gnu.org/licenses/>.

import httpx
import pytest
from fastmcp import FastMCP

from yaxgate_mcp.client import YaxgateClient, YaxgateError
from yaxgate_mcp.config import Config
from yaxgate_mcp.tools.health import register_health_tools


# Verifies auth headers, endpoint path, and tool invocation against a mocked gate.
@pytest.mark.anyio
async def test_client_and_health_tool_success() -> None:
    # Simulates a healthy yaxgate response and checks outgoing request details.
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.path == "/health"
        assert request.headers.get("Authorization") == "Bearer test-token"
        return httpx.Response(200, json={"ok": True, "service": "yaxgate"})

    config = Config(
        yaxgate_base_url="http://yaxgate.local",
        yaxgate_api_key="test-token",
    )
    client = YaxgateClient(config)
    await client._client.aclose()
    client._client = httpx.AsyncClient(
        base_url=config.yaxgate_base_url,
        headers={"Accept": "application/json", "Authorization": "Bearer test-token"},
        transport=httpx.MockTransport(handler),
    )

    mcp = FastMCP("test-yaxgate-mcp")
    register_health_tools(mcp, client)

    try:
        tool = await mcp.get_tool("yaxgate_health")
        assert tool is not None

        result = await mcp.call_tool("yaxgate_health", {})
        payload = (
            result.structured_content
            if hasattr(result, "structured_content") and result.structured_content
            else result
        )
        assert payload == {"status": "ok", "yaxgate": {"ok": True, "service": "yaxgate"}}
    finally:
        await client.close()


# Ensures HTTP error responses are wrapped into YaxgateError.
@pytest.mark.anyio
async def test_client_raises_yaxgate_error_on_http_error() -> None:
    # Simulates a 503 service unavailable response from yaxgate.
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(503, json={"error": "unavailable"})

    config = Config(yaxgate_base_url="http://yaxgate.local")
    client = YaxgateClient(config)
    await client._client.aclose()
    client._client = httpx.AsyncClient(
        base_url=config.yaxgate_base_url,
        headers={"Accept": "application/json"},
        transport=httpx.MockTransport(handler),
    )

    try:
        with pytest.raises(YaxgateError):
            await client.get("/health")
    finally:
        await client.close()
