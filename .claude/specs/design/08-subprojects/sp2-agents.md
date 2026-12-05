# SP2 agents: design

Status: DRAFT for the operator, revision 4 (revision 2 applies D-245 and D-246, revision 3 applies D-248, revision 4 applies D-250 [D-250]). Step 3 of PD H.6.
Template: `00-template.md`. Flows: `00-flow-register.md`. Coverage lists: `00-completeness.md`. Contracts with SP1: `sp1-server-core.md`, as ruled by D-237.
This design cites rules. It restates none. `[new Un]` marks a sentence that no source supports. Section 8 holds row Un. `(D-240, Un)`, `(D-240, Qn)` and `(D-241, Rn)` cite the ruling that settles a sentence. `(D-245, Xn)` cites row Xn of the second ruling batch (`../11-constraints/batch.md`, section "Rulings"). That batch rules the consequences of D-242, the four product-wide constraints. `(D-246)` cites the feedback server rulings (the N6 lines of that batch). `(D-248, Xn)` cites row Xn of the third ruling batch (`../11-constraints/batch3.md`, section "Rulings"). Its row ids are never rows of this design. `(D-250, Xn)` cites row Xn of the fourth ruling batch (`../11-constraints/batch4.md`, Parts A to D and section "Rulings"). Its row ids B4-n, SP7 Un, Hn and Nn are never rows of this design [D-250].
SP1 rulings are written "D-237 Un" (the row id of `sp1-server-core.md` §8). A bare "Un" is always a row of this design.
SP2 is sub-project 2 of D-99. The decision log wins over this design (PD 00). D-238 assigns D-213, D-219, D-220, D-226 and D-231 to SP2 as well.

## 1. Scope

### 1.1 What SP2 builds

| Part | What SP2 does | Where the rule lives | Decisions |
|---|---|---|---|
| Agent worker | A separate, supervised process with bounded queues. It holds the ADK agents, the model router and the budget guard. A worker stall leaves the engine, hooks, approvals and web UI up | PD C.2.1, C.3, C.5, overview K1 | D-167, D-27, F-01, D-192 |
| Main agent | Coordinator and gatekeeper. The only conversational voice. Relays requests to the operator, applies approved moves, runs planning with the sub-agents, refuses bad moves | PD E.2.1, C.2.5, PM §2.2 | F-01, D-06, D-201, D-07, D-118, D-192 |
| Analyst | Intake, requirement stories and criteria, splits per slice and per repo, assignment claims on Issues and research Spikes | PD E.2.2, PM §6.9 | D-163, D-80, D-122, D-64, D-137, D-166, D-203, D-227 |
| Architect | Decisions and Risks as drafts, Constraints with the Analyst, design-gap triage, change impact, technical Spikes, the typed Risk Retired proposal | PD E.2.8, D-237 U10 | D-163, D-166, D-231, D-237 |
| Planner | Ordering, splits, estimates, capacity fit, sprint and release scope proposals, restructuring proposals, the compensating Change Request | PD E.2.3, PM §2.1, §6.2, §6.8, F.2.3 | D-165, D-116, D-115, D-138, D-125, D-199, D-211 |
| Scrum Master | Events, Impediments, the sealed-sprint guard, close outcome proposals, the daily report, the waiting list, queue rank, the daily S1 approval set | PD E.2.4, PM §2.2, §6.2, §6.3, §6.5, §6.7 | D-117, D-118, D-120, D-142, D-165, D-187, D-198, D-203, D-235 |
| Release Manager | Release iterations, version, notes in English and Arabic, finish story, stabilization list, candidate and trusted build request, combined run request, deploy and rollback records, Go preparation | PD E.2.9, PM §6.5, §6.5.1 | D-164, D-52, D-81, D-169, D-172, D-173, D-175, D-179, D-180, D-189, D-209, D-235, D-236, D-237 |
| Verifier | PR checks, trusted run starts, verdicts, inspection records, Final Cause, regression opt-out proposals, Verifier-written Test Cases, unverified-merge checks, Risk Retired moves | PD E.2.5, PM §7.2 to §7.4, §6.6, §6.7 | D-47, D-103, D-105, D-186, D-64, D-91, D-200, D-213, D-220, D-226, D-189, D-231, D-228 |
| Curator | Lessons, Prompt documents, the retrospective with the Scrum Master, assignment claims on Lessons | PD E.2.6, PM §3.20, §3.25 | D-97, D-111, D-227 |
| Screener | Screening of untrusted text, feedback bundles and their redaction, `feedback_propose`. SP2 builds and screens the report text that the installation sends to the feedback server (D-248, F2) | PD E.2.7, C.8, G.3 | D-121 R14, D-67, D-248 |
| Model router | Levels L1 to L3, the default mapping, routing per agent and request class, provider fallback, the local-only switch, secret masking toward cloud providers | PD E.5.1, C.2.6, [call K9] | F-10, D-08, D-28, D-133, D-158 |
| Budget guard | Daily and monthly budgets, the 80% warning and the 100% stop, the Verifier reserve, the Verifier floor, a reservation before each paid call and a settlement after it, host cost in reports | PD E.5.2, G.9, D-237 U7 | D-43, D-53, D-156, D-174, D-171, D-178, D-218, D-237 |
| Brakes and stop | Brakes on write, refusal and cost rate per sub-agent. The operator stops or resumes any sub-agent. Disputed verdicts of a paused window | PD E.1, PM §9.2 | D-147 |
| Approval service | Request policy (which code, which items, which set), sets and the daily S1 set, re-asks with a diff, the Go-lost re-ask, AP-AWAY requests, queue rank, phone notices through ntfy | PD C.2.7, C.7, F.1, PM §9.1, §6.2.1 | D-12, D-16, D-34, D-74, D-131, D-136, D-142, D-162, D-198, D-199, D-200 |
| A2A task handling | The main agent's card, the four task types, task states, input-required with no approval | PD F.3, F.2.6, F.1 | D-37, D-07, D-16, D-171, D-237 |
| Sessions and handoffs | ADK session store per project, declared rebuildable. Agents resume from the last handoff and the journal | PD C.3, G.1, S2, [call C126] | D-35, D-218 |
| Agent activity data | The agent states, runs, tool calls and inter-agent messages that the SP4 live view shows. The activity view stays as ruled: live and animated in v1 (D-245, S6) | D-219 | D-219, D-18, D-245 |
| Docs and tests | Docs in English and Arabic, the G.4 layers for SP2 parts | PD G.4, G.10 | F-07, D-19, D-24, D-32 |

- D-121 (R1 to R15) applies to every part.
- D-153 approved the agent rights of PD E.4. D-165 extends them to nine agents. D-197 and D-217 keep all nine and report an unexercised agent.
- The approval service runs in the server process, not in the worker (overview K1, PD C.3 `server` row). The router and the budget guard run in the worker (PD C.3 `agent-worker` row).
- SP2 code reaches the store only through engine tools under an agent principal (PD E.1, D-121 R10, [call K2]). The worker opens only its own session store (PD C.3, D-35).
- Capability rows (PD D.2): CA-01 (intake), CA-03 (Architect drafts), CA-04 (Risks), CA-05 (main agent, prompts), CA-07 (Verifier), CA-11 (Curator), CA-13 (approval service), CA-15 (Scrum Master reports), CA-19 (Screener), CA-24 (unattended loop). PD D.2.1: A2A conversation, LLM abstraction and budgets, Chore enabler (Scrum Master), restructuring guard.
- Worker internals are open: dispatch of events and schedules to sub-agents [new U24]. The stall deadline of supervision is an installation setting, default 2 minutes (D-241, R5). The bounded queue is SP1 admission (FL-09).
- Router and budget internals are open: model order within a level [new U27]. The reservation estimate is an upper bound: the input tokens counted before the call plus the call's maximum output tokens, times the price of that model in a price table. It counts every billable unit (system text, tools, cached input). Every call sets a maximum output. The price is fixed on the reservation. The real usage settles it after the call. The price table is a setting in the catalog. Each release ships defaults, and the operator edits them in the UI. A local model costs zero (D-250, B4-15). The repeated-loop trigger of the brakes: the same tool, the same argument hash and the same result hash 5 times in the one-hour window pause the sub-agent. A poll whose answer changes does not count. The pause is a notice with one-click resume (D-250, B4-16) [D-250]. The request classes are the four F.3 task types for the main agent. Sub-agents route per agent (D-240, U15). The engine works with no model. The setup asks for a remote provider key, with a cost warning, or for a local endpoint. A Claude preset is offered. No spend by default. This changes the default level table of D-240 (U16) (D-245, N4).
- A new install gets a simple preset: one model for every agent, Flow mode, multi-repo release controls hidden for a one-repo project, A2A peers and telemetry export off. Each is one switch away. The setup checks the one-model choice against the Verifier floor (D-245, S9).
- The Scrum Master's daily report time is a project setting, default 07:00 project time (D-240, U22).
- The unattended loop of CA-24 runs with stop words, brakes and parking (PD H.2, D-41, PM §6.4.1). SP3 ships a loop driver that starts one host session per item. SP1 picks and claims atomically. SP2 gives the brakes and the parking notice (D-240, Q21).

### 1.2 What SP2 does not build

| Part | Owner | Flow |
|---|---|---|
| Approval records, request states, hash checks, capture intake, batch re-check, revoke as inverse move | SP1 (F.1, PD H.1 call, `sp1-server-core.md` §1.1) | FL-12, FL-29 |
| Task admission: authenticate before enqueue, bind to caller, queue-full answer | SP1 (FL-09, D-237 U21) | FL-09 |
| Engine tools, cost records and the reserve and settle transactions | SP1 (F.2.8, PD C.2.2, D-237 U7) | FL-10, FL-30 |
| The F.8 surface and the application sessions. SP2 areas sit behind it. Keycloak holds sign-in (D-245, K2) | SP1 (F.8, D-237 U5) | FL-21 |
| Trusted build job and the read of the deployed digest | SP1 (PD C.2.8, D-237 U20) | FL-50, FL-51 |
| Inbox UI, runs and agents views, the live activity view | SP4 (F.1, D-219) | FL-21 |
| Hooks, chat capture, `connect` | SP3 | FL-11, FL-12 |
| Feedback filing and signal polling. D-246 reverses the GitHub filing | SP1 sends reports and status checks to the SP7 feedback server (PD F.1, D-246). SP1 owns the sender and the pull: transport and state. SP4 owns the screens. SP7 owns the server contract (D-248, F2) | FL-26, FL-65, FL-66 |
| Images and packaging of the worker | SP6 (F.10 server image) | FL-43 |

## 2. Dependencies

### 2.1 Sub-projects

| Sub-project | SP2 needs | SP2 gives | Flows |
|---|---|---|---|
| SP1 | Admitted tasks, engine tools, events, approval records and checks, cost reserve and settle, the process definition with tool rights, purge commands, brief slots | Engine calls under agent principals, approval requests, verdicts and PR checks, Screener results, nudges for the brief, telemetry | FL-09, FL-10, FL-17, FL-25, FL-29, FL-30, FL-44, FL-45, FL-49, FL-50, FL-51 |
| SP3 | The bridge tool and A2A tasks from consumers. Host cost, where the connector reads it (D-53) | Task replies, the chat question text through the brief or the bridge reply (PD C.7). The SP2 approval service builds that text in the server process. SP1 stores it with its hash (D-240, B1) | FL-06, FL-08 |
| SP4 | Operator actions on the SP2 areas of F.8 | Agent runs, LLM calls and cost, brakes, stop and resume, activity data (D-219) | FL-21, FL-23, FL-58 |
| SP5 | Text for the Screener | Screen results, redacted bundles | FL-25 |
| SP6 | The worker in the server image and the Compose stack, ntfy in the stack | Worker code, agent instructions | FL-43 |

- The register holds worker supervision as FL-57, the activity data of D-219 as FL-58 and host cost into reports as FL-59. D-240 settles them: FL-57 by Q13, FL-58 by SP4 U4, FL-59 by Q19.

### 2.2 Spikes

| Spike | What it settles in SP2 | Gates |
|---|---|---|
| S1 ADK pause and resume | A conversation waits days for an approval and resumes after a restart. Fallback: rebuild from the journal, with the records independent ([call K3]) [new U28] | M2 |
| S2 ADK SQLite session store | Parallel sub-agents, a crash during an approval pause, one store per project file. Fallback: an own store on the D-25 schema [new U29] | M2 |
| S7 A2A 1.0 SDK conformance | The kit passes for JSON-RPC with streaming. A fallback that changes D-37 goes to the operator (D-170) [new U30] | M2 |
| S4 Chat answer capture | Sets which hosts have chat approval. The approval service offers chat only where the contract passes (D-74) | M3 |

## 3. Data owned

### 3.1 Owned: SP2 defines, writes and versions

| Data | Holds | Source |
|---|---|---|
| `sessions.sqlite` per project | ADK conversation state. Rebuildable, not in backups | D-35, PD C.3, [call C126] |
| Agent instructions | One instruction set per agent, shipped in the server image [new U23] | PD F.10 server image |
| Level table | Models per level, the default agent mapping, the Verifier floor default | PD E.5.1, [call K9] |
| Approval policy | Which code and items a request carries, set composition, re-ask text | PD C.2.7, PM §9.1, §4 codes |

- SP1 stores these records through engine tools and catalog settings: A2A task records, sub-agent job records with their definition version (F.2 common contract), LLM-call log rows, brake and pause state, routing and budget settings. SP2 owns the row shape (D-240, Q6).
- SP2 writes messages, tool call names and result codes into the project store through SP1 engine tools. They stay for the life of the project. A backup carries them and a purge reaches them (D-240, Q5). An LLM-call row also holds the prompt text and the completion text (D-247, R18). Text capture is a setting, off by default. When on: both directions are scanned before storage, only the operator reads it, it expires, and a purge drops it. This narrows R18 (D-245, L7). Captured prompt and completion text is kept 30 days by default (a setting). Shortening applies to existing captures. Expired text stays expired after a restore (D-248, G30).

### 3.2 Read only or held for others

| Data | Owner | What SP2 does with it |
|---|---|---|
| Items, links, journal, claims | SP1 | Reads and writes through engine tools (PD E.1) |
| Approval records | SP1 (F.1) | Creates requests with `approval_request`. Reads answers from `approval.answered` (F.6) |
| Cost records and reservations | SP1 (PD C.2.2, D-237 U7) | Reserves before and settles after each paid call |
| Process definition and tool rights | SP1 (F.11, D-204) | The worker offers each agent only the tools of its Who rows (F.2.8, D-230) |
| Contract status per host | SP1 (FL-13) | The approval service offers chat only where it passed (D-74). The test runs at each host session start, and its result holds for that session (D-250, B4-6) [D-250] |
| Provider keys | Keychain or Docker secrets (PD C.3) | The router reads them. They never leave the server (PD G.2) |

## 4. Flows

| Flow | SP2 role | Note |
|---|---|---|
| FL-06 | Owner | Bridge tool task contract. SP1 hosts the MCP endpoint (F.2.6) |
| FL-08 | Owner | A2A tasks from peers (F.3). Card version follows F.11 A2A row |
| FL-09 | Consumer | Admitted tasks. Queue full refuses with a retry time (F.3, D-237 U21) |
| FL-10 | Producer | Engine calls under agent principals. The two cost tools carry the role "any sub-agent": the worker calls under the principal of the agent that makes the paid call. The Risk Retired proposal stays with the Architect. Three `engine_tools` rows with no `e4` key hold the three tools. SP1 names the tools (D-240, Q20). SP1 accepts a cost settle call only from the principal and task that made the reservation (D-241, R15) |
| FL-17 | Consumer | Events start sub-agents (D-197). Resume from the last journal position (F.6). SP1 keeps that position in the catalog, keyed by a stable subscription name, not by a credential. SP2 advances it through an engine tool after its effect is done. Each effect deduplicates by event id (D-250, B4-13) [D-250] |
| FL-21 | Producer of content | The owner is the SP1 surface (F.8 rule, D-237 U5). SP2 serves the area behind it |
| FL-23 | Producer | GenAI conventions, no prompt or completion capture, allowlist (PD G.5) |
| FL-25 | Owner | Screener calls. SP2 builds and screens the report text for the feedback server (D-248, F2). Regex-flagged text, plus all imported and inbound feedback text, goes to the Screener (D-240, U12). When the Screener cannot run, text stays "not screened" and hidden (D-240, B3) |
| FL-29 | Owner | Approval orchestration. SP1 holds the records ([call K3]) |
| FL-30 | Caller | Owner SP1 (D-237 U7) |
| FL-31 | Owner | Phone notices. ntfy access control: a publisher token for the server and a read token for the phone (D-240, U17). SP2 owns the one end-to-end phone delivery test (D-240, Q26). Push, remote access and away mode are optional. The locked-iPhone test applies only when iOS delivery is claimed (D-245, M7) |
| FL-32 | Consumer | Release Manager and Scrum Master read `release.row_changed` (F.6). `deploy_record` never moves a row (F.2.8) |
| FL-33 | Consumer | The main agent asks AP-GO again on `release.go_lost` (PM §6.5, F.6) |
| FL-44 | Consumer | Tool rights per agent. Jobs record the definition version (F.2, [call C127]) |
| FL-45 | Producer | Sub-agent nudges and paused agents reach the brief (D-118, D-147). The Scrum Master's `notify` writes brief notices shown in the main agent's voice (D-240, U21) |
| FL-49 | Holder | Sessions and LLM-call logs. Confirm each purge command (D-237 U23). A purge drops every session of the project and scrubs its LLM-call rows. This removes more than the named content (D-240, U19) |
| FL-50 | Producer | `candidate_prepare` requests the trusted build (F.2.8, D-237 U20) |
| FL-51 | Consumer | `deploy_record` records the receipt. SP1 reads the digest for "observed" (D-237 U20) |
| FL-54 | Consumer | A2A 1.0 on the card (F.11) |
| FL-57 | Owner (D-245, L8), consumer | Worker supervision: stall detection and restart (D-167). The watchdog ends the worker when the worker's heartbeat stops. SP2 owns the signal and the deadline, SP6 the restart, SP1 the watch (D-240, Q13). The watchdog is the main process of the worker container (D-241, R5) |
| FL-72 | Consumer | The worker's Keycloak identity. SP1 checks tokens offline (D-245, K1) |
| FL-58 | Producer | Owner SP1 (D-245, L8). Agent activity data for the SP4 live view (D-219). Messages, tool call names and result codes go into the project store (D-240, Q5). The contract is one PD amendment: an agent state event and new Runs and agents fields (D-240, SP4 U4) |

## 5. Failure behaviour per boundary

| Boundary | Failure | Rule |
|---|---|---|
| Worker stall or restart | Engine, hooks, approvals and web UI stay up. Agent work waits | D-167, T-09. The server refuses new agent work with a retry time while the worker is down (D-240, Q13) |
| Worker restart with open reservations | Unsettled reservations survive | PD E.5.2, H5-05, D-237 U7 |
| Paid call whose response is lost | The lost call keeps its effect identity and settles at its reserved amount. The task fails with "paid call lost" (D-240, Q4). The same work is not dispatched again until the lost call is reconciled or the operator approves the repeat (D-241, R3) | D-218. The operator enters the billed amount in the web (D-240, U10) |
| Crash after an external effect | Reconcile the uncertain outcome before a retry. A repeat is deduplicated | PD E.1, F.6, D-121 R15, H5-13. A lost paid call gets no new call inside its task. A new task is new work under the normal budget and brakes (D-240, Q4) |
| Duplicate event | One effect per event id and identity | F.6, D-121 R15 |
| Agent queue full | The edge refuses with "agent queue full" and a retry time | F.3, D-237 U21 |
| Task resume or stream subscription | Tenant and actor checked again | F.3, D-171 |
| Input-required answer that carries an approval | Never applies. Approvals go through F.4 or the web | F.3, D-16, D-26 |
| Provider outage | Back off, then the next model of the same level, else the task waits | D-121 R8 |
| Paid model with no price in the price table | SP2 refuses it with "no price for model X" [D-250] | D-121 R8, D-250 (B4-15) |
| Paid call whose cost cannot be bounded | Refused [D-250] | D-250 (B4-15) |
| Budget at 80% | Warning. `budget.threshold` event | D-43, F.6 |
| Budget at 100% | Paid models stop. Local models run. Deterministic paths go on | D-43, D-121 R14 |
| Verifier reserve spent and only models below the floor remain | Verification waits. CI results flow. The brief asks the operator | D-133, D-174. The Verifier draws the shared part first, then its reserve. Others stop at budget minus reserve (D-240, U9) |
| Brake threshold passed | The sub-agent pauses. The brief shows it. Verdicts of the window are disputed and re-verified | D-147. An SP2 module in the server process sets the pause, and SP1 refuses the calls of a paused agent (D-240, B2, Q29). The thresholds are project settings, defaults 30 writes, 10 refusals and $1 per sub-agent per hour, reset after the pilot (D-240, U7). The window holds every verdict the agent wrote in the brake's measuring window (D-240, U8). A repeated loop is the same tool, argument hash and result hash 5 times in the one-hour window. Its pause is a notice with one-click resume (D-250, B4-16) [D-250] |
| Operator stops a sub-agent | It stops at once | D-147, PD E.3.6 |
| Engine refusal | The agent reads the rule, boundary and next step | D-121 R8 |
| Stale approval answer | Recorded, never applied. The main agent re-asks with a diff | PM §9.1, D-121 R6 |
| Batch answer with one failed check | No item applies. The main agent asks again with a diff | D-192 M13 |
| Late answer | Recorded as Late, shown with a revoke action | PM §9.1 |
| Host contract failed | Chat approval off for that host. The brief says so. Web works. Each host session start runs the contract test. A failed or unclear result turns chat approval off for that host in that session, even if an earlier session passed (D-250, B4-6) [D-250] | D-74, D-250 (B4-6) |
| AP-FILE or AP-OPS | Offered in the web only | D-68, D-121 R13 |
| Missed phone notice | The tailnet inbox shows every pending request. Push is optional (D-245, M7) | PD C.2.7, D-131 |
| Go lost in restore | AP-GO asked again for the same manifest. A refusal takes the unapproved-tag path | PM §6.5, D-235, D-209 |
| Requests answered or revoked in the lost window | Asked again | H5-02, PM §9.2 |
| Screener cannot run | Text stays "not screened" and hidden (D-240, B3). Unscreened text stays out of briefs, prompts and consumer reads (D-237 U19) | PD G.3 |
| Away plan, outcome that does not match | Applies as Returned and is listed. No Split | D-198, PM §6.2.1 |
| Restructuring above the daily cap | Each further move needs AP-MOVE | D-199 |
| Unapproved-tag mark | The server refuses the deploy record and the next Go in the same repos | D-209, [call C121] |
| Partially promoted release | The server refuses its deploy record. Recovery is a new candidate | D-180, D-235 |
| Diverged main | A new candidate, combined run and Go | D-179 |
| Lower-epoch record after a restore | Goes to the replay inbox. Counts only after review | D-231, PM §9.2 |
| Purge command | SP2 confirms only when its copies are gone. A failure keeps the purge open | D-237 U23, PD G.8 |

## 6. Security boundary

### 6.1 Walls, tokens and identities

| Wall or token | SP2 enforces or relies on | Source |
|---|---|---|
| Agent worker wall | Each delegated call names its project and actor. SP1 checks them again (PD C.2.1) | PD G.1, D-171, D-178 |
| Agents wall | One session store per project. ADK app and user state hold no project data | PD G.1, D-35 |
| Untrusted text | An agent that reads it never approves or changes process, budget or settings | D-121 R14 |
| Approval power | No agent approves. The main agent applies approved moves only with a live record | PD E.2.1, [call K3], D-12 |
| Tool rights | Each agent sees only the tools its definition rows grant | F.2.8, D-153, D-230 |
| Provider keys | Held by the router. Never leave the server | PD G.2, D-28 |
| Peer token | A2A peers use their own token for one project | PD G.2, F.3 |
| Worker credential | One worker credential. Each call names the agent principal and the task. SP1 checks both (D-240, U3). SP1 issues, verifies and revokes every identity, from one inventory (D-240, Q7). Changed by D-245 (K1): every identity is a Keycloak identity. Machines use the device grant and service accounts. SP1 checks tokens offline and keeps its own deny list. Fallback if the MCP sign-in spikes fail: machine clients use server-issued tokens. Machine tokens live 5 minutes (D-245, K3). Changed by D-248 (C7): only the failing host's MCP path falls back to a server-issued token. Its approval hook, the other host and the runners keep Keycloak identities | PD G.2, D-245, D-248 |
| Cloud prompts | Secret hits masked. The SP1 scan module, with its pattern version, runs in the worker (D-240, U14). The local-only switch routes agents that read repo content to local models | [call C78], D-158, PD E.2 |
| Telemetry | Ids and measures. Prompt and completion capture off | PD G.5, [call C47], D-192 |
| Activity text (D-219) | Stays on the server, shown as plain text, in purge reach | D-219 |
| Feedback bundle | Work item content never leaves. The Screener redacts | D-67, [call C18] |
| ntfy | Content-free notices. iOS poll server sees a message id and a hashed topic only | D-162, PD C.2.7 |

### 6.2 G.3 threat rows (keys in `00-completeness.md`)

| Row | SP2 control | Source |
|---|---|---|
| T-01 | Agents that read untrusted text have no approve, process, budget or settings power | D-121 R14 |
| T-02 | The Screener checks text. Unscreened text stays out of prompts and briefs | PD G.3, D-237 U19 |
| T-03, T-04 | Requests carry a request id and content hashes. The hook compares the shown text with the stored request. The SP2 approval service builds the text (D-240, B1) | PD C.7, PM §9.1, D-121 R6, D-171 |
| T-07 | AP-FILE and AP-OPS never offered in chat | D-68, D-121 R13 |
| T-09 | Separate supervised worker | D-167 |
| T-11 | Atomic reservation before each paid call, through SP1 | D-171, D-237 U7 |
| T-13 | Only the Verifier writes trusted verdicts. Per-case results. Agent-reported verdicts never count | D-47, D-141, D-171 |
| T-14 | The Release Manager never records a deploy of an unapproved-tag release | D-209 |
| T-17 | Manifest binding. Operator-attested marks on builds and receipts | D-175, D-192, D-218 |
| T-23 | Secret masking. Local-only switch | [call C78], D-158 |
| T-24 | Brakes, budgets, operator stop | D-147, D-43 |

## 7. Acceptance tests

| Test | Expected outcome | Source |
|---|---|---|
| M2 exit | As PD H.2 row M2: an intake becomes approved stories through web approvals, and the Verifier closes a story | D-99 |
| H5-01 Authenticated queueing and verdict authority | As H5-01. SP2 side: every delegated call authenticates, and only the Verifier or the operator writes a trusted verdict | D-178, D-47, D-141 |
| H5-05 Worker restart during paid calls | As H5-05 | D-171, D-237 U7 |
| H5-06 Release candidate walk-through | As H5-06. SP2 side: a version override makes a new candidate, and the Release Manager marks unobserved receipts "operator-attested" | D-175, D-176, D-218 |
| H5-07 Diverged main at promotion | As H5-07. SP2 side: the Release Manager builds a new candidate | D-179 |
| H5-09 Partial promotion with a lost acknowledgment | As H5-09. SP2 side: the deploy record is refused, recovery is a new candidate and version | D-180, D-235 |
| H5-10 Restore with AP-GO lost | As H5-10. SP2 side: the main agent asks AP-GO again for the same manifest | D-235 |
| H5-13 Duplicate event and crash after an external effect | As H5-13. A lost paid call gets no second paid call: the task fails with "paid call lost" (D-240, Q4) | PD E.1, F.6 |
| H5-15 Feedback server end to end | As PD H.5 row H5-15. SP2 side: SP2 builds and screens the report text (D-248, F2) | D-248 (F6) |
| H5-16 Stalled `Verifying` claim | As H5-16. SP2 side: the Scrum Master lists it. The key was H5-15 before D-248 added the feedback row | D-203, [call C109] |
| Pilot (Gate B) measures | Calls and cost per closed story per agent. An agent never called reads "unexercised" | D-197, D-217, PD H.7 |
| Access conformance [new U32] | Each agent can call only its F.2.8 and E.4 rights. A refused call names the rule | D-153, D-230 |
| Approvals with the worker down [new U32] | Requests stay in the inbox, and answers apply | D-167, overview K1 |
| Re-ask [new U32] | A stale answer and a failed batch each give one re-ask with a diff | PM §9.1, D-192 M13 |
| Away plan [new U32] | A matching outcome applies. A non-matching one is Returned and listed. No Split runs | D-198 |
| Daily S1 set [new U32] | Pending S1 changes arrive as one daily set. A Severity 1 item joins at once | D-142, D-72 |
| Restructuring cap [new U32] | Moves up to the cap apply with an undo. The next move asks AP-MOVE | D-199 |
| Cost race [new U32] | Parallel paid calls never share a remaining balance | D-171, T-11 |
| Verifier reserve and floor [new U32] | Others cannot spend the reserve. Verification waits only with the reserve spent and only models below the floor | D-174, D-133 |
| Budget stop [new U32] | At 100% paid calls stop, local calls run, every deterministic path works | D-43, D-121 R14 |
| Provider fallback [new U32] | An outage backs off, then the next model of the level, else the task waits | D-121 R8 |
| Local-only switch [new U32] | With the switch on, no agent that reads repo content calls a cloud model | D-158 |
| Secret masking [new U32] | A seeded secret never reaches a cloud request | [call C78] |
| Telemetry redaction [new U32] | Marker text in prompts never leaves through telemetry | PD G.4, D-192 |
| Brakes and stop [new U32] | A brake pauses the agent, the brief shows it, the window's verdicts read disputed. Operator stop is immediate | D-147 |
| A2A edge [new U32] | The conformance kit passes. An input-required reply never approves. A resume after token revocation fails | S7, D-16, D-171 |
| Screener gating [new U32] | Unscreened text reaches no brief, prompt or consumer read | D-237 U19 |
| Purge holder [new U32] | A purge leaves no copy in sessions or LLM-call logs, then SP2 confirms | D-237 U23 |
| Risk Retired [new U32] | The Verifier's Retired move cites the Architect's typed proposal. The Architect alone cannot retire a Risk | D-231, D-237 |
| Verifier-written tests [new U32] | Each one a release uses is audited when readied, up to the cap of 3. Above it, known-bad checks run | D-213, D-220, D-226 |
| Lost-window evidence [new U32] | A merged lost-window item waits in Resolved until the Verifier's current evidence passes | D-236, PM §9.2 |
| Chat offer [new U32] | No chat question for a host whose contract failed | D-74 |
| Screener down | With the Screener down, selected text stays hidden from briefs, prompts and consumer reads | D-240 (B3) |
| Worker watchdog | Test: the worker is alive, its event loop is frozen, and the engine still serves. The watchdog ends the worker | D-240 (Q13), D-241 (R5) |
| Phone delivery | SP2 owns one end-to-end test that holds SP4's inbox assertion. The home-loss notice of Q2 has its own test, with the standby add-on (D-245, S1). The phone delivery test applies only when push is on. The locked-iPhone test applies only when iOS delivery is claimed (D-245, M7) | PD G.4, D-240 (Q26) |
| No model at first start | The engine works with no model. Nothing spends until the operator sets a provider key or a local endpoint | D-245 (N4) |
| Preset and Verifier floor | The setup checks the one-model choice against the Verifier floor | D-245 (S9) |
| Text capture | Off by default. When on, both directions are scanned before storage, only the operator reads the text, it expires, and a purge drops it. The text is kept 30 days by default. A shorter retention also applies to existing captures. Expired text stays expired after a restore | D-245 (L7), D-248 (G30) |

- Case specs are step 5 [new U32].

## 8. Unresolved decisions

### 8.1 Operator's

Ruled by D-240 (2026-12-04) and D-241 (2026-12-05). The Ruling column holds the accepted option of each row. The options and recommendations stay as the record of what was asked. A row id Qn, Bn or Rn names a row of `reviews/consolidated-batch.md`. An option letter after Qn is the letter of that batch row, not of the row in this table. "Changed by D-245 (row)" marks a row that the second ruling batch (2026-12-05) changes.

| Id | Item | Options | Recommendation | Ruling |
|---|---|---|---|---|
| U1 | "Who" of the D-237 cost reserve and cost settle tools in `process-definition.yaml`. The model router is not an actor code. The definition holds the role "any sub-agent" (MA to SR). E.4 already has RN and LT outside the actor list | (a) Role "any sub-agent": the worker calls under the principal of the agent that makes the paid call. `procdef.py` does not check an `engine_tools` Who against the roster, so the row passes as it is. With an `e4` key, its E.4 check reads the role as an unknown actor and needs role expansion. (b) A new service actor for the budget guard, with only these two tools. The agent is a parameter. It needs a new actor code and a PD G.2 identity. (c) SV, the server rule. It needs no new code, but SV performs moves inside the server, and these calls come from the worker | (a): the principal gives cost per agent (D-43), and SP1 can check that only VE draws the Verifier reserve (D-174) | Q20 (a), D-240. R15, D-241 |
| U2 | Definition entries for the three D-237 tools. Names unset. The Risk Retired proposal's Who is AR (PD E.2.8) | (a) One definition amendment adds three `engine_tools` rows with no `e4` key: cost reserve and cost settle (Who per U1), the Risk Retired proposal (AR). SP1 names the tools. F.2.8 regenerates. (b) As (a), and the two cost tools also get an E.4 row. With U1 (a) this needs the checker change of U1 | (a): no E.4 right changes, because a reservation grants no budget power (D-121 R14) | Q20 (a), D-240 |
| U3 | Identity of the worker and the agent principals toward SP1. PD G.2 has no row | (a) One worker credential. Each call names the agent principal and the task. SP1 checks both. (b) One token per agent principal, all held by the worker | (a): all principals sit in one process anyway, and SP1 checks the task binding (D-178) | (a), D-240. Inside the inventory of Q7. Changed by D-245 (K1): every identity is a Keycloak identity |
| U4 | Place of task records, job records with their definition version, LLM-call rows, brake and pause state, routing and budget settings | (a) SP1 stores through engine tools and catalog settings. SP2 owns the row shape. (b) An SP2 file per project, backed up. (c) The session store | (a): one writer and one backup path (D-121 R10), and sessions are not backed up ([call C126]). It adds SP1 work, and it moves A2A task state that `sp1-server-core.md` §3.2 lists as SP2's (X8) | Q6 (a), D-240 |
| U5 | Content of LLM-call rows and inter-agent messages (D-219) | (a) LLM-call rows hold ids and measures only. Message text lives in the session store. (b) Rows also hold prompt and completion text | (a): text stays on the server as D-219 asks, and the purge has one text holder. Message depth and retention stay with the SP4 design (D-219) | Q5 (a), D-240: messages, tool call names and result codes in the project store, for the life of the project. R18 (gap ruling). Changed by D-245 (L7): text capture is a setting, off by default. Changed by D-248 (G30): captured text is kept 30 days by default (a setting) |
| U6 | Where brakes and the pause state run. PM §9.2 says "server brakes" | (a) An SP2 module in the server process sets the pause. SP1 refuses calls of a paused agent. (b) The worker enforces them | (a): a misbehaving worker cannot skip a check outside it. It adds a pause check to SP1 (X8) | B2 (a), server side, D-240. Q29 (a), D-240 |
| U7 | Brake thresholds: unset | (a) Project settings, defaults 30 writes, 10 refusals and $1 per sub-agent per hour, reset after the pilot. (b) No defaults. The operator sets them | (a): brakes work from the first run, and the pilot measures real rates (D-197) | (a), D-240 |
| U8 | Window of disputed verdicts after a brake (D-147) | (a) Every verdict the agent wrote in the brake's measuring window. (b) Only verdicts the operator marks | (a): wrongness is unknown at pause time | (a), D-240 |
| U9 | Draw order of the Verifier reserve, and where other agents stop | (a) The Verifier draws the shared part first, then its reserve. Others stop at budget minus reserve. (b) The Verifier draws only its reserve | (a): verification waits only when the reserve is spent (D-174) | (a), D-240 |
| U10 | Reconcile of a lost-response paid call (D-218) | (a) The operator enters the billed amount in the web. (b) The server reads the provider usage API | (a): PD G.2 gives provider keys no billing scope | (a), D-240 |
| U11 | H5-13 "no second paid call" against a lost response | (a) The first call settles at its reserved amount. The task may make one new call under a new reservation. (b) The task fails and waits for the operator | (a): the lost response gives no result, and the first call is already charged | Q4 (a), D-240: the task fails with "paid call lost". R3, D-241 |
| U12 | Which text goes to the Screener. Unflagged text never clears under D-237 U19 | (a) All text from untrusted sources (PM §9.2 list). (b) Regex-flagged text only. Unflagged text clears at write. (c) As (b), plus all imported and inbound feedback text | (c): PD G.3 screens flagged text, and PD H.3.2 screens imports | (c), D-240 |
| U13 | Screener cannot run (budget spent, outage) | (a) Text stays "not screened" and hidden. The brief counts it. (b) Regex floor only, then clear | (a): fail closed (D-121 R8) | B3 (a), D-240, with its test |
| U14 | How the worker masks secrets toward cloud models | (a) The SP1 scan module, with its pattern version, runs in the worker. (b) An engine call before each cloud send | (a): one pattern set, no extra call per request. SP1 then ships the scan as a shared module (X8) | (a), D-240. SP1 work |
| U15 | Request classes for routing (D-28): unset | (a) The four F.3 task types for the main agent. Sub-agents route per agent. (b) Per agent only | (a): F.3 already names the request kinds | (a), D-240 |
| U16 | Default level table | (a) Claude models at all three levels until the operator adds a local provider. (b) A local model at L1 from the start | (a): D-08 puts Claude first, and a new install has no local model | (a), D-240. Changed by D-245 (N4): the engine works with no model, and no spend by default |
| U17 | ntfy publish and subscribe auth | (a) ntfy access control: a publisher token for the server and a read token for the phone, both in PD G.2. (b) Open topics on the tailnet | (a): G.3 leaves a compromised tailnet device as residual risk | (a), D-240. Inside the inventory of Q7. Changed by D-245 (M7): push is optional |
| U18 | Worker supervision | (a) The server process watches a worker heartbeat and restarts it, in both install modes. (b) Compose health check in Docker, the CLI in standalone | (a): one mechanism for both modes (D-13). It adds the watch to the SP1 server process (X8) | Q13 (c), D-240. Default of 2 minutes and R5, D-241 |
| U19 | Purge in SP2 holders | (a) Drop every session of the project and scrub its LLM-call rows. Agents resume from handoffs. (b) Search and scrub matching text | (a): sessions are rebuildable ([call C126]), and a search can miss copies | (a), D-240. The operator accepts that this removes more than the named content |
| U20 | Split of the unattended loop (CA-24) | (a) SP3 runs the loop in the host. SP1 picks. SP2 gives brakes and the parking notice. (b) The main agent drives the loop through A2A tasks | (a): the consumer writes code (D-06), and the picker is atomic in SP1 (PM §6.4.1) | Q21 (a), D-240 |
| U21 | Path of sub-agent nudges into the brief | (a) The Scrum Master's `notify` writes brief notices shown in the main agent's voice. (b) MA gains `notify` and relays | (a): D-118 names the brief as the main agent's channel, so no new right | (a), D-240 |
| U22 | Daily report time: unset | (a) A project setting, default 07:00 project time. (b) At the operator's first sign-in of the day | (a): reports then arrive before work starts | (a), D-240 |
| U33 | Who builds the chat question text. PD C.7 step 4 says the approval service (SP2). PM §9.1 says "the server" | (a) The SP2 approval service builds it in the server process and passes it in `approval_request`. SP1 stores it with its hash. (b) SP1 builds it from the stored record and the code template | (a): PD C.7 places it in the approval service, which runs in the server process (overview K1) | B1 (a), D-240 |

### 8.2 Builder's

| Id | Item | Settled by |
|---|---|---|
| U23 | Content of each agent's instructions | Internal |
| U24 | Dispatch of events and schedules to sub-agents, ADK agent-tool wiring | Internal |
| U25 | Stall thresholds of the worker supervision | Internal. Settled by D-240 (Q13) and D-241 (R5). Settled by D-250 (B4-1): the watchdog is the main process of the worker container. The stall deadline is an installation setting, default 2 minutes with no heartbeat [D-250] |
| U26 | Reservation estimate and price table | [call K9]. Settled by D-250 (B4-15 a): an upper bound from a price table that counts every billable unit. The price is fixed on the reservation. A paid call whose cost cannot be bounded is refused [D-250] |
| U27 | Model order within a level, back-off timing | Internal. Stays Builder's. Confirmed by D-250 (B4-23) [D-250] |
| U28 | Resume of approval waits and in-flight tasks after a restart | S1 |
| U29 | Session store choice | S2 |
| U30 | A2A SDK, binding and card | S7 |
| U31 | Detection rule for "repeated loops" | Settled by D-250 (B4-16 b): the same tool, argument hash and result hash 5 times in one hour pause the sub-agent. The worker computes the hashes at call time and keeps only the hashes. The count is a project setting, set again after the pilot. The pause is a notice with one-click resume [D-250] |
| U32 | The new tests of section 7 join the step-5 case list | Internal. D-240 (B12) |

## Conflicts with SP1 or the register

| Id | Finding | Evidence |
|---|---|---|
| X1 | Resolved by register revision 3 (FL-21, FL-30, FL-50, FL-51). Each owner cell now reads SP1. FL-21 reads "SP1 surface", and SP2 serves the area behind it | D-237 U5, D-237 U7, D-237 U20. Register revision 3 applies D-237 |
| X2 | Resolved by register revision 3 (FL-31). FL-31 now lists SP1 as a producer. Sign-in lock notices go through ntfy | PD G.2.1 Throttling row |
| X3 | Resolved by D-240 (Q13, SP4 U4, Q19). Finding before the ruling: The register now holds worker supervision (FL-57), the D-219 activity data (FL-58) and host cost into reports (FL-59). Each owner is open (register F27, F28, F29). None of the three has an F section (register F12) | D-167, D-219, D-53. F.4 has no host-cost message (register F29) |
| X4 | Resolved by D-240 (E1, B1). Finding before the ruling: PD C.2.7 lists capture intake and Stale, Void, Late, Revoked records under the SP2 service. F.1, PD H.1 and the SP1 design give them to SP1. This design follows F.1. The question text is U33 | PD C.2.7, C.7, PM §9.1, F.1, `sp1-server-core.md` §1.1 |
| X5 | Resolved by D-240 (B2, Q29). Finding before the ruling: PM §9.2 says "server brakes". PD C.2.5 puts brakes in the agents layer. The SP1 design has no brake part | U6 |
| X6 | Resolved by D-240 (Q7). Finding before the ruling: F.8 Tokens issues connector, local tool and runner tokens, not the peer token of F.3 and G.2 (FL-48, register F34) | PD G.2, F.3, F.8 |
| X7 | Resolved by D-240 (Q4). Finding before the ruling: H5-13 expects no second paid call. D-218 charges a lost response and gives no result | U11 |
| X8 | Resolved by D-240 (Q6, Q29, SP2 U14, Q13). Finding before the ruling: Recommendations U4 (a), U6 (a), U14 (a) and U18 (a) add work to the ruled SP1 design. U4 (a) also moves A2A task state that the SP1 design lists as SP2's | `sp1-server-core.md` §1.1, §3.2 |

