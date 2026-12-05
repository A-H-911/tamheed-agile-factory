# LangGraph and LangChain for Tamheed Agile Factory: deep comparison

Date: 2026-12-02. Status: research input for the operator (D-27). Not a decision.
Method: GitHub API, PyPI and npm registries, package contents (wheels and tarballs read locally), official docs and pricing pages.
Numbers in brackets point to the sources list. "Unverified" means no primary source confirmed the claim.
This report extends the earlier report [47]. Facts on Mastra and Google ADK come from [47] unless a new source is given.

## Summary

1. LangGraph is two different things. The library is MIT. The server ("Agent Server", ex "LangGraph Platform") is not open source.
2. The PyPI `langgraph-api` wheel is under Elastic License 2.0 [9]. Its production mode needs a LangSmith license key, Postgres and Redis [11][12].
3. Self-hosting the Agent Server needs the Enterprise plan or a "LangSmith license" [11][13]. The free "Self-Hosted Lite" tier is not in current docs [14].
4. So we must not put the Agent Server in a public GHCR image (D-20). It also breaks D-25 (SQLite per project), because it wants Postgres.
5. The useful A2A endpoint (v1.0 plus v0.3 method names) and the `/mcp` endpoint exist only inside the Agent Server [30][31].
6. The MIT library has no A2A server and no MCP server. We would write both with the official SDKs. That is the "thin own core" path.
7. The library is strong where Tamheed Agile Factory is hard: durable interrupts that wait indefinitely, approve/edit/reject middleware, time travel [25][27][28].
8. Python has a SQLite checkpointer and a SQLite long-term store [23]. The docs call `SqliteSaver` "for development" [22]. We must test it.
9. LangChain v1 `create_agent` is built on LangGraph [8]. Use it for each sub-agent. Use LangGraph for the main agent's control flow.
10. The JS edition lags. It has no SQLite store [24], it uses a native SQLite addon, and the new MCP layer is "Python today, TypeScript soon" [32].
11. Stability: semver, 1.x stays supported 12 months after 2.0 [7]. But satellite packages churn: MCP adapters and supervisor repos are archived [20][33].
12. OpenTelemetry works without LangSmith as a backend: `LANGSMITH_TRACING_MODE=otel` [37], or Apache-2.0 OpenInference or OpenLLMetry [38][39].
13. New fact against Mastra: its EE code ships inside `@mastra/core` with a no-redistribution license (D-27). That is a high risk for public images.
14. Recommendation: LangGraph Python library (MIT) as the agent engine inside a thin own core with the official MCP and A2A SDKs. No Agent Server.
15. Main trade-off: we gain the best approvals and checkpoint model, and we own A2A, MCP, auth, tenancy and packaging. Language choice is open (Q2).

## 1. What each product is today

| Part | What it is | License | Version on 2026-12-02 |
|---|---|---|---|
| `langgraph` (Py) | Low-level graph runtime: state, nodes, checkpoints, interrupts [1] | MIT [1] | 1.2.25, 2026-12-01 [5] |
| `@langchain/langgraph` (JS) | Same runtime for TypeScript [2] | MIT [2] | 1.7.6 [6] |
| `langchain` (Py) / `langchain` (JS) | Agent layer. `create_agent`, middleware, model init [8] | MIT [3][4] | Py 1.5.2, JS 1.6.9 [5][6] |
| `langchain-core` / `@langchain/core` | Base types for models, tools, messages | MIT | Py 1.8.5, JS 1.5.1 [5][6] |
| `langchain-classic` | Legacy chains, retrievers, hub, community exports [8] | MIT | not checked |
| Deep Agents | "Batteries-included agent harness" on LangGraph. Sub-agents, HITL, file backends. Py and JS [21] | MIT [21] | Py 0.7.44, JS 1.17.1 |
| Agent Server (`langgraph-api`, Py) | HTTP runtime: threads, runs, queue, cron, auth, A2A, MCP [12] | Elastic-2.0 [9] | 0.19.2 [9] |
| `@langchain/langgraph-api` (JS) | "In-memory implementation of the LangGraph.js API" [16] | MIT [16] | 1.8.2 |
| LangSmith | Tracing, evals, deployments. SaaS or Enterprise self-hosted [13] | Commercial | n/a |

- LangChain v1 docs: "Because `create_agent` is built on LangGraph, you automatically get built in support for long running and reliable agents" [8].
- LangGraph Platform is now named "LangSmith Agent Server" and "LangSmith Deployment" in the docs [11][12].
- Stability promise: semver. Major means breaking. The previous major gets "security updates and critical bug fixes for 12 months" after the next major [7]. The JS policy page was not read: unverified.
- Release cadence since 2026-09-01 (GitHub releases, counted per package):
  - Python `langgraph`: 14 releases, all patch (1.2.12 to 1.2.25). `langchain-core`: 26. `langchain`: 16. `langchain-anthropic`: 13 [1][3].
  - JS `@langchain/langgraph`: 23. `@langchain/langgraph-sdk`: 38. `@langchain/core`: 23. `langchain`: 19 [2][4].
  - The raw repo totals (276 and 280 for the JS repos) count every package in each monorepo. Do not compare them with single-package counts.
- Popularity: `langgraph` 45,726 stars. `langchain` 150,303. `langgraphjs` 3,438. `langchainjs` 18,380. `deepagents` 31,760 [1][2][3][4][21].

## 2. Licenses and the public Docker image

Open-source parts (MIT): `langgraph`, `langchain`, `langchain-core`, all checkpointers (`-sqlite`, `-postgres`), provider packages, `langgraph-cli`, Deep Agents, and the JS in-memory API server [5][6][16].

Source-available parts:
- `langgraph-api` 0.19.2 ships an Elastic License 2.0 `LICENSE` file inside the wheel [9][15]. `langgraph-runtime-inmem` and `langgraph-api-core-bin` are also Elastic-2.0 [10].
- ELv2 allows use, copy and distribution. It forbids two things. Quote: "You may not provide the software to third parties as a hosted or managed service" and "You may not move, change, disable, or circumvent the license key functionality" [15].
- The PyPI wheel selects a runtime with `LANGGRAPH_RUNTIME_EDITION` = `inmem`, `postgres` or `community` [9]. Only `inmem` is on PyPI. `langgraph-runtime-postgres` is not on PyPI [10].
- The `inmem` runtime runs a Go core on SQLite (`.langgraph_api/core.sqlite`) [9]. Its binary package is described as "Platform binary for the LangGraph local development server" [10].
- The wheel contains a `langgraph_license` module that is a "Noop license middleware" [9]. That is the dev-server path.
- The `community` edition appears only in code comments as "out-of-tree" [9]. What it is: unverified.

Production self-hosting:
- Standalone server: the overview says you bring your own PostgreSQL, Redis and LangSmith license, with no control plane [11].
- `LANGGRAPH_CLOUD_LICENSE_KEY` "will be used to authenticate ONCE at server start up". `DATABASE_URI` must be Postgres. `REDIS_URI` is the pub-sub broker [12].
- Self-hosted with control plane "Requires the Enterprise plan" [11]. Pricing lists "Self-hosted and hybrid deployment options" only under Enterprise. The Developer plan has no Agent Server [13].
- "Self-Hosted Lite" (free up to 1 million nodes) was announced in 2024 [14]. It is not in current docs or pricing. Current status: unverified, assume gone.
- JS deployments use the image `langchain/langgraphjs-api`, which runs the same Python API server with a JS worker [17]. Same license terms apply (inferred from [17], unverified in license text).
- The MIT JS server prints: "This in-memory server is designed for development and testing. For production use, please use LangSmith Deployment" [16]. It has file persistence but no A2A or MCP routes (checked in package 1.8.2) [16].

Answer for Tamheed Agile Factory:
- A public GHCR image that embeds the production Agent Server: no. It needs a LangSmith license key, Postgres and Redis.
- A public image that embeds the `inmem` dev runtime: ELv2 may permit distribution, but LangChain labels it for development. We give no legal conclusion here. Do not build on it.
- A public image with only the MIT library: yes, no license risk found.
- Transitive check (installed trees, 2026-12-02): Python stack (47 packages) is MIT, BSD, Apache-2.0, PSF or MPL-2.0. JS stack (77 packages) is MIT, ISC, Apache-2.0, BSD or Unlicense. No Elastic, Enterprise or commercial license text was found inside the LangChain or LangGraph packages.

## 3. Multi-agent patterns and control of sub-agents

The docs list five patterns [18]:
- Subagents: "A main agent coordinates subagents as tools. All routing passes through the main agent."
- Handoffs: tool calls update state that switches the active agent or its tools and prompt.
- Skills: one agent loads prompts and knowledge on demand.
- Router: a routing step classifies input and sends it to one or more agents.
- Custom workflow: a LangGraph graph that mixes deterministic steps and agents. Other patterns become nodes.

How the main agent controls sub-agents:
- Each sub-agent is a `create_agent(model=..., tools=[...])` wrapped as a tool [19]. Its tool list is fixed at build time. It sees only those tools.
- "Each subagent invocation works in a clean context window" [19]. Sub-agents can run in parallel and in the background [19].
- Each sub-agent can use its own model [19]. So the Verifier can use Claude and the Curator a local model (D-08).
- Hierarchies: a sub-agent can itself be a supervisor, or a subgraph with its own checkpoint namespace [22].
- Gatekeeping (D-06): the main agent's graph can put deterministic nodes around LLM steps. Rules can refuse a transition in code, not in a prompt. This is a strong fit.
- `langgraph-supervisor` (Py) is archived. Its README now recommends "the supervisor pattern directly via tools" [20]. `langgraph-swarm` Py had its last PyPI release on 2025-12-04 [5]. Treat both as legacy.
- Deep Agents adds file backends, HITL and sub-agents out of the box [21]. Per-sub-agent tool limits in Deep Agents: unverified.
- Permissions beyond the tool list (for example per-tenant secrets) are ours to build in every option.

## 4. Persistence, threads, memory, approvals, time travel, tenancy

Checkpointers and stores:
- Python: `SqliteSaver`, `AsyncSqliteSaver`, `SqliteStore` (with `sqlite-vec` for vectors) and a SQLite cache, all in `langgraph-checkpoint-sqlite` 3.1.3 [23].
- Python: `PostgresSaver` and Postgres store in `langgraph-checkpoint-postgres` 3.2.1 [5].
- The docs say: "`SqliteSaver`: Local file-based storage for development". For production they show `PostgresSaver` [22].
- The SQLite saver uses one connection with a lock: "check_same_thread=False is OK as the implementation uses a lock" [23]. Write throughput under many agents: unverified.
- JS: `@langchain/langgraph-checkpoint-sqlite` 1.1.1 exports only `SqliteSaver` [24]. No SQLite long-term store in JS. It depends on `better-sqlite3`, a native addon [24].
- Threads: a `thread_id` keys each conversation's checkpoints. Long-term memory lives in a Store with namespaces [22].
- Fit with D-25: one SQLite file per project can hold checkpoints next to our own tables. Same file or a sibling file: a design choice, unverified for locking.

Human-in-the-loop (key for D-12 and D-16):
- `interrupt()` saves state and "waits indefinitely until you resume execution" [27].
- On resume "the runtime restarts the entire node from the beginning" [27]. Code before `interrupt()` must be idempotent.
- `HumanInTheLoopMiddleware` checks each tool call against `interrupt_on`. Decisions: `approve`, `edit`, `reject`, `respond` [25]. JS has `humanInTheLoopMiddleware` with the same decisions [26].
- "You must configure a checkpointer to persist the graph state across interrupts" [25].
- Resume after a server restart follows from the checkpoint plus the same `thread_id` [22][27]. An explicit doc sentence about restarts: not found, unverified. Test it.
- Our D-16 proof stays ours: the hook-captured answer resumes the interrupt. LangGraph never decides who may approve.

Time travel:
- `get_state_history` lists checkpoints. Invoke with an old checkpoint config to replay. `update_state` on an old checkpoint forks [28].
- Use: audit of gate decisions, and replay of a Verifier run after a rule change.

Multi-tenancy:
- Library: none built in. Isolation is by our `thread_id` and store namespace scheme, and by one SQLite file per project.
- Agent Server only: `@auth.authenticate` and `@auth.on` handlers add owner metadata and filter threads and store items [29]. Not available to library users.

## 5. Protocols: A2A and MCP

A2A:
- Agent Server: endpoint `/a2a/{assistant_id}`, card at `/a2a/{assistant_id}/.well-known/agent-card.json` [30][48].
- It "speaks the A2A v1.0 JSON-RPC binding and also accepts the v0.3 method names" [30]. `SendMessage`, `SendStreamingMessage` (SSE), `GetTask`, `CancelTask`, `ListTasks` work [30].
- `SubscribeToTask` and push notification config are "Not yet" [30]. Needs `langgraph-api >= 0.4.21` [30].
- `interrupt()` maps to `TASK_STATE_INPUT_REQUIRED` with an `Interrupt` artifact [30]. That maps well to approvals.
- Library: no A2A server or client. The A2A project ships a LangGraph sample executor on the official `a2a-sdk` [41]. Current SDKs: `a2a-sdk` 1.4.0 (Py), `@a2a-js/sdk` 1.3.0, both Apache-2.0 [42]. Spec versions per SDK: unverified.

MCP client:
- Python: MCP moved into `langchain.mcp` (`pip install "langchain[mcp]"`, needs `langchain>=1.4.0`). It "is in beta, so the API may still change" [32].
- It targets the stateless MCP revision 2026-07-28, maps elicitation to interrupts, and is built on FastMCP [32].
- `langchain-mcp-adapters` (Py) is archived and points to `langchain.mcp` [33]. JS still uses `@langchain/mcp-adapters` 2.0.3. The JS rewrite is "soon to follow" [32].

MCP server:
- Agent Server: `/mcp` with Streamable HTTP. "The MCP endpoint does not use sessions." Needs `langgraph-api>=0.18.0`. Auth is the same as the API [31]. It exposes agents as tools. Custom non-agent tools: unverified.
- Library: none. We write it with the official SDK: `mcp` 2.3.0 (Py) or `@modelcontextprotocol/sdk` 1.32.2 (JS), both MIT [42].
- Our MCP tool `ask_main_agent` (bridge for hosts without A2A) is the same amount of work in every option except Mastra.

## 6. Providers and per-agent models

- `init_chat_model("provider:model")` picks a provider by prefix [34]. Packages: `langchain-anthropic` 1.7.13, `langchain-ollama` 1.2.0, and JS `@langchain/anthropic` 1.6.7, `@langchain/ollama` 1.3.1 [5][6][35].
- OpenAI-compatible servers use `model_provider="openai"` with `base_url` [34]. LM Studio works this way. A named LM Studio package: not found.
- Per-node and per-agent model: each `create_agent` takes its own model [19]. Dynamic model per request uses `@wrap_model_call` middleware [34].
- Claude subscription rules from [47] apply unchanged: API keys only for multi-tenant use.

## 7. Observability without LangSmith

- The LangSmith SDK resolves a tracing mode from `LANGSMITH_TRACING_MODE`. Python modes: `langsmith`, `hybrid`, `otel`. JS modes: `langsmith`, `otel` [37].
- Legacy flags `LANGSMITH_OTEL_ENABLED` and `LANGSMITH_OTEL_ONLY` still work in Python [37].
- Standard `OTEL_*` variables redirect the exporter to any OTLP backend [36]. The docs show fan-out through an OpenTelemetry Collector [36].
- LangSmith maps GenAI semantic convention attributes, and also OpenInference and Traceloop attributes [36]. Whether LangChain spans emit GenAI semconv names in `otel` mode: unverified.
- Whether `otel` mode runs without any LangSmith API key: unverified. Spike item.
- Vendor-neutral options, both Apache-2.0: `openinference-instrumentation-langchain` 0.1.90 (Py) and 4.2.4 (JS), `opentelemetry-instrumentation-langchain` 0.63.1 (Py) [38][39].
- D-18 fit: our built-in views read our own run and cost tables. OTel export is an add-on. No LangSmith needed.

## 8. Packaging, footprint, Windows, Docker

- Measured install (macOS arm64, 2026-12-02):
  - Python `langgraph` + `langgraph-checkpoint-sqlite` + `langchain` + `langchain-anthropic`: 91 MB.
  - JS equivalent with `@langchain/langgraph-checkpoint-sqlite`: 124 MB of `node_modules`, of which `better-sqlite3` is 12 MB.
- Single binary:
  - Python: PyInstaller or similar is possible in principle. Not tested: unverified.
  - JS: Bun compile with the `better-sqlite3` native addon: unverified. Native addons often block single-file builds.
- Windows:
  - Python libraries are pure Python plus `aiosqlite`. `langgraph-checkpoint-sqlite` requires `sqlite-vec` [23].
  - `sqlite-vec` 0.1.9 has a `win_amd64` wheel but no `win_arm64` wheel and no sdist [40]. So install on Windows ARM64 likely fails (inferred, not tested).
  - The dev server core binary has `win_amd64` and `win_arm64` wheels [10]. It is not usable for us (section 2).
  - JS on Windows depends on `better-sqlite3` prebuilt binaries: unverified.
- Docker: library-only images are ordinary Python or Node images. No license key, no Postgres, no Redis.

## 9. Pros and cons for Tamheed Agile Factory

Severity: High = can block a binding decision. Medium = real cost or risk. Low = minor.

Pros:
- High: MIT library, no license key, no redistribution limit. Public GHCR images stay clean (D-20).
- High: durable interrupts plus approve/edit/reject middleware match D-12 and D-16. Approvals can wait for days.
- High: deterministic graph nodes let the main agent enforce gates in code (D-06, D-22). Prompts alone are not enough.
- Medium: SQLite checkpointer and SQLite store in Python fit one file per project (D-25).
- Medium: time travel gives replay and audit of gate decisions.
- Medium: per-sub-agent model and tools, with context isolation (D-08).
- Medium: largest ecosystem and a written semver and maintenance policy [7].
- Low: OTel export without the LangSmith service [37][38].

Cons:
- High: A2A, MCP server, auth handlers and threads API live only in the Elastic-licensed Agent Server. Library users build all four.
- High: the Agent Server cannot ship in our public images and needs Postgres and Redis. Using it would break D-20 and D-25.
- Medium: docs call `SqliteSaver` "for development" [22]. Concurrency and crash behavior need our own tests.
- Medium: resume restarts the whole node [27]. Side effects before an interrupt must be idempotent.
- Medium: satellite churn. MCP adapters moved to a beta namespace. Supervisor library archived. `langchain-core` had 26 releases in three months.
- Medium: JS edition lags Python (no SQLite store, MCP rewrite pending, native SQLite addon).
- Medium: no single binary was tested for Python or JS. The standalone brew and choco install (F-14, D-13) is unproven. Windows ARM64 likely needs a `sqlite-vec` workaround.
- Low: docs and defaults steer to LangSmith. We must switch tracing mode on purpose.
- Low: Python adds a second language if the web control plane is TypeScript.

## Comparison table

LG = LangGraph. "Lib" = MIT library only. "Server" = Agent Server (Elastic-2.0, license key). Severity of risk in brackets.

| Row | LG (Python) | LG (JS) | Mastra | Google ADK | Thin own core |
|---|---|---|---|---|---|
| License risk for public images | Lib: none (MIT). Server: not shippable (ELv2 plus key) | Lib: none (MIT). Server: same as Py | High. EE code inside `@mastra/core`, no-redistribution text (D-27) | Low. Apache-2.0 [47] | Low. MIT and Apache-2.0 SDKs [42] |
| A2A | Lib: none, add `a2a-sdk`. Server: v1.0 plus v0.3 names, no push [30] | Lib: none, add `@a2a-js/sdk`. Server: via Py server [17] | Built in, v0.3 and v1.0 [47] | Built in, `to_a2a`, Go `adka2a` [47] | Official SDK, our code |
| MCP server | Lib: none, add `mcp`. Server: `/mcp` stateless [31] | Lib: none, add official SDK | Built in, `MCPServer` [47] | Not found [47] | Official SDK, our code |
| MCP client | `langchain.mcp`, beta [32] | `@langchain/mcp-adapters` 2.0.3 | Built in, `MCPClient` [47] | Built in, `mcptoolset` [47] | Official SDK, our code |
| Multi-agent control | Strong. Graph plus subagents as tools [18][19] | Assumed same as Py. JS docs not read, unverified | Supervisor agents [47] | Agent tree, workflow agents [47] | Ours to build |
| HITL approvals | Strong. Durable `interrupt`, HITL middleware [25][27] | Same middleware [26]. JS interrupt and time-travel docs unverified | Tool approval and suspend [43]. Durability detail unverified | "Action confirmations" exist [45]. Detail unverified | Ours to build |
| Persistence on SQLite | Saver, store, cache [23]. Docs say "for development" [22] | Saver only, native addon [24] | LibSQL adapter [44]. File mode unverified | `DatabaseSessionService` supports SQLite [46] | Ours, on our D-25 schema |
| Multi-tenancy | Lib: ours. Server: `@auth.on` filters [29] | Lib: ours | Resource-scoped memory. RBAC is EE [47] | Go authn/authz packages [47] | Ours |
| Providers incl. local | Anthropic, Ollama, OpenAI-compatible `base_url` [34][35] | Same packages in JS [6] | Model router, LM Studio by URL [47] | Gemini first. Claude, Ollama via adapters [47] | AI SDK or LiteLLM [47] |
| OTel | `otel` mode and OpenInference [37][38] | `otel` mode and OpenInference JS [37][38] | `OtelExporter` [47] | OTLP export [47] | AI SDK OTel [47] |
| Packaging and Windows | 91 MB. No binary tested. No win_arm64 `sqlite-vec` [40] | 124 MB. Native addon. Binary unverified | Node. Windows unverified [47] | Go native binary. Windows unverified [47] | Depends on stack. Go or Bun possible |
| Maturity and churn | High maturity. Core patch-only (14). Satellites churn | Medium. 23 core releases. Lags Py | Medium. 22 tags in 3 months [47] | Medium. Four SDKs, uneven parity [47] | We own all churn |
| Team skill fit | Unknown | Unknown | Unknown | Unknown | Unknown |
| Overall | Best engine. Needs our A2A and MCP layer | Viable, weaker than Py | Most built in. Blocked by EE risk until Mastra answers | Good A2A. No MCP server | Most work. Fewest dependencies |

## Recommendation

Use the LangGraph Python library (MIT) as the agent engine inside a thin own core.
- Main agent: a LangGraph graph with deterministic gate nodes and LLM steps.
- Sub-agents (Analyst, Planner, Verifier, Curator, Screener): LangChain `create_agent`, each with its own model and tool list, called as tools.
- Approvals: `interrupt()` and the HITL middleware. Our hook-captured answer (D-16) resumes the thread.
- Persistence: `SqliteSaver` and `SqliteStore` on the project's SQLite file set (D-25), after a load and crash spike.
- Protocols: our own server with the official `mcp` and `a2a-sdk` packages. A2A tasks map to LangGraph threads. `ask_main_agent` maps to the same task.
- Observability: our own views (D-18), plus `LANGSMITH_TRACING_MODE=otel` or OpenInference for OTLP export.
- Never use the Agent Server, its images or the `langgraph dev` runtime in shipped images.

Main trade-off: we get the strongest approval, checkpoint and replay model, with no license risk. In return we build and maintain the A2A and MCP server layer, auth, tenancy and packaging ourselves. Packaging is the weakest point: moving the server to Python means no tested single binary for brew and choco yet.
This changes the earlier report [47], which recommended Mastra in TypeScript. The new D-27 license fact on Mastra is the main reason. Mastra would give A2A and MCP for free but carries the EE redistribution risk. Mastra stays the fallback if Mastra confirms in writing that unused EE code may ship.

Why not LangGraph JS: same license benefit, but no SQLite store, a native SQLite addon, and the new MCP layer lands in Python first [24][32]. Pick JS only if the operator ranks one language over these gaps (Q2).

## Operator questions

Q1. Which agent engine do we build on?
- A. LangGraph Python library inside a thin own core, no Agent Server. **(Recommended)**
- B. Mastra, but only after a written answer from Mastra that shipping `@mastra/core` with unused EE code in a public image is allowed.
- C. Google ADK (Go), plus our own MCP server layer.
- D. Thin own core with no agent framework (AI SDK or LiteLLM only).

Q2. Which language for the server core? Team skill is unknown to this research.
- A. Python for the server and agents. TypeScript only for the web control plane. **(Recommended)** Best LangGraph feature parity.
- B. TypeScript everywhere with LangGraph.js. One language, but weaker SQLite and MCP support.
- C. Run a one-week spike of A and B on the same approval flow, then decide.

Q3. Do we ever use the LangSmith Agent Server?
- A. No. Not in images, not in production. Use the MIT library only. **(Recommended)**
- B. Buy an Enterprise license for the operator's own fleet only. Public images stay library-only.
- C. Ask LangChain in writing whether the ELv2 `inmem` runtime may ship in a public image, then decide.

Q4. How do we treat `SqliteSaver`, which the docs label "for development"?
- A. Use it, after a spike: parallel sub-agents, crash during interrupt, resume after restart, backup and restore, and one server process binding a separate checkpointer per project file. Fall back to B if it fails. **(Recommended)**
- B. Write our own checkpointer on the D-25 schema from day one, using the `langgraph-checkpoint` base class.
- C. Use Postgres for checkpoints. This reopens D-25.

## Sources

All read on 2026-12-02. Release and star counts come from the GitHub REST API. Versions come from the PyPI JSON API and `npm view`.

1. LangGraph repo (MIT, releases): https://github.com/langchain-ai/langgraph
2. LangGraph.js repo (MIT, releases): https://github.com/langchain-ai/langgraphjs
3. LangChain repo: https://github.com/langchain-ai/langchain
4. LangChain.js repo: https://github.com/langchain-ai/langchainjs
5. PyPI packages `langgraph`, `langchain`, `langchain-core`, `langgraph-checkpoint-postgres`, `langgraph-supervisor`, `langgraph-swarm`: https://pypi.org/project/langgraph/
6. npm packages `@langchain/langgraph`, `langchain`, `@langchain/core`, `@langchain/anthropic`, `@langchain/ollama`, `@langchain/mcp-adapters`: https://www.npmjs.com/package/@langchain/langgraph
7. LangChain versioning policy: https://docs.langchain.com/oss/python/versioning
8. What's new in LangChain v1: https://docs.langchain.com/oss/python/releases/langchain-v1
9. `langgraph-api` 0.19.2 wheel (LICENSE, `langgraph_runtime`, `langgraph_license`, `embedded_core.py`): https://pypi.org/project/langgraph-api/
10. `langgraph-api-core-bin` and `langgraph-runtime-inmem` (Elastic-2.0, wheel list): https://pypi.org/project/langgraph-api-core-bin/
11. Deploy agents overview: https://docs.langchain.com/langsmith/deploy-overview
12. Self-host standalone servers: https://docs.langchain.com/langsmith/deploy-standalone-server
13. LangSmith plans and pricing: https://www.langchain.com/pricing
14. LangGraph Platform announcement, 2024 (historic Self-Hosted Lite): https://www.langchain.com/blog/langgraph-platform-announce
15. Elastic License 2.0 text: https://www.elastic.co/licensing/elastic-license
16. `@langchain/langgraph-api` 1.8.2 (MIT LICENSE, README, `dist/cli/spawn.mjs`): https://www.npmjs.com/package/@langchain/langgraph-api
17. LangGraph CLI, Dockerfile for `langchain/langgraphjs-api`: https://docs.langchain.com/langsmith/cli
18. Multi-agent patterns: https://docs.langchain.com/oss/python/langchain/multi-agent
19. Subagents: https://docs.langchain.com/oss/python/langchain/multi-agent/subagents
20. `langgraph-supervisor-py` (archived, README note): https://github.com/langchain-ai/langgraph-supervisor-py
21. Deep Agents: https://github.com/langchain-ai/deepagents
22. Persistence: https://docs.langchain.com/oss/python/langgraph/persistence
23. `langgraph-checkpoint-sqlite` 3.1.3 wheel (saver, store, cache, docstrings): https://pypi.org/project/langgraph-checkpoint-sqlite/
24. `@langchain/langgraph-checkpoint-sqlite` 1.1.1 (exports, `better-sqlite3`): https://www.npmjs.com/package/@langchain/langgraph-checkpoint-sqlite
25. Human-in-the-loop (Python): https://docs.langchain.com/oss/python/langchain/human-in-the-loop
26. Human-in-the-loop (JS): https://docs.langchain.com/oss/javascript/langchain/human-in-the-loop
27. Interrupts: https://docs.langchain.com/oss/python/langgraph/interrupts
28. Time travel: https://docs.langchain.com/oss/python/langgraph/use-time-travel
29. Make conversations private (`@auth.on`): https://docs.langchain.com/langsmith/resource-auth
30. A2A endpoint in Agent Server: https://docs.langchain.com/langsmith/server-a2a
31. MCP endpoint in Agent Server: https://docs.langchain.com/langsmith/server-mcp
32. MCP in LangChain, 2026-09-03: https://www.langchain.com/blog/mcp-in-langchain-stateless-protocol-elicitation-and-more
33. `langchain-mcp-adapters` (archived): https://github.com/langchain-ai/langchain-mcp-adapters
34. Models and `init_chat_model`: https://docs.langchain.com/oss/python/langchain/models
35. `langchain-anthropic` and `langchain-ollama`: https://pypi.org/project/langchain-ollama/
36. Trace with OpenTelemetry: https://docs.langchain.com/langsmith/trace-with-opentelemetry
37. LangSmith SDK source (Py 0.16.5 `client.py`, JS `lib/utils/env.js`): https://github.com/langchain-ai/langsmith-sdk
38. OpenInference LangChain instrumentation: https://pypi.org/project/openinference-instrumentation-langchain/
39. OpenLLMetry LangChain instrumentation: https://pypi.org/project/opentelemetry-instrumentation-langchain/
40. `sqlite-vec` 0.1.9 wheels: https://pypi.org/project/sqlite-vec/
41. A2A samples, LangGraph agent executor: https://github.com/a2aproject/a2a-samples
42. Official SDKs: https://pypi.org/project/a2a-sdk/ , https://pypi.org/project/mcp/ , https://www.npmjs.com/package/@a2a-js/sdk , https://www.npmjs.com/package/@modelcontextprotocol/sdk
43. Mastra human-in-the-loop: https://mastra.ai/docs/agents/human-in-the-loop
44. `@mastra/libsql` 1.33.0: https://www.npmjs.com/package/@mastra/libsql
45. ADK action confirmations: https://adk.dev/tools-custom/confirmation/
46. ADK sessions: https://adk.dev/sessions/session/
47. Earlier report in this repo: `.claude/specs/research/agent-framework.md`
48. Agent Server changelog: https://docs.langchain.com/langsmith/agent-server-changelog
