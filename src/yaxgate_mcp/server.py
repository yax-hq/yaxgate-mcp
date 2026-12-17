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

import asyncio
import logging
import sys

from fastmcp import FastMCP

from yaxgate_mcp.client import YaxgateClient
from yaxgate_mcp.config import load_config
from yaxgate_mcp.tools.health import register_health_tools


# Routes all logs to stderr so stdout remains reserved for MCP protocol traffic.
def configure_stderr_logging(level_name: str) -> None:
    level = getattr(logging, level_name, logging.INFO)
    handler = logging.StreamHandler(sys.stderr)
    handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s"))

    root = logging.getLogger()
    root.handlers.clear()
    root.setLevel(level)
    root.addHandler(handler)


# Wires configuration, HTTP client, and modular tool sets into a FastMCP instance.
def create_server() -> tuple[FastMCP, YaxgateClient]:
    config = load_config()
    configure_stderr_logging(config.log_level)

    mcp = FastMCP("yaxgate-mcp")
    client = YaxgateClient(config)
    register_health_tools(mcp, client)
    return mcp, client


# Runs the server event loop and ensures the HTTP client closes on shutdown.
async def _run() -> None:
    mcp, client = create_server()
    try:
        await mcp.run_async()
    finally:
        await client.close()


# Entry point exposed via pyproject.toml scripts.
def main() -> None:
    asyncio.run(_run())


if __name__ == "__main__":
    main()
