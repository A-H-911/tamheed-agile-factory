# Tamheed Agile Factory product design: architecture

Part C of the product design. Read `00-overview.md` first for status and tags.
Names of tools, events and messages come from `04-interfaces.md`. They are all [call] unless a row says otherwise.

## C.1 Position

- Tamheed Agile Factory is a side agent for consumer coding agents. It records what the work is. Frameworks decide how the agent works. [F-11] [D-59]
- The main agent is the only conversational voice for consumers. Sub-agents work behind it. [F-01] [D-118]
- Deterministic MCP tools reach the process engine directly, without the main agent. The engine is the gatekeeper for those calls. [D-07] [D-192]
- It works beside ECC, Superpowers and other frameworks. In connected repos it is the tracker. [F-13] [D-58]
- One home server holds each project. One machine is the complete default install. In the pilot setup, the home server is the operator's always-on Mac Studio. [D-05] [D-13] [D-245]

## C.2 Components and responsibilities

### C.2.1 Server core and process engine (sub-project 1)

| Responsibility | Tag |
|---|---|
| Runs the process the operator accepted: types, transitions, links, gates, claims, sprints, releases, approvals | [D-150] [D-99] |
| Applies every move as one store transaction: revision, links, journal events, claim and approval rows | [D-25] [call C73] |
| Checks the revision each write names. Refuses a write on a changed item. Sprints, releases, process templates and memberships carry a revision too | [D-31] [D-192] |
| Checks a rule across items (a seal, a Go, a batch approval) again in the same transaction as the write | [D-192] |
| Runs gates and readiness checks with populations | [D-22] [D-135] |
| Never needs an LLM for a state move, a gate, rule T or an approval | [D-121 R14] [call K2] |
| Serves MCP tools, the hook API, A2A, approval intake and the control-plane API from the server process | [D-07] [D-37] [D-167] |
| Stays responsive when the agent worker stalls or restarts | [D-167] |
| Emits internal events to agents, the control plane and telemetry | [call] |
| Holds the claim leases and expires them. A server outage freezes leases | [D-102] [D-121 R4] |
| Holds the leases of assignment claims: sub-agent work without code and without a branch (§6.4.1). See `04` F.2.4 | [D-192] [call C92] |

- The engine is plain Python code. Sub-agents reach it only through its tool functions, never through SQL. [D-121 R10] [call K2]
- ADK agents run in a separate, supervised agent worker process with bounded queues. One install and one Compose stack still hold both. [D-167]
- The worker reaches the engine through scoped engine calls. Each call names its project and actor, and the server checks them again. [D-167] [D-171]
- The process template of a project is data: types, fields, states, transitions and link types are rows. [D-25] [D-39]
- An Active claim has a 30-minute lease. The connector renews an Active code claim by a heartbeat every 5 minutes. A `Verifying` claim never expires and needs no heartbeat (§6.4.1, `04` F.2.4). [D-237]

### C.2.2 Store: per-project SQLite and the server catalog

| Responsibility | Tag |
|---|---|
| One SQLite file per project holds items, revisions, links, journal, claims, approvals, runs and costs | [D-25] [D-09] |
| A small catalog file holds projects, repos, actors, token hashes, templates, outbound feedback and settings | [D-25] [call C18] |
| Custom fields live in a JSON column. List-valued fields are native | [D-25] [D-82] |
| Only the server opens the files. Every reader and writer has its own token | [D-121 R10] |
| One writer task per project. Readers use read-only connections | [call K4] |
| An SQLite authorizer per role refuses ATTACH and tables outside the role | [call K4] |
| Each file carries a schema version. The server migrates a file at open, after a consistent copy | [F-17] [call] |
| Disk full turns the server read-only and tells the operator | [call C77] |
| An operation that writes both the catalog and a project store carries one operation id. After an interruption it resumes from that id, and a repeated step changes nothing | [D-218] |

### C.2.3 Journal and git snapshot export

| Responsibility | Tag |
|---|---|
| Appends typed events. Corrections append. Nothing is removed except by a purge | [D-121 R1] [D-128] |
| One writer task owns the shared snapshot repo. Each project has its own branch in it. Project exports queue to the writer | [D-171] [D-155] [D-184] |
| A purge invalidates every queued push that holds purged content | [D-171] [D-128] |
| Exports one deterministic JSONL file per table, rows sorted by id | [D-38] [D-03] |
| Commits to the project's snapshot branch after write batches, at most once per minute | [D-38] [D-155] [D-184] |
| Writes canonical JSON: sorted keys, UTF-8, LF. An idle round trip gives zero diff | [call C37] |
| Rebuilds exports from the store as a complete set. Quarantines leftover temp files | [D-121 R10] |
| Pushes the project snapshots to the backup destination, with one branch per project, with a request id | [D-127] [D-155] [D-184] [D-121 R15] [D-248] |
| A purge rewrites and force-pushes only the purged project's branch. Other projects' history and recovery manifests stay valid | [D-184] [D-128] |
| Pushes at least hourly and after each write batch. The recovery promise follows the newest complete copy that passed a check | [D-182] [D-248] |
| The backup destination holds the project snapshots, the catalog copy, the recovery manifest and the id ledger. A standby machine, when present, receives copies. When they disagree, the backup destination is authoritative | [D-248] |

### C.2.4 Git mirror and forge adapter

| Responsibility | Tag |
|---|---|
| Keeps a read-only mirror clone of each linked repo, from its git remote | [D-56] |
| Uses a read-only deploy key for private repos | [D-56] |
| Fetches when a connector hook pings "pushed or tagged", and on a timer | [D-56] [call C71] |
| Pins every evidence commit under its own refs, so a force-push cannot remove proof | [D-107] |
| Turns git facts into git events: merges, reverts, tags, untracked commits | [D-121 R3] [D-146] [call C71] |
| Detects claim-fencing breaches after the fact, where the mirror shows them. It cannot refuse a push | [D-134] [D-178] |
| Records a git fact it cannot observe, such as worktree identity or a ref changed twice between fetches, as unknown | [D-171] |
| Feedback goes to the feedback server, not to the forge (C.2.12). The mirror and the forge adapter hold no feedback credential | [D-246] |
| The mirror classifies the reserved archive tag prefix as "archive, not a release" (`04` F.9) | [D-240] |
| The forge adapter supports GitHub with a free account and Forgejo. Both are tested in v1. If the Forgejo spike fails, v1 ships with GitHub only, and the second forge moves after v1 (`06` H.4) | [D-245] |

### C.2.5 Agents layer (sub-project 2)

| Agent | Responsibility | Tag |
|---|---|---|
| Main agent | Coordinator and gatekeeper, not the product owner: the operator is the product owner. Runs planning with the sub-agents, answers "what next", relays requests to the operator, applies approved moves | [D-06] [F-01] [D-201] |
| Analyst | Intake, requirements and acceptance criteria. Extracts stories, criteria, questions, assumptions. Splits per slice and per repo | [D-163] [D-80] [D-122] |
| Architect | Decisions and ADRs for approval, Constraints, Risks, design-gap triage, change impact, technical Spikes. Of the User Stories it creates only Non-functional stories, co-authored with the Analyst (§4.3) | [D-163] |
| Planner | What and how much: ordering proposals, splitting, estimates, capacity fit, sprint and release scope proposals | [D-165] [D-116] [D-138] [D-125] |
| Scrum Master | How the work flows: events, impediments, the sealed-sprint guard, close outcome proposals, reports, chasing approvals | [D-165] [D-117] [D-118] |
| Release Manager | Release iterations: version proposal, EN and AR notes, finish story, stabilization list, deploy and rollback records, Hotfix and Patch scheduling. Prepares Go | [D-164] |
| Verifier | Checks done-claims against evidence, checks pull requests, runs trusted runs, writes verdicts | [D-47] [D-103] [D-134] |
| Curator | Drafts lessons, conventions and skills. Runs the retrospective with the Scrum Master | [call C3] [D-117] [D-97] |
| Screener | Screens untrusted text. Builds and redacts feedback bundles | [call C3] [D-121 R14] [call C18] |

- The roster has 9 agents: the main agent and 8 sub-agents. [D-165]
- A sub-agent runs only when it is called: by the main agent, an engine event or a schedule event. The Gate B pilot measures calls and cost per closed story per agent. The Screener stays separate, as the boundary for hostile text. [D-197]
- The Architect owns technical Spikes and claims nothing. A consumer agent holds the code claim of each Experiment and PoC. [D-203] [call C113]
- The operator may also hold the code claim of a technical Spike. Gate A accepted this call. [call C116] [D-227]
- A sub-agent that works an item without code holds an assignment claim: no branch, no worktree, no hook fencing. The server keeps its lease (§6.4.1, `04` F.2.4). [D-192] [call C92]
- The Planner and the Scrum Master meet at planning and close. [D-165] [D-120]
- Each sub-agent can use its own model. [D-08]
- Each sub-agent has automatic brakes on rate, cost and repeated loops. The operator can stop any sub-agent at once. [D-147]
- Access levels per agent are in `03-agents-and-access.md`. The operator approved them. [D-153]

### C.2.6 Model router and budget guard

| Responsibility | Tag |
|---|---|
| Maps each agent and request class to a model level. The main agent classifies each request | [D-28] |
| Supports all local, all Claude, or mixed. Claude through an API key or a cloud provider | [D-28] [D-08] |
| Tracks cost per agent, item and sprint. Daily and monthly budget per project | [D-43] |
| Warns at 80%. At 100% stops paid models. Local models run until the operator raises the budget | [D-43] |
| Keeps a Verifier reserve slice of each budget that other agents cannot use. Holds verification only when the reserve is spent and only models below the floor remain | [D-133] [D-174] |
| Backs off on a provider outage, then uses the next model of the same level, else the task waits | [D-121 R8] |
| Uses ADK's LiteLLM adapter behind its own level table | [call K9] |
| The engine works with no model. The setup asks for a remote provider key, with a cost warning, or for a local endpoint. A Claude preset is offered. No spend by default | [D-245] |
| A new install uses one model for every agent (`00` A.7). The setup checks that choice against the Verifier floor | [D-245] |

### C.2.7 Approval service (SP2)

| Responsibility | Tag |
|---|---|
| Creates approval requests that bind a content hash and context | [D-121 R6] |
| Offers each request in the web inbox and in the consumer chat. The first answer wins | [D-12] [D-34] |
| Accepts a chat answer only from the hook capture, with the approval token | [D-16] [D-26] |
| A chat answer also needs the operator's Keycloak delegation for that machine, bound to the exact question. The delegation for one machine lasts 12 hours. When it expires, the approval waits in the web inbox | [D-245] |
| Turns chat approval off for a host whose contract check fails. The brief says so | [D-74] |
| The contract check runs at each host session start. A failed or unclear result turns chat approval off for that host in that session, even if an earlier session passed. Web approval stays | [D-250] |
| A failed chat-capture check alone only turns chat approval off. A failed enforcement-hook check quarantines the session (C.2.9) | [D-252] |
| The operator grants the 12-hour delegation in the web UI after a fresh sign-in, for one machine. The server keeps it. Nothing on the machine holds it. It ends at 12 hours, at sign-out in the web UI, or by a revoke on the machine's screen | [D-252] |
| Before the dialog shows, a pre-check asks the server whether the question may be answered in chat: a live delegation for this machine, and a request type that is not web-only. AP-FILE, AP-OPS and the other web-only approvals never go to chat. If not, or if the pre-check fails or times out, the question goes to the web inbox | [D-252] |
| The pre-check is not the authorization. At capture the server checks again the machine, the request, its type, the choices, the revision and the delegation | [D-252] |
| A spike tests, per host and per operating system, both ways a model-run command could approve: reading the approval credential, and calling the connector's capture path or its local socket without the operator (`06` H.4 S4). Where either works or stays unproved, chat approval is off on that host and system, and web approval stays. If it fails everywhere, chat approval returns to the operator for a redesign | [D-252] |
| Accepts AP-FILE and AP-OPS in the web UI only | [D-68] [D-121 R13] [D-128] |
| Records Stale, Void, Late and Revoked answers. Never applies a stale answer | [D-121 R6] [call C72] |
| Supports batch approvals with one hash per item | [D-136] |
| Applies an away plan: pre-answered seals and close outcomes only. A close outcome applies only when it matches the plan and the D-120 default rule. Any other proposal applies as Returned and waits for the operator's return. No Split runs unattended | [D-131] [D-198] |
| When push is on, sends phone notifications through a self-hosted ntfy server, reached through remote access. Push is optional | [D-131] [D-162] [D-245] |
| On iOS, instant delivery needs the upstream ntfy poll server. It receives only a message id and a hashed topic URL. The phone then fetches the content through remote access | [D-162] [call] [D-245] |
| After a missed notification, the web inbox still shows every pending request. On one machine the web inbox is enough | [D-131] [call] [D-245] |

- Approvals belong to SP2. [D-99]
- SP2 orchestrates approvals. SP1 holds the request records, the capture intake, the hashes, the batch re-checks and the Stale, Void, Late and Revoked records. [D-240]
- SP2 sends approval notices. SP1 sends the sign-in lock notice, when push is on. SP4 is the inbox that a notice opens. [D-240] [D-245]
- The SP2 approval service builds the chat question text in the server process and passes it in `approval_request`. SP1 stores it with its hash. [D-240]
- An approval request is a record in the SP1 store with its own states. The SP1 engine refuses an approval move without a live record. [call K3]
- ADK pause and resume only parks the conversation that waits for the answer. [call K3]

### C.2.8 Trusted runners and the sandbox

| Responsibility | Tag |
|---|---|
| Runs each repo's declared test command at the PR head and at the merge commit | [D-134] |
| Starts each run in a fresh container or a clean workspace at the exact commit | [D-152] |
| Gives no network, except a per-repo allowlist the operator sets | [D-152] |
| Gives no access to server data or other repos. Applies CPU, memory and time limits | [D-152] |
| Runs other platforms on a server-controlled runner of that platform, on the same machine or another. Until a matching runner registers, the affected verification stays blocked and visible | [D-151] [D-245] |
| Refuses to close work items in a repo without a declared test command | [D-134] |

- Trusted runs use a second Docker daemon on the home server, separate from the server's own Docker. [D-168]
- That daemon runs rootless, in a non-privileged container of the Compose stack, with a container runtime that allows nested Docker without privileged mode. Privileged Docker-in-Docker is never used. Spike S9 checks the choice. [D-192] [call]
- Fallback: a rootless daemon in its own small Linux VM. A VM takes the daemon out of the Compose stack, so it touches D-154 and D-168. Gate A ruled on it: the VM is used only if spike S9 shows that a rootless daemon cannot run in a non-privileged container. [D-192] [D-170] [call] [D-227]
- Spike S9 also runs on the free container programs of spike S15. The D-227 VM fallback applies to the sandbox. No fallback brings back an install mode with no Docker. [D-245]
- The sandbox stays core. The runner VM is installed only for a project whose tests need Docker inside a job. Unfamiliar code needs an explicit trust choice at repo intake (C.2.9). [D-245]
- The sandbox launcher talks only to that second daemon. It has no access to the server's daemon or volumes. It fetches code through the runner protocol. [D-168]
- The Windows runner uses a dedicated low-privilege account and a clean workspace. [D-168]
- Trust limit: unprivileged jobs, no daemon sockets or runner credentials inside jobs, no writable state shared across projects, CPU, memory and disk limits. One runner role is the exception: a job of the runner VM role below has its own private Docker daemon. [D-177] [D-241]
- On Windows the token-holding service identity is separate from the process that runs the tests. [D-177]
- In scope: the operator's own repos and their dependencies. Hostile third-party workloads are out of scope. They would need a VM. [D-177]
- For the product's own repo, the Docker-dependent stages and the combined end-to-end run execute on a runner VM as trusted runs. [D-241]
- The runner VM is a new runner role. Each such job runs in a disposable Linux VM with its own private Docker daemon. The job never gets the server's daemon or the sandbox's daemon. A new spike proves the role and decides where the VM runs: the home server first, else another runner machine. The spike reports to the operator (`06` H.4). [D-241] [D-245]
- Fallback if that spike fails, for the product's own repo only: the combined trusted run is the set of layers that run in the sandbox with no Docker. Docker stages stay marked pipeline evidence, and the release notes say so. D-173 and D-176 stay as they are. [D-241]
- The Release Manager builds an immutable release candidate. The version is set and committed before the build. [D-175]
- The candidate manifest names each repo's source commit and artifact digest. Any change makes a new candidate. [D-175]
- Before Go, a combined trusted run tests the candidate's exact artifacts from all repos together, for every release, single-repo ones included. [D-169] [D-173] [D-175]
- The runner reports a result. The Verifier then writes the criterion verdict, naming the criterion revision and the candidate manifest. [D-178] [D-47]
- A live Acceptance Criterion needs one of two kinds of evidence to be Met. One is a linked Test Case with a current Pass. The other is a Verifier or operator inspection record that says what was checked. A bare commit citation does not count. [D-186]
- Go stays blocked while any commit on the release ref came from an unverified merge, in scope or not (rel-unverified-merge, §6.6). The Verifier checks the merged range, or the operator accepts it. No Waiver and no AP-FORCE clears it. No forge write token is used. [D-189] [D-56] [D-134] [D-203] [D-227]
- Trusted build: the sandbox launcher builds the candidate from mirror commits and records the output digest in the manifest. A build from any other place is marked "operator-attested" in the manifest, the Go request and reports. [D-192] [call]
- The product's own release images: a probe checks a daemonless image builder under the sandbox limits (`06` H.4). If the probe passes, the launcher builds the images as a trusted build. If it fails, the pipeline builds the images and the manifest marks the build "operator-attested". The proof runs from the exact source to the artifact digest, the combined run and the receipt. Pipeline-only results carry a mark and never pass a trusted-run gate. [D-240]
- SP1 runs the trusted build as a sandbox launcher job, and reads the deployed digest on the target for an observed receipt. For the product's own release, the CLI on the home server reads the running digest from the daemon and sends the receipt, as SP1's probe. The Release Manager (SP2) requests the build and records the receipt. SP6 ships the launcher image. [D-237] [D-240]
- For the product's own release, the CLI sends the receipt with a local-tool token, one receipt per deployment attempt id. The receipt lists the running digest of every required service. The release reads "observed" only when all match the manifest. [D-241]
- A deploy receipt is "observed" only when the running digest is read on the deployment target itself. The server reads it, or the CLI reads it as SP1's probe for the product's own release. A registry digest alone never makes it observed. Otherwise it reads "operator-attested" (§6.5.1). [D-192] [D-179] [D-218] [D-227] [D-240]
- The mirror detects a release tag pushed without a valid Go. The server marks the release "unapproved tag", unless the tag reads "Go lost in restore" (D-235). The mark blocks the deploy record of that release and the next Go in the same repos. Only the operator's acceptance or a rollback clears it. No Waiver and no AP-FORCE clears it, and no forge write token is used (§6.5). Only a tag whose repo, name and target commit match a recorded archive is exempt from the unapproved-tag rule (`04` F.9). [D-209] [D-56] [call C121] [D-241]
- The combined run is never waived or forced. A failed or missing run means fix and run again. [D-176]
- Go and the deploy receipt bind to the manifest. The shipped candidate takes no new commits after Go. Later merge-backs proceed. [D-175] [D-179]
- The finish story opens before candidate preparation, under a consumer agent's claim. The Release Manager coordinates the build and records the deployment. [D-179]
- The operator may also claim and work the finish story. Gate A accepted this call. [call C116] [D-227]
- Promotion fast-forwards main from the expected head to the tested commit. If main has diverged, a new candidate is built and approved. [D-179]
- Each repo row records its expected and observed refs, its tag and its outcome. When one repo is tagged and another repo's main diverged, the release stays recorded as partially promoted. The tag stays. [D-180]
- Recovery from a partial promotion is a new candidate with a new version, a fresh combined run and a new Go. [D-180]
- Each repo row moves only on what the mirror observes: Waiting, Main advanced, Tagged, Diverged, Tag elsewhere or Unknown. Tagged needs main at the tested commit. Tag elsewhere follows the unapproved-tag rule. A lost acknowledgment is a late observation. A partially promoted release is final and never deploys. Go void or a cancel after one row is Tagged also makes it partially promoted. Its scope goes to the replacement, and its version is never used again (process model §6.5). [D-180] [D-235]
- After a restore, a tag on the tested commit of a candidate whose AP-GO was pending at the backup point reads "Go lost in restore". AP-GO is asked again for the same manifest. [D-235]
- A job report holds a result per Test Case. A skipped or missing case is unproven. [D-171]
- Runners pull jobs. They fetch code only from the server mirror, never from the consumer machine. [call K7] [D-151]
- SP1 writes one runner client. SP6 packages it in the launcher image and in the runner package. [D-240]

### C.2.9 Connectors (sub-project 3)

| Part | Claude Code | OpenCode | Tag |
|---|---|---|---|
| Package | The plugin `taf` from the marketplace `tamheed-agile-factory` | An npm plugin package | [F-03] [call] [D-240] |
| Pointer | 3-5 marked lines in CLAUDE.md | 3-5 marked lines in AGENTS.md | [D-30] |
| Brief | SessionStart command hook fetches it | The P10 initialization of each new session id fetches it and puts it in that session's instructions, before the first tracked action (D-252, P10) [D-252]. The first tracked action of each new session id waits until that session is initialized: brief, contract test, epoch read. Spike S22 proves the signal [D-252] | [D-30] [call] [D-252] |
| Hard block | PreToolUse deny. The connector sets `onFailure: "block"` on every enforcement hook [D-252] | Permission evaluate hook with deny. Fail-closed behaviour is spike S3 | [D-10] [D-29] [D-57] [call] [D-252] |
| Chat approval capture | PostToolUse on the question tool. Observed, not documented | The form reply event. Inferred, spike S4. Fallback: web approval only | [D-16] [D-74] [call] |
| MCP | The MCP server `taf`: remote HTTP. Sign-in through Keycloak (spike S17). Fallback: a server-issued machine token in a header. The host MCP config holds no token: `headersHelper` asks the connector command for a fresh token on each connection [D-252] | Remote server. Sign-in through Keycloak (spike S17). Fallback: a server-issued machine token in a header. The host MCP config holds no token. S17 tests OpenCode's OAuth with Keycloak [D-252] | [D-07] [D-15] [call] [D-240] [D-245] [D-252] |
| A2A bridge | One MCP bridge tool | Same | [D-37] |
| Handoff | Asked at compaction and stop | Asked where the host allows it | [D-42] [call] |

- The decisions fix what each connector must do. The host mechanism named in each cell is a [call] from the research. [call]
- The server tracks the last good contract check per host build, mode and loaded configuration. Silence shows "enforcement unknown since last contact". Only independent evidence marks a connector disabled. [D-171] [D-178]
- Each connector release publishes a version floor per host. The floor is the oldest host version on which every enforcement hook passes its crash, timeout and bad-output tests. It is published for Claude Code and for OpenCode. Spikes S3, S4 and the per-host contract tests set it. [D-192] [D-29] [call]
- A host build older than the floor, or not in the floor table, quarantines its sessions. The server holds the quarantine, as for a failed self-check: reads, repair, handoff and the rescue push stay open, and an Active claim of the session pauses. A rollback to an old build is quarantined the same way. A failure of the chat-capture check alone only turns chat approval off. Such a build does not run "soft enforced". [D-252]
- A per-host contract test proves denial, timeout, crash and a missing registration of each enforcement hook on each supported host version. A version that fails is left out of the published floor table, so it is not supported. D-29's premise reads "fail-closed when configured and proved". [D-252]
- A host version that is not in the floor table, or that fails its enforcement-hook checks, quarantines its sessions until the operator restores a supported host or a compatible signed connector passes its checks. [D-252]

- The OpenCode connector is built first, then Claude Code. Both hosts pass the M3 exit test. [D-245]
- If spike S22 finds no reliable per-session signal on OpenCode, OpenCode sessions do no tracked work (read and web approval only) until a later host version gives one. This changes OpenCode's place as the first-built host, and the row returns to the operator. [D-252]
- Quarantine: a session must send its initialization and contract report before its first tracked write. A failed enforcement-hook self-check, or no report, quarantines the session: SP1 refuses its claims and writes. Reads, repair, handoff and the rescue push (under its existing rules) stay open. An Active claim of that session is paused. The brief says why, how to repair, and that SP1 cannot stop local file and git writes on that machine. [D-252]
- Quarantine is per session id: a new session that passes its checks starts clean. Missing or unverifiable proof keeps the quarantine, also under a new session id. [D-252]
- Several host sessions on one machine: each is recorded under the machine actor, holds at most one code claim, and each code claim binds its own worktree. Assignment claims have no branch or worktree and never block a session (D-49, PM §6.4.1). A write from a session that does not hold the claim is refused by the session id (spike S14, with the brief-supplied session id as its fallback). Where no trustworthy session id exists, tracked writes are refused (D-252, X8, read with D-192 B3). [D-252]
- A host path that hooks cannot see (for example OpenCode Code Mode, a host subagent whose tool calls fire no hook, a compound shell command): the connector turns such a feature off where the host allows it, and checks at each session start that it stays off. Only where it cannot be turned off does a path that hooks cannot see and that can write files or git refs make the session read-only for tracked work (next bullet). A path that provably cannot write may stay, and the brief says it is not watched. A compound shell command that the classifier cannot read is refused in a tracked session. Spike S26 tests these paths. [D-252]
- The classifier of compound shell commands is the connector's `pre_tool` (SP3, `04` F.4). Hooks cannot deny local writes on a path that they cannot see, so turning the feature off closes the path. Where it cannot be turned off, SP1 refuses the session's tracked server operations, and the brief states that local file and git writes on that path are not stopped. [D-252]
- A small helper process per host session sends the heartbeat and runs the drift timer, with no machine-wide daemon. It renews only while it can prove that its session still owns the claim. When ownership or liveness is unknown, it stops and the lease runs out. Spike S27 tests it. Fallback: no timer, and the lease runs out during a long idle time. [D-252]
- No telemetry exporter runs on a consumer machine. The connector keeps redacted local diagnostics only. The format is in the LLD. [D-252]
- `connect` detects hosts and frameworks. The operator approves each repo-to-project link. [D-59] [D-98]
- SP3 builds `connect` and `connect --reauth` as one module. SP6 ships it inside the CLI. [D-240]
- "The connector command", "the upgrade command" and "the trusted CLI" in this design are one program: the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240 Q22). [D-252]
- The central UI holds the settings of each connector and repo, and sends them at session start. An "add a machine" screen shows the command and the one-time code. A protected file changes by an approval that `connect` applies and acknowledges. [D-245]
- For a connector, tokens come from Keycloak by its device grant. The client keeps the device code, the screen shows the user code, and the operator approves on the signed-in page. Enrolment also returns the server epoch. [D-252]
- The machine stays not linked until both clients are enrolled. SP1 refuses a client of a machine that is not fully enrolled. After a crash the same enrolment attempt resumes. Cancel or expiry revokes the clients that did enrol, in either order. If one credential is lost later, the machine returns to not linked until it is enrolled again. [D-252]
- The UI shows when each connector last applied its settings. [D-248]
- A local repair screen covers a connector that cannot reach the server. [D-245]
- Repo intake at the link captures the test command, the test platform, the result adapter and the report paths (`04` F.5.1). A repo without them cannot close work items. [D-134] [D-151] [D-203]
- Unfamiliar code needs an explicit trust choice at repo intake. [D-245]
- A repo whose test platform the machine cannot run is accepted. Its affected verification stays blocked and visible until a matching runner registers, on the same machine or another. [D-245]
- Repo intake also captures per-repo path lists. They name the paths that count as source for the hard block and as tracked work when the server is unreachable. The lists have a default and change under AP-PROC. [D-240]
- When the operator approves a repo link, the server creates that repo's standing Chore enabler (§6.4.3). A consumer agent claims a chore Task under it with a branch, a PR check and a passing test. Rule T holds. No Feature, seal or approval is needed. [D-187] [call]
- The repo link writes the catalog and the project store, so it carries one operation id and resumes after an interruption (C.2.2). [D-218]
- Committed footprint: the pointer and the plugin enable. Per machine: tokens and the server address. [D-59] The per-host rules file is also committed, beside the pointer. [D-252]
- Host memory that the connector writes: the pointer section, the promoted lesson skill files, and one rules file per host for the discipline text. It never writes host auto memory, other instruction files or global files, and never user-written text. On a conflict in a file it manages, it stops and shows the conflict. It never reads or scans the operator's private host memory. The pointer says that the tracker is the source of truth. [D-252]
- The rules file is managed by the connector and protected: a change always needs the operator's approval (D-132 class one), because it holds the discipline text. An upgrade carries its rules-file edit inside the one upgrade approval. If a user edits the file, the connector stops and shows the drift. It never overwrites the edit. A generated local cache of the approved committed file is allowed. The path per host is an LLD detail. [D-252]
- The connector creates one git worktree per claimed item on each machine. [D-104]
- For a claim that needs a worktree, tracked writes stay blocked until the session works in that worktree and its write targets are checked. If the host cannot move the session there, the operator starts a new session in the worktree folder, and it takes over the claim (PM §6.4.1). In the unattended loop, a failed restart parks the work. A missing or broken worktree is repaired without switching the main checkout. [D-252]
- A worktree finds its project through the git common directory of its repo. If that gives no match, the connector uses the repo's remote URL. So every worktree of a linked repo maps to the same project. [D-218] [call]
- Worktree cleanup: the connector removes a worktree when its item is Closed and a retention period has passed (§6.4.3). Worktree retention is a project setting, default 7 days [D-245]. Branches stay. On Windows it clears read-only file flags first. A worktree with unpushed commits stays, and the brief reports it. [D-192] [call C101] [call]
- Framework adapters map Superpowers specs and plans and ECC output to items, evidence, handoffs and lesson candidates. [D-59]
- Hook scripts, connector settings and MCP files need the operator's approval to change. A drift hash reports changes. [D-132] The per-host rules file joins this list (class one). [D-252]
- On OpenCode these are every `opencode.json` and `opencode.jsonc` at any depth, the same files under each `.opencode/`, every `.opencode/plugins/` directory, and each local plugin directory that those files name. The list follows spike S3 (`04` F.4). The AGENTS.md pointer section stays unlocked by an active item (D-132 class two). Agents, commands and skills under `.opencode/` stay free. [D-250]
- A connector switch (`06` H.3.1 phase 4) is an AP-PROC change of protected files. A `connect` switch mode makes every edit as one AP-PROC change after the final import. [D-237] [D-240]
- SP1 marks the switch passed only when the connector's drift and contract reports show the approved files and the connector's report shows the tamheed plugin disabled in that repo. [D-237] [D-241]
- The switch mode disables the tamheed plugin under the AP-PROC approval. Claims stay blocked until a fresh session shows that the old note does not come back. A failed switch restores the old plugin state. [D-252]
- Coexistence with tamheed in one repo: SP3 and the separate import tool of SP5 never write the heading text "## Tamheed progress tracking" or the tamheed note span markers. Only the switch step removes the span. One test asserts it. [D-240] [D-245]
- A second test opens a new legacy session after the switch and checks that the note does not come back. [D-241]
- The unattended loop: SP3 ships a loop driver that starts one host session per item. SP1 picks and claims atomically. SP2 gives the brakes and the parking notice. [D-240]
- Once a loop session is initialized, it picks and claims for itself through the SP1 picker, atomically. Brakes are checked before each dispatch, and a brake stops the next dispatch. Only the operator stops the loop (a stop word typed by the operator, or stop in the web UI). The current headless session then hands off and ends. A headless session never answers an approval; approvals wait in the web inbox. [D-252]
- The connector keeps a local journal for offline replay. Claims and approvals never queue. [D-11] [D-121 R9]
- Offline replay covers only the facts that the connector records. MCP calls go from the host to the server directly, so MCP writes do not queue while the server is down. The next brief lists what is unsent or unknown. [D-252]
- Package integrity: the trusted CLI, the product CLI (D-252 apply, M4), checks the separate signed connector package against the signed list of the installed release. It uses signed data kept outside the package (the pilot bundle when offline). It checks at install, upgrade and `connect`, and at each session start when the start hook runs it. On OpenCode, which has no start hook, the check runs in the initialization of each session (the OpenCode session gate above), which calls the trusted CLI for every session, read-only ones included. [D-252] The connector's own report is only a second check. SP1 takes the result from the trusted CLI's own check, bound to the session, not from the connector's report. [D-252] A mismatch or missing signed data quarantines the session until a repair. Limit, stated in the guide: plugin code that the host loaded before the check has already run. [D-252]
- Upgrade: the operator approves one upgrade, the signed package digest and the protected-file edits in each affected repo, in the web UI or at the upgrade command. Floating auto-update is off; versions are pinned. After the upgrade each session rechecks the loaded version. On a failure the connector restores the last compatible signed version and reports it. [D-252]
- The connector command has `unlink` (one repo) and `uninstall` (the machine), each approved in the web UI. They first drain the journal (send what is unacknowledged) or record the operator's discard. They remove only the entries that the connector manages and keep user settings and committed history. They release or hand off an Active claim and keep a worktree with unpushed commits. Uninstall also disables the plugin and revokes the machine's Keycloak clients. A machine that cannot reach the web UI can still uninstall after a local confirmation: it wipes its credentials, and the revocation and the purge confirmation wait for the next contact or are done from the web UI. A lost machine is removed from the web UI: its clients are revoked there, with no claim of a local scrub. [D-252]
- The local journal replays in one order per repo. A stuck record stops only its repo. An age cap and a size cap stop new tracked work on that machine. An unacknowledged record is never deleted, except by a purge or the operator's recorded discard (`04` F.4). [D-250]

### C.2.10 Web control plane (sub-project 4)

| Responsibility | Tag |
|---|---|
| Management, configuration, monitoring and observability in one web UI | [F-09] |
| English and Arabic from day one, with right-to-left layout for Arabic | [D-19] |
| Boards per backlog level and a sprint taskboard. Columns are states with bilingual labels | [D-54] |
| A phone-friendly approval inbox, reached through remote access when it is on | [D-131] [D-245] |
| Every setting is readable and editable in the product web UI at its scope. A file or a CLI flag is never the only way. A secret shows a status, never its value | [D-242] [D-245] |
| The product web UI has screens for everything an operator of this product needs from Keycloak. The realm is set up automatically. The Keycloak console stays reachable only for settings that no product screen uses | [D-245] |
| One machine-readable settings catalog holds every setting with scope, default, check and screen. It classifies all 193 entries. It generates the simple Settings screens and the guide. A fixed value stays a constant and is not a setting. Enrolment, migration, approvals and restarts stay designed flows | [D-245] |
| Each number is classed before the settings catalog is built: a setting, a protocol value, a measured fact or a security floor. Only settings are editable. Protocol values, measured facts and security floors show read-only in the UI. A setting with a floor cannot go below it (`04` F.8) | [D-250] |
| SP1 holds the settings catalog and its API. SP4 owns the screens. Each setting also names the component that checks and applies it. The setup and local repair screens work while SP1 is down [D-248]. The CLI serves the setup wizard and the local repair screen as a small local page on the machine, so they work while SP1 is down. SP4 builds the screens, SP6 the CLI side [D-249] | [D-248] [D-249] |
| A secret can be set, replaced and revoked, and is never shown again. The UI says when a removed secret is still valid at its issuer | [D-245] |
| The setup wizard: `up` starts it in the browser on localhost. It asks for the data folder, the administrator account, the backup destination, the model provider, the optional features, and the Keycloak server options that the Keycloak console does not hold. The single-use code from `up` creates the first administrator. It is the only setup code: valid 15 minutes, localhost only, closed after use [D-248]. Setup warns that a second disk in the same machine does not protect against machine loss [D-248] | [D-245] [D-248] |
| A named screen later edits, restarts and rolls back the Keycloak server options | [D-245] |
| An install with no backup destination shows a permanent warning. The recovery promise follows the newest complete copy that passed a check | [D-245] |
| A health screen: mirrors, credentials, forge access, CI, providers, backups, enforcement, untracked work, queue | [D-121 R8] [call C77] |
| The health screen shows "sign-in service down" when Keycloak is down while the server is up. An unauthenticated health read gives the session the same message for its brief | [D-252] |
| The operator grants the 12-hour chat delegation for one machine in the web UI, after a fresh sign-in. The machine's screen revokes it (C.2.7) | [D-252] |
| Web approval of a connector `unlink` (one repo) or `uninstall` (the machine). A lost machine is removed here: its Keycloak clients are revoked, with no claim of a local scrub | [D-252] |
| Approval of one connector upgrade: the signed package digest and the protected-file edits in each affected repo. The upgrade command can take the same approval | [D-252] |
| Views of agent runs, LLM calls and cost, work item flow and errors | [D-18] |
| A live animated agent activity view. It shows each server and consumer agent with its state (active, idle, waiting, paused) and the work moving between them. A drill-down per agent shows its runs, tool calls and the messages between agents. Text stays on the server, a purge reaches it, and it shows as plain text. Details in the sub-project 4 design | [D-219] [call] |
| Process template editing and reviewed template upgrades | [D-39] |
| Web-only actions: feedback filing approval, risky operations, purge | [D-68] [D-121 R13] [D-128] |
| The activity view also shows trusted runners and A2A peers. v1 has no replay of a past period. It has the live view plus the per-agent drill-down history | [D-240] |
| SP2 writes messages, tool call names and result codes into the project store through SP1 engine tools. They stay for the life of the project. A backup carries them and a purge reaches them | [D-240] |
| The web has no brief page. Each brief notice that this design names shows on the health screen or in the inbox | [D-240] |
| Western digits and Gregorian dates in both languages | [D-240] |
| Accessibility target: WCAG 2.2 AA, checked in the UI end-to-end tests in both languages | [D-240] |
| English is the source of the UI text and the guides. A translation pass writes Arabic. A lint checks structure. The operator checks a sample each release | [D-240] |
| Operator views show text that the Screener has not cleared as plain text with a "not screened" mark | [D-240] |

- The control plane is a TypeScript single-page app served by the server. It uses the control-plane API only. [D-33] [call]
- SP4 builds the web UI from M1. SP1 builds the API. [D-248]
- The M1 page is the first slice of the one web app, with the Settings area. There is no throwaway page and no parity test. [D-245]
- At M1 the first slice holds pending approvals with content and diff, answer and revoke, AP-OPS, the operator PR check, the inspection record and verdict, unapproved-tag acceptance, token issue and revoke, and one health line. [D-237] [D-245]
- The M1 page is TypeScript, as D-33 says. [D-240]

### C.2.11 Observability

| Responsibility | Tag |
|---|---|
| Built-in views: agent runs, LLM calls and cost, work item flow, errors | [D-18] |
| OpenTelemetry export for an optional external stack | [D-18] |
| Telemetry carries ids and measures, never titles or text | [call C47] |
| An allowlist names each telemetry attribute that may leave the server. The exporter drops every other attribute. Prompt and completion capture of the GenAI conventions stays off | [D-192] [call] |
| A redaction test puts marker text in items and prompts, then checks that no export carries it | [D-192] [call] |
| Every metric shows its population. No members reads "no data" | [D-22] |
| On one machine there is no outage notice during an outage. At the next start the server reports the last-seen time and the restart time | [D-245] |
| With the standby add-on, the standby machine watches the home server's heartbeat. A missed heartbeat reads "home server outage". A live heartbeat with no queued work reads "no work". The standby process of SP1 sends the outage notice through a second ntfy instance on the standby machine, because the stack's ntfy runs on the home server. The phone subscribes to both ntfy instances. SP6 packages the second instance | [D-218] [call] [D-240] [D-245] |
| The second ntfy checks its own publisher and reader tokens locally. They are created at the standby install and listed in the identity inventory (`05` G.2) | [D-241] [D-245] |
| SP4 owns one exporter module in the server process. The agent worker sends its spans to it | [D-240] |
| The allowlist is fixed per release. Export is off until the operator sets a target on localhost or the private network | [D-240] [D-245] |
| When a telemetry export fails, the exporter drops the batch, counts the drops and shows "telemetry export failing" on the health screen. It never blocks a write | [D-240] |

### C.2.12 Feedback channel and the feedback server (sub-project 7)

| Responsibility | Tag |
|---|---|
| Outbound Feedback items live in the server catalog | [call C18] |
| The Screener builds and redacts the bundle. Work item content never leaves | [D-67] [call C18] |
| The operator approves the exact text in the web UI, with a fresh sign-in (AP-FILE). The installation then sends the report to the feedback server | [D-68] [D-245] [D-246] |
| Feedback sending is off until the operator turns it on and the installation registers. Turning it off stops dispatch and retries at once and shows pending reports. Sending to a changed destination needs a confirmation [D-248]. The confirmation shows the old and the new address and the number of reports waiting [D-249]. After a new registration, the H12 confirmation approves the move of the waiting ordinary reports to the new address. A waiting security report moves only if the key fingerprint is unchanged. A report whose send to the old server had a lost reply is first checked with the old server [D-251] | [D-248] [D-249] [D-251] |
| The feedback server is a purpose-built server, separate from every installation. It belongs to the product repo. It holds the reports, the triage and the status itself | [D-246] |
| The feedback server runs its own Keycloak and PostgreSQL. An installation registers once after its operator approves, and gets its own client identity. Registration is limited and revocable. Maintainers sign in to the triage UI through that Keycloak | [D-246] |
| The feedback server's Keycloak issues the installation's identity. After a restore, re-registration recovers access to earlier reports [D-248]. This needs the one-time recovery code. A lost code means a new registration with no earlier history [D-250] | [D-248] [D-250] |
| A moderated public status page shows only what a maintainer publishes: a short title and the status. Report text, reporter identity and security reports are never public. D-67 holds | [D-246] |
| A security report: the installation encrypts it to the security public keys that ship in the product repo [D-250], and sends it on a separate route. The private keys never live on the feedback server | [D-246] [D-250] |
| A security report takes its own move on the encrypted route, never the ordinary filing move. AP-FILE approves the exact redacted text and the private destination before encryption. A failed encryption or a refused receipt leaves it pending. A retry sends its stored encrypted bytes | [D-248] |
| Limits: 256 KB per report and 50 reports per installation per day. Closed reports are kept for good. Each limit is a setting in the feedback server's UI. The installation keeps a refused 51st report of a day and retries with the same request id at the reset time that the server gives. The backlog shows. No retry when sending is off or the report is withdrawn [D-251] | [D-246] [D-251] |
| The feedback server also has a total monthly budget, a setting set below the quota of its public address. The budget counts what the public address meters: requests and outbound bytes, including token calls, public page reads and refusals [D-248]. Near either limit the server refuses new reports with `server busy, try after <date>` | [D-246] [D-248] |
| An identical retry returns the first receipt. Different text under the same request id is refused and needs a new AP-FILE approval and a new request id | [D-248] |
| An installation keeps a refused report and retries, so nothing is lost. Status checks are daily | [D-246] |
| The maintainers' installation pulls accepted reports, outbound only, and creates Inbound Feedback items in the product's project. The pull is in v1. Each accepted report is imported once by its stable report id, also after a crash | [D-246] [D-248] |
| The notes of a tagged release list the ordinary report ids it fixes. The feedback server reads them and marks each report "released in version X". A security fix is never named publicly. A maintainer-only record links it | [D-246] [D-248] |
| The server's statuses map to the Feedback states of process model §4.23 and §10. Filed = the server's receipt. Received, Accepted and Declined are statuses that only a maintainer role sets. An older or repeated status never undoes a newer one | [D-248] |
| A maintainer can redact a kept report. A record with no content stays: the hash, the actor, the reason and the time. The reporter is notified and told to rotate the secret. Backups and restores apply the redaction. An encrypted security report follows its own offline procedure | [D-248] |
| The design requires only an always-on Docker host with a public HTTPS name. The maintainers choose the place | [D-246] |
| A released fix that nobody can re-run stays open until checked again | [D-66] |
| The server contract is one versioned contract in the one interface catalog. `04` F.9 points to it | [D-250] |
| The installation's operator starts registration in Settings, by the device grant. One client per installation, a daily cap on new registrations, and single-use invitation codes as the fallback. A one-time recovery code, kept outside the backup, proves continuity after a restore (`04` F.9) | [D-250] |
| Security reports use the age format and a versioned key file with two or more security keys. Each release pins its fingerprint. The server keeps the ciphertext, its size, time and installation only. The reporter sees the ordinary states, privately. The server refuses to publish a security report. The ordinary pull never reads security reports (`04` F.9). A failed key-file check holds a security report unsent with "security key check failed" on the health screen. A report is never sent with an untrusted key [D-251] | [D-250] [D-251] |
| Two quota limits, each 80% of what the public address meters: requests and outbound bytes. Revoke stops new reports and marks earlier ones "from a revoked installation" (`04` F.9) | [D-250] |
| Reporter actions carry an action id and the expected status. A withdrawal from Filing Pending is local at once. Only when a send was tried and its reply was lost does the installation check the server by request id at the next contact, and only if the server got the report does it also withdraw it there. A report that was never sent shows "withdrawn", with no server step (`04` F.9) | [D-250] |
| The release reader needs no credential for a public repo. While the host is down it shows "release status stale since" and never marks Released from unread notes. After recovery it reads every release since the last one processed (`04` F.9) | [D-250] |
| The feedback server backs up both databases and the Keycloak configuration as one set. Revocations and redactions go to the destination at once. A security maintainer replaces an encrypted report with a redacted copy (`04` F.9) | [D-250] |

- SP7 designs and builds the feedback server and owns the server contract. SP1 owns the sender and the pull in the installation: transport and state. SP2 builds and screens the report text. SP4 owns the screens. [D-246] [D-248]
- SP7 is built in M5, with its own end-to-end exit test (`06` H.2). [D-248]
- One mechanism: the maintainers' own installation reports upstream like every other installation. Feedback about a project's own code is ordinary work in that project. [D-248]
- This reverses D-68 and D-69. No feedback uses the public issue form, maintainer labels on the forge, or the forge's private vulnerability reporting. [D-246]
- Pilot setup: the operator's own feedback server runs on the operator's machine, reached through ngrok's free plan. That plan gives 20,000 requests and 1 GB a month, one assigned stable domain and a revocable licence. Browser visitors to the public status page and to the Keycloak sign-in see ngrok's warning page first, and page views count against the quota. The warning page does not affect installations that send reports. The quota guard still refuses new reports near the total monthly budget. [D-246]
- The pilot keeps two separate Keycloak servers: the installation's and the feedback server's. A test runs public sign-ins and a backup while a local hook and an approval run. It checks that ngrok reaches neither admin console. If the machine cannot carry it, the feedback stack moves to another host, never to a weaker identity setup. [D-248]
- The feedback server is its own Compose project. The tunnel agent runs as a container on a separate entry network that holds only the feedback server's web service and Keycloak's public sign-in paths, never an admin console. It shares no volume, network, credential or Docker socket with the installation. [D-250]
- Host exit: the maintainers may move the feedback server to any Docker host with a public HTTPS name, for example Tailscale Funnel when ngrok stops. Installations use the address that the product repo publishes. Reports wait on the installation while the server is unreachable. [D-250]

### C.2.13 Backup, off-site copies and recovery

| Responsibility | Tag |
|---|---|
| Pushes the project snapshots to the backup destination, one branch per project, never to the public code repo | [D-127] [D-155] [D-184] [D-248] |
| Copies store files and mirror pins every night to the backup destination, when one is set | [D-127] [D-155] [D-245] |
| Copies the server catalog at least hourly to the backup destination. Warns when that copy is over one hour old | [D-203] [call C112] [D-245] |
| Writes the ledger to the backup destination at each event when it is reachable: the id high mark, purge records, revocations and the epoch | [D-234] [D-245] |
| Ids come from ranges reserved ahead. A new range waits for the destination's acknowledgment when a destination is set. While the destination is unreachable, the server uses the range it has. It refuses new items when that range runs out, with "id reservation needs the backup destination". With no destination, ranges are local. Changing or removing the destination first transfers the id high mark durably | [D-248] |
| With the standby add-on, restores on the standby machine so that every linked repo can claim again within 4 hours of the operator's confirmation of the loss (`05` G.6.1) | [D-182] [D-234] [D-245] |
| On one machine, restores on the same machine from the backup destination into isolated staging, with the original fenced (`05` G.6.1) | [D-245] |
| Runs upgrade, rollback, restore, project move and purge on a copy, then swaps | [D-121 R13] |
| Checks integrity at start and before each backup | [call C77] |
| Warns when the last snapshot push is over one hour old | [D-192] [D-182] |
| Shows the recovery promise. It follows the newest complete copy that passed a check. With no destination: no protection against machine loss. With a destination: the age of that copy [D-248]. The 4-hour target shows only with a tested standby. A miss shows on the health screen and in the brief | [D-192] [D-182] [call] [D-245] |
| The backup holds the Keycloak database and configuration | [D-245] |
| Backups never copy a live database folder. Each PostgreSQL is dumped (pg_dump), and Keycloak's configuration is exported | [D-250] |
| Project records (candidate manifests, promotion rows) live in the project store. Installation records (the replay inbox, the local epoch, the reserved ranges) live in the catalog. One recovery manifest ties them together | [D-250] |
| A restore checks the snapshot digests and reconciles with the ledger before writes resume. A purge also removes the purged project's records from the replay inbox | [D-250] |

- The backup destination is optional. The operator sets it in the UI: any git remote, or a folder on another disk. It is private, with access control and encryption. [D-245]
- An install with no backup destination runs, with a permanent warning. A restore with no trusted ledger opens a new id namespace and keeps the old ids as aliases. The restored content stays marked "not reconciled" until the operator confirms the purges and revocations that came after the backup. [D-245]
- The standby add-on is optional and designed in v1. It does not gate the one-machine M1. It turns on the off-home receiver, the watch, the outage notice, the restore target and the readiness check. [D-245]
- SP1 owns the standby process: the off-home receiver, the heartbeat watch and the outage notice. SP6 packages it. SP4 shows its state. [D-237] [D-245]
- SP1 owns the weekly readiness check, as part of the standby process. SP6 packages it. [D-240] [D-245]
- The standby package is the same CLI and server image, installed with a standby role. It is not in the M1 delivery list. It ships with the standby add-on. [D-240] [D-245] [D-248]
- The server reserves ids in ranges of 1000. It reserves the next range when half of the current one is used (`05` G.6). [D-237]

### C.2.14 Build pipeline (sub-project 6)

| Responsibility | Tag |
|---|---|
| A container-native pipeline in Docker, triggered by git hooks or by hand | [D-17] |
| The same pipeline runs on any dev machine. No GitHub CI | [D-17] [F-15] |
| Publishes images to GHCR, a Homebrew tap, a Chocolatey package and a Linux script. All three package channels ship at M6 | [D-20] [D-245] |
| Uses git flow for development and releases of Tamheed Agile Factory itself | [F-16] |
| Publishes a checksum for each release artifact, and signs the checksum list. One ed25519 key signs the list. The CLI carries the public key, checks the list at install, `up` and `upgrade`, and pins images by digest | [D-218] [D-240] [D-245] |
| The signing key is a file that the operator connects only to publish a release | [D-245] |
| Four pipeline credentials: the signing key, the registry push, the real-host test login and the provider key. Each has a UI entry and a rotation path. The registry push, the real-host test login and the provider key are Docker secrets on the home server. Only the home server publishes. Dev machines run every stage except publish | [D-240] [D-245] |
| Before going public, images are private container images on GHCR only. The private npm scope goes. If GHCR private images stop being free, the pilot installs from the one signed bundle that the maintainer builds once and copies to each pilot machine [D-249] | [D-240] [D-245] [D-249] |
| During the pilot the maintainer builds and signs one bundle once. It reaches each pilot machine by file copy, and each machine checks its digest and signature. Public channels start at the first public release | [D-248] |
| During the pilot the Claude Code marketplace is a local folder or a private git repo, tested first | [D-248] |
| SP6 packages the separate import tool beside the CLI | [D-248] |
| The feedback server image ships in the same signed bundle: the pilot bundle during the pilot, the release bundle from the first public release. A consumer installation does not start it [D-250] | [D-249] [D-250] |
| The D-241 (R17) fallback stays. Only the ruled publish path on the home server ever receives signing or publish credentials. A test shows that no other trigger reaches them. Triggers, caching and the branch-to-stage map stay Builder's | [D-250] |

## C.3 Runtime and deployment

| Container or service | Holds | Mode | Tag |
|---|---|---|---|
| `server` | Engine, store access, MCP, A2A edge, hook API, approval intake, control-plane API, static UI files | Docker | [D-13] [D-167] [D-245] |
| `agent-worker` | ADK agents, model router, budget guard. Supervised, restarted on a stall, bounded queues. The watchdog is the main process of the worker container | Docker | [D-167] [D-241] [D-245] |
| `keycloak` | Sign-in for people and machine clients. The setup creates the realm | Docker stack. v1 also accepts an existing Keycloak, only with administrator rights on its own realm there. Without them the setup refuses and says why | [D-245] |
| `postgresql` | The Keycloak database | Docker stack | [D-245] |
| `test-docker` | A second Docker daemon for trusted runs only. Rootless, in a non-privileged container. Never privileged. Fallback: its own VM, outside the stack, only if spike S9 fails | Docker | [D-168] [D-192] [call] [D-227] [D-245] |
| `sandbox-launcher` | Starts one fresh container per trusted run on the second daemon | Docker | [D-134] [D-168] [D-245] |
| `runner` | A trusted runner of another platform, on the same machine or another | Per platform, own identity | [D-151] [D-245] |
| `otel-collector` | Optional external stack | Optional | [D-18] |
| `ntfy` | Self-hosted push server for approval notices, reached through remote access. iOS delivery also uses the upstream poll server | Docker stack. Optional: only when push is on | [D-162] [call] [D-245] |
| `ntfy` (second instance) | The home-server-loss notice. It checks its own publisher and reader tokens locally | The standby machine of the standby add-on | [D-240] [D-241] [D-245] |
| (feedback server) | A separate server of the product repo: reports, triage, the public status page, its own Keycloak and PostgreSQL (C.2.12). It is not part of an installation's stack | Any always-on Docker host with a public HTTPS name, chosen by the maintainers. In the pilot it keeps its own Keycloak, separate from the installation's. If the machine cannot carry both, the feedback stack moves to another host [D-248]. It is its own Compose project. Its tunnel agent sits on a separate entry network. A consumer installation does not start it [D-250] | [D-246] [D-248] [D-250] |
| (runner VM) | A runner role: one disposable Linux VM per job, with its own private Docker daemon | The home server first, else another runner machine. The spike decides (`06` H.4) | [D-241] [D-245] |

- brew and choco install the `tamheed-agile-factory` CLI. `up` starts this Compose stack and the setup wizard (C.2.10). The CLI serves the setup wizard and the local repair screen as a small local page on the machine, so they work while SP1 is down [D-249]. Every server part runs in Docker. There is no install mode with no Docker. [D-154] [D-245]
- Worker supervision: a small watchdog process runs beside the worker in its container, apart from the worker's event loop. It ends the worker when the worker's heartbeat stops. The Docker restart policy starts the container again. [D-240] [D-245]
- The server watches the worker heartbeat. While the worker is down, the server refuses new agent work with a retry time and shows the state on the health screen. SP2 owns the signal and the deadline, SP6 the restart, SP1 the watch. [D-240]
- The stall deadline is an installation setting. Its default is 2 minutes with no heartbeat, set again after the pilot. [D-240] [D-241]
- Each stateful service keeps its data in its own subfolder of the data folder chosen in setup, mounted only on that service. [D-250]
- Each service has a Compose health check with its native check (pg_isready, Keycloak's health endpoint). SP1 reads the health of the services it already calls. The launcher reports the health of what it runs. SP1 gets no new path into an isolated part. [D-250]

Data layout on the home server [call]:

```text
data/
  catalog.sqlite                 server catalog
  projects/<project-id>/
    store.sqlite                 project store
    sessions.sqlite              agent session state (only if the D-35 spike passes)
    snapshot/                    this project's branch of the one private snapshot repo
  mirrors/<repo-id>.git          read-only mirror with pinned evidence refs
  quarantine/                    leftover temp files and newer files after a rollback
  backups/                       consistent copies before migrations and risky operations
```

- Agent sessions in `sessions.sqlite` are declared rebuildable. Backups do not copy them. After a restore each agent resumes from its last handoff and the journal. [D-218] [call C126]
- The server listens on localhost by default, and on the chosen private network address only when remote access is on [D-248]. Setup configures and tests TLS, the Keycloak callbacks and passkey re-enrolment for that address [D-248]. Setup configures TLS for the chosen private address. With Tailscale it fetches the certificate itself. With the user's own name the user supplies the certificate files. SP6 owns it [D-249]. Remote access is a setting. Tailscale is the supported and recommended way, because it gives a name and a certificate. A user's own private DNS name and certificate is the other way. [D-15] [D-160] [D-245]
- A negative test for each published port shows that no other interface and no IPv6 wildcard answers. The attachment port of `04` F.8 is one of them. The feedback server's public entry is tested apart. [D-250]
- Secrets (provider keys, forge tokens) live in Docker secrets. [call] [D-245]
- The catalog stores token hashes only. [call]

## C.4 System context

```mermaid
flowchart LR
    OP(("Operator"))
    subgraph CONSUMERS["Consumer machines"]
        CC["Claude Code plus connector"]
        OC["OpenCode plus connector"]
        LT["Local tool"]
    end
    TAF["Tamheed Agile Factory server on the home server, with Keycloak"]
    GH["Git forge: GitHub or Forgejo"]
    LLM["LLM providers: cloud and local"]
    BD["Backup destination, optional"]
    SB["Standby machine, optional add-on"]
    RN["Trusted runner on another platform"]
    OTEL["Optional OpenTelemetry stack"]
    PUSH["ntfy server, optional"]
    UPOLL["ntfy upstream poll server, iOS only"]
    FS["Feedback server of the product repo"]

    OP -->|web control plane and approvals| TAF
    OP -->|chat answers| CC
    CC -->|MCP tools, hook API, A2A bridge| TAF
    OC -->|MCP tools, hook API, A2A bridge| TAF
    LT -->|governed tool writes| TAF
    TAF -->|fetch mirrors| GH
    CC -->|push branches, open PRs| GH
    TAF -->|model calls| LLM
    TAF -->|snapshots, copies and ledger| BD
    SB -->|heartbeat watch, restore target| TAF
    RN -->|pull jobs, report results| TAF
    TAF -->|telemetry| OTEL
    TAF -->|content-free notices| PUSH
    PUSH -->|message id and hashed topic only| UPOLL
    TAF -->|approved reports, daily status checks| FS
```

| Edge | Tag |
|---|---|
| Operator to server: web approvals and management | [D-12] [F-09] |
| Consumer to server: MCP for deterministic work, A2A for judgment | [D-07] [D-37] |
| Local tool to server: governed batch writes through tools | [D-140] |
| Server to forge: read-only mirror fetch | [D-56] [D-246] |
| Server to the backup destination: snapshots, copies and the ledger. Optional | [D-127] [D-245] [D-248] |
| Standby machine to server: the watch and the restore target. Optional add-on | [D-245] |
| Runner to server: pulls jobs with its own identity | [D-151] [D-245] |
| Server to telemetry stack | [D-18] |
| Server to phone, and the upstream poll server for iOS. Optional | [D-131] [D-162] [call] [D-245] |
| Server to feedback server: approved reports, security reports on a separate route, daily status checks | [D-246] |

## C.5 Containers inside the server

```mermaid
flowchart TB
    subgraph SERVER["server container"]
        API["Protocol edge: MCP, A2A, hook API, control-plane API"]
        AUTH["Token check and project binding"]
        ENG["Process engine"]
        APS["Approval intake and records"]
        EXP["Snapshot exporter, one writer"]
        MIR["Mirror and forge adapter"]
        BUS["Internal event bus"]
        TEL["Telemetry"]
        UI["Static control-plane files"]
    end
    subgraph WORKER["agent-worker container, supervised"]
        AG["Agents layer: main agent and sub-agents"]
        MR["Model router and budget guard"]
    end
    subgraph DATA["data volume"]
        CAT[("catalog.sqlite")]
        PS[("store.sqlite per project")]
        SNAP[("snapshot repos")]
        MRR[("mirrors")]
    end
    subgraph TESTD["second Docker daemon"]
        SBX["sandbox-launcher container"]
        RUNC["fresh run containers"]
    end
    subgraph IDP["keycloak and postgresql containers"]
        KC["Keycloak realm"]
    end

    API --> AUTH --> ENG
    AUTH -.->|realm keys for the offline token check| KC
    AUTH -->|authenticated task, bound to its caller, bounded queue| AG
    AG -->|scoped engine calls| ENG
    AG --> MR
    ENG --> APS
    ENG --> PS
    AUTH --> CAT
    ENG --> BUS
    BUS --> AG
    BUS --> EXP
    BUS --> TEL
    EXP --> SNAP
    MIR --> MRR
    ENG --> MIR
    SBX -->|runner protocol: lease, fetch, report| MIR
    SBX --> RUNC
```

- Agents never touch the data volume directly. They act through engine tools under their own principal. [D-121 R10] [call K2]
- One authenticated sequence: the server authenticates before it enqueues, binds the task to its caller, and authenticates each delegated call of the worker. [D-178]
- The sandbox launcher reaches the server only through the runner protocol. It never sees the server's daemon, volumes or stores. [D-152] [D-168]
- An agent stall or restart leaves the engine, hooks, approvals and web UI running. [D-167]
- The token check verifies Keycloak tokens offline and applies the SP1 deny list (`05` G.2). [D-245]

## C.6 Sequence 1: from claim to verified after merge

```mermaid
sequenceDiagram
    autonumber
    participant CA as Consumer agent
    participant HK as Connector hooks
    participant SV as Server engine
    participant MI as Mirror
    participant RN as Trusted runner
    participant VE as Verifier
    participant GH as Forge

    CA->>SV: claim_take for a ready story
    SV-->>CA: claim id, lease, bound branch name
    HK->>HK: create the worktree for the item
    CA->>HK: edit and commit in the bound worktree
    HK->>SV: hook check: active claim, branch, worktree
    SV-->>HK: allow
    CA->>GH: push the branch at each progress event
    HK->>SV: git ping: pushed
    SV->>MI: fetch and pin the evidence commit
    CA->>SV: run_request for a Task at the branch head
    SV->>RN: job: test command at that commit
    RN->>MI: fetch the exact commit
    RN-->>SV: result Pass, bound to job and commit
    CA->>SV: item_move Task to Closed under rule T
    CA->>GH: open the pull request
    CA->>SV: item_move story to Resolved
    SV->>SV: park the claim as Paused
    SV->>VE: PR check request
    VE->>RN: trusted run at the PR head
    RN-->>VE: Pass
    VE->>SV: record the PR check pass for the head commit
    SV->>SV: move the claim to Verifying
    CA->>HK: merge the pull request
    HK->>SV: merge check: PR pass at the current head
    SV-->>HK: allow
    CA->>GH: merge into the integration branch
    HK->>SV: git ping: merged
    SV->>MI: fetch the merge commit
    SV->>VE: post-merge run request
    VE->>RN: trusted run at the merge commit
    RN-->>VE: Pass
    VE->>SV: item_move story to Closed, citing the ci result
    SV->>SV: claim ended, journal events, snapshot export
```

| Steps | Rule | Tag |
|---|---|---|
| 1-2 | One active claimer per item. One active code claim per session. A `Verifying` claim is not the session's active claim, so the session may claim a new item at once. Predecessors merged | [D-102] [D-49] [D-106] [D-192] |
| 2 | Branch per item: `feature/<ID>-<slug>` | [D-101] [call C49] |
| 3 | One worktree per claimed item | [D-104] |
| 4-6 | Hard block: no edit or commit without the active item, the bound branch and the worktree | [D-57] [D-101] [D-104] [D-10] |
| 7-9 | Push at every progress event. The mirror pins evidence commits | [D-107] [D-56] |
| 10-14 | A Task closes by its claimer under rule T, from a trusted run | [D-108] [D-85] [D-134] |
| 15-17 | Resolved = PR open and branch tests pass. The claim parks as Paused until the PR check reports. A failed check returns it to Active | [D-103] [D-121 R5] [call C65] |
| 18-22 | The PR check binds the head commit. A PR pass moves the claim to `Verifying` (§6.4.1). To push again, the owner returns the claim to Active, and the PR check is void | [D-121 R7] [D-105] [D-192] [call C94] |
| 23-26 | A hook blocks the merge until the Verifier passes the PR. The agent merges its own PR. A `Verifying` claim allows only the merge of the head that passed. It refuses edits, commits and pushes, and needs no heartbeat. The writes of a non-Active claim are listed in §6.4.2. | [D-105] [D-192] [call C94] [call C117] |
| 18-22 | When the Verifier cannot run, the operator may record the PR check in the web UI. It is marked "operator-verified" and satisfies the merge hook. An operator inspection record never does | [D-185] [D-203] |
| 10-14, 18-33 | A chore Task has no Resolved state. Its claim goes from Active to `Verifying` at the PR pass. After the post-merge pass, the claimer closes the Task under rule T. That close is the one more write that the `Verifying` claim allows | [D-187] [D-203] [call C107] |
| 31-32 | The run result has writer class ci. CI writes results only, never verdicts. The Verifier's move cites that result | [D-103] [D-203] |
| 27-33 | Closed only after the merge and a passing trusted run on the merge commit. The claim ends at Closed. A failed post-merge run returns it to Active, unless it waits as blocked by an earlier failure (§6.4.1) | [D-103] [D-114] [D-47] [D-192] [D-227] |
| 5-6, 24-25 | The hook enforces. The server sees only pushed commits. A worktree breach stays unknown to it | [D-134] [D-171] [D-178] |

## C.7 Sequence 2: chat approval capture with the D-74 safeguard

```mermaid
sequenceDiagram
    autonumber
    participant MA as Main agent
    participant AP as Approval service
    participant WEB as Web inbox
    participant CA as Consumer agent
    participant HK as Connector hooks
    participant OP as Operator

    HK->>AP: contract report for this host version, at connector start
    MA->>AP: request approval: code, item, content hash
    AP->>WEB: show the pending request
    AP->>AP: build the chat question text with the request id
    alt contract check failed
        AP-->>CA: brief: chat approval is off, use the web inbox
    else contract check passed
        AP-->>CA: question text through the brief or the bridge reply
        CA->>HK: ask the operator with the host question tool
        HK->>AP: pre-check before the dialog: the server checks the request id and the text hash, no pre-filled answers, a live delegation and a request type that is not web-only
        HK->>OP: host question dialog
        OP-->>HK: answer
        HK->>HK: post-check: answer shape known, not a timeout answer
        HK->>AP: capture: request id, answer, approval token
        AP->>AP: request live, content hash unchanged, first answer, live delegation for this machine and question
        AP->>MA: approved, apply the move
        AP->>WEB: show the result
    end
    opt operator answers in the web first
        OP->>WEB: answer
        WEB->>AP: answer with the web session
        AP->>AP: the web answer wins, a later chat answer is Late
    end
```

| Steps | Rule | Tag |
|---|---|---|
| 1, 5 | A contract test per host version runs in the pipeline and at connector start. On failure, chat approval is off and the brief says so | [D-74] |
| 1, 5 | Connector start means each host session start. A failed or unclear result turns chat approval off for that host in that session, even if an earlier session passed. Web approval stays | [D-250] |
| 2 | An approval binds a content hash and its context | [D-121 R6] |
| 3 | The web inbox always works on its own | [D-74] [D-12] |
| 4 | The SP2 approval service builds the chat question text with the request id, in the server process. SP1 stores it with its hash | [D-121 R6] [D-240] |
| 7-12 | The hook captures the answer from the host dialog. The model cannot type it | [D-16] |
| 8 | Deny a question call that already carries answers | [call] |
| 8 | `pre_tool` also covers the host question tool. The server checks the request id and the text hash before the dialog shows (`04` F.4) | [D-240] |
| 8 | The pre-check also asks for a live delegation for this machine and a request type that is not web-only. If not, or if the pre-check fails or times out, the question goes to the web inbox. The pre-check is not the authorization (C.2.7) | [D-252] |
| 11 | Reject an answer that the host timeout submitted, and an unknown answer shape | [call] |
| 12 | The capture uses the approval token, which only hook scripts read | [D-26] |
| 8, 11 | The hook checks that the shown question matches the server's stored text, choices and ids. Otherwise the request falls back to web approval | [D-171] |
| 13 | A stale answer is recorded, never applied, and re-asked with a diff | [D-121 R6] |
| 13 | A chat answer also needs the operator's Keycloak delegation for that machine, bound to the exact question. The delegation lasts 12 hours. When it expires, the approval waits in the web inbox | [D-245] |
| 13 | At capture the server checks again the machine, the request, its type, the choices, the revision and the delegation. The operator grants the delegation in the web UI after a fresh sign-in | [D-252] |
| 13, 18 | The first answer the server receives wins. Both channels show the result | [D-12] |
| all | Chat approvals are trusted for every gate except web-only codes. The journal records the channel | [D-34] [D-68] [D-121 R13] |

- The two tokens stop accidental forgery, not a determined agent. Hooks and the agent run as the same OS user. [D-34] D-252 (P14) replaces the operator's acceptance of this risk: the spike below decides, as in `05` G.3 (approval forgery in chat). [D-252]
- A spike tests, per host and operating system, whether a model-run command can read the approval credential or call the capture path without the operator (`06` H.4 S4). Where either works or stays unproved, chat approval is off on that host and system (web approval only). If it fails everywhere, chat approval returns to the operator for a redesign. [D-252]
- The Keycloak delegation binds a chat answer to the operator, the machine and the exact question. [D-245]

## C.8 Sequence 3: feedback from an installation to a release

The feedback server replaces the filing on the public issue form (C.2.12). [D-246]

```mermaid
sequenceDiagram
    autonumber
    participant SA as Agent or operator
    participant SR as Screener
    participant SV as Installation server
    participant OP as Operator in the web UI
    participant FS as Feedback server
    participant MT as Maintainers in the triage UI
    participant MI as Maintainers' installation
    participant RM as Release Manager
    participant RC as Release channels

    SA->>SV: feedback_propose with kind and context
    Note over SV: An item of Feedback Kind Local tool stays inside the installation. It is never sent
    SV->>SR: build the report bundle
    SR-->>SV: redacted bundle, no work item content
    SV->>SV: secret scan on the bundle
    SV->>OP: AP-FILE request with the exact text
    OP-->>SV: approve the exact text, with a fresh sign-in
    alt Feedback Kind Security
        SV->>FS: report encrypted to the security public keys, on the separate route
    else other kinds, except Local tool
        SV->>FS: report with the installation's client identity and a request id
    end
    alt the feedback server refuses the report
        FS-->>SV: "server busy, try after #lt;date#gt;"
        SV->>SV: Feedback state Filing Pending, keep the report and retry later
    else the feedback server accepts the report
        FS-->>SV: receipt with the report id
        SV->>SV: Feedback state Filed
        MT->>FS: triage the report
        MI->>FS: pull accepted reports, outbound only
        MI->>MI: create an Inbound Feedback item in the product's project, once per report id
        MI->>RM: the accepted fix is verified
        RM->>MI: Go request of the next scheduled release, with notes in English and Arabic
        MI->>RC: the release ships after the operator approves Go
        FS->>FS: read the notes of the tagged release, mark each named report "released in version X"
        SV->>FS: daily status check
        SV->>SV: Feedback state Released
        OP->>RC: upgrade through the release channels
        SA->>SV: the operator or the Verifier checks the fix again
        SV->>SV: Feedback Closed as Verified
    end
```

| Steps | Rule | Tag |
|---|---|---|
| 1 | Feedback is a governed channel. Outbound items live in the catalog | [D-63] [call C18] |
| 1 | An item of Feedback Kind Local tool is never sent. It stays inside the installation. The operator accepts it, and it closes as Retired | [call C18] [D-140] |
| 2-3 | The Screener redacts tenant data, paths, tokens and personal data | [D-67] [call C18] |
| 4 | The write scan also runs on the bundle | [call C78] |
| 5-6 | Web approval of the exact text, with a fresh sign-in. A chat approval is not enough | [D-68] [D-245] |
| 7 | The installation encrypts a security report to the security public keys that ship in the product repo [D-250], and sends it on a separate route. The private keys never live on the feedback server | [D-246] [D-250] |
| 7 | The format is age. The report is encrypted to every key of the versioned key file that the release pins, and names the key file version. A report refused for a revoked key is encrypted again under a new request id. A queued report goes only to the destination and security key it was approved for. The new encryption needs no new AP-FILE approval. It uses only a verified pinned key file, and the report's history records the old and the new key fingerprints. The approved key is the approved key file of the release [D-251] | [D-250] [D-251] |
| 7 | A security report takes its own move on the encrypted route, never the ordinary filing move. AP-FILE approves the exact redacted text and the private destination before encryption. A failed encryption or a refused receipt leaves it pending | [D-248] |
| 7 | A security report uses the same states as an ordinary report. Only maintainers with the security role see it. Released is set through the maintainer-only record, never through public release notes | [D-249] |
| 8 | Before sending to a changed feedback destination, a confirmation shows the old and the new address and the number of reports waiting. After a new registration, the H12 confirmation approves the move of the waiting ordinary reports to the new address. A waiting security report moves only if the key fingerprint is unchanged. A report whose send to the old server had a lost reply is first checked with the old server [D-251] | [D-249] [D-251] |
| 8 | The installation sends the report with its own client identity. It registered once, after its operator approved | [D-246] |
| 8 | Sending carries a request id. A retry uses the same request id, and the write is idempotent | [D-121 R15] [D-246] |
| 9-10 | Limits: 256 KB per report and 50 reports per installation per day. Near the total monthly budget the feedback server refuses new reports with `server busy, try after <date>`. The installation keeps a refused report and retries, so nothing is lost. A refused 51st report of a day is retried with the same request id at the reset time that the server gives [D-251] | [D-246] [D-251] |
| 9-10 | A refused report stays in Filing Pending. It never reaches triage | [D-248] |
| 9-10 | A report in Filing Pending can be withdrawn at any time, with sending on or off [D-249] [D-251]. The withdrawal cancels its queued dispatch and retries in the same step. A later status poll never reopens it. If the server refuses the withdrawal, the screen shows "withdrawn here; server withdrawal refused" with a way to resolve it. The withdrawal is local at once. A report that was never sent never leaves the installation, and shows "withdrawn" with no server step. Only when a send was tried and its reply was lost does the installation check the server by request id at the next contact, and only if the server got the report does it also withdraw it there [D-250] | [D-249] [D-250] |
| 9-10 | The budget has two limits, each 80% of what the public address meters: requests and outbound bytes | [D-250] |
| 11-12 | Filed = the server's receipt. An identical retry returns the first receipt | [D-248] |
| 13 | The feedback server holds its own triage. Maintainers sign in to the triage UI through the feedback server's Keycloak | [D-246] |
| 13 | Roles "maintainer" and "security maintainer". Report text shows as plain text, with no live links. A maintainer publishes a title and status per report. The server refuses to publish a security report | [D-250] |
| 14-15 | The maintainers' installation pulls accepted reports, outbound only, and creates Inbound Feedback items in the product's project | [D-246] |
| 14-15 | The ordinary pull reads ordinary reports only. The server keeps an accepted report available until the installation confirms a durable import, and sends it again until then | [D-250] |
| 14-15 | Each accepted report is imported once by its stable report id, also after a crash | [D-248] |
| 15 | Inbound text is untrusted. Only a read-only triage agent reads it | [D-121 R14] |
| 16-18 | Routine accepted feedback ships in the next scheduled release. Severity 1 ships at once in a Hotfix | [D-145] [D-227] |
| 17 | The Release Manager prepares Go of that release with notes in English and Arabic | [D-164] [D-81] [D-227] |
| 18 | The operator approves Go | [D-164] [D-83] |
| 19 | The notes of a tagged release list the ordinary report ids it fixes, and the feedback server reads them. A security fix is never named publicly. A maintainer-only record links it | [D-246] [D-248] |
| 19 | The feedback server reads release notes from the product repo's host that the maintainers configure (GitHub or Forgejo), through that host's release API | [D-249] |
| 19 | While that host is down, the server shows "release status stale since" and never marks Released from notes it could not read. After recovery it reads every release since the last one processed | [D-250] |
| 20 | Status checks are daily | [D-246] |
| 20 | Only the reporting installation and the maintainers read a private report and its full status. Anyone reads a published title and status | [D-249] |
| 20-21 | Received, Accepted and Declined are statuses that only a maintainer role sets. Released = a tagged release's notes name the report. An older or repeated status never undoes a newer one (process model §10) | [D-248] |
| 22 | The upgrade comes only through the release channels, never from a link in a report | [D-20] [call C18] [D-246] |
| 23-24 | A released fix that nobody can re-run stays open | [D-66] |
| 23-24 | The reporting installation verifies, reopens or withdraws through the feedback server | [D-248] |
| 23-24 | Each reporter action carries an action id and the status it expects. If a maintainer changed the status first, the action is refused with "status changed, reload" | [D-250] |
