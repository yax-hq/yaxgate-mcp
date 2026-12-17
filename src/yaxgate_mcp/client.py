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

from yaxgate_mcp.config import Config


# Domain error raised when HTTP requests to yaxgate fail.
class YaxgateError(RuntimeError):
    """Error raised when a request to the Yaxgate API fails."""


# Async HTTP client wrapper around yaxgate endpoints.
class YaxgateClient:
    # Initializes headers and the underlying async httpx client.
    def __init__(self, config: Config) -> None:
        self._config = config
        headers: dict[str, str] = {"Accept": "application/json"}
        if config.yaxgate_api_key:
            headers["Authorization"] = f"Bearer {config.yaxgate_api_key}"

        self._client = httpx.AsyncClient(
            base_url=config.yaxgate_base_url,
            timeout=config.request_timeout,
            headers=headers,
        )

    # Sends a GET request and returns decoded JSON when a response body exists.
    async def get(self, path: str, params: dict[str, object] | None = None) -> object:
        normalized_path = "/" + path.lstrip("/")
        try:
            response = await self._client.get(normalized_path, params=params)
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise YaxgateError(f"yaxgate-request failed ({normalized_path}): {exc}") from exc

        if not response.content:
            return None
        return response.json()

    # Closes the underlying HTTP connection pool cleanly.
    async def close(self) -> None:
        await self._client.aclose()
