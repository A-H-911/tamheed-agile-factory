# Tamheed Agile Factory product design: interface contracts

Part F of the product design. Read `00-overview.md` first for status and tags.
Every tool name, task type, event name, endpoint and message in this part is a [call] unless a row cites a decision.
D-37 names `ask_main_agent` only as an example. So that name is a [call] too.

## F.1 Sub-projects and their boundaries

| Sub-project | Owns | Tag |
|---|---|---|
| SP1 server core | Store, process engine, rules, gates, journal, git export, MCP tools | [D-99] |
| SP1 server core | Also: mirror, hook API, approval records and their checks, trusted-run jobs | [call] |
| SP1 server core | Also: the standby process of the standby add-on (off-home receiver, heartbeat watch, outage notice), the one F.8 surface and the token check against Keycloak, the trusted candidate build and the read of the deployed digest, purge completion across every holder | [D-237] [D-245] |
| SP1 server core | Also: the one identity inventory, the offline token check and the deny list (`05` G.2) [D-245]. The storage of SP2 state through engine tools and catalog settings. The refusal of the calls of a paused agent. The watch of the worker heartbeat. The verification cohort and the audit lists as read tools. The one runner client. The weekly readiness check. The backup and upgrade operation and its status. The scan module that the worker also runs | [D-240] |
| SP2 agents | Main agent, sub-agents, model routing, budgets, approvals (the approval service) | [D-99] |
| SP2 agents | Also: A2A task handling | [call] |
| SP2 agents | Also: the approval notices, the brakes and the parking notice of the unattended loop, the worker liveness signal and its deadline, and the one end-to-end phone delivery test | [D-240] |
| SP2 agents | Also: builds and screens the text of each feedback report | [D-248] |
| SP3 connectors | Claude Code and OpenCode connectors, `connect` and onboarding | [D-99] |
| SP3 connectors | Also: hooks, worktrees, local journal | [D-10] [D-104] [D-11] [call] |
| SP3 connectors | Also: `connect` and `connect --reauth` as one module, which SP6 ships inside the CLI. The loop driver of the unattended loop. The versioned host-floor table of the release bundle | [D-240] |
| SP4 web control plane and observability | Web UI in English and Arabic, views, OpenTelemetry export | [D-99] [D-18] [D-19] |
| SP4 web control plane and observability | Also: shows the standby state and the backup destination state | [D-237] [D-245] |
| SP4 web control plane and observability | Also: the Settings screens generated from the settings catalog, the setup wizard, the Keycloak screens, the connector settings and the add-a-machine screen, the secret screens, and the feedback screens of the installation | [D-245] [D-246] |
| SP4 web control plane and observability | Also: one telemetry exporter module in the server process, and the guides of the release bundle | [D-240] |
| SP4 web control plane and observability | Also: builds the web UI from M1. SP1 builds the API. SP1 holds the settings catalog and its API, and SP4 owns the screens | [D-248] |
| SP5 tamheed import tool | tamheed migration | [D-99] [D-246] |
| SP5 tamheed import tool | A separate tool outside the product. It reads tamheed, builds the F.7 snapshot and the fidelity report, and handles previews and the archive | [D-240] [D-245] [D-246] |
| SP6 distribution | Docker, brew, choco, the pipeline | [D-99] |
| SP6 distribution | Also: the Linux script and runner packaging | [D-20] [D-151] [call] |
| SP6 distribution | Also: packaging of the standby process, and the sandbox launcher image | [D-237] [D-245] |
| SP6 distribution | Also: the one manifest and the packaging of the release bundle, the restart of the agent worker, and the packaging of the runner client, the second ntfy instance and the weekly readiness check | [D-240] |
| SP6 distribution | Also: packages the separate import tool beside the CLI. Owns the one-machine free-path exit test at M3, with every sub-project contributing | [D-248] |
| SP7 feedback server | The feedback server: a separate server of the product repo with its own triage, its own Keycloak and PostgreSQL, registered installations and a moderated public status page (`01` C.2.12) | [D-246] |
| SP7 feedback server | Also: the server contract with the installations. SP7 is built in M5 | [D-248] |
| SP1 server core | Also: the pull of accepted reports from the feedback server into the product's own project | [D-246] |
| SP1 server core | Also: the feedback sender in the installation (registration, reports, status checks, security reports) and the pull: transport and state. The feedback server's Keycloak issues the installation's identity | [D-248] |

```mermaid
flowchart LR
    SP3["SP3 connectors"] -->|MCP tools| SP1["SP1 server core"]
    SP3 -->|hook protocol| SP1
    SP3 -->|A2A bridge tool| SP2["SP2 agents"]
    SP2 -->|engine tools| SP1
    SP1 -->|internal events| SP2
    SP1 -->|internal events| SP4["SP4 control plane and observability"]
    SP4 -->|control-plane API| SP1
    SP4 -->|control-plane API| SP2
    SP5["SP5 tamheed import tool"] -->|import API, export format| SP1
    SP5 -->|Screener calls| SP2
    SP1 -->|reports, status checks, pull of accepted reports| SP7["SP7 feedback server"]
    RUN["Trusted runners"] -->|runner protocol| SP1
    SP6["SP6 distribution"] -.->|images, packages, pipeline| SP1
    SP6 -.-> SP3
    SP6 -.-> SP4
    SP6 -.-> RUN
```

| Boundary | What crosses it | Section |
|---|---|---|
| SP3 to SP1 | MCP tools, hook protocol | F.2, F.4 |
| SP3 to SP2 | The A2A bridge tool, A2A tasks | F.3 |
| SP2 to SP1 | Engine tools under an agent principal, internal events | F.2.8, F.6 |
| SP1 and SP2 to SP4 | Control-plane API, internal events, telemetry | F.8, F.6 |
| SP5 to SP1 | Import API, export format [D-246] | F.7, F.9 |
| SP1 to SP7 | The pull of accepted reports [D-246]. The sender: registration, reports, status checks and security reports. SP7 owns the server contract [D-248] | F.9 |
| SP1 to runners | Runner protocol | F.5 |
| SP6 to all | Images, packages, pipeline stages | F.10 |

## F.2 MCP tools (SP3 and A2A peers to SP1 and SP2) [call K5]

Common contract:
- Every tool call carries the MCP token. The token binds one project and one actor. [D-15] [D-26] [D-48]
- No MCP tool can approve. The MCP token can never approve. [D-26]
- A write names the revision it read. A changed item refuses the write. Sprints, releases, process templates and memberships carry a revision too. [D-31] [D-192]
- A write returns a marker: inserted, updated or unchanged. A create carries a request id. A repeat returns the first item. [call C73]
- A write in a claim names its claim id. The server accepts it only while the claim is Active. A claim that is not Active allows these writes only (§6.4.2). (1) A `Verifying` claim allows the merge of the head that passed. (2) A `Verifying` claim on a chore Task allows the claimer's close of that Task after the post-merge pass. (3) Any non-Active claim allows the handoff write. (4) A Paused or Expired claim also allows docs and one push to the rescue ref `rescue/<ID>/<claim id>`. [D-121 R4] [D-203] [call C107] [D-119] [call C117]
- A refusal names the rule, the failed boundary and a next step. [D-121 R8] [call]
- Changing rules travel in tool results, not in descriptions. [D-87]
- Below the project's connector version floor, claims, writes and chat approvals are refused with "update the connector". [D-121 R8]
- Approvals, claims and jobs record the process-definition version in force for the project. Jobs are trusted run attempts and sub-agent tasks. The version is that of the D-204 process definition. [D-218] [call C127]
- When the reserved id range runs out while the backup destination is unreachable, the creation of a new item is refused with "id reservation needs the backup destination" (§9.2). [D-236] [D-237] [D-245] [D-248]
- A new id range waits for the destination's acknowledgment when a destination is set. With no destination, ranges are local. Changing or removing the destination first transfers the id high mark durably. [D-248]
- A former home server that returns with a lower epoch is fenced. It answers every write, claim and approval with "fenced" (§9.2). [call C125] [D-237]
- Live requests carry no server epoch. The answer to the first authenticated call of a connection carries it (F.4, F.5). [D-237] [D-240]
- The connector supplies the session id and the connector version as MCP headers, through a host header mechanism. The server binds each MCP call to its host session and connector version by them. A new M0 probe proves the mechanism (`06` H.4). [D-240]
- Fallback if that probe fails on a host: claim tools take a session id that the brief supplies, and the server refuses an id that matches no open session of that token. [D-240]
- MCP calls go from the host to the server directly, so the server is the wall for them. Each MCP write carries the client's highest seen epoch, a durable high-water mark on the machine. A server with a lower epoch refuses the write (D-231). This catches a restored older server, which would accept its own epoch. [D-252]
- The server also fences each MCP write by session id and enforces each tool's own claim rules. A write from a session that does not hold the claim is refused. Where no trustworthy session id exists, tracked writes are refused. [D-252]
- A lost MCP write reply is never reported as "not sent". The next call reconciles it by its request id (D-121 R15). MCP writes do not queue while the server is down. The next brief lists what is unsent or unknown. [D-252]
- The server refuses the claims and writes of a quarantined session (F.4). [D-252]

### F.2.1 Read group

| Tool | Contract |
|---|---|
| `item_get` | One item with fields, links, state and revision. Optional as-of time |
| `item_query` | Items by type, kind, state, field, link, membership. Paged. Optional as-of time |
| `trace_query` | Links from one item, by link type and depth |
| `board_view` | One board or taskboard as columns of item ids and labels |
| `gate_report` | Gate and check results with populations for an item, sprint or release |
| `metrics_read` | One metric with its population |
| `brief_read` | The session brief: current item, obligations, approved lessons, notices, under a line budget |
| `approval_status` | The state of one approval request. Read only |

Tags: [call C74] [D-22] [D-30].

### F.2.2 Plan group

| Tool | Contract |
|---|---|
| `whats_next` | The next workable item for this actor, with the reason. Never claims it. The verification queue can be older than its target. The target defaults to 45 minutes, below the 1-hour bar of D-181, and the project can change it. Then it advises to wait, or to help clear the queue, before a new claim. This is advice: no claim is refused for it |

Tags: [D-06] [D-121 R5] [D-202] [D-218] [call C106] [call C119].

### F.2.3 Write group

| Tool | Contract |
|---|---|
| `item_create` | Create one item under the type's create rules. A Change Request needs its Change Set at create (§4.18). The Architect drafts a Decision, ADR or Risk with it, for the operator's approval (`03` E.2.8) |
| `item_update` | Change fields of one item. An edit of approved content must apply one entry of an approved Change Set (§3.18). Other edits of approved content are refused |
| `item_move` | Run one transition. Approval moves need a live approval record |
| `link_add`, `link_end` | Add or end one typed link. A link is never removed |
| (retraction) | A retraction names the record and is authorized against its original principal and delegated role |
| `discussion_add` | Append to an item's Discussion field |
| `items_batch` | Many single writes in one transaction. One marker per item. All or nothing |
| (compensating Change Request) | A Change Request revoked after some entries of its Change Set applied reads "partly applied, revoked". The Planner proposes one compensating Change Request at once. It cites the same Decisions, and its Change Set returns each target to a consistent plan. The operator approves it with AP-CR. If the operator rejects it, the plan and the mark stay |

Tags: [D-31] [D-124] [D-121 R1] [D-121 R11] [D-140] [D-163] [call C73] [call C93] [D-192] [D-203] [D-211] [call C123] [D-227].

### F.2.4 Claim group

| Tool | Contract |
|---|---|
| `claim_take` | Claim one item. Returns claim id, lease end, bound branch and worktree name. If worktree setup fails or its acknowledgment is lost, a retry resumes the same claim id. Incomplete setup shows, and is reconciled before a takeover |
| `claim_heartbeat` | Keep the lease alive. Also sent by hooks |
| `claim_resume` | Resume a Paused claim with one fresh lease. Return a `Verifying` claim to Active to push again. Its PR check is then void |
| `claim_release` | Push, write a handoff, and end the claim with reason released |

Tags: [D-101] [D-102] [D-104] [D-121 R4] [call C65] [call C94].

- Claim states: Active, `Verifying`, Paused, Expired, Ended (§6.4.1). A PR pass moves a code claim to `Verifying`. It allows only the merge of the head that passed, needs no heartbeat, and is not the session's active claim. The claim ends at Closed. The writes of a non-Active claim are listed in §6.4.2. [D-192] [call C94] [call C117]
- A chore Task has no Resolved state. Its claim goes from Active to `Verifying` at the PR pass. After the post-merge pass, the claimer closes the Task. That close is the one more write that the `Verifying` claim allows. [D-203] [call C107]
- A `Verifying` claim never expires. After the stall time (default 24 hours) with no merge, or no chore Task close, the Scrum Master lists it. The operator ends it. A takeover claim binds the same branch, and starts `Verifying` while the head keeps its PR pass, else Active. [D-203] [call C109]

- A chore claim sits on a chore Task under the repo's standing Chore enabler (§6.4.3). It binds a branch, needs a PR check and a passing test, and needs no Feature, seal or approval. [D-187]
- Sub-agent work without code uses an assignment claim (§6.4.1). It binds one item to one sub-agent principal. It has no branch, worktree or hook fencing. The server holds its lease. The agent worker renews it on each engine call. It never blocks a consumer session. [D-192] [call C92]
- The tool names `assignment_take` and `assignment_release` (F.2.8) and the renewal on each engine call are calls of this design. [call]
- Assignment claims cover Issues and Research Spikes without code (Analyst) and Lessons (Curator). Items with code keep code claims (`03` E.2). [D-192] [call C92]
- After a restore, a claim granted in the lost window answers "claim unknown after restore, claim again". A new claim binds the existing branch, as a takeover does (§9.2). [D-234] [D-237]
- The acknowledgment of worktree setup is a named F.4 message, safe to repeat. It also gives the connector the claim id (F.4). [D-240]
- A new session on the same machine takes over an Active claim at once only with positive evidence that the old session ended (its session-end event, or the connector's check that its process is gone), or with the old session's explicit handoff. The move is atomic from the expected owner. From then on the server refuses writes and heartbeats from the old session id. With no such evidence, the claim waits for its lease to end or for the operator's forced takeover in the web UI, and the worktree is reconciled (PM §6.4.1). [D-252]

### F.2.5 Evidence group

| Tool | Contract |
|---|---|
| `evidence_add` | Record a progress event, commit, pull request or document link |
| `verdict_report` | Record a verdict marked "agent-reported", with evidence. Never counts for Closed |
| `run_request` | Ask for a trusted run at the branch head of a claimed item |
| `handoff_write` | Store a handoff for the next session |

Tags: [D-107] [D-141] [D-134] [D-42].

### F.2.6 Converse group (the A2A bridge)

| Tool | Contract |
|---|---|
| `ask_main_agent` | Create the same A2A task that an A2A client creates. Returns the reply or a task id |
| `task_status` | Read the state and output of one A2A task |
| `task_reply` | Answer an input-required task with text. Never an approval |

Tags: [D-37] [D-07] [D-26].

### F.2.7 Feedback group

| Tool | Contract |
|---|---|
| `feedback_propose` | Create an Outbound Feedback item in Proposed. Sending it to the feedback server needs AP-FILE in the web UI [D-246] |

Tags: [D-63] [D-68] [call C18].

### F.2.8 Engine tools for sub-agents (SP2 to SP1)

The Who column below is generated from `../process/process-definition.yaml` (D-230). Sub-agents in the agent worker call the same read and write tools as scoped engine calls, under their own principal. The server authenticates each call. These tools are not on MCP. [call K2] [D-167] [D-178]

| Tool | Who | Contract | Tag |
|---|---|---|---|
| `approval_request` | MA | Create an approval request with code, items and content hashes | [D-121 R6] [D-136] |
| `backlog_apply` | MA | Apply a restructuring the Planner proposed, up to the project's daily cap (default 10 moves: items whose parent or Area Path changes). Above the cap, each further move needs AP-MOVE. Each applied batch shows in the daily report with a one-tap undo | [D-125] [D-199] [call C104] |
| `impact_report` | AR | Write a change-impact report from trace queries | [D-163] |
| `release_create`, `version_propose`, `notes_draft` | RM | Create a release iteration. Propose the version. Draft notes in English and Arabic | [D-164] [D-52] [D-81] |
| `stabilization_set`, `candidate_prepare`, `deploy_record`, `go_prepare` | RM | Keep the stabilization list. Coordinate the candidate build, manifest and builder provenance. Record deployment receipts with their source. `deploy_record` never moves a promotion row: rows move only on what the mirror observes (§6.5). For an observed receipt, SP1 reads the deployed digest on the target. Prepare the AP-GO request | [D-164] [D-175] [D-179] [D-180] [D-129] [call] [D-235] [D-237] |
| `combined_run_request` | RM | Ask for the combined run on the candidate manifest. Never waived or forced | [D-169] [D-175] [D-176] |
| `estimate_set` | PL | Set an estimate with its source: default or actuals | [D-138] |
| `sprint_create` | PL | Create a sprint with dates, capacity and a proposed Sprint Goal: one short text. AP-SEAL approves the goal with the members | [call C29] [D-192] [call C98] |
| `restructure_propose` | PL | Propose re-parent, rank and repo moves | [D-125] |
| `report_write` | SM | Write the daily report or an event report | [D-117] |
| `notify`, `impediment_open`, `outcome_propose`, `approval_rank` | SM | Notices, Impediment issues, close outcomes, queue rank. During an away plan an outcome that does not match the plan and the D-120 rule applies as Returned | [D-117] [D-120] [D-198] [call C72] [D-227] |
| `trusted_run_start` | VE | Start a trusted run at a commit | [D-134] |
| `pr_check_record` | VE, OP | Record a PR check bound to the head commit. The operator records it through web approval in F.8. The journal and reports mark it "operator-verified". Only a head-bound PR check satisfies the merge hook | [D-105] [D-121 R7] [D-185] [D-203] |
| `verdict_write` | VE, OP (through the web control plane) | Write a verdict citing a run or a commit. A Met verdict on a live Acceptance Criterion needs a linked Test Case with a current Pass, or an inspection record. A bare commit citation is refused for it | [D-85] [D-147] [D-186] [D-47] |
| `inspection_record` | VE, OP | Record an inspection of one criterion revision at a commit: what was checked, how, and the outcome. It is criterion evidence only and never satisfies the merge hook | [D-186] [D-203] [call C90] |
| `assignment_take`, `assignment_release` | AN, CU | Take or end an assignment claim on an item. The server holds the lease | [D-192] [call C92] |
| `screen_text`, `bundle_build` | SR | Screen text. Build a redacted feedback bundle | [D-121 R14] [call C18] |
| the cost reserve tool (SP1 names it) | any sub-agent | Reserve the cost of one paid call, in one project-store transaction. SP2 calls it before each paid call, under the principal of the agent that makes the call | [D-237] [D-240] |
| the cost settle tool (SP1 names it) | any sub-agent | Settle one paid call, in one project-store transaction. SP2 calls it after each paid call. SP1 accepts the call only from the principal and task that made the reservation | [D-237] [D-240] [D-241] |
| the Risk Retired proposal tool (SP1 names it) | AR | Write the Architect's typed proposal of Risk State Retired. The Verifier's move cites that record | [D-231] [D-237] [D-240] |

- `candidate_prepare` requests the trusted build. SP1 runs it as a sandbox launcher job (F.5). [D-237]
- D-237 added three engine tools, and the process definition now holds them (D-240). SP1 cost tools reserve and settle paid calls, in one project-store transaction each. SP2 calls them before and after each paid call. The Architect's typed proposal of Risk State Retired is the record that the Verifier's move cites (D-231). SP1 names the three tools. [D-237] [D-240]
- The two cost tools take the role "any sub-agent": the worker calls under the principal of the agent that makes the paid call. The Risk State Retired proposal stays with the Architect. The definition gains three `engine_tools` rows with no `e4` key. SP1 names the tools. [D-240]
- SP1 accepts a cost settle call only from the principal and task that made the reservation. [D-241]
- The worker has one credential. Each call names the agent principal and the task, and SP1 checks both (`05` G.2). [D-240]
- SP1 refuses the calls of a paused agent. [D-240]
- SP1 stores SP2 state through engine tools and catalog settings: task records, job records with their definition version, LLM-call rows, brake and pause state, routing and budget settings. SP2 owns the row shape. [D-240]
- For the product's own release, the CLI on the home server reads the running digest from the daemon and sends the receipt, as SP1's probe (`01` C.2.8). [D-240]

## F.3 A2A (consumers and peers to SP2)

| Rule | Tag |
|---|---|
| The server speaks A2A 1.0 for A2A peers | [D-37] |
| Only the main agent has an agent card. Sub-agents are not reachable | [F-01] [call] |
| Binding: JSON-RPC with streaming over server-sent events. Polling also works | [call] |
| Tenant and actor are checked again on every task resume, stream subscription and delegated engine call, not only on the first request | [D-171] |
| Auth: the connector's MCP token as a bearer token. A peer agent receives its own token | [D-15] [call] |
| The bridge tool and an A2A client create the same task type | [D-37] |
| An input-required task never carries an approval. Approvals go through F.4 or the web | [D-16] [D-26] |
| Push notifications to peers: not in v1 | [call] |
| A full agent queue refuses a new task in the D-121 R8 form. The refusal names the boundary and the last good contact, says "agent queue full" and gives a retry time | [D-121 R8] [D-237] |

| Task type (skill) | Purpose | Result |
|---|---|---|
| `converse` | A free request that needs judgment | Text reply, item ids, or proposed actions |
| `intake` | Turn a goal or document into proposed items | Proposed items for the operator's approval |
| `plan` | Break an item into children or plan a sprint | Proposed children or a sprint proposal |
| `explain` | Explain a refusal, a gate result or a brief notice | Text with rule ids |

Task states follow A2A: submitted, working, input-required, completed, failed, canceled, rejected. [D-37] [call]

## F.4 Hook protocol (SP3 to SP1) [call K6]

Every hook runs one local connector command. The command calls the server's hook API over HTTP and keeps the local journal.

| Message | Hook event | Server answer | Tag |
|---|---|---|---|
| `session_start` | Session start | The brief, enforcement level, unreachable level, contract status, notices. The settings of the connector and its repo, which the central UI holds. On the first authenticated call of a connection, the server epoch | [D-30] [D-74] [D-240] [D-245] |
| `pre_tool` | Before an edit, write, shell commit, push, merge or tag, and before the host question tool | allow, or deny with the rule and a next step | [D-10] [D-57] [D-101] [D-104] [D-105] [D-240] |
| `post_tool` | After a tool | Progress facts and active hours | [D-71] [D-107] |
| (host-spend observation) | When the host exposes its spend | SP1 records the spend with the cost record | [D-53] [D-240] |
| (worktree setup acknowledgment) | After the worktree setup of a claim | A named message with claim id, worktree id and machine. Idempotent per claim and safe to repeat. It also gives the connector the claim id | [D-240] |
| `approval_capture` | After the host question tool | Accepted, Stale, Void, Late, or refused. A mismatch of shown text, choices or ids routes the request to web approval | [D-16] [D-26] [D-121 R6] [D-171] |
| `git_ping` | After push, merge or tag | Fetch scheduled | [D-56] |
| `heartbeat` | Timer while a claim is Active. A helper process per host session sends it [D-252] | Lease end. On the first authenticated call of a connection, the server epoch | [D-102] [D-240] [D-252] |
| `handoff` | Compaction and stop | Stored, or a request to write one | [D-42] |
| `contract_report` | Connector start, which is each host session start [D-250]. It comes before the session's first tracked write [D-252] | Chat approval on or off for this host version. A failed or unclear result turns chat approval off for that host in that session, even if an earlier session passed. Web approval stays [D-250]. A failed enforcement-hook self-check, or no report, quarantines the session [D-252] | [D-74] [D-250] [D-252] |
| `drift_report` | Connector start and a timer | Drift event when protected files changed without approval | [D-132] |
| `replay` | After an outage | Only the facts that the connector records are applied. MCP writes never enter the journal [D-252]. After a restore, every record from a lower server epoch goes to the replay inbox, facts and runner results included | [D-121 R9] [D-231] |

Contract:
- `approval_capture` carries the approval token. No other message does. [D-26]
- The server accepts a captured answer only with the operator's Keycloak delegation for that machine, bound to the exact question. The delegation lasts 12 hours. When it expires, the approval waits in the web inbox. [D-245]
- The capture names the server-built request id. A capture without it is refused. [D-121 R6]
- The capture carries a hash of the shown question text, choices and item ids. The server compares it with its stored request. A mismatch refuses chat approval for that request. [D-171]
- Approval credential test: spike S4 tests, per host and per operating system, whether a model-run command can read the approval credential, or call the connector's capture path or its local socket without the operator. Where either works or stays unproved, chat approval is off on that host and system (web approval only). If it fails everywhere, chat approval returns to the operator for a redesign. [D-252]
- On a fail-closed host, a hook failure or timeout blocks. The deny text names the boundary and the last good contact. [D-29] [D-121 R8]
- On Claude Code the connector sets `onFailure: "block"` on every enforcement hook. A per-host contract test proves denial, timeout, crash and a missing registration on each supported version. A version that fails is left out of the published floor table (`01` C.2.9). Spike S24 tests it. [D-252]
- A session sends its initialization and contract report before its first tracked write. With no report, its writes are refused. A failed enforcement-hook self-check quarantines the session: SP1 refuses its claims and writes. Reads, repair, handoff and the rescue push (under its existing rules) stay open. An Active claim of that session is paused. The brief says why, how to repair, and that SP1 cannot stop local file and git writes on that machine. A failed chat-capture check alone only turns chat approval off. [D-252]
- Quarantine is per session id: a new session that passes its checks starts clean. Missing or unverifiable proof keeps the quarantine, also under a new session id. [D-252]
- OpenCode session gate: the first tracked action of each new session id is held until that session is initialized (brief, contract test, epoch read). Spike S22 proves that the signal comes before the first tool call. It runs first in the spike plan. If no reliable gate exists, OpenCode sessions do no tracked work (read and web approval only) until a later host version gives one, and the row returns to the operator (`01` C.2.9). [D-252]
- At each session start, when the start hook runs it, the trusted CLI checks the connector package against the signed list (`01` C.2.9). A mismatch or missing signed data quarantines the session until a repair. After an upgrade each session rechecks the loaded version. A host version that is not in the floor table, or that fails its enforcement-hook checks, quarantines its sessions. [D-252]
- On OpenCode, which has no start hook, the package check runs in the initialization of each session (the session gate above), which calls the trusted CLI for every session, read-only ones included. SP1 takes the result from the trusted CLI's own check, bound to the session, not from the connector's report. [D-252]
- A host build older than the floor, and a rollback to an old build, quarantine their sessions, as a host version that is not in the floor table does. The server holds the quarantine, with the rules of a failed self-check above. A failure of the chat-capture check alone only turns chat approval off. Such a build does not run "soft enforced". [D-252]
- "The connector command", "the upgrade command" and "the trusted CLI" are one program: the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240 Q22). [D-252]
- The classifier of compound shell commands is the connector's `pre_tool` (SP3). Hooks cannot deny local writes on a path that they cannot see, so turning the feature off closes the path (`01` C.2.9). Where it cannot be turned off, SP1 refuses the session's tracked server operations, and the brief states that local file and git writes on that path are not stopped. [D-252]
- Token refresh: the connector command refreshes tokens and keeps its refresh credential in the OS credential store. The host MCP config holds no token. On Claude Code, `headersHelper` asks the connector command for a fresh token on each connection. If a refresh cannot run (credential store or connector failure), tracked work stops and the screen shows the repair. No long-lived token is placed in the host config (`05` G.2). [D-252]
- Keycloak down while the server is up: an unexpired, non-denied token keeps working, since SP1 checks tokens offline. After it expires, the session is fail-closed: no claim, no write, no tracked work. The "queue facts" level is not used, because the server is reachable. An unauthenticated health read gives the session the "sign-in service down" message for its brief. The heartbeat stops, so the lease of the Active claim runs out. [D-252]
- Hooks also see MCP tool calls where the host fires them, as a second wall and to record outcomes. Spike S23 proves it on both hosts. A host path that hides MCP calls from hooks follows the unseen-path rule of `01` C.2.9. [D-252]
- The heartbeat helper renews only while it can prove that its session still owns the claim. When ownership or liveness is unknown, it stops and the lease runs out. [D-252]
- Worktree binding: for a code claim that needs a worktree, tracked writes stay blocked until the session works in that worktree and its write targets are checked. If the host cannot move the session there, the operator starts a new session in the worktree folder, and it takes over the claim through the resume and takeover rule (D-252 P12). In the unattended loop, a failed restart parks the work. A missing or broken worktree is repaired without switching the main checkout. [D-252]
- With the server unreachable, the per-consumer level decides: queue facts and replay, or block tracked work. Block is the default. [D-11] [D-14]
- The per-consumer unreachable level is a server setting per connector actor. The `session_start` answer carries it, as it carries the enforcement level, and the machine caches it. With no cache the connector blocks. [D-240]
- Claims and approvals never queue offline. [D-121 R9]
- The hook check of a commit, push or merge names its claim id. [D-121 R4]
- Every message carries the connector version. The server applies the version floor. [D-121 R8]
- The pre-check denies a question-tool call that already carries answers. The post-check refuses timeout answers and unknown shapes. [call]
- Each record that the connector queues carries the server epoch it last saw. Live hook requests carry no epoch, but answers do. Each MCP write carries the client's high-water epoch, and a server with a lower epoch refuses it (D-252 P5, which amends "requests carry no epoch" for MCP writes). How each host carries it is open for S17, S23 and the LLD. [D-252] The answer to the first authenticated call of a connection carries the server epoch. For a connector these calls are `session_start` and `heartbeat`. [D-231] [D-237] [D-240]
- A connector stores the highest epoch it saw and refuses a server with a lower one, before its first write. A re-authentication reads the epoch again. [call C125] [D-237] [D-240]
- The client receives the current epoch with its token at enrolment (F.8 Tokens). [D-241]
- A hook check that names a lost-window claim receives "claim unknown after restore, claim again" (F.2.4). [D-234] [D-237]
- `pre_tool` also covers the host question tool. The server checks the request id and the text hash before the dialog shows. [D-240]
- The host-spend observation has a version. SP3 reads the spend, SP1 records it with the cost record, and SP4 shows it. The label "Tamheed Agile Factory only" applies only when the host exposes no spend. The contract covers duplicates, missing values and the anchor of each amount. [D-240]
- Host spend that fits no single item shows as "unattributed host spend" of the project. [D-241]
- Agent hours are the sum of the gaps between the hook events of a session. Each gap is capped at 5 minutes. The hours are booked to the session's active claim. [D-240]
- The release-finish `pre_tool` check denies a push to main when the remote main is not at the expected head. The mirror stays the record. [D-240]
- Deny texts and notices that hooks show are in controlled English, with rule codes. [D-240]
- The local journal replays in one order per repo. Each repo's records replay in local write order. A refused or stuck record stops only its repo, which shows "blocked" in the brief and on the health screen. [D-250]
- The local journal has an age cap (default 7 days) and a size cap (default set in the LLD from a measurement). Both are settings. At either cap no new tracked work starts on that machine. An unacknowledged record is never deleted, except by a purge or the operator's recorded discard. [D-250]
- OpenCode protected files (D-132): every `opencode.json` and `opencode.jsonc` at any depth, the same files under each `.opencode/`, every `.opencode/plugins/` directory, and each local plugin directory that one of those files names. Spike S3 lists OpenCode's real load paths, including files that a plugin imports and symbolic links, and the list follows S3. Config outside the repo cannot be protected: a change there shows as drift in the brief and on the health screen. The AGENTS.md pointer section stays unlocked by an active item (D-132 class two). Agents, commands and skills under `.opencode/` stay free. [D-250]
- Host memory that the connector writes: the pointer, the promoted lesson files and one rules file per host. It never writes host auto memory, other instruction files, global files or user text, and never reads or scans private host memory (`01` C.2.9). [D-252]
- The per-host rules file is committed beside the pointer, managed by the connector and protected on both hosts: a change always needs the operator's approval (D-132 class one). Its edit rides in the upgrade approval. A user edit stops and shows the drift; the connector never overwrites it. [D-252]
- Fallback if S3 shows that the connector cannot block a change on OpenCode: the drift hash catches it at session start and before a commit, and tracked work stops until the operator approves. [D-250]

## F.5 Runner protocol (SP1 to trusted runners) [call K7]

| Message | Direction | Content | Tag |
|---|---|---|---|
| `runner_register` | runner to server | Platform, labels, version. Uses the runner token | [D-151] |
| `job_lease` | runner to server | Long poll. Returns one job or nothing. The answer to the first job lease of a connection carries the server epoch | [call] [D-240] |
| `job_fetch` | runner to server | Read-only fetch of the job's commits, and the artifacts named by digest for a combined job | [D-152] [D-56] [D-175] |
| `job_heartbeat` | runner to server | Keeps the job lease | [call] |
| `job_report` | runner to server | Per Test Case: case id, case revision, automation reference, outcome (pass, fail, skipped). Also exit code, log digest, duration, resource use | [D-134] [D-171] |

| Rule | Tag |
|---|---|
| A job names the repo, the commit and the declared test command. It also names the Test Cases with revisions and automation references, the platform, the allowlist and limits, and the process-definition version | [D-134] [D-151] [D-152] [D-171] [D-218] |
| A Pass is current only while its pinned Shared Steps and Shared Parameters revisions, command, result adapter and test image are the current ones. A change makes each affected Pass not current. An open Task then returns to In Progress. A Closed item stays Closed. The next trusted run renews the Pass | [D-218] [D-121 R3] [call C127] |
| A skipped, missing or unmapped Test Case is unproven. It never counts as Pass | [D-171] [D-85] |
| A combined job carries the candidate manifest: each repo's source commit and artifact digest. Its report names the same manifest | [D-169] [D-175] |
| The server refuses a report whose manifest or digests differ from the job's | [D-175] |
| The server accepts a report only for the leased job, its commit and the runner token | [D-134] [call] |
| A repeated report with the same job id is idempotent | [D-121 R15] |
| Result order: for one case revision, a result on a later commit in ancestry wins. On the same commit, the result of the newer valid attempt wins. Arrival time never decides | [D-192] |
| Results on two commit lines that neither descends from the other never replace each other. Each check reads the result on the commit it needs | [call C95] |
| The home-server sandbox launcher speaks the same protocol. It runs on a second Docker daemon with no access to the server's daemon or volumes | [D-168] |
| The job report carries the result manifest of F.5.1 | [D-192] |
| A live Acceptance Criterion is Met only from one of two records (§7.3). One is a linked Test Case with a current Pass in a job report. The other is an inspection record. A job report alone never makes a criterion Met without that link | [D-186] [call C90] |
| Runner and CI output is a result, never a verdict. The Verifier writes the verdict, naming the criterion revision and the candidate manifest | [D-134] [D-47] [D-178] [D-203] |
| Each queued runner record carries the server epoch the runner last saw. After a restore a lower-epoch report goes to the replay inbox (§9.2). A runner stores the highest epoch it saw and refuses a server with a lower one. It learns the epoch from the answer to its first job lease | [D-231] [call C125] [D-237] [D-240] |
| The sandbox launcher runs the trusted candidate build as a job from mirror commits and records the output digest in the manifest (`01` C.2.8) | [D-237] |
| SP1 writes the one runner client. The launcher image and the runner package both carry it | [D-240] |
| The runner VM is a runner role. Each of its jobs runs in a disposable Linux VM with its own private Docker daemon. The job never gets the server's daemon or the sandbox's daemon (`01` C.2.8) | [D-241] |
| The pipeline writes test results with a CI token for one project. That token writes test results only | [D-240] |
| Job order across projects is round robin. A free runner takes the next project's oldest job that it can run. A job with no matching runner never holds its project's turn. The lease is atomic | [D-250] |

### F.5.1 Test-result ingestion contract

Each repo declares its test command, the result adapter and the report paths at repo intake (`01` C.2.9, F.8). A repo without them cannot close work items. The runner runs the command, then turns the framework reports into one result manifest. [D-192] [D-203] [call]

| Part | Contract | Tag |
|---|---|---|
| Result manifest | Versioned JSON. Holds manifest version, job id, repo, commit, adapter name and version, and one row per case: Automation Ref, outcome (pass, fail, skipped), duration. An adapter maps a framework error to fail. Also a digest of each raw report file | [D-192] [call] |
| Automation Ref | The framework's own full test id, as the adapter writes it. For JUnit XML: `classname` plus `name`. The Test Case stores the same string | [D-192] [call] |
| Adapters | One per framework, pinned and versioned. JUnit XML first: it covers pytest, Jest with a JUnit reporter, Maven Surefire and Go through a converter. Others follow on demand | [D-192] [call] |
| Currency | A change of the repo's declared command, result adapter or test image makes each affected Pass not current (F.5) | [D-218] [call C127] |
| Mapping | The server matches each Test Case of the job to a manifest row by Automation Ref. A case with no row is missing. A row with no case is reported, never counted | [D-192] [D-171] |
| Unproven | Missing, skipped, duplicate or unmapped refs never count as Pass | [D-171] [D-85] |
| Fail wins | A non-zero exit code, a report parse error or an empty report on a job with cases is a failed job, never a Pass | [D-192] [call] |
| Raw evidence | The runner sends the raw report files. The server keeps them under their digests | [D-192] [call] |
| Fixtures | Each adapter has known-good and known-bad fixtures in the pipeline. Known-bad covers a skipped case, a missing case, a renamed test, a duplicate ref and malformed XML. It also covers an empty report, and a non-zero exit with all cases passing. No known-bad fixture may read Pass | [D-192] |

- The known-bad fixtures are also the false-green oracle of the D-181 measurement protocol (`06` H.7). [D-192] [D-181]

## F.6 Internal events (SP1 to SP2 and SP4)

| Event | When | Main consumers |
|---|---|---|
| `item.changed`, `item.moved` | A revision or a transition | SP2 main agent and Scrum Master, SP4 views |
| `link.changed` | A link added or ended | SP4 views, exporter |
| `claim.changed` | A claim starts, pauses, moves to `Verifying`, expires or ends | SP2 Scrum Master, SP4 |
| `approval.requested`, `approval.answered` | Approval life | SP2 main agent, SP4 inbox [D-240] |
| `git.event` | Merge, revert, tag, untracked commit | SP2 Verifier, Scrum Master |
| `run.completed` | A trusted run reports | SP2 Verifier |
| `connector.unknown` | Expected connector checks stop. Shown as "enforcement unknown since last contact" unless evidence shows the connector disabled | SP4 health, brief |
| `budget.threshold` | 80% or 100% of a budget | SP2 router, SP4 |
| `agent.paused` | A brake or the operator pauses a sub-agent | SP4, brief |
| `snapshot.committed` | An export commit | SP4 health |
| (agent state event) | An agent changes state. The event carries ids and codes only. SP2 produces it for server agents. SP1 relays consumer agent states from hooks and claims [D-240] | SP4 |
| `health.changed` | A boundary fails or recovers | SP4 health screen |
| `release.row_changed` | A promotion row moves: Waiting, Main advanced, Tagged, Diverged, Tag elsewhere or Unknown (§6.5) [D-235] [D-237] | SP2 Release Manager and Scrum Master, SP4 |
| `release.go_lost` | After a restore, a tag on the exact tested commit of a candidate whose AP-GO was pending at the backup point reads "Go lost in restore" (§6.5) [D-235] [D-237] | SP2 main agent, SP4 inbox |

| Rule | Tag |
|---|---|
| Events carry project id, item ids, actor, revision and codes. Never titles or text | [call C47] |
| Events derive from journal rows. A consumer that restarts reads from its last journal position | [D-121 R1] [call] |
| A browser view is not such a consumer. On reconnect the UI reads its views again, then subscribes fresh | [D-240] |
| Events never change state. Only engine tools do | [D-121 R10] [call] |
| The `feedback.signal` observation is removed. Feedback goes to the feedback server (F.9) | [D-246] |
| A consumer binds each external side effect to the event id and its own identity. Effects are deduplicated, and an uncertain remote outcome is reconciled after a crash | [call] [D-121 R15] |
| SP1 keeps each consumer's position in the catalog. The position is keyed by a stable subscription name, not by a credential, so a key rotation keeps it. Each effect deduplicates by event id, so a crash between the effect and the position save repeats nothing | [D-250] |

## F.7 Export format (SP1 to backups, project moves and SP5, and SP5 to the import) [call K10]

```text
snapshot/
  manifest.json          format version, store schema version, template version, table list, digest per file
  tables/<table>.jsonl   one row per line, rows sorted by id
```

| Rule | Tag |
|---|---|
| One deterministic JSONL file per table, rows sorted by id | [D-38] |
| Canonical JSON: sorted keys, UTF-8, LF. An idle round trip gives zero diff | [call C37] |
| No wall-clock time outside row data. The commit carries the time | [call] |
| Written as a complete set. Temp leftovers are quarantined | [D-121 R10] |
| A purge rewrites only the purged project's branch of the snapshot repo and keeps a tombstone row | [D-128] [D-184] |
| The same format serves backup checks, restore checks, project moves and preview imports | [call K10] |
| The row shape of each table is published and versioned under the format version (F.11) | [D-237] |
| SP5 also produces an F.7 snapshot for the import (F.9) | [D-240] |

## F.8 Control-plane API (SP1 and SP2 to SP4)

| Area | Content | Tag |
|---|---|---|
| Projects and repos | Create, link a repo with approval, settings, templates, connector floors. The repo link captures the test command, the test platform, the result adapter and the report paths (F.5.1) | [D-59] [D-39] [D-121 R8] [D-203] |
| Items and boards | The same reads and writes as MCP, under the operator's principal | [call C41] |
| Product Goal | The operator marks one live Epic as the Product Goal. The backlog board and each sprint plan and AP-SEAL request show its Objective, or "no Product Goal" | [D-201] [call C103] |
| Flow views | Each card shows its age from its first In Progress state. It also shows a target finish time: start plus the 85th percentile cycle time of the last 20 delivered items of its type. Below 5 such items it reads "no data". The board shows the verification queue age against its target | [D-202] [call C106] |
| Definition of Done | A generated view per type that lists the existing Closed rules: rule T, criterion evidence and the merge verification. It adds no rule | [D-203] |
| Approvals | Inbox, answer, untick items of a set, revoke. A batch answer checks the ticked subset again in one transaction: each content hash and each rule between the ticked items. If one check fails, no item applies, and the main agent asks again with a diff (§9.1) | [D-12] [D-136] [D-121 R6] [D-192] |
| Away plan | AP-AWAY in the web UI or the chat. During the plan only a close outcome that matches the plan and the D-120 default rule applies. Any other proposal applies as Returned and is listed for the operator's return. No Split runs while the operator is away | [D-131] [D-198] |
| One-tap answers | AP-OPTOUT for a regression opt-out, shown in the inbox [D-240]. AP-MOVE for restructuring moves above the daily cap. A one-tap undo per restructuring batch in the daily report. The undo runs the inverse moves under their own rules and refuses the ones that now fail | [D-199] [D-200] [call C104] [call C105] |
| Unapproved tag | Accept the tag, or roll the release back. Acceptance is a journaled operator act with a reason, with no new approval code. The server refuses it while rel-combined-e2e or rel-unverified-merge fails on the tagged commit. A rollback reads "rolled back, not deployed", and the version is never used again | [D-209] [call C121] |
| Compensating Change Request | Approve or reject the Planner's compensating Change Request for a "partly applied, revoked" Change Request, with AP-CR | [D-211] [call C123] |
| Verification by the operator | Record a PR check marked "operator-verified" when the Verifier cannot run. Write criterion inspection records: criterion evidence only, never a merge unlock. Accept unverified-merge commits on a release ref | [D-185] [D-186] [D-189] [D-203] |
| Runs and agents | Agent runs, tool calls and messages, LLM calls and cost, brakes, stop and resume. The operator enters the billed amount of a lost paid call here | [D-18] [D-147] [D-240] |
| Health | Mirrors, credentials, forge, CI, providers, backups, enforcement, untracked work | [D-121 R8] [call C77] |
| Operations | Upgrade, rollback, restore, project move, purge, final import | [D-121 R13] [D-128] [D-240] |
| Feedback | Bundle review and AP-FILE. The one registration of the installation at the feedback server, after the operator approves. A refused report and its retry | [D-68] [D-246] |
| Feedback | The sending switch, off until the operator turns it on and the installation registers. Turning it off stops dispatch and retries at once and shows pending reports. Sending to a changed destination needs a confirmation [D-248]. The confirmation shows the old and the new address and the number of reports waiting [D-249]. After a new registration, this confirmation approves the move of the waiting ordinary reports to the new address [D-251] | [D-248] [D-249] [D-251] |
| Feedback | The operator starts the registration in Settings, and the device grant signs it in. At first registration the screen shows a recovery code once, for the operator to save outside the backup. A changed server address needs a new registration. A withdrawal from Filing Pending is local at once. It can be withdrawn at any time, with sending on or off; the withdrawal cancels its queued dispatch and retries in the same step, a later status poll never reopens it, and a server refusal shows "withdrawn here; server withdrawal refused" with a way to resolve it [D-251]. A report that was never sent reads "withdrawn", with no server step. Only when a send was tried and its reply was lost does it read "withdrawn here, and on the server at the next contact": the installation checks the server by request id at the next contact, and only if the server got the report does it also withdraw it there | [D-250] |
| Tokens | Every identity is a Keycloak identity. SP1 checks tokens offline and keeps its own deny list [D-245]. Enrolment of a client that has no token yet: the client shows a one-time code. The operator approves it on the signed-in web page. The server hands the token to the waiting client. No token text shows in the browser. This one enrolment serves `connect`, `connect --reauth`, the importer and a runner. For connectors, D-252 (X2) narrows it to Keycloak's device grant (row below) [D-252] | [D-15] [D-140] [D-151] [D-240] [D-252] |
| Tokens | The client receives the current epoch with its token at enrolment | [D-241] |
| Tokens | Each connector keeps two separate credentials, both Keycloak clients, enrolled by Keycloak's device code. The approval credential stays out of MCP. A spike proves both flows per host (`06` H.4 S17). Enrolment also returns the server epoch | [D-248] |
| Tokens | For a connector, tokens come from Keycloak by its device grant. The client keeps the device code, the screen shows the user code, and the operator approves on the signed-in page. Enrolment also returns the server epoch. Other clients keep the enrolment above | [D-252] |
| Tokens | A machine stays not linked until both clients of its connector are enrolled. SP1 refuses a client of a machine that is not fully enrolled. After a crash the same enrolment attempt resumes. Cancel or expiry revokes the clients that did enrol, in either order. If one credential is lost later, the machine returns to not linked until it is enrolled again | [D-252] |
| Stream | Server-sent events of F.6 for live views. On reconnect the UI reads its views again, then subscribes fresh | [call] [D-240] |
| Promotion rows | Each repo row with its state (§6.5) | [D-235] [D-237] |
| Go lost in restore | AP-GO asked again for the same manifest. An approval lets the tag count. A refusal makes it an unapproved tag (§6.5) | [D-235] [D-237] |
| Backup and standby | The backup destination and its copy ages, the recovery promise, the permanent warning with no destination. With the standby add-on: last heartbeat, the weekly readiness check, "no second machine" | [D-234] [D-236] [D-237] [D-245] |
| Settings | Every setting, readable and editable at its scope. The screens and the guide are generated from the one settings catalog | [D-245] |
| Settings | Before the settings catalog is built, each number is classed: a setting (the operator can change it, with a default), a protocol value (fixed by a contract), a measured fact, or a security floor. Only settings are editable. Protocol values, measured facts and security floors show read-only in the UI, so every configuration stays visible (D-242 constraint 3). A setting with a floor cannot go below it | [D-250] |
| Settings | SP1 holds the settings catalog and its API, SP4 the screens. Each setting also names the component that checks and applies it. The setup and local repair screens work while SP1 is down [D-248]. The CLI serves the setup wizard and the local repair screen as a small local page on the machine, so they work while SP1 is down. SP4 builds the screens, SP6 the CLI side [D-249] | [D-248] [D-249] |
| Setup wizard | Data folder, administrator account, backup destination, model provider, optional features, and the Keycloak server options that the Keycloak console does not hold. A named screen later edits, restarts and rolls back the Keycloak server options | [D-245] |
| Identity | Screens for everything an operator of this product needs from Keycloak. The realm is set up automatically | [D-245] |
| Connectors | The settings of each connector and repo. The server sends them at session start (F.4). An "add a machine" screen with the command and the one-time code. A local repair screen covers a connector that cannot reach the server. The UI shows when each connector last applied its settings [D-248] | [D-245] [D-248] |
| Chat delegation | The operator grants the 12-hour chat delegation for one machine in the web UI, after a fresh sign-in. The server keeps it. It ends at 12 hours, at sign-out in the web UI, or by a revoke on the machine's screen (`01` C.2.7) | [D-252] |
| Unlink, uninstall, lost machine | Approval of a connector `unlink` (one repo) or `uninstall` (the machine). Removal of a lost machine: its Keycloak clients are revoked here, with no claim of a local scrub. The revocation and the purge confirmation of an offline uninstall can also be done here (`01` C.2.9) | [D-252] |
| Connector upgrade | Approval of one upgrade: the signed package digest and the protected-file edits in each affected repo. The upgrade command can take the same approval (`01` C.2.9) | [D-252] |
| Health | "Sign-in service down" when Keycloak is down while the server is up | [D-252] |
| Secrets | Set, replace and revoke. A secret shows a status, never its value. The UI says when a removed secret is still valid at its issuer | [D-245] |
| Deploy receipt of the product's own release | The CLI sends the receipt with a local-tool token, one receipt per deployment attempt id. It lists the running digest of every required service. The release reads "observed" only when all match the manifest (`01` C.2.8). The release channels are the environments of the product's own project. Production is the home server that runs the release | [D-241] [D-247] |
| Purge state | One purge state, plus the names of the holders that have not confirmed | [D-240] |
| Purge state | The operator may mark a holder "lost or destroyed" with a reason, with a fresh sign-in (`05` G.8) | [D-241] |
| Write-scan pass | The false-positive pass of the write scan (§9.2) | [D-240] |
| Reports | The daily report and report snapshots | [D-240] |
| Restore drill record | The drill record of `05` G.6.1 step 9 | [D-240] |
| Restore drill record | The one-machine drill record keeps the loss, the confirmation, the lost window, the first claim and the last repo able to claim. Only the outage notice drops | [D-248] |
| Audits | The Verifier-written test audit and the release audit. SP1 computes the D-181 verification cohort, the release audit sample and the Verifier-written audit list from the journal, as read tools. SP4 shows them | [D-240] |
| Migration | The generic import of a snapshot into a new project, the final import and the switch state. Previews, the fidelity report and the archive belong to the separate import tool (F.9) | [D-240] [D-245] |
| Activity marks | The UI sends activity marks to an endpoint, each with the project and the screen's activity. SP1 journals active intervals | [D-240] |

| Rule | Tag |
|---|---|
| REST with JSON under a versioned path | [call] |
| The operator signs in through Keycloak, as `05` G.2.1 describes. AP-FILE, AP-OPS and the lost-holder attestation ask for a fresh sign-in by step-up | [D-68] [D-192] [call] [D-245] |
| The server returns codes and parameters. The UI renders English and Arabic text | [D-19] [call] |
| The D-204 process definition holds every code with its parameters and English text. SP4 adds Arabic. A code with no Arabic text fails the build | [D-240] |
| Rendering: sanitized HTML, a strict Content Security Policy, attachments served from an isolated origin, CSRF tokens on every change | [D-171] |
| Attachment origin: a second port on the same host name serves attachments only. Each link carries a short-lived signed token. The browser also sends the session cookie to that port. The attachment listener ignores it, and HttpOnly keeps script away from it. The attachment port also sends download-only, a sandbox content policy and no-sniff, as a second wall. The listener is part of the same SP1 service | [D-250] |
| Control-plane streams re-check the session and project on each subscription | [D-171] |
| The UI ships inside the server image, so UI and API versions always match | [call] |
| SP1 owns this one versioned surface, the web sessions behind the Keycloak sign-in, the token check against Keycloak and CSRF. SP2 areas sit behind it. SP4 owns the UI | [D-237] [D-245] |

## F.9 Migration interfaces (SP5) and the feedback server (SP7)

The separate import tool of SP5 reads tamheed, builds the snapshot and the fidelity report, and handles previews and the archive. The product keeps a generic import of a snapshot into a new project, and the `connect` switch step. [D-245] [D-246]

| Interface | Contract | Tag |
|---|---|---|
| `import_preview` | The separate import tool [D-245]. Import the repo's committed tamheed JSONL, read at a pinned schema. The tool loads each preview into a read-only preview project through the import API [D-248]. Never open a copy through tamheed. A census of package data across all branches and worktrees runs before each preview. Repeatable. A preview masks a write-scan hit and lists it | [D-40] [D-218] [D-240] |
| Fidelity report | Built by the separate import tool [D-245]. What mapped, what was split, what needs a mitigation. One line per D.3 row that applies | [D-40] [F-12] |
| `import_final` | One final import on the operator's command, at a slice boundary. The command is an AP-OPS approval: web only, with a fresh sign-in. tamheed stays the writer of record. The order is: the final import, then the repo link with AP-PROC and `connect`, then the switch, then the archive. The plugin disable of the switch is the freeze. The final import refuses while a write-scan hit is neither fixed in tamheed nor passed by the operator. The archive is a tagged commit plus a zip, made only after the switch passes (`06` H.3) | [D-40] [D-203] [D-208] [call C111] [D-240] |
| Re-import | Every re-import compares against the previous final import and lists each difference, so no write between the two is lost silently. After a failed switch, the new final import loads a new project. The comparison lists each tamheed change and each write in the previous project. The previous project is retired, kept and not purged, after the operator confirms | [D-208] [call] [D-240] |
| Import API | Takes an F.7 snapshot and loads it into a new or throwaway project | [D-237] |
| Import records | The product keeps the final-import baseline and the comparisons in the project, as generic import evidence keyed by an import id, not a tamheed-specific API. The separate import tool reads it only with an explicit read permission | [D-250] |
| Import ids | An import takes every id from a reserved range, as any item does. A load that needs more ids than the reserved range holds is refused whole before any write, with "id reservation needs the backup destination" [D-248]. A retry gives the same ids to the same rows | [D-234] [D-236] [D-240] |
| Import ids | An import reserves its whole id allocation in one atomic step against a durable import id, and a retry uses it again | [D-241] |
| Importer | The separate import tool outside the product. It runs the census, reads the JSONL, builds the F.7 snapshot and the fidelity report, handles previews and the archive, and sends the snapshot to the import API. It gets its token by the enrolment of F.8 Tokens. The switch edits belong to the `connect` switch mode (`01` C.2.9) | [D-240] [D-245] |
| Import source | The operator names the source commit on the integration branch. The operator also names the production tag from the repo's git tags, or none, which gives "unversioned". The census lists each other branch or worktree with different package data, and each id that holds different rows on two branches, as fidelity lines for the phase 2 review. The import never merges rows from two branches | [D-240] |
| Pinned schema | The separate import tool pins package version 4.0.0 and its exact column set. It refuses any other version, and any file with a missing or unknown column. It maps each column that has a process model §3 field. Every other column becomes a fidelity line, and its value stays in the archive zip | [D-240] [D-245] |
| Preview project | An explicit preview exception: reads only, no claims, writes, approvals, snapshot push or off-home copy. It is a purge holder while it exists, and a named purge reaches it. Replacement deletes it with a journal entry. It is isolated from other projects, and a restore checks it against the purge records | [D-240] |
| Preview project | The old preview stays until its replacement and that replacement's fidelity report are both ready | [D-241] |
| Preview project | The separate tool loads each preview through the import API, with the D-240 Q17 isolation and purge rules and D-241 R12. The tool owns the phase 2 review report. The final import is AP-OPS through the API | [D-248] |
| Archive | The separate import tool tags locally under a reserved prefix, and the operator pushes the tag. SP1's mirror classifies that prefix as "archive, not a release". The zip becomes a project attachment. The write scan runs on it, and it is a purge holder | [D-240] [D-245] |
| Archive | Only a tag whose repo, name and target commit match a recorded archive is exempt from the unapproved-tag rule. A scan hit in the archive zip follows the final-import rule: the archive step waits until the hit is fixed in tamheed or the operator passes it | [D-241] |
| Switch commit | The operator accepts the switch commit as a chore with a reason, through the D-146 path | [D-240] |
| Mapping | The SP5 importer mapping table (`06` H.3.4), tested on the tamheed lab fixture. Source Alias keeps each tamheed id, and legacy id markers resolve through it. Requirements that span slices split per slice. Settled tamheed items import as legacy-settled. One project per repo: every package imports into it, each under its own Area Path. Source Alias is the package name plus the tamheed id | [call C23] [D-80] [D-215] [D-218] [call C124] [D-240] |
| Feedback server | A purpose-built server, separate from every installation, that belongs to the product repo. It holds the reports, the triage and the status itself. It runs its own Keycloak and PostgreSQL. SP7 designs and builds it | [D-246] |
| Server contract | The server contract is one versioned contract in the one interface catalog (`06` H.6.1). The rows below point to it. The LLD fixes the routes, the refusals, the request ids and the pull confirm | [D-250] |
| Registration | An installation registers once after its operator approves, and gets its own client identity. Registration is limited and revocable. Maintainers sign in to the triage UI through the feedback server's Keycloak. The feedback server's Keycloak issues the installation's identity [D-248]. After a restore, re-registration recovers access to earlier reports [D-248]. This needs the one-time recovery code (Recovery). A lost code means a new registration with no earlier history [D-250] | [D-246] [D-248] [D-250] |
| Registration | The installation's operator starts registration in Settings. The device grant signs it in. The feedback server creates one client per installation, never a shared client. New registrations per day have a cap, a setting. At the cap new registrations wait, and registered installations are not affected. Spike S21 proves the per-installation client creation (`06` H.4 S21). Fallback: maintainers issue single-use invitation codes in the triage UI. A changed server address needs a new registration | [D-250] |
| Recovery | At first registration the Feedback settings screen shows a one-time recovery code once. The operator saves it outside the backup. After a restore the new registration presents it. The feedback server links the earlier reports to the new client, revokes the old client and shows the event to maintainers. The code is then used up, and a new code shows. Attempts are rate-limited. Lost code: the installation registers as new, with no earlier history | [D-250] |
| Tokens | Installation tokens live 5 minutes and are checked offline, with the feedback server's own deny list. While its Keycloak is down, unexpired, non-denied tokens with a known signing key pass, and new sign-ins wait. Revoke in the triage UI always writes the deny list | [D-250] |
| Report | The installation sends the approved exact text with its client identity and a request id. A retry uses the same request id, and the write is idempotent. A refused report stays on the installation and is sent again (Quota guard). An identical retry returns the first receipt [D-248]. Different text under the same request id is refused and needs a new AP-FILE approval and a new request id [D-248]. A queued report goes only to the destination and security key it was approved for [D-250]. After a new registration, the H12 confirmation approves the move of the waiting ordinary reports to the new address. A waiting security report moves only if the key fingerprint is unchanged. A report whose send to the old server had a lost reply is first checked with the old server, so its history does not split [D-251] | [D-121 R15] [D-246] [D-248] [D-250] [D-251] |
| Security report | The installation encrypts a security report to the security public keys that ship in the product repo, and sends it on a separate route. The private keys never live on the feedback server [D-250]. A Feedback item of Feedback Kind Security is never public. It takes its own move on the encrypted route, never the ordinary filing move [D-248]. AP-FILE approves the exact redacted text and the private destination before encryption [D-248]. A failed encryption or a refused receipt leaves it pending [D-248]. A retry sends its stored encrypted bytes under the same request id [D-248]. It uses the same states as an ordinary report. Only maintainers with the security role see it [D-249] | [D-69] [D-240] [D-246] [D-248] [D-249] |
| Security key file | The format is age. A versioned key file in the product repo lists two or more security public keys, held by different security maintainers, so one lost key loses no report. Each release pins the file's fingerprint. Each report is encrypted to every listed key and names the key file version. Normal rotation: a new key in a new release, and the server accepts the old version for a set period, a setting. Compromise: a security maintainer revokes the old version in the triage UI, and the server refuses it at once. Installations keep their reports until the release with the new key is installed. A report refused for a revoked key is encrypted again under a new request id [D-250]. This needs no new AP-FILE approval. It uses only a verified pinned key file. The report's history records the old and the new key fingerprints. Never plaintext, never the old key. The approved key of a queued report is the approved key file of the release [D-251]. Failed key-file check: the report stays unsent with "security key check failed", shown on the health screen. A damaged key file is repaired from the signed bundle. A bad or revoked release key needs a new release. A report is never sent with an untrusted key, and there is no manual export [D-251] | [D-250] [D-251] |
| Security report on the server | The server keeps the ciphertext, its size, time and installation only. A security maintainer decrypts away from the server. The reporter sees the ordinary states, privately. Report Id holds the server's id. Advisory Id stays for a real advisory | [D-250] |
| Public status page | Moderated. Only what a maintainer publishes shows: a short title and the status. Report text, reporter identity and security reports are never public | [D-67] [D-246] |
| Public status page | A publish action per report, with a title that the maintainer writes. Unpublish at any time. The server refuses to publish a security report. Unpublish cannot recall copies that someone already saw | [D-250] |
| Limits | 256 KB per report and 50 reports per installation per day. Closed reports are kept for good. Each limit is a setting in the feedback server's UI [D-246]. The installation keeps a refused 51st report of a day and retries with the same request id at the reset time that the server gives, not at local midnight. The backlog shows. No retry when sending is off or the report is withdrawn [D-251] | [D-246] [D-251] |
| Quota guard | A total monthly budget, a setting set below the quota of the server's public address. It counts what the public address meters: requests and outbound bytes, including token calls, public page reads and refusals [D-248]. Near either limit the server refuses new reports with `server busy, try after <date>`. The installation keeps a refused report and retries, so nothing is lost. Status checks are daily. A test exhausts the quota and checks the retry after the reset [D-248] | [D-246] [D-248] |
| Quota guard | Two limits, each 80% of what the public address meters: requests and outbound bytes. The defaults come from the maintainers' plan (for ngrok free: 16,000 requests and 800 MB a month). Both are settings. Spike S19 measures real use. If the provider cuts the address first, installations see "unreachable" and keep the reports. No paid upgrade | [D-250] |
| Abuse | Revoke stops new reports and actions at once. Earlier reports stay visible to maintainers, marked "from a revoked installation", for an explicit dismiss or keep. Revoke is recorded and can be undone. Security reports stay with the security maintainers | [D-250] |
| Accepted reports | The maintainers' installation pulls accepted reports, outbound only, and creates Inbound Feedback items in the product's project. SP1 owns this pull. The pull is in v1 [D-248]. Each accepted report is imported once by its stable report id, also after a crash [D-248]. The ordinary pull reads ordinary reports only, never security reports. The maintainers' installation pulls as a service client with a pull-only role. The server keeps an accepted report available until the installation confirms a durable import, and sends it again until then [D-250] | [D-246] [D-248] [D-250] |
| Released | The notes of a tagged release list the ordinary report ids it fixes. The feedback server reads them and marks each report "released in version X". A security fix is never named publicly. A maintainer-only record links it. The feedback server reads release notes from the product repo's host that the maintainers configure (GitHub or Forgejo), through that host's release API [D-249]. For a security report, Released is set through the maintainer-only record, never through public release notes [D-249]. A public repo needs no credential to read release notes. A private or rate-limited host takes an optional read-only token, set in the triage UI. While the host is down, the server retries with back-off and shows "release status stale since". It never marks Released from notes it could not read. After recovery it reads every release since the last one processed [D-250] | [D-246] [D-248] [D-249] [D-250] |
| Statuses | Filed = the server's receipt. Received, Accepted and Declined are statuses that only a maintainer role sets. Declined is a Closed disposition. Released = a tagged release's notes name the report. The reporting installation verifies, reopens or withdraws through the server. An older or repeated status never undoes a newer one (process model §10). A report in Filing Pending can be withdrawn at any time, with sending on or off [D-249] [D-251]. The withdrawal cancels its queued dispatch and retries in the same step. A later status poll never reopens it. If the server refuses the withdrawal, the screen shows "withdrawn here; server withdrawal refused" with a way to resolve it. The withdrawal is local at once. A report that was never sent never leaves the installation, and shows "withdrawn" with no server step. Only when a send was tried and its reply was lost does the installation check the server by request id at the next contact, and only if the server got the report does it also withdraw it there [D-250]. Only the reporting installation and the maintainers read a private report and its full status. Anyone reads a published title and status [D-249] | [D-248] [D-249] [D-250] |
| Reporter actions | Verify, reopen and withdraw go through owner-only routes on the server. Each action carries an action id and the status it expects. If a maintainer changed the status first, the action is refused with "status changed, reload" | [D-250] |
| Redaction | A maintainer can redact a kept report. A record with no content stays: the hash, the actor, the reason and the time. The reporter is notified and told to rotate the secret. Backups and restores apply the redaction. An encrypted security report follows its own offline procedure | [D-248] |
| Redaction | The offline procedure: a security maintainer decrypts offline, redacts, encrypts the redacted text to the security keys and uploads it. The server replaces the ciphertext and keeps the no-content record. The record goes to the backup destination at once, so a restore applies it. The reporter is told to rotate the secret | [D-250] |
| Triage UI | Roles "maintainer" and "security maintainer". Maintainers sign in with Keycloak's own factors, as D-245 (K8) rules for an installation. The first maintainer comes from a one-time setup code on the server's local setup page, closed after use. Two security maintainers are recommended. Loss of the last one is recovered by a setup command on the host. The triage UI holds every setting and wraps the Keycloak actions, in English and Arabic. Report text shows as plain text, with no live links. No report body enters any log | [D-250] |
| Backup | A nightly backup to a private, encrypted destination set in the UI. The time is a setting; the LLD sets its default. Both databases and the Keycloak configuration are dumped together as one set and restored together. Revocations and redactions are also written to the destination at once, and a restore applies them before it serves. The deny list is in the backup. With no destination, the triage UI shows "no backup" | [D-250] |
| Hosting | The design requires only an always-on Docker host with a public HTTPS name. The maintainers choose the place. The pilot setup uses ngrok's free plan on the operator's machine (`01` C.2.12). The pilot keeps two separate Keycloak servers. If the machine cannot carry them, the feedback stack moves to another host, never to a weaker identity setup [D-248] | [D-246] [D-248] |
| Hosting | The feedback server is its own Compose project. The tunnel agent runs as a container on a separate entry network that holds only the feedback server's web service and Keycloak's public sign-in paths, never an admin console. Host exit: the maintainers may move the server to any Docker host with a public HTTPS name, for example Tailscale Funnel when ngrok stops. Installations use the address that the product repo publishes. Reports wait on the installation while the server is unreachable | [D-250] |

## F.10 Distribution interfaces (SP6)

| Artifact | Content | Tag |
|---|---|---|
| Server image | Server, agents, UI files. Published to GHCR | [D-20] [D-13] |
| Sandbox launcher image | Trusted-run launcher for the second Docker daemon | [D-134] [D-168] |
| Runner package | The runner for other platforms. The runner is a role of the CLI, so its tokens use `connect --reauth`. The package carries the one runner client that SP1 writes | [D-151] [D-240] |
| Import tool package | SP6 packages the separate import tool beside the CLI | [D-248] |
| Feedback server image | SP7 builds it. It ships in the same signed bundle: the pilot bundle during the pilot, the release bundle from the first public release. A consumer installation does not start it [D-250] | [D-246] [D-249] [D-250] |
| brew and choco packages | The `tamheed-agile-factory` CLI with bundled Python: the Compose stack and the setup wizard. Upgrade, backup, connect, `restore prepare` and `connect --reauth` (`05` G.6.1). Also the `connect` switch mode. One CLI with the bundled Python serves all three operating systems. The CLI serves the setup wizard and the local repair screen as a small local page on the machine, so they work while SP1 is down [D-249] | [D-33] [D-154] [D-234] [D-240] [D-245] [D-249] |
| Linux path | The images and an install script. The script installs the CLI too | [D-20] [D-240] |
| Claude Code connector | The plugin `taf` in the marketplace `tamheed-agile-factory`, in the product repo. Its MCP server is `taf`. During the pilot the marketplace is a local folder or a private git repo, tested first [D-248] | [F-03] [call] [D-240] [D-248] |
| OpenCode connector | An npm plugin package with an exact version | [F-03] [call] |
| Connector versions | Both connectors are pinned. Floating auto-update is off. The operator approves each upgrade: the signed package digest and the protected-file edits in each affected repo (`01` C.2.9) | [D-252] |
| Pipeline | Docker stages: lint, unit, property, integration, isolation, contract, e2e, build, publish | [D-17] [D-32] [call] |
| Checksums | Each release publishes a checksum for every artifact above, and a signed checksum list. One ed25519 key signs the list. The key is a file that the operator connects only to publish a release [D-245]. The CLI carries the public key and checks the list at install, `up` and `upgrade`. It pins images by digest. The trusted CLI also checks the resolved connector package on a consumer machine against the signed list of the installed release, from signed data kept outside the package (the pilot bundle when offline): at install, upgrade and `connect`, and at each session start when the start hook runs it. On OpenCode it runs in the initialization of each session (F.4) [D-252]. A mismatch or missing signed data quarantines the session until a repair [D-252] | [D-218] [D-240] [D-252] |
| Standby package | The standby add-on: the same CLI and server image, installed with a standby role. It packages the second ntfy instance and the weekly readiness check. It ships with the standby add-on, not in the M1 delivery list [D-248] | [D-240] [D-245] [D-248] |
| Release bundle | One signed bundle in English and Arabic. SP3 owns the versioned host-floor table. SP4 owns the guides. SP6 owns the one manifest and the packaging | [D-240] |
| Private channels | Before going public: private container images on GHCR only. The private npm scope goes. If GHCR private images stop being free, the pilot installs from the one signed bundle that the maintainer builds once and copies to each pilot machine [D-249]. The maintainer builds and signs one bundle once. It reaches each pilot machine by file copy, and each machine checks its digest and signature [D-248]. Public channels start at the first public release [D-248] | [D-240] [D-245] [D-248] |
| M1 delivery slice | At M1: the server image, the Compose stack with the second daemon, Keycloak and PostgreSQL, the launcher image, `up` with the setup wizard, `restore prepare`, `connect --reauth` and the Docker test stage. The standby package is not in the M1 delivery list. It ships with the standby add-on [D-248]. M6 adds brew, choco, the Linux script, the runner package, publish and signing | [D-240] [D-245] |
| `upgrade` and `backup` | `upgrade`: the CLI gets and checks the artifacts. The server takes AP-OPS and makes the copy. The CLI swaps the containers. The new server migrates at open. `backup`: the CLI asks the server for an immediate snapshot push and a consistent copy. Both resume from an operation id. SP1 owns the operation and its status | [D-240] |
| Pipeline credentials | Four: the signing key, the registry push, the real-host test login and the provider key. Each has a UI entry and a rotation path. The signing key is a file that the operator connects only to publish. The other three are Docker secrets on the home server. Only the home server publishes. Dev machines run every stage except publish. The D-241 (R17) fallback stays. Only the ruled publish path on the home server ever receives signing or publish credentials, and a test shows that no other trigger reaches them. Triggers, caching and the branch-to-stage map stay Builder's [D-250] | [D-240] [D-245] [D-250] |
| Real-store copies | Only the pipeline on the home server uses real-store copies, in a throwaway volume deleted after the stage. Dev machines use fixture stores. The copy is a holder in the purge holder list (`05` G.8) | [D-240] |

## F.11 Versioning and compatibility

| Surface | Rule | Tag |
|---|---|---|
| Product | One semver for server, connectors and images in a release. Every F.10 artifact carries the one release semver | [call] [D-240] |
| Older versions | Backward compatibility and migration from older Tamheed Agile Factory versions. Direct upgrade from any release of the current and the previous major. Older releases step through | [F-17] [D-240] |
| MCP revision | The server accepts the current revision and the older `initialize`-based one | [D-87] |
| MCP tools | Names and schemas stay stable across upgrades. Within a major, only additive changes | [D-87] [call] |
| MCP tools | The server sends `list_changed` on upgrade | [D-87] |
| MCP tools | A call from an older listing receives "tools changed, restart the host session" | [call C76] |
| MCP tools | A renamed tool answers "renamed to X" for one minor version | [call C76] |
| Connectors | Each project sets a minimum connector version. Below it, claims, writes and chat approvals are refused | [D-121 R8] |
| Connectors | Versions are pinned. After an upgrade each session rechecks the loaded version. On a failure the connector restores the last compatible signed version and reports it | [D-252] |
| Host versions | A host version that fails its per-host contract test is left out of the published floor table, so it is not supported. A host version that is not in the floor table, or that fails its enforcement-hook checks, quarantines its sessions until the operator restores a supported host or a compatible signed connector passes its checks. This holds for a host build older than the floor and for a rollback to an old build. It replaces "soft enforced" for such builds | [D-252] |
| Hook protocol | Versioned path. The server serves the current and the previous major | [call] |
| Chat capture | A contract test per supported host version. On failure, chat approval is off for that host. The test runs at each host session start. A failed or unclear result turns chat approval off for that host in that session, even if an earlier session passed [D-250] | [D-74] [D-250] |
| A2A | Version 1.0 on the agent card. The spike checks SDK conformance | [D-37] [call] |
| Runner protocol | Versioned. A runner below the floor receives no jobs | [call] |
| Export format | The manifest carries the format version. Readers accept the current and the previous major | [F-17] [call] |
| Store schema | Each file carries its version. Migrate at open after a consistent copy. Refuse a newer file | [F-17] [call] |
| Process templates | Template upgrades are offered to projects as a reviewed migration | [D-39] |
| Process changes | Never rewrite item data. Fields retire with values kept | [D-121 R12] |
| Process definition | Approvals, claims and jobs keep the D-204 process-definition version in force when they were written. An upgrade that changes the definition raises its version and never rewrites old records | [D-204] [D-218] [call C127] [call] |
| Upgrades | Run on a copy, then swap. Web approval only | [D-121 R13] |
| Bad upgrade | Fix forward with a patch release. Roll back only when the store is unreadable | [D-130] |
