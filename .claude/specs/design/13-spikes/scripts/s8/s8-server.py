"""S8 stand-in MCP server (D-253). Usage: python3 s8-server.py <port> <wire-log.jsonl>

One streamable HTTP endpoint (/mcp) on loopback, built with the Python MCP SDK, with three tools shaped like the
product's: a read tool with structured output, a write tool that names the revision it read, and a tool with no
arguments. A thin ASGI wrapper logs each HTTP request and response to <wire-log.jsonl>: the MCP-Protocol-Version
and Mcp-Session-Id headers, the JSON-RPC method and the request _meta. R1 spikes (S14, S23) reuse this server as
the stub that logs headers, _meta and calls.
"""
import json
import sys
import time

import uvicorn
from pydantic import BaseModel, Field

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

CURRENT_REVISION = 3
ITEMS = {"I-1": "First item"}

mcp = MCPServer("taf-s8-stand-in", version="0.0.1")


class Item(BaseModel):
    id: str
    title: str
    revision: int = Field(description="The revision a write must name.")


class Status(BaseModel):
    epoch: int
    version: str


@mcp.tool()
def item_get(item_id: str) -> Item:
    """Read one item with its revision."""
    if item_id not in ITEMS:
        raise ToolError(f"no item {item_id}")
    return Item(id=item_id, title=ITEMS[item_id], revision=CURRENT_REVISION)


@mcp.tool()
def item_update(item_id: str, title: str, revision: int) -> Item:
    """Change an item's title. The write names the revision it read; a changed item refuses the write."""
    if item_id not in ITEMS:
        raise ToolError(f"no item {item_id}")
    if revision != CURRENT_REVISION:
        raise ToolError(f"stale revision: read {revision}, current {CURRENT_REVISION}; read the item again")
    # shortcut: the stand-in does not store the write, so both protocol forms see the same item.
    return Item(id=item_id, title=title, revision=CURRENT_REVISION + 1)


@mcp.tool()
def server_status() -> Status:
    """The server epoch and version. Takes no arguments."""
    return Status(epoch=1, version="0.0.1")


def wire_logger(app, path: str):
    async def wrapped(scope, receive, send):
        if scope["type"] != "http":
            return await app(scope, receive, send)
        headers = {k.decode().lower(): v.decode() for k, v in scope["headers"]}
        body = b""
        chunks = []

        async def recv():
            nonlocal body
            msg = await receive()
            if msg["type"] == "http.request":
                body += msg.get("body", b"")
            chunks.append(msg)
            return msg

        row = {"t": time.time(), "http": scope["method"], "path": scope["path"],
               "req_protocol_version": headers.get("mcp-protocol-version"),
               "req_session_id": bool(headers.get("mcp-session-id"))}

        async def snd(msg):
            if msg["type"] == "http.response.start":
                rh = {k.decode().lower(): v.decode() for k, v in msg["headers"]}
                row.update(status=msg["status"], resp_session_id=bool(rh.get("mcp-session-id")),
                           resp_content_type=rh.get("content-type"))
                try:
                    payload = json.loads(body) if body else {}
                except ValueError:
                    payload = {}
                if isinstance(payload, dict):
                    row.update(method=payload.get("method"), meta=(payload.get("params") or {}).get("_meta"),
                               body_protocol_version=(payload.get("params") or {}).get("protocolVersion"))
                with open(path, "a") as f:
                    f.write(json.dumps(row) + "\n")
            await send(msg)

        return await app(scope, recv, snd)

    return wrapped


if __name__ == "__main__":
    port, log_path = int(sys.argv[1]), sys.argv[2]
    app = mcp.streamable_http_app()
    uvicorn.run(wire_logger(app, log_path), host="127.0.0.1", port=port, log_level="warning",
                lifespan="on")
