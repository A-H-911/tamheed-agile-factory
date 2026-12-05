"""S8 contract suite (D-253). Usage: python3 contract-s8.py <url> <out.json>

Runs the same 7 tool contract tests twice against one MCP endpoint over HTTP: with the SDK client pinned to
2026-07-28, and in legacy mode (initialize handshake, 2025-11-25). Also opens one client in auto mode and records
the version it lands on. Writes outcomes and payloads to <out.json>; analyze-s8.py applies the pass test.
"""
import json
import sys

import anyio

from mcp import Client

FORMS = {"modern": "2026-07-28", "legacy": "legacy"}


def dump(x):
    """Plain JSON form of a pydantic object or list of them."""
    if isinstance(x, list):
        return [dump(i) for i in x]
    return x.model_dump(mode="json", exclude_none=True) if hasattr(x, "model_dump") else x


async def call(client: Client, name: str, args: dict) -> dict:
    try:
        r = await client.call_tool(name, args)
    except Exception as e:  # a protocol error counts as an error outcome
        return {"raised": type(e).__name__, "message": str(e)[:200]}
    return {"is_error": bool(r.is_error), "structured": r.structured_content,
            "text": [c.text for c in r.content if getattr(c, "type", "") == "text"]}


def is_err(o: dict) -> bool:
    return "raised" in o or o.get("is_error") is True


async def suite(url: str, mode: str) -> dict:
    async with Client(url, mode=mode) as client:
        tools = sorted((dump(t) for t in (await client.list_tools()).tools), key=lambda t: t["name"])
        listing = [{k: t.get(k) for k in ("name", "inputSchema", "input_schema", "outputSchema", "output_schema")
                    if t.get(k) is not None} for t in tools]
        res = {
            "read": await call(client, "item_get", {"item_id": "I-1"}),
            "write": await call(client, "item_update", {"item_id": "I-1", "title": "New", "revision": 3}),
            "stale_write": await call(client, "item_update", {"item_id": "I-1", "title": "New", "revision": 2}),
            "no_args": await call(client, "server_status", {}),
            "unknown_tool": await call(client, "no_such_tool", {}),
            "missing_arg": await call(client, "item_update", {"item_id": "I-1"}),
        }
        tests = {
            "list": [t["name"] for t in listing] == ["item_get", "item_update", "server_status"]
            and all(len(t) == 3 for t in listing),
            "read": not is_err(res["read"]) and res["read"]["structured"] == {"id": "I-1", "title": "First item", "revision": 3},
            "write": not is_err(res["write"]) and res["write"]["structured"] == {"id": "I-1", "title": "New", "revision": 4},
            "stale_write": res["stale_write"].get("is_error") is True and any("stale revision" in t for t in res["stale_write"]["text"]),
            "no_args": not is_err(res["no_args"]) and res["no_args"]["structured"] == {"epoch": 1, "version": "0.0.1"},
            "unknown_tool": is_err(res["unknown_tool"]),
            "missing_arg": is_err(res["missing_arg"]),
        }
        return {"protocol_version": client.protocol_version, "listing": listing, "results": res, "tests": tests}


async def main(url: str, out: str) -> None:
    report = {form: await suite(url, mode) for form, mode in FORMS.items()}
    async with Client(url) as auto:
        report["auto_protocol_version"] = auto.protocol_version
    from importlib.metadata import version
    report["versions"] = {p: version(p) for p in ("mcp", "mcp-types", "uvicorn", "starlette")}
    with open(out, "w") as f:
        json.dump(report, f, indent=1, default=str)
    print(json.dumps({f: report[f]["tests"] for f in FORMS}), report["auto_protocol_version"])


if __name__ == "__main__":
    anyio.run(main, sys.argv[1], sys.argv[2])
