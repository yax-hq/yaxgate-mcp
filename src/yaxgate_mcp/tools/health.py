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

from fastmcp import FastMCP

from yaxgate_mcp.client import YaxgateClient


# Registers health-check tools against the shared yaxgate HTTP client.
def register_health_tools(mcp: FastMCP, client: YaxgateClient) -> None:
    # Exposes a lightweight readiness/status check for the configured gate.
    @mcp.tool()
    async def yaxgate_health() -> dict[str, object]:
        """Checks availability of the configured yaxgate instance."""
        data = await client.get("/health")
        return {"status": "ok", "yaxgate": data}