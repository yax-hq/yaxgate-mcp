# yaxgate-mcp

Lightweight Python/FastMCP starter template for building modular MCP servers around `yaxgate` and YAX-HQ services.

## Architecture

- `src/yaxgate_mcp/config.py` — Environment-based configuration (`YAXGATE_BASE_URL`, `YAXGATE_API_KEY`, `YAXGATE_TIMEOUT`, `LOG_LEVEL`).
- `src/yaxgate_mcp/client.py` — Async `httpx` HTTP client wrapper and error handling for `yaxgate`.
- `src/yaxgate_mcp/tools/` — Modular MCP tool definitions (starting with `health.py`).
- `src/yaxgate_mcp/server.py` — `FastMCP` server lifecycle, tool registration, and entry point.
- `tests/` — Unit tests using `pytest` and `anyio`.

### Protocol & Logging Rules

- `stdout` is reserved strictly for MCP JSON-RPC traffic.
- All application logs are routed to `stderr`.

## Quickstart

### 1. Install dependencies

```bash
uv sync

```

### 2. Configure environment

Create a `.env` file (or pass environment variables directly to your MCP client):

```env
YAXGATE_BASE_URL=http://localhost:3000
YAXGATE_API_KEY=
YAXGATE_TIMEOUT=10.0
LOG_LEVEL=INFO

```

### 3. Run the server

```bash
uv run yaxgate-mcp

```

### 4. Run tests

```bash
uv run pytest

```

## Extending with New Tools

1. Add a new module under `src/yaxgate_mcp/tools/` (for example, `services.py`) with a `register_*_tools(mcp, client)` function.
2. Keep request/HTTP details inside `YaxgateClient` (`client.py`) and keep tool functions focused on inputs, outputs, and domain calls.
3. Register the new tool module in `create_server()` inside `src/yaxgate_mcp/server.py`.
4. Add corresponding tests under `tests/`.
