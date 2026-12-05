"""S7 part 2, task types (D-253). Usage: python3 probe-s7.py <port> <out.json>

Starts a stand-in A2A server on a2a-sdk (JSON-RPC only, streaming on, the four PD F.3 skills on its card) in a
child process on loopback, then drives it with the SDK's own client over JSON-RPC with streaming:
- converse, intake, plan, explain: one streaming message each, naming the skill in message metadata;
- input-required: a converse task that asks for input, then a second message on the same task.
An httpx hook records each JSON-RPC method and the response content type, to show the stream is server-sent events.
Writes the observed event sequences to <out.json>; analyze-s7.py applies the pass test.
"""
import asyncio
import json
import multiprocessing
import sys
import time
import uuid

import httpx
from google.protobuf import struct_pb2

SKILLS = {
    "converse": "A free request that needs judgment",
    "intake": "Turn a goal or document into proposed items",
    "plan": "Break an item into children or plan a sprint",
    "explain": "Explain a refusal, a gate result or a brief notice",
}


def serve(port: int) -> None:
    import uvicorn
    from starlette.applications import Starlette

    from a2a.helpers.proto_helpers import new_task_from_user_message
    from a2a.server.agent_execution.agent_executor import AgentExecutor
    from a2a.server.request_handlers import DefaultRequestHandler
    from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
    from a2a.server.tasks.inmemory_task_store import InMemoryTaskStore
    from a2a.server.tasks.task_updater import TaskUpdater
    from a2a.types import AgentCapabilities, AgentCard, AgentInterface, AgentSkill, Part

    class StandIn(AgentExecutor):
        async def execute(self, context, event_queue) -> None:
            updater = TaskUpdater(event_queue, context.task_id, context.context_id)
            msg = context.message
            if context.current_task is None:
                await event_queue.enqueue_event(new_task_from_user_message(msg))
            meta = dict(msg.metadata.items()) if msg.metadata else {}
            skill = meta.get("skill") or "converse"
            await updater.start_work()
            if meta.get("ask") and context.current_task is None:
                await updater.requires_input(updater.new_agent_message([Part(text=f"{skill}: which item?")]))
                return
            await updater.add_artifact(parts=[Part(text=f"{skill} result")], name=skill)
            await updater.complete()

        async def cancel(self, context, event_queue) -> None:
            await TaskUpdater(event_queue, context.task_id, context.context_id).cancel()

    url = f"http://127.0.0.1:{port}"
    card = AgentCard(
        name="taf-s7-stand-in", description="S7 stand-in main agent", version="0.0.1",
        supported_interfaces=[AgentInterface(url=url, protocol_binding="JSONRPC", protocol_version="1.0")],
        capabilities=AgentCapabilities(streaming=True, push_notifications=False),
        default_input_modes=["text"], default_output_modes=["text"],
        skills=[AgentSkill(id=k, name=k, description=v, tags=["taf"]) for k, v in SKILLS.items()],
    )
    handler = DefaultRequestHandler(agent_executor=StandIn(), task_store=InMemoryTaskStore(), agent_card=card)
    app = Starlette(routes=[*create_jsonrpc_routes(request_handler=handler, rpc_url="/"),
                            *create_agent_card_routes(agent_card=card)])
    uvicorn.run(app, host="127.0.0.1", port=port, log_level="warning")


def state_name(state: int) -> str:
    from a2a.types import TaskState
    return TaskState.Name(state).removeprefix("TASK_STATE_").lower().replace("_", "-")


def event_row(ev) -> dict:
    kind = next((f for f in ("task", "message", "status_update", "artifact_update") if ev.HasField(f)), "?")
    if kind == "task":
        return {"kind": "task", "state": state_name(ev.task.status.state), "task_id": ev.task.id}
    if kind == "status_update":
        return {"kind": "status", "state": state_name(ev.status_update.status.state), "task_id": ev.status_update.task_id}
    if kind == "artifact_update":
        return {"kind": "artifact", "name": ev.artifact_update.artifact.name, "task_id": ev.artifact_update.task_id}
    return {"kind": kind}


async def drive(port: int) -> dict:
    from a2a.client import ClientConfig, create_client
    from a2a.types import GetTaskRequest, Message, Part, Role, SendMessageRequest

    wire: list[dict] = []

    async def on_request(req: httpx.Request) -> None:
        if req.method == "POST":
            wire.append({"method": json.loads(req.content or b"{}").get("method")})

    async def on_response(resp: httpx.Response) -> None:
        if resp.request.method == "POST" and wire:
            wire[-1]["content_type"] = resp.headers.get("content-type", "")

    http = httpx.AsyncClient(event_hooks={"request": [on_request], "response": [on_response]}, timeout=30)
    client = await create_client(f"http://127.0.0.1:{port}", ClientConfig(streaming=True, httpx_client=http,
                                                                          supported_protocol_bindings=["JSONRPC"]))

    def message(skill: str, ask: bool = False, task_id: str = "", context_id: str = "") -> SendMessageRequest:
        meta = struct_pb2.Struct()
        meta.update({"skill": skill, **({"ask": True} if ask else {})})
        return SendMessageRequest(message=Message(
            message_id=str(uuid.uuid4()), role=Role.ROLE_USER, parts=[Part(text=f"{skill} request")],
            metadata=meta, task_id=task_id, context_id=context_id))

    async def run(req: SendMessageRequest) -> list[dict]:
        return [event_row(ev) for ev in [e async for e in client.send_message(req)]]

    out: dict = {"types": {}, "input_required": {}}
    for skill in SKILLS:
        events = await run(message(skill))
        task_id = next((e["task_id"] for e in events if e.get("task_id")), "")
        final = await client.get_task(GetTaskRequest(id=task_id))
        out["types"][skill] = {"events": events, "get_task_state": state_name(final.status.state)}
    first = await run(message("converse", ask=True))
    task_id = next((e["task_id"] for e in first if e.get("task_id")), "")
    mid = await client.get_task(GetTaskRequest(id=task_id))
    second = await run(message("converse", task_id=task_id, context_id=mid.context_id))
    final = await client.get_task(GetTaskRequest(id=task_id))
    out["input_required"] = {"first": first, "second": second, "task_id_same": all(
        e.get("task_id", task_id) == task_id for e in second), "get_task_state": state_name(final.status.state)}
    out["wire"] = wire
    card = (await http.get(f"http://127.0.0.1:{port}/.well-known/agent-card.json")).json()
    out["card"] = {"skills": [s["id"] for s in card.get("skills", [])],
                   "bindings": [i.get("protocolBinding") for i in card.get("supportedInterfaces", [])],
                   "streaming": card.get("capabilities", {}).get("streaming")}
    await client.close()
    await http.aclose()
    return out


def main() -> int:
    port, out_path = int(sys.argv[1]), sys.argv[2]
    server = multiprocessing.Process(target=serve, args=(port,), daemon=True)
    server.start()
    for _ in range(50):
        try:
            httpx.get(f"http://127.0.0.1:{port}/.well-known/agent-card.json", timeout=1)
            break
        except httpx.HTTPError:
            time.sleep(0.2)
    try:
        result = asyncio.run(drive(port))
    finally:
        server.terminate()
    from importlib.metadata import version
    result["versions"] = {p: version(p) for p in ("a2a-sdk", "httpx", "starlette", "uvicorn")}
    with open(out_path, "w") as f:
        json.dump(result, f, indent=1)
    print(json.dumps(result)[:400])
    return 0


if __name__ == "__main__":
    sys.exit(main())
