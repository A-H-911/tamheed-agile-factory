"""S7 SUT patch (D-253). Usage: python3 patch-sut.py <generated sut_agent.py> [--validate-input-modes]

The A2A TCK generates its own a2a-python SUT. S7 changes only its agent card, as the fixed pass test says:
JSON-RPC is the one declared interface, and the four PD F.3 task types are added as skills. It also binds the
HTTP server to loopback. Each replacement must match exactly once, so a changed generator fails loudly.
"""
import sys
from pathlib import Path

SKILLS = """        skills=[
            AgentSkill(
                id='tck',
                name='TCK Conformance',
                description='Handles TCK conformance test messages',
                tags=['tck'],
            ),
            AgentSkill(id='converse', name='converse', description='A free request that needs judgment', tags=['taf']),
            AgentSkill(id='intake', name='intake', description='Turn a goal or document into proposed items', tags=['taf']),
            AgentSkill(id='plan', name='plan', description='Break an item into children or plan a sprint', tags=['taf']),
            AgentSkill(id='explain', name='explain', description='Explain a refusal, a gate result or a brief notice', tags=['taf']),
        ],"""

REPLACEMENTS = [
    (  # declare JSON-RPC only
        """            AgentInterface(
                url=f'http://{host}{REST_URL}',
                protocol_binding='HTTP+JSON',
                protocol_version='1.0',
            ),
            AgentInterface(
                url=f'{host.rsplit(":", 1)[0]}:{grpc_port}',
                protocol_binding='GRPC',
                protocol_version='1.0',
            ),
""",
        "",
    ),
    (
        """        skills=[
            AgentSkill(
                id='tck',
                name='TCK Conformance',
                description='Handles TCK conformance test messages',
                tags=['tck'],
            ),
        ],""",
        SKILLS,
    ),
    ("main_app, host='0.0.0.0', port=http_port", "main_app, host='127.0.0.1', port=http_port"),
    ("grpc_server.add_insecure_port(f'[::]:{grpc_port}')", "grpc_server.add_insecure_port(f'127.0.0.1:{grpc_port}')"),
]


def patch(text: str) -> str:
    for old, new in REPLACEMENTS:
        count = text.count(old)
        if count != 1:
            raise SystemExit(f"patch-sut: expected one match, found {count}: {old.strip()[:60]!r}")
        text = text.replace(old, new)
    return text


# Run 2 only: the SDK's own option (default off) that rejects parts whose media type the card does not accept.
VALIDATE = (
    "        agent_card=agent_card,\n    )\n\n    # JSON-RPC",
    "        agent_card=agent_card,\n        validate_input_modes=True,\n    )\n\n    # JSON-RPC",
)

if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--validate-input-modes" in sys.argv:
        REPLACEMENTS.append(VALIDATE)
    target.write_text(patch(target.read_text()))
    print(f"patched {target.name}")
