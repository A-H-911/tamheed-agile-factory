# Agent framework research for Tamheed Agile Factory

Date: 2026-12-02. Status: research input for the operator. Not a decision.
Method: GitHub API, npm registry and official docs, read on 2026-12-02. Numbers in brackets point to the sources list.
"Unverified" means no primary source was found or read for that claim.

## Summary

1. Recommendation: build the Tamheed Agile Factory server on **Mastra** (TypeScript, Apache-2.0 core).
2. Mastra is the only candidate with A2A server, MCP server, MCP client and per-agent models all first-party in one package [26][27][28].
3. Its A2A endpoints serve protocol v0.3 and v1.0 on the same agent card [26]. The current A2A spec is v1.0.1 [50].
4. It has OpenTelemetry export with GenAI semantic conventions [29] and request-scoped tenant isolation for memory [31].
5. Main trade-off: RBAC and Studio SSO are "Enterprise Edition" features. They need an EE license in production [30].
6. So Tamheed Agile Factory must own its role model, or obtain an EE license. Basic API auth needs no EE license [30].
7. Second risk: Mastra ships very often (core 1.87.0 on 2026-12-02). We must pin versions and budget upgrade work [9b].
8. Runner-up: **Google ADK**. Choose it if a native single binary (Go) or Python matters more than an MCP server.
9. ADK Go has an A2A server, REST server, authn/authz, an MCP client and Anthropic and OpenAI-compatible models [21].
10. ADK Go does not show an MCP server for agents. That gap matters because consumers use MCP for tool calls.
11. Do not fork OpenCode. Its v2 core is already published as npm packages without the TUI [9][3].
12. OpenCode is a single-user coding harness. It has no A2A and no documented multi-tenant model. Use it as an optional worker.
13. Claude subscription: a multi-tenant server must use API keys. Anthropic forbids routing plan credentials for other users [11].
14. A single operator may run the unmodified Claude Code binary with their own login [11][12]. That is an operator decision (Q2).
15. The Claude Agent SDK is Claude-only and under Anthropic Commercial Terms [10][13]. Use it only as an optional sub-agent backend.

## Criteria table

Snapshot from the GitHub API and npm on 2026-12-02. "Created" is the repo or package creation date, not the first release.

### Table A: identity and maturity

| Candidate | Language / runtime | License | Created | Stars | Releases since 2026-09-01 | Last release |
|---|---|---|---|---|---|---|
| OpenCode core | TypeScript, Bun and Node, Effect [1] | MIT [1] | repo 2025-04-30, `@opencode/*` 2026-09-02 [9] | 230,628 [1] | 38 [2] | v2.4.3, 2026-11-29 [2] |
| Claude Agent SDK | TS and Python, wraps Claude Code binary [10] | TS: Anthropic Commercial Terms [13]. Python: MIT [14] | TS 2025-09-27, Py 2025-06-11 | 1,921 TS, 8,693 Py | 69 TS, 39 Py | TS 0.3.334, 2026-12-01 |
| OpenAI Agents SDK | Python and TS [17] | MIT [17] | 2025-03-11 | 30,989 Py, 4,054 JS | 16 Py, 36 JS | Py v0.26.2 and v1.0.0-alpha.3, 2026-12-01/02 |
| Google ADK | Python, Go, Java, TS [20][21][53] | Apache-2.0 [20] | 2025-04-01 | 22,486 Py, 9,036 Go | 11 Py, 13 Go | Py v2.15.1 (11-25), Go v2.9.0 (12-01) |
| Mastra | TypeScript, Node [25] | Apache-2.0, plus `ee/` dirs under a source-available EE license [25] | repo 2024-08-06 | 29,971 [25] | 22 [25] | core 1.86.0 release, 1.87.0 on npm [9b] |
| LangGraph | Python and TS [33] | MIT library. Agent Server needs a LangSmith license [34] | 2023-08-09 | 45,726 | 50 | 1.2.25, 2026-12-01 |
| Pydantic AI | Python [35] | MIT [35] | 2024-06-21 | 21,507 | 48 | v2.78.0, 2026-12-02 |
| MS Agent Framework | Python, .NET, Go [40] | MIT [39] | 2025-04-28 | 115 (anomalous, 870 forks) [39] | 18 | python-1.26.0, 2026-11-13 |
| CrewAI | Python [43] | MIT [43] | 2023-10-27 | 61,443 | 29 | 1.15.47, 2026-11-30 |
| Letta | moved to `letta-code` (TS) [44] | Apache-2.0 [44] | 2023-10-11 | 25,626 (old repo) | 0 in old repo | 0.16.8, 2026-05-14 (old repo) |
| Vercel AI SDK (provider layer) | TypeScript [45] | Apache-2.0 [45] | 2023-05-23 | 28,333 | 100+ | ai 7.0.187, 2026-12-01 |
| LiteLLM (provider layer) | Python [47] | MIT, plus `enterprise/` dir under its own license [47] | 2023-07-27 | 64,350 | 100+ | v1.108.22, 2026-12-02 |

### Table B: agent capabilities

| Candidate | Multi-agent model | A2A server / client | MCP server / client | Providers, local models, per-agent model |
|---|---|---|---|---|
| OpenCode core | Primary agent plus subagents in child sessions via a `subagent` tool [7] | None found in code or docs | Client yes [8]. Agents as MCP server: unverified | models.dev catalog, Ollama, LM Studio, custom OpenAI-compatible [6]. Per-agent model yes [7] |
| Claude Agent SDK | Subagents via `AgentDefinition`, per-subagent model [15] | None documented | In-process SDK MCP servers and external MCP clients [10][15] | Claude only. Bedrock, Vertex, Foundry via Claude Code auth (unverified for SDK page) |
| OpenAI Agents SDK | Handoffs, agents as tools, guardrails, sessions [18] | None (only test fixtures mention a2a) | Client yes [18]. Server: unverified | OpenAI first. Other models via `AnyLLMModel` and similar adapters [19] |
| Google ADK | Agent tree with sub-agents and workflow agents (unverified detail) | Server `to_a2a()` and `adk api_server --a2a`, client `RemoteA2aAgent` [22][52]. Go: `server/adka2a` [21] | Client yes (`mcptoolset`) [21]. Agents as MCP server: not found | Gemini native. Claude, LiteLLM, Ollama, OpenAI-compatible [23]. Go has `anthropicmodel` and `openaimodel` [21] |
| Mastra | Supervisor agents with `agents` property, plus workflows [28] | Server automatic per agent, v0.3 and v1.0 on one card. Client `A2AAgent` as subagent [26] | Server `MCPServer` exposes agents, tools, workflows. Client `MCPClient` [27] | Model router string IDs, 600+ models claimed [32]. Local LM Studio documented via custom URL [55]. Local Ollama by the same URL pattern (unverified by name). Per-agent and dynamic model per request [32] |
| LangGraph | Graph of nodes and subgraphs | Agent Server only (licensed) [34]. Library: none | Agent Server has `/mcp` (licensed) [34] | Via LangChain integrations (unverified) |
| Pydantic AI | Delegation via tools, programmatic hand-off, graphs [38] | Server via external `fasta2a` bridge [36] | Client and server [37] | Many providers, Ollama listed in model settings [54]. Per-agent model yes [38] |
| MS Agent Framework | Agents plus graph workflows [40] | Server `A2AExecutor`, client `A2AAgent` [41] | Client yes [40]. Server: unverified | Foundry, Azure OpenAI, OpenAI, Anthropic, Ollama [40] |
| CrewAI | Crews and Flows | Client delegation and server mode [43] | Yes (unverified detail) | Many (unverified) |
| Letta | Stateful agents with memory | Unverified | Unverified | Unverified |
| Vercel AI SDK | Not an orchestrator | No | MCP client (unverified) | First-party providers, OpenAI-compatible, LM Studio, community Ollama provider [45] |
| LiteLLM | Not an orchestrator | Gateway proxies A2A agents, serves A2A 0.3 or 1.0 per agent [48] | MCP gateway [49] | 100+ providers via one OpenAI-style API, per-key budgets [49] |

### Table C: server fit and operations

| Candidate | Long-running multi-tenant server | OpenTelemetry | Packaging footprint | Windows | Extension model | Main risks |
|---|---|---|---|---|---|---|
| OpenCode core | HTTP server with one password. Embeddable host with no listener [3][4]. Multi-tenant: not documented | Not evidenced in v2. A v1 `openTelemetry` key appears in config normalization | Bun-compiled CLI, 109-126 MB zip per platform, Docker image on GHCR [2][4] | Yes, windows-x64 and arm64 builds [2] | Plugins via `@opencode/plugin`, Markdown agents [3][7] | v1 to v2 rewrite in Sep 2026. Rust CLI in progress. Coding-only scope |
| Claude Agent SDK | Sessions per process of Claude Code. Multi-tenant: our job | Yes, documented [16] | Needs Claude Code binary | Unverified | Hooks, skills, MCP | Claude-only. Proprietary terms. Subscription limits |
| OpenAI Agents SDK | Sessions primitive [18] | Own tracing. OTel via third-party instrumentor [56] | Python package | Unverified | Tools, guardrails | 1.0 alpha in progress. No A2A |
| Google ADK | Session services incl. database (Go `session/database`) [21]. authn/authz packages in Go [21] | Yes, OTLP export [24] | Go: native binary possible (size unverified). Python: interpreter | Unverified | Plugins, tools, callbacks | Gemini and Google Cloud bias. No MCP server for agents found |
| Mastra | Server with auth providers. `MASTRA_RESOURCE_ID_KEY` forces per-user memory, 403 on foreign threads [31] | Yes, `OtelExporter` with GenAI conventions, plus Langfuse and others [29] | Node app. Single binary: unverified | Unverified | Tools, workflows, processors, storage adapters | EE license for RBAC and SSO [30]. High release churn |
| LangGraph | Agent Server with Postgres and Redis [34] | Via LangSmith (unverified OTel) | Docker plus Postgres plus Redis [34] | Unverified | Graph nodes | Paid license for the server part [34] |
| Pydantic AI | Library only. Server is ours | Yes, built on OTel [38] | Python | Unverified | Capabilities, toolsets | A2A via external bridge only [36] |
| MS Agent Framework | Hosting packages, Foundry focus [41] | Yes, GenAI conventions, on by default since python-1.6.0 [42] | Python or .NET | .NET yes (unverified for agents) | Middleware, workflows | Azure pull. Star-count anomaly [39] |
| CrewAI | Production A2A pushed to paid AMP platform [43] | Via OpenInference (unverified) | Python | Unverified | Tools, Flows | Open-core pull to AMP |
| Letta | App Server in `letta-code` [44] | Unverified | npm package [44] | Unverified | Unverified | Repo move in 2026 |
| Vercel AI SDK | n/a | Yes, `@ai-sdk/otel` with GenAI conventions [46] | npm | n/a | Provider spec | Major versions move fast (v6 and v7 both live) |
| LiteLLM | Gateway with virtual keys, teams, budgets, spend logs [49] | Unverified | Python service plus database (unverified) | Unverified | Callbacks | Extra Python service to ship |

### Table D: Claude subscription use

Rule for all rows: a product may not offer Claude.ai login or route plan credentials for its users. API keys are the supported path [11].

| Candidate | Claude plan (subscription) use |
|---|---|
| OpenCode core | Only via its "Claude Agent" provider, which runs a locally signed-in Claude Code [6]. Direct OAuth was blocked in 2026 [51] |
| Claude Agent SDK | Signed-in plan draws from the user's own limits [12]. Offering that login to others needs Anthropic approval [10] |
| OpenAI Agents SDK | API key only. No plan route found |
| Google ADK | API key only. No plan route found |
| Mastra | API key only. No plan route found |
| LangGraph | API key only. No plan route found |
| Pydantic AI | API key only. No plan route found |
| MS Agent Framework | API key only. No plan route found |
| CrewAI | API key only. No plan route found |
| Letta | Unverified |
| Vercel AI SDK | API key only. No plan route found |
| LiteLLM | API key only. A gateway that pooled plan logins would breach [11] |

## Finalist 1: Mastra

What we keep from Mastra:
- Agent runtime, supervisor and subagent pattern, per-agent model selection [28][32].
- A2A server on every registered agent, card at `/api/.well-known/<agent>/agent-card.json` [26].
- `MCPServer` to expose the main agent and its tools to Claude Code and OpenCode [27].
- `MCPClient` to give sub-agents external tools, with per-request toolsets and tool approval [27].
- Observability pipeline with OTLP export and sampling [29].
- Memory scoping by resource and thread, enforced by the server [31].

What we own:
- Tenant model, roles and the web control plane (RBAC is EE in production [30]).
- Mastra Studio is a developer UI [26b]. Use it in development. Do not ship it as our control plane.
- Cost accounting from token usage and a price table. Mastra cost reports: unverified.
- Claude subscription adapter, if the operator wants it (Q2).
- Packaging: Docker image first. Brew and Chocolatey ship Node plus our bundle unless a single binary proves possible (Q4).

Why Mastra over the rest:
- It is the only candidate where the two consumer paths (A2A and MCP server) exist on the same agent without glue.
- TypeScript matches OpenCode, the AI SDK provider ecosystem and a web control plane.
- Apache-2.0 core suits a public repo. Docker distribution is an open risk: the EE text forbids redistribution, and EE code ships inside `@mastra/core` [25]. See Q5.

Watch points:
- EE code ships inside `@mastra/core` (`@mastra/core/auth/ee`) [25]. We must not import it in production without a license.
- 22 tagged releases in three months [25]. Pin exact versions. Upgrade on a schedule.
- Windows and single-binary builds are not documented. Prove them in a spike (Q4).

## Finalist 2: Google ADK

What it offers:
- A2A is first-class: `to_a2a()` wraps an agent and generates the card [22]. `RemoteA2aAgent` consumes remote agents [52].
- ADK Go v2 has `server/adka2a`, `server/adkrest`, `server/authn`, `server/authz` and `session/database` [21].
- Model adapters in Go: Gemini, Anthropic and OpenAI-compatible (so Ollama and LM Studio) [21][23].
- OTLP telemetry export [24].
- Go gives a native binary for brew, Chocolatey and Docker. Binary size: unverified.

Gaps:
- No MCP server for agents found in ADK Go. We would write a thin MCP server that forwards to the main agent.
- Defaults and docs lean to Gemini and Google Cloud [23].
- Four language SDKs move at different speeds. Feature parity across them: unverified.

When to pick ADK instead of Mastra:
- The operator ranks "single native binary on Windows" above "MCP server out of the box".
- Or the team prefers Go or Python to TypeScript.

## Extract the OpenCode core?

Short answer: extraction is not needed, and a fork is not advised.

Facts:
- OpenCode v2 is split into packages `core`, `server`, `sdk`, `ai`, `tui` and more [1]. `@opencode/core` and `@opencode/sdk` are on npm [9].
- `@opencode/core` and `@opencode/sdk` do not depend on `@opencode/tui`. Only `tui` is private [1].
- `@opencode/sdk` hosts OpenCode inside an app and serves the API in memory with no listener [3].
- `opencode serve` gives an HTTP API with an OpenAPI 3.1 document of 200 operations [4][5].
- License is MIT [1]. Forking is legal.

Why not fork:
- The `@opencode/*` packages first appeared on 2026-09-02. That was a v1 to v2 rewrite [9].
- 38 releases since 2026-09-01 [2]. A fork would drift within weeks.
- A Rust CLI that talks to the TS server is in progress [1]. More churn is coming.
- The core is a coding harness: pty, git, worktrees, ripgrep, SQLite, file watchers [1]. Most of it is irrelevant to a general multi-agent server.
- It has no A2A, no documented multi-tenant model and one shared server password [4].
- It is built on Effect. Our team would need Effect skills to change it.

What we would keep, if we use it at all:
- `@opencode/sdk` as a dependency, run as an optional "coding sub-agent" inside Tamheed Agile Factory.
- Or `opencode serve` as a separate process that a Tamheed Agile Factory sub-agent drives over HTTP.
- Its models.dev catalog idea for provider and price data [6].

What we would own:
- Orchestration, tenancy, A2A, MCP server, control plane and observability. That is the whole product.

## Claude subscription use

- Anthropic: OAuth (plan) login is "intended exclusively for purchasers" of plans for "ordinary use of Claude Code and other native Anthropic applications" [11].
- Anthropic: developers of products "should use API key authentication" [11].
- Anthropic: it "does not permit third-party developers to offer Claude.ai login" or "route requests through Free, Pro, Max, or Ultra plan credentials on behalf of their users" [11].
- Anthropic: developers "may not collect, store, or intermediate Claude.ai credentials or session tokens" [11].
- Agent SDK overview repeats the ban "unless previously approved" [10].
- Help center (update of 2026-10-07): when signed in with a plan, the Agent SDK and `claude -p` "still draw from your subscription limits" [12].
- OpenCode now offers Claude plans only through a "Claude Agent" provider that runs a locally signed-in Claude Code [6].
- Earlier in 2026 Anthropic blocked OpenCode from its OAuth system (secondary source) [51].

Consequence for Tamheed Agile Factory:
- Multi-tenant mode: API keys or cloud providers only. No plan login. No token storage.
- Single-operator mode: a sub-agent backend may run the unmodified Claude Code binary that the operator signed in to. Allowed status for a self-hosted product: not confirmed. See Q2.

## Risks

1. Mastra EE creep. More features may move under `ee/`. Mitigation: keep auth and RBAC in our own code.
2. Mastra churn. Mitigation: exact version pins, a weekly upgrade job, contract tests on A2A and MCP endpoints.
3. A2A version split. Clients may speak 0.3 or 1.0. Mastra serves both [26]. Test both.
4. Consumer A2A support is unproven. OpenCode: no A2A client found in its repo. Claude Code as an A2A client: unverified. If absent, the "conversational" path must also exist as an MCP tool.
5. Claude terms are spread over three pages and changed during 2026 [10][11][12][51]. Mitigation: API key as the default. Subscription path off by default.
6. Claude Agent SDK license. TS SDK is under Commercial Terms [13]. Shipping it inside our Docker image may count as redistribution: unverified. Ask before bundling.
7. Packaging. Node apps are large. OpenCode shows Bun can produce 110-126 MB single binaries [2]. Mastra under Bun compile: unverified.
8. Windows. Only OpenCode has verified Windows builds in this set [2]. All others need a spike.
9. Tenant isolation. No framework gives full multi-tenant isolation of tools, files and secrets. We own sandboxing.

## Open questions for the operator

Q1. What do sub-agents mainly do?
- A. General work (research, planning, review) with tools from MCP servers. **(Recommended)** Mastra fits directly.
- B. Mostly code editing in repos. Then embed OpenCode SDK as the coding worker under Mastra.
- C. Both, split by agent type. Same as A plus B, at higher cost.

Q2. Claude subscription mode?
- A. API keys and cloud providers only, in all modes. **(Recommended)** No terms risk.
- B. Allow an opt-in single-operator mode that runs the operator's own signed-in Claude Code binary. Off by default.
- C. Ask Anthropic for written approval first, then decide.

Q3. How do consumer agents send conversational requests if they lack an A2A client?
- A. Expose both: A2A for clients that have it, plus an MCP tool such as `ask_main_agent` that maps to the same A2A task. **(Recommended)**
- B. A2A only. Wait for consumer support.
- C. MCP only. Drop A2A until a consumer needs it.

Q4. Is a single native binary for brew and Chocolatey a hard requirement?
- A. No. Docker first, then Node plus bundle for brew and Chocolatey. **(Recommended)** Keeps Mastra.
- B. Yes, hard requirement. Then prefer ADK Go and write our own MCP server layer.
- C. Run a one-week spike on Bun compile of a Mastra server, then decide.

Q5. Roles, access control and the Mastra EE code in our Docker image?
- A. Build our own simple roles (owner, member, viewer) on Mastra's non-EE auth hooks, and also do D. **(Recommended)**
- B. Buy a Mastra EE license for RBAC and SSO.
- C. Put an external gateway (for example LiteLLM virtual keys) in front for keys and budgets.
- D. Before any public image, get a written answer from Mastra on whether shipping unused `ee/` code inside `@mastra/core` counts as redistribution.

Q6. Where do cost and budget limits live?
- A. In Tamheed Agile Factory, from token usage plus a models.dev price table. **(Recommended)** No extra service.
- B. In a LiteLLM gateway sidecar, which already tracks spend per key and team [49]. Adds a Python service.

## Sources

All read on 2026-12-02 unless noted. Star and release counts come from the GitHub REST API on that date.

1. OpenCode repo, README and package manifests: https://github.com/anomalyco/opencode
2. OpenCode releases and v2.4.3 assets: https://github.com/anomalyco/opencode/releases
3. OpenCode SDK overview: https://opencode.ai/docs/build/sdk/
4. OpenCode web and server mode: https://opencode.ai/docs/cli/web/
5. OpenCode HTTP API reference: https://opencode.ai/docs/api
6. OpenCode providers: https://opencode.ai/docs/providers/
7. OpenCode agents: https://opencode.ai/docs/agents/
8. OpenCode ACP: https://opencode.ai/docs/cli/acp/
9. npm `@opencode/sdk` (created 2026-09-02, 2.4.3): https://www.npmjs.com/package/@opencode/sdk
9b. npm `@mastra/core` (1.87.0): https://www.npmjs.com/package/@mastra/core
10. Claude Agent SDK overview: https://code.claude.com/docs/en/agent-sdk/overview
11. Claude Code legal and compliance, authentication and credential use: https://code.claude.com/docs/en/legal-and-compliance
12. Use the Claude Agent SDK with your Claude plan: https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan
13. Claude Agent SDK TS repo and LICENSE.md: https://github.com/anthropics/claude-agent-sdk-typescript
14. Claude Agent SDK Python repo: https://github.com/anthropics/claude-agent-sdk-python
15. Agent SDK subagents: https://code.claude.com/docs/en/agent-sdk/subagents
16. Agent SDK observability: https://code.claude.com/docs/en/agent-sdk/observability
17. OpenAI Agents SDK Python repo: https://github.com/openai/openai-agents-python
18. OpenAI Agents SDK docs: https://openai.github.io/openai-agents-python/
19. OpenAI Agents SDK tracing: https://openai.github.io/openai-agents-python/tracing/
20. ADK Python repo: https://github.com/google/adk-python
21. ADK Go repo (server, model, session, tool dirs): https://github.com/google/adk-go
22. ADK A2A exposing quickstart: https://adk.dev/a2a/quickstart-exposing/
23. ADK models: https://adk.dev/agents/models/
24. ADK logging and OTLP export: https://adk.dev/observability/logging/
25. Mastra repo and LICENSE.md and ee/LICENSE: https://github.com/mastra-ai/mastra
26. Mastra A2A: https://mastra.ai/docs/connections/a2a
26b. Mastra getting started (Studio at localhost:4111): https://mastra.ai/docs
27. Mastra MCP: https://mastra.ai/docs/connections/mcp
28. Mastra subagents and multi-agent guide: https://mastra.ai/docs/subagents and https://mastra.ai/docs/guides/multi-agent-systems
29. Mastra OpenTelemetry exporter: https://mastra.ai/integrations/observability/opentelemetry
30. Mastra license page (EE feature list): https://mastra.ai/docs/license
31. Mastra request context: https://mastra.ai/docs/server/request-context
32. Mastra model router: https://mastra.ai/blog/model-router
33. LangGraph repo: https://github.com/langchain-ai/langgraph
34. LangSmith deploy overview: https://docs.langchain.com/langsmith/deploy-overview
35. Pydantic AI repo: https://github.com/pydantic/pydantic-ai
36. Pydantic AI A2A (FastA2A): https://pydantic.dev/docs/ai/integrations/a2a/
37. Pydantic AI MCP: https://pydantic.dev/docs/ai/mcp/overview/
38. Pydantic AI multi-agent: https://pydantic.dev/docs/ai/guides/multi-agent-applications/
39. Microsoft Agent Framework repo: https://github.com/microsoft/agent-framework
40. Microsoft Agent Framework overview: https://learn.microsoft.com/en-us/agent-framework/overview/
41. Microsoft Agent Framework A2A hosting: https://learn.microsoft.com/en-us/agent-framework/hosting/self-hosting/a2a/server
42. Microsoft Agent Framework observability: https://learn.microsoft.com/en-us/agent-framework/agents/observability
43. CrewAI repo and A2A doc: https://github.com/crewAIInc/crewAI/blob/main/docs/edge/en/learn/a2a-agent-delegation.mdx
44. Letta repo and letta-code: https://github.com/letta-ai/letta and https://github.com/letta-ai/letta-code
45. Vercel AI SDK repo and providers: https://github.com/vercel/ai and https://ai-sdk.dev/docs/foundations/providers-and-models
46. AI SDK telemetry: https://ai-sdk.dev/docs/ai-sdk-core/telemetry
47. LiteLLM repo and LICENSE: https://github.com/BerriAI/litellm
48. LiteLLM A2A gateway: https://docs.litellm.ai/docs/a2a
49. LiteLLM gateway overview: https://docs.litellm.ai/docs/simple_proxy
50. A2A spec releases (v1.0.1, 2026-05-28): https://github.com/a2aproject/A2A/releases
51. The New Stack on Agent SDK terms (secondary): https://thenewstack.io/anthropic-agent-sdk-confusion/
52. ADK A2A consuming quickstart: https://adk.dev/a2a/quickstart-consuming/
53. ADK JS repo: https://github.com/google/adk-js
54. Pydantic AI model settings (Ollama): https://pydantic.dev/docs/ai/api/pydantic-ai/settings/
55. Mastra models, local LM Studio: https://mastra.ai/models
56. Microsoft Foundry tracing for agent frameworks (OpenAI Agents SDK instrumentor): https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-agent-framework
