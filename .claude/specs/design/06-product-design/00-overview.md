# Tamheed Agile Factory product design: overview

Status: DRAFT for the operator. Product-level design (D-100). It does not restate the process model.
The process model is CONFIRMED (D-150). Read it in `../01-process-model/00-index.md`. This design references its sections as §n.
Update 2026-12-03: Gate A ruled every call (D-227). `[call]` tags now mark accepted calls unless process model Appendix C.1 says cut. The 25 Gate A cuts are applied, and each changed place carries [D-227].
Update 2026-12-05: the second ruling batch of D-242 (D-245) and the feedback server (D-246) are applied. Each changed place carries [D-245] or [D-246]. The batch is `../11-constraints/batch.md`. In that batch, rows S1 to S12 and K1 to K9 are batch rows. They are not the spikes S1 to S19 of `06` H.4 or the calls K1 to K10 of section K.
Update 2026-12-05: the third ruling batch (D-248) is applied. Each changed place carries [D-248]. The batch is `../11-constraints/batch3.md`. Its rows C1 to C13, F1 to F8 and G1 to G30 are batch rows, not spikes or calls.
Update 2026-12-05: the gap rulings of D-249 are applied. Each changed place carries [D-249]. The source is `../11-constraints/apply-gaps-3.md`, rows H1 to H13.
Update 2026-12-05: the batch 4 rulings of D-250 are applied. Each changed place carries [D-250]. The batch is `../11-constraints/batch4.md`. Its rows B4-1 to B4-23, H3 to H9 and N1 to N3 are batch rows. Its rows U3 to U24 are rows of the SP7 design (`../08-subprojects/sp7-feedback-server.md` section 8.1).
Update 2026-12-05: the gap rulings J1 to J4 and K1 of D-251 are applied. Each changed place carries [D-251]. The rulings are in `../11-constraints/apply-gaps-4.md`, section "Rulings (operator, 2026-12-05)".
Update 2026-12-05: batch 5 of D-252, the consumer agent, is applied. Each changed place carries [D-252]. The batch is `../12-consumer/batch5.md`. Its rows X1 to X8 and P1 to P18 are batch rows, not the spikes or the PD rows P-nn. D-252 adds spikes S22 to S28 to `06` H.4. Its Part C items go to the LLD or to the spike plan.
Update 2026-12-05: the spike plan rulings of D-253 (batch 6) are applied. Each changed place carries [D-253]. The batch is `../13-spikes/batch6.md`, and the plan is `../13-spikes/plan.md`. Its rows D1 to D8, F1 to F7, Q1 and Q2 are batch rows, not decisions or spikes. D-253 changes `06` H.2 (M3, web-only approval) and the H.4 fallbacks of S6, S14, S15, S17, S18, S19, S25 and S28.

## Tags

| Tag | Meaning |
|---|---|
| [D-xx], [F-xx] | An operator decision in `../../decisions-log.md` says it. |
| [D-121 Rn] | Family rule Rn of D-121. Full text in `../03-scenario-catalog.md`. |
| [call Cn] | A design call of the process model (Appendix C). Gate A accepted it unless Appendix C.1 says cut (D-227). |
| [call] | A design call of this document. Gate A accepted it (D-227). |
| [call Kn] | One of the ten most consequential calls of this document (section K). |
| [open Pn] | The operator must decide. None remain: D-153 to D-162 settled P1 to P10 (section P). |

Precedence: the decisions log wins over this design. A later log row wins over an earlier row (log section "Precedence and supersessions").

## Part map

| Part | Holds |
|---|---|
| `00-overview.md` | A: intent, users, goals, non-goals, constraints. B: approaches. Key calls and the open list |
| `01-architecture.md` | C: components, responsibilities, runtime, diagrams and sequences |
| `02-capability-map.md` | D: capability map v2, mitigations per behaviour, the "will NOT do" list |
| `03-agents-and-access.md` | E: agent roster, access levels, model router and budgets |
| `04-interfaces.md` | F: contracts between the seven sub-projects, versioning and compatibility [D-246] |
| `05-quality-security-ops.md` | G: tenancy, tokens, threats, tests, observability, backup, upgrade, purge, budgets |
| `06-roadmap.md` | H: build order, milestones, tamheed migration roadmap, spikes, exit tests, execution sequence, D-181 measurement protocol |
| `07-coverage-matrix.md` | I: every F- and D- row mapped to a section and a sub-project |

## Summary

1. Tamheed Agile Factory is a standalone agent server for software project lifecycle management. [F-01] [F-08]
2. One server runs per machine. One home server holds each project. One machine is the complete default install. A backup destination and a standby machine are optional. Other machines reach the home server only when remote access is on. [F-02] [D-05] [D-13] [D-242] [D-245]
3. The main agent is the only conversational voice for consumers. It is the coordinator and gatekeeper: it runs planning, answers "what next", and refuses moves that break rules. The operator is the product owner and marks the Product Goal. Eight sub-agents work behind the main agent and run only when called. Deterministic MCP tools reach the process engine directly. The engine is the gatekeeper for those calls. [F-01] [D-06] [D-07] [D-165] [D-192] [D-197] [D-201]
4. The consumer coding agent writes the code. Tamheed Agile Factory never writes consumer code. [D-06] [F-11]
5. The work item model follows Azure DevOps Agile as a model only. The confirmed process is "Tamheed Agile Factory process v1". [F-04] [D-21] [D-150]
6. Each project has its own SQLite store. The server exports versioned JSONL snapshots to git. [D-25] [D-03] [D-38]
7. Connectors are thin: hooks, a 3-5 line pointer, MCP tools and one A2A bridge tool. [F-03] [D-30] [D-37]
8. The OpenCode connector is built first, then Claude Code. Both hosts pass the M3 exit test. Codex comes later, as a "soft enforced" host. Neither Cursor nor Grok Build is in v1. Both are listed as possible later hosts. [F-03] [D-29] [D-245]
9. The agent engine is Google ADK (Python). The web control plane is TypeScript, in English and Arabic. [D-27] [D-33] [D-19]
10. Only the Verifier or the operator sets a verified state. A trusted sandbox run is the proof. [D-47] [D-134] [D-152]
11. Docker is the one install mode. Every server part runs in Docker Compose. There is no install mode with no Docker. brew and choco ship the CLI with a bundled Python runtime. [D-13] [D-33] [F-14] [D-245]
12. It succeeds the original tamheed. Both run until each repo migrates on the operator's word. A separate tool outside the product reads tamheed and builds the import snapshot. [F-12] [D-04] [D-40] [D-245]
13. No component needs a payment or a subscription. An LLM that is not local is the one exception. [D-242]
14. Every setting is readable and editable in the product web UI. Keycloak does sign-in for people and for machine clients. [D-242] [D-245]
15. Feedback about the product goes to a separate feedback server of the product repo, with its own triage. [D-246]

## A. Intent, users, goals and constraints

### A.1 Why build it

The operator gave four reasons. All four count. [D-01]

| Reason | What fails today | What Tamheed Agile Factory does | Tag |
|---|---|---|---|
| Context cost | The tamheed note, skills and tool descriptions load into every session | A 3-5 line pointer plus a short brief under a line budget | [D-01] [D-30] |
| Prompt-only discipline fails | Agents skip obligations that live only in prompt text | The server refuses bad moves. Hooks hard-block where the host supports it | [D-01] [D-10] [D-29] |
| One view of many repos | Each repo holds its own store. No view spans repos | One server, one project spans repos, one control plane | [D-01] [D-09] [F-09] |
| Host and LLM freedom | tamheed is bound to Claude Code and Claude models | Connectors per host. Any LLM provider, local or cloud | [D-01] [F-10] [D-08] |

### A.2 Users

- First users: the operator and the operator's own machines and agents. This is the pilot setup. [D-02] [D-245]
- The product is open source that anybody can use. It never depends on a user who has more than one machine. [D-242]
- Publication to other operators comes later. v1 has one operator for each installation. [D-02] [call] [D-245]
- Consumer agents are users of the MCP and A2A surfaces. Each connector token is one actor. [D-48]

### A.3 Goals

| Id | Goal | Tag |
|---|---|---|
| G1 | Manage the whole project lifecycle: intake, backlog, sprints or flow, releases, defects, feedback | [F-08] [D-150] |
| G2 | Enforce the process in the server, not in prompt text | [D-01] [D-10] [D-121] |
| G3 | Keep claimed apart from verified, with proof that agents cannot forge | [D-47] [D-103] [D-134] |
| G4 | Make every operator approval an authenticated, content-bound record | [D-12] [D-16] [D-34] [D-121 R6] |
| G5 | Isolate tenants fully. A tenant is a project | [F-02] [D-09] |
| G6 | Run any LLM provider, with per-agent models, levels and budgets | [F-10] [D-28] [D-43] |
| G7 | Give observability, monitoring and reports in the control plane and over OpenTelemetry | [F-06] [D-18] |
| G8 | Keep the footprint in consumer repos small | [F-03] [D-30] [D-59] |
| G9 | Migrate tamheed repos with a mitigation for each behaviour that does not migrate | [F-12] [D-40] |
| G10 | Stay compatible across Tamheed Agile Factory versions | [F-17] [D-87] |
| G11 | Ship docs, diagrams and user guides in English and Arabic | [F-07] [D-19] |

### A.4 Non-goals for v1 (deferred, not refused)

| Non-goal | Why deferred | Stopgap | Tag |
|---|---|---|---|
| Brownfield adopt | The field never used it | The Analyst runs a normal intake on the repo | [D-41] |
| Codex connector, and Cursor and Grok Build as possible later hosts | OpenCode and Claude Code come first | None. Those hosts receive level 1 when they arrive | [F-03] [D-29] [D-245] |
| Named teams | One implicit team per project is enough | Area Path = repo gives ownership | [D-50] |
| More than one operator per installation | The first users are one operator and the operator's machines | One operator account in Keycloak | [D-02] [call] [D-245] |
| Native Linux packages | Images and a script cover Linux | The Docker image and an install script | [D-20] |
| Derived graph or analytics index | Only past about 1M links per project | Recursive queries on SQLite | [D-25] |
| Work item templates | Not in v1 | Copy an item, or create it with field values | [call C74] |

- v1 keeps every approved role, type, mode and install channel. v1 tests and certifies only the model routes, dashboards and result adapters that the two acceptance anchors use (`06` H.2, H.7). It publishes that tested set. [D-206]
- The install mode with no Docker (`--standalone`) is dropped. [D-245]

### A.5 Anti-goals

Anti-goals are things Tamheed Agile Factory never does. The full list with reasons is in `02-capability-map.md` section D.4. [F-18]
In short: it never writes consumer code, never syncs with Azure DevOps, never runs GitHub CI and never replaces other frameworks. [D-06] [D-21] [F-15] [F-13]

### A.6 Constraints from the first brief

| Row | Constraint | Where it binds |
|---|---|---|
| F-01 | Standalone agent server. One main agent coordinates sub-agents. The main agent is the only conversational voice. Deterministic MCP tools reach the engine directly [D-07] [D-192] | `01` C.2, `03` E |
| F-02 | One server per machine, many consumers, full multi-tenant isolation | `01` C.2, `05` G.1 |
| F-03 | MCP and A2A plus small connectors. Claude Code and OpenCode first. Small footprint | `01` C.2.9, `04` F.3 |
| F-04 | Azure DevOps style work items, extensible and customizable. No reuse of the tamheed store structure | process model §3 |
| F-05 | Store with extension, backup, restore, export, version control, access levels. Low maintenance. Local | `01` C.2.2, `05` |
| F-06 | Observability, monitoring and reporting | `01` C.2.11, `05` G.5 |
| F-07 | Documentation, diagrams and user guides | `06` H.1, all parts |
| F-08 | Project lifecycle management is the main use | process model |
| F-09 | A web control plane | `01` C.2.10 |
| F-10 | LLM provider abstraction, local or cloud | `03` E.4 |
| F-11 | A side agent for consumer agents | `01` C.1 |
| F-12 | Migration utility from tamheed, with a mitigation per non-migrating behaviour | `02` D, `06` H.3 |
| F-13 | Works beside frameworks such as ECC. Replaces none | `02` D.4 |
| F-14 | brew, choco and a Linux path. macOS, Windows, Linux | `01` C.3, `06` H |
| F-15 | No GitHub CI. Infrastructure around Docker | `01` C.2.14, `05` G.4 |
| F-16 | Git flow for development and release management | `05` G.4, process model §6.5 |
| F-17 | Backward compatibility and migration from older Tamheed Agile Factory versions | `04` F.8, `05` G.7 |
| F-18 | A capability map and a migration roadmap | `02`, `06` H.3 |

### A.7 Product-wide constraints and install profiles

| Row | Constraint or rule | Where it binds | Tag |
|---|---|---|---|
| D-242 (1) | No component needs a payment or a subscription. An LLM that is not local is the one exception | `01` C.3, C.2.14, `06` H.4 | [D-242] |
| D-242 (2) | The product is open source that anybody can use. It never depends on a user who has more than one machine | A.7 profiles, `01` C.2.13, `05` G.6 | [D-242] |
| D-242 (3) | Every configuration of the system has a UI | `01` C.2.10, `04` F.8 | [D-242] [D-245] |
| D-242 (4) | Keycloak does authentication and authorization | `05` G.2, G.2.1 | [D-242] [D-245] |

| Profile | What it holds | Tag |
|---|---|---|
| One machine | The complete default install. The home server runs every server part in Docker Compose | [D-245] |
| Backup destination | Optional. A private backup destination that the operator sets in the UI, with access control and encryption (`05` G.6) | [D-245] |
| Standby add-on | Optional. A standby machine that turns on the off-home receiver, the watch, the outage notice, the restore target and the readiness check. It is designed in v1. It does not gate the one-machine M1 (`01` C.2.13) | [D-245] |

- An install with no backup destination runs, with a permanent warning in the UI. [D-245]
- The recovery promise that the UI shows follows the newest complete copy that passed a check. The 4-hour target shows only with a tested standby (`05` G.6). [D-245]
- Push, remote access and away mode are optional features. The web inbox is enough on one machine. [D-245]
- A repo that needs a platform that the machine cannot run is accepted. The affected verification stays blocked and visible until a matching runner registers, on the same machine or another. [D-245]
- A new install gets a simple preset: one model for every agent, Flow mode, multi-repo release controls hidden for a one-repo project, A2A peers and telemetry export off. Each is one switch away. The setup checks the one-model choice against the Verifier floor. [D-245]

## B. Approaches considered

Each table names the options, the trade-off of each, and the pick. Research files are input only. The decisions log holds the pick.

### B.1 Agent engine

| Option | What it offered | What it cost | Result |
|---|---|---|---|
| Google ADK, Python | A2A server built in, Apache-2.0, SQLite session service, OTLP export, Claude and local models through adapters | No MCP server for agents. Approval pause detail unverified | **Picked** [D-27] |
| Mastra (TypeScript) | A2A, MCP server and client, supervisor agents, all first-party | Enterprise code ships inside its core package under a no-redistribution license | Rejected [D-27] |
| LangGraph library (Python) | Durable interrupts, approve and reject middleware, SQLite checkpointer | No A2A or MCP server in the library | Rejected [D-27] |
| LangGraph Agent Server | A2A and MCP endpoints | Not open source. Needs a license key, Postgres and Redis | Rejected [D-27] |
| ADK Go | Native binary, A2A, authn and authz packages | No MCP server for agents. Windows and binary size unverified | Rejected [D-27] |
| No framework | Fewest dependencies | We own all orchestration, A2A and state | Rejected [D-27] |
| Fork the OpenCode core | MIT, coding harness | Fast churn, no A2A, single-user design | Not chosen. D-27 picked ADK |
| Pydantic AI, OpenAI Agents SDK, Claude Agent SDK, Microsoft Agent Framework, CrewAI | Partial fits | A2A only through bridges, vendor bias, or license terms | Not chosen. D-27 picked ADK |

Consequences of the pick:
- The MCP server layer uses the official MCP SDK. [D-27]
- ADK's SQLite session store is used only after a spike passes. Otherwise an own store on the D-25 schema replaces it. [D-35]
- The approval pause and resume in ADK is a spike before build (`06` H.4). [call]

### B.2 Languages

| Option | Trade-off | Result |
|---|---|---|
| Python server and agents, TypeScript control plane | Best fit for ADK Python and the MCP and A2A SDKs. Two languages | **Picked** [D-33] |
| TypeScript everywhere | One language. Weaker SQLite and MCP support in the candidate engines | Not chosen. D-33 picked Python |
| Go server | Native binary. ADK Go lacks an MCP server | Not chosen. D-27 and D-33 picked Python |

### B.3 Store

| Option | Trade-off | Result |
|---|---|---|
| SQLite, one file per project plus a catalog | Embedded, no second service, hard tenant wall per file, stable file format. One writer per file. No native roles | **Picked** [D-25] |
| PostgreSQL | Native roles and row security. A second service on three OSes and major-version upgrades | Not chosen. D-25 picked SQLite |
| Dolt or Doltgres | Native version control. No row or column security. Binary chunks in git | Not chosen. D-25 picked SQLite |
| A graph database | License, edition gating or maintenance problems. The data is small | Not picked. Only a derived index past about 1M links [D-25] |
| tamheed's text store in the repo | Diffable in git. Lock files, silent overwrites, per-repo upgrades | Not picked. The store is the truth, git receives exports [D-03] [F-04] |

### B.4 Protocols and channels

| Choice | Options | Trade-off | Result |
|---|---|---|---|
| Consumer channel | MCP only, A2A only, both | MCP is fast and every host has it. A2A fits judgment but no host has a native client | MCP for deterministic work, A2A for judgment [D-07] |
| A2A reach | Native A2A, a CLI bridge, an MCP bridge tool | Hosts lack A2A clients | A2A 1.0 on the server plus one MCP bridge tool per connector [D-37] |
| MCP revision | Current only, current plus older, older only | Host revisions are unverified | Current plus the older `initialize` revision [D-87] |
| Approval proof | Hook capture, MCP elicitation, out-of-band web only | Hook capture runs as the agent's OS user. Web only leaves the chat | Hook capture plus web, first answer wins [D-12] [D-16] [D-34] [D-74] |
| Tokens | One token, two tokens, OAuth 2.1 | One token lets the model approve | Two tokens per connector [D-26] [D-15]. Every identity is a Keycloak identity. Machine tokens live 5 minutes [D-245] |
| Network | Localhost, remote access through Tailscale, remote access through another private network | Exposure against reach | Localhost by default. The chosen private network address only when remote access is on [D-248]. Remote access is a setting. Tailscale is the supported and recommended way. A user's own private DNS name and certificate is the other way [D-15] [D-160] [D-245] |

### B.5 Runtime and install

| Option | Trade-off | Result |
|---|---|---|
| Docker containers | Same runtime on three OSes. Needs Docker | **The one install mode** [D-13] [D-245] |
| Standalone server | No Docker for the server. Trusted runs still need the second Docker daemon, and Keycloak needs Java and a database | Dropped [D-245] |
| Container runtime | Docker Desktop needs a paid plan for larger companies | Docker Engine on Linux. On macOS and Windows, Docker Desktop and one free program (Colima, Docker Engine in WSL2). A spike tests them (`06` H.4) [D-245] |
| brew and choco | Native install path. Must carry Python | Ship a bundled Python runtime for the CLI [D-33] [F-14] [D-245] |
| What the packages install | A CLI that manages containers, or the server runtime itself | The `tamheed-agile-factory` CLI. `up` runs a Docker Compose stack and starts the setup wizard. It also upgrades, backs up and connects [D-154] [D-245] |
| Release channels | GHCR images, Homebrew tap, Chocolatey package, a Linux script | Registry only, no GitHub CI [D-20]. All three package channels at M6 [D-245] |

### B.6 Build and test pipeline

| Option | Trade-off | Result |
|---|---|---|
| GitHub Actions | Hosted. Banned by the first brief | Not picked [F-15] |
| Container pipeline on the home server | Same pipeline on any dev machine. Triggered by git hooks or by hand | **Picked** [D-17] |
| Trusted test runs for consumer repos | Agents can forge local runs | Verifier runs in a Docker sandbox from the mirror [D-134] |
| Other platforms | The pilot home server is a Mac | A server-controlled runner of that platform, on the same machine or another. Until a matching runner registers, the affected verification stays blocked and visible [D-151] [D-245] |
| Git forge | GitHub only, or also a self-hosted free forge | GitHub with a free account, and Forgejo. Both are tested in v1. A spike tests the pull-request flow on Forgejo [D-245] |

### B.7 Models and providers

| Option | Trade-off | Result |
|---|---|---|
| One model for all agents | Simple. Expensive or weak | Not picked [D-28] |
| Model levels per agent and per request class | The main agent classifies and routes | **Picked** [D-28] [D-08] |
| Claude by subscription login | Not allowed for a product | Offered and not chosen [D-28] |
| Claude by API key or cloud provider, plus local models | Allowed. Costs money per call | **Picked** [D-28] [D-08] |
| The model at first start | The engine works with no model, or a model is required | The engine works with no model. The setup asks for a remote provider key, with a cost warning, or for a local endpoint. A Claude preset is offered. No spend by default [D-245] |

### B.9 Identity, settings and feedback

| Choice | Options | Result |
|---|---|---|
| Who gets a Keycloak identity | People only, or every identity | Every identity is a Keycloak identity. SP1 checks tokens offline and keeps its own deny list (`05` G.2) [D-245] |
| What Keycloak owns | Sign-in and the operator role, roles generated into Keycloak, or Keycloak Authorization Services | Keycloak holds sign-in, the operator role and the proof of a fresh sign-in. SP1 keeps the generated rights matrix and every process rule [D-245] |
| How Keycloak runs | Containers in the stack, or also an existing Keycloak | Keycloak and PostgreSQL containers in the stack. v1 also accepts an existing Keycloak, only with administrator rights on its own realm there [D-245] |
| Settings | A file or a CLI flag, or the web UI | The product web UI holds every setting and wraps the common Keycloak actions. One settings catalog generates the simple screens and the guide [D-245] |
| Feedback to the maintainers | The public issue form, the repo's forge tracker, or a custom server | A custom feedback server with its own triage, separate from every installation, that belongs to the product repo [D-246]. One mechanism: the maintainers' own installation reports upstream like every other installation [D-248] |

### B.8 Enforcement in consumer hosts

| Option | Trade-off | Result |
|---|---|---|
| Level 1: server refuses, hooks nudge | Works on every host. Agents can still edit | Configurable [D-10] |
| Level 2: hooks hard-block | Strong only where hooks fail closed | Default where the host documents fail-closed hooks [D-10] [D-29] |
| Server unreachable: continue and replay, or block | Replay keeps work moving. Block keeps the record honest | Block by default, everywhere [D-11] [D-14]. Replay limits follow [D-121 R9] |

## K. The ten most consequential design calls

Each is a [call], not a decision, unless its row names the decision that settled it. The operator may accept or override each open one.
Gate A ruled these calls (D-227): all are accepted.
Before any sub-project design work starts, the operator rules on every provisional call in one batch. This is Gate A in `06` H.6. It comes after the prune pass and before step 1. The batch holds process model Appendix C and every [call] of this design. One generated static page groups them by topic, each with a recommendation. The operator accepts all, or unticks the calls to discuss. See `06` H.6. [D-188] [D-218]
A prune pass comes before Gate A. Codex and OpenCode list the rules, approvals, types and calls to remove or merge, each with the operator minutes it saves. The verified list shows on the Gate A page as a "cut" column next to each call. [D-214]

| Id | Call | Where |
|---|---|---|
| K1 | Decided by D-167: ADK agents run in a separate, supervised worker process with bounded queues. The engine, hook API, approvals and web UI stay in the server process | `01` C.2.1, C.3 |
| K2 | The process engine is plain Python over SQLite. It never needs an LLM. ADK agents call it as tools | `01` C.2.1, `03` E.1 |
| K3 | The approval service is SP2. Its requests are SP1 store records with their own states. ADK pause only parks the waiting conversation | `01` C.2.7 |
| K4 | One writer task per project file, plus read-only connections and an SQLite authorizer per role | `01` C.2.2, `05` G.1 |
| K5 | MCP tool names and groups as listed in `04` F.2, stable from v1 | `04` F.2 |
| K6 | Hooks call one local connector command. It holds the replay journal and reads the approval token | `04` F.4 |
| K7 | Trusted runners pull jobs from the server and fetch code from the server mirror only | `04` F.5 |
| K8 | Replaced by D-168: trusted runs use a second Docker daemon. The launcher has no access to the server's daemon or volumes | `01` C.2.8, C.3 |
| K9 | The model router uses ADK's LiteLLM adapter behind an own level table and budget guard | `03` E.5 |
| K10 | The JSONL snapshot format is also the backup, restore, project move and import interchange format | `04` F.7 |

## P. Former open items

The operator answered every open item. No [open] item remains.

| Id | Question | Answer | Decision |
|---|---|---|---|
| P1 | Access levels of agents and actors | `03` E.2 to E.4 approved as shown | [D-153] |
| P2 | What brew and choco install (O-06) | The `tamheed-agile-factory` CLI with bundled Python: Docker Compose, plus upgrade, backup, connect. `--standalone` is dropped (D-245) | [D-154] [D-245] |
| P3 | Backup targets | Copies go to the optional backup destination that the operator sets in the UI (D-245). One private snapshot repo with one branch per project | [D-155] [D-184] [D-245] |
| P4 | Real-host E2E cap | $5 per pipeline run. The run stops before it and reports what it skipped | [D-157] |
| P5 | Default project budget | $5 per day and $60 per month, provisional until measured in the first field release | [D-156] [D-174] |
| P6 | Repo content to cloud models | A per-project local-only switch, off by default | [D-158] |
| P7 | Coverage threshold | 80% line coverage on the server code, in the local pipeline | [D-159] |
| P8 | Listener | Localhost by default. Remote access is a setting: Tailscale, or the user's own private DNS name and certificate (D-245) | [D-160] [D-245] |
| P9 | Going public | Private until a full release cycle of dogfooding. Before that, private container images on GHCR only (D-245). Then public GHCR, brew tap, choco | [D-161] [D-245] |
| P10 | Phone push | Optional (D-245). Self-hosted ntfy in the Docker stack, reached through remote access | [D-162] [D-245] |
