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

import os
from dataclasses import dataclass


# Immutable runtime configuration for the yaxgate MCP server.
@dataclass(frozen=True)
class Config:
    yaxgate_base_url: str = "http://localhost:3000"
    yaxgate_api_key: str | None = None
    request_timeout: float = 10.0
    log_level: str = "INFO"


# Loads and normalizes configuration values from environment variables.
def load_config() -> Config:
    raw_key = os.getenv("YAXGATE_API_KEY", "").strip()
    return Config(
        yaxgate_base_url=os.getenv("YAXGATE_BASE_URL", "http://localhost:3000").rstrip("/"),
        yaxgate_api_key=raw_key or None,
        request_timeout=float(os.getenv("YAXGATE_TIMEOUT", "10.0")),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
    )

