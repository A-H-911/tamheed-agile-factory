# SP3 connectors: design

Status: DRAFT for the operator, revision 4 (revision 2 applies D-245 and D-246, revision 3 applies D-248, revision 4 applies D-250 [D-250]). Step 3 of PD H.6.
Template: `00-template.md`. Flows: `00-flow-register.md`. Coverage lists: `00-completeness.md`. Contracts with SP1: `sp1-server-core.md` as ruled by D-237.
This design cites rules. It restates none. `[new Un]` marks a sentence that no source supports. Section 8 holds row Un. `(D-240, Un)`, `(D-240, Qn)` and `(D-241, Rn)` cite the ruling that settles a sentence. `(D-245, Xn)` cites row Xn of the second ruling batch (`../11-constraints/batch.md`, section "Rulings"). That batch rules the consequences of D-242, the four product-wide constraints. `(D-246)` cites the feedback server rulings (the N6 lines of that batch). `(D-248, Xn)` cites row Xn of the third ruling batch (`../11-constraints/batch3.md`, section "Rulings"). Its row ids are never rows of this design. `(D-250, Xn)` cites row Xn of the fourth ruling batch (`../11-constraints/batch4.md`, Parts A to D and section "Rulings"). Its row ids B4-n, SP7 Un, Hn and Nn are never rows of this design [D-250].
SP3 is sub-project 3 of D-99. The decision log wins over this design (PD 00). Gate A accepted the host mechanisms of PD C.2.9 as calls (D-227).
"D-237 (SP1 Un)" names a ruled row of the SP1 design. A bare "Un" is a row of this design.

## 1. Scope

### 1.1 What SP3 builds

| Part | What SP3 does | Where the rule lives | Decisions |
|---|---|---|---|
| Connector packages | A Claude Code plugin from the product's marketplace. An OpenCode npm plugin package with an exact version. Both hosts must pass the M3 exit test. The OpenCode connector is built first, then Claude Code. This changes the connector order of PD H.2 M3 (D-245, N5). Codex comes later at level 1. Neither Cursor nor Grok Build is in v1. Both are listed as possible later hosts (D-245, X4). The Claude Code plugin is `taf`, its MCP server is `taf`, and the marketplace is `tamheed-agile-factory` (D-240, Q24) | PD C.2.9, F.10, H.2 | F-03, D-29, D-245 |
| Committed footprint | The 3-5 line marked pointer in CLAUDE.md or AGENTS.md, and the plugin enable. Pointer text and skills are open [new U27]. Per machine: tokens and the server address. No absolute paths in committed files | PD C.2.9, D.3.5 (P-02, P-24) | D-30, D-59, D-98 |
| Pointer rule | The pointer routes epics and claims to Tamheed Agile Factory, the tracker in connected repos. ECC, Superpowers and other frameworks stay installed and decide how the agent works | PD C.1, D.4 (N4, N5) | F-13, D-58, D-239 |
| Session brief | The session-start hook fetches the brief (Claude Code). The plugin setup puts it in session instructions (OpenCode) | PD C.2.9, F.4 `session_start` | D-30 |
| Hard block | `pre_tool` checks before an edit, write, commit, push, merge or tag: active item, bound branch, bound worktree, no direct commit to the integration branch or main, claim fencing, the rescue ref. Docs, specs and plans stay free | PM §6.4.2, §6.4.3, F.4, PD C.6 | D-10, D-57, D-101, D-104, D-119, D-121, D-139, D-78 |
| Merge gate | The merge hook allows only the head with a PR check pass. An operator-verified PR check counts. An inspection record never does | PM §6.4.3, PD C.6 | D-105, D-185, D-203, D-210 |
| Release finish hooks | The finish story runs under a consumer agent's claim. The release-finish hook refuses the tag while Go is void. The hook refuses a re-tag of a used version on another commit | PM §6.5, §6.7, [call C71] | D-179, D-123 |
| Enforcement levels and host floors | Level 2 only on fail-closed hosts. A version floor per host in each connector release. On an older host build, hard block and chat approval are off, shown as "soft enforced". Host version detection is open [new U24] | PD C.2.9, B.8, G.4 | D-10, D-29, D-192 (M16) |
| Contract checks | A contract check per enforcement hook kind at connector start. The connector reports the loaded install (scope and version). A user-scope install is refused. Connector start means each host session start. The connector runs the start-time contract test, reports the install scope, the connector version and the host version, and the brief of that session says whether chat approval is on. A failed or unclear result turns chat approval off for that host in that session, even if an earlier session passed. Web approval stays (D-250, B4-6) [D-250] | PM §9.2, F.4 `contract_report`, [call C76] | D-74, D-121 R8 |
| Protected files and drift | Hook scripts, connector settings and MCP files need the operator's approval to change. The pointer section stays unlocked by an active item. `drift_report` sends the drift hash. The drift timer interval is open [new U23]. The OpenCode protected files: every `opencode.json` and `opencode.jsonc` at any depth, the same files under each `.opencode/`, every `.opencode/plugins/` directory, and each local plugin directory that one of those files names. Agents, commands and skills under `.opencode/` stay free, as `.claude/` skills do under D-70 (option (a) of `batch4-binchanges.md`, which B4-3 takes; option (b), the whole tree, was not taken). Spike S3 lists OpenCode's real load paths, including files a plugin imports and symbolic links, and the list follows S3. Config outside the repo cannot be protected: a change there shows as drift in the brief and on the health screen (D-250, B4-3) [D-250] | PD C.2.9, PM §6.4.3, F.4 | D-70, D-132 |
| Chat approval capture | Pre-check, host dialog, post-check, capture with the approval token, the request id and the hash of the shown text. A chat answer also needs the operator's Keycloak delegation for that machine, bound to the exact question. The delegation lasts 12 hours. When it expires, the approval waits in the web inbox (D-245, K6). Each answer is bound to its exact request, choices and revision. Expiry, sign-out, revocation or a text mismatch sends the question to the web inbox. The delegation never lets an agent approve (D-248, C4) | PD C.7, F.4 `approval_capture` | D-12, D-16, D-26, D-34, D-74, D-121 R6, D-171 |
| Progress, hours and host cost | `post_tool` progress facts and active hours. `git_ping` after push, merge or tag. Agents push at every progress event. Host model spend goes in the PD F.4 host-spend observation, sent when the host exposes its spend (D-240, Q19). How the connector reads it per host is Builder's [new U26]. Agent hours are the sum of gaps between hook events of a session, each gap capped at 5 minutes, booked to the session's active claim (D-240, U10) | F.4, PD E.5.2, PM §2.1 | D-71, D-107, D-53 |
| Heartbeat | A timer while a claim is Active, also while the session waits for the operator, because an Expired claim never revives (D-121 R4) [new U22]. Lease 30 minutes, heartbeat every 5 minutes | F.4, F.2.4, PM §6.4.1 | D-121 R4, D-237 (SP1 U11) |
| Handoff | Asked at compaction and stop, where the host allows it. With none, the server writes one from the journal | F.4 `handoff`, PD C.2.9 | D-42 |
| Unreachable server and local journal | The per-consumer level decides: block tracked work (default), or queue facts and replay. Claims and approvals never queue. Queued records carry the server epoch last seen. The journal replays in one order per repo: each repo's records replay in local write order. A refused or stuck record stops only its repo. Caps: an age cap (default 7 days) and a size cap (default set in the LLD from a measurement), both settings. At either cap no new tracked work starts on that machine. An unacknowledged record is never deleted, except by a purge or the operator's recorded discard (D-250, B4-11) [D-250]. A local repair screen covers a connector that cannot reach the server (D-245, U3). The CLI serves it as a small local page on the machine, so it works while SP1 is down (D-249, H9) | F.4, PM §9.2, [call K6] | D-11, D-14, D-121 R9, D-231 |
| Client-side fencing | The connector refuses a server with a lower epoch than the highest it saw. The answer to the first authenticated call of a connection carries the epoch: `session_start` and `heartbeat`. The connector stores the highest epoch and refuses a lower one before its first write. A re-authentication reads the epoch again (D-240, Q1). The connector receives the current epoch with its token at enrolment (D-241, R1). Enrolment also returns the server epoch (D-248, C8) | F.4, PD G.6, [call C125] | D-218, D-248 |
| Lost-window claims | A hook check that names a lost-window claim receives "claim unknown after restore, claim again". The new claim binds the existing branch | F.2.4, F.4, PM §9.2 | D-234 |
| Worktrees | One worktree per claimed item on each machine. A worktree finds its project through the git common directory, else the remote URL. Cleanup after Closed plus the worktree retention. Worktree retention is a project setting, default 7 days (D-245, X5). Branches stay. Windows read-only flags cleared first. Unpushed commits keep the worktree | PD C.2.9, PM §6.4.3, F.2.4, [call C101] | D-104, D-139, D-192 (m2), D-218 |
| Bound-branch repair | A removed bound branch is recreated from the worktree or a bundle of pinned commits. A renamed one is refused with "rename the branch back to <name>" | PM §6.4.3, [call C66] | D-101 |
| `connect` and onboarding | Detect hosts and frameworks. Five entry paths: greenfield, adopt (deferred, an Analyst intake instead), tamheed import, extra repo, second machine. The repo link request carries the intake: test command, test platform, result adapter, report paths. One operation id resumes an interrupted link. The server creates the Chore enabler at approval. `connect` proposes detected intake values for the operator to confirm [new U29]. Unfamiliar code needs an explicit trust choice at repo intake (D-245, S5). The central UI holds the settings of each connector and repo, and sends them at session start. An "add a machine" screen shows the command and the one-time code. A protected file changes by an approval that `connect` applies and acknowledges (D-245, U3). Each connector keeps two separate credentials, both Keycloak clients, enrolled by Keycloak's device code. The approval credential stays out of MCP. Enrolment also returns the server epoch (D-248, C8) | PD C.2.9, PM §6.9 step 1, F.8 Projects and repos | D-59, D-98, D-41, D-134, D-151, D-187, D-203, D-218 |
| `connect --reauth` | After a restore, a new token per consumer machine. The address stays. After a restore every machine client enrols again (D-245, K5) | PD G.6.1 step 6, F.10 | D-234 |
| Connector switch from tamheed | The switch is an AP-PROC change of protected files. SP1 marks it passed from the connector's drift and contract reports. Until it passes, claims on the repo's items are refused. A `connect` switch mode makes every repo edit as one AP-PROC change after the final import (D-240, Q10). SP1 marks the switch passed only when the connector's report shows the tamheed plugin disabled in that repo (D-241, R14). The product keeps the `connect` switch step. The tamheed importer is a separate tool outside the product (D-245, S8 and follow-up) | PD C.2.9, H.3.1 phase 4, H.3.2, PM §6.5 | D-208, D-203, D-132, D-237 (SP1 U9) |
| Framework adapters | Map Superpowers specs and plans and ECC output to items, evidence, handoffs and Lesson candidates. Triggers and detection are open [new U25] | PD C.2.9 | D-59 |
| MCP and A2A reach | MCP over remote HTTP with the MCP token header. The A2A bridge tool is one MCP tool on the server edge. Every identity is a Keycloak identity. Machines use the device grant and service accounts. Spikes test the MCP sign-in in Claude Code and OpenCode. Fallback if they fail: machine clients use server-issued tokens (D-245, K1). Only the failing host's MCP path falls back to a server-issued token. Its approval hook, the other host and the runners keep Keycloak identities (D-248, C7). The connector reaches the server on localhost by default, and on the chosen private network address only when remote access is on (D-248, C9) | PD C.2.9, F.2.6, F.3 | D-07, D-15, D-37, D-248 |
| Unattended loop | The consumer side of the v1 loop: stop words, parking, the atomic server picker | PD D.2 CA-24, D.3.5, PM §6.4.1, [call C65] | D-41 |
| Docs and tests | Connector docs and user guide in English and Arabic, English in controlled English. Per-host contract tests, real-host end-to-end runs under a $5 cap, the G.4 layers for SP3 parts | PD G.4, G.10, F-07 | F-07, D-19, D-24, D-32, D-157 |

- D-121 (family rules R1 to R15) applies to every part. R4, R6, R8, R9 and R15 apply most.
- D-171 and D-178 set the connector-silence rule: silence reads "enforcement unknown since last contact". Only independent evidence marks a connector disabled (PD C.2.9). SP1 decides that reading. SP3 sends the reports.
- D-210 keeps parallel merges. The merge hook still decides per head (H5-08).
- D-236 makes the M3 exit test run the home-server-loss drill again with real connectors. Changed by D-248 (C2): M3 repeats the one-machine restore drill with real connectors. The two-machine drill is the standby add-on's exit test.
- D-227 accepted the host mechanisms of PD C.2.9 and the calls of F.4 that this design cites.
- Capability rows (PD D.2): CA-06 (hooks), CA-12 (handoff and resume, hook side), CA-13 (capture), CA-23 (consumer connector), CA-24 (loop, with SP2). PD D.2.1: claims, branches and worktrees (with SP1), the Chore enabler (`connect`).
- Each machine holds its own connector tokens (D-59, PD G.6.1 step 6). Each machine's token is its own actor (D-240, B5).
- SP3 never writes the heading text "## Tamheed progress tracking" or the note span markers of tamheed. Only the switch step of Q10 removes the span. One test asserts it (D-240, Q25).

### 1.2 What SP3 does not build

| Part | Owner | Flow |
|---|---|---|
| Hook API, brief content, claim engine, leases, approval records and their checks, replay inbox, connector floors, the switch-passed mark | SP1 (F.1, D-237) | FL-11 to FL-14, FL-52 |
| MCP tools and the A2A bridge tool on the server edge | SP1 hosts. SP2 owns A2A tasks (F.1) | FL-01 to FL-07 |
| Approval service and the chat question text | SP2 (F.1, PD C.7 step 4) | FL-29 |
| The M1 page, then the full inbox, health screen, connector state views. The M1 page is the first slice of the one web app (D-245, S10) | SP4 builds the web UI from M1, SP1 the API (D-248, G7) | FL-22, FL-20 |
| Package publishing, signed checksums, the `tamheed-agile-factory` CLI (D-239), the runner package and runner re-auth | SP6 (F.10) | FL-43, FL-41 |
| Importer, final import, migration order. The tamheed importer is a separate tool outside the product (D-245, S8) | SP5 (F.9, D-246) | FL-24, FL-52 |
| Codex connector | Later, after the first two hosts (PD H.2). Cursor and Grok Build are possible later hosts, not in v1 (D-245, X4) | none |

## 2. Dependencies

### 2.1 Sub-projects

| Sub-project | SP3 needs | SP3 gives | Flows |
|---|---|---|---|
| SP1 | Hook API answers (allow or deny, brief, levels, contract status). MCP tools. Repo link and intake endpoint. Token issue. The lost-window refusal. The connector floor per project | Hook messages with claim id and connector version. Queued records with the epoch last seen. Contract, drift and install reports. Repo link requests | FL-01 to FL-05, FL-07, FL-11 to FL-14, FL-28, FL-34, FL-35, FL-45, FL-52, FL-54, FL-55, FL-59 |
| SP2 | The question text of each chat approval (through the brief or the bridge reply). A2A tasks behind the bridge tool. The Scrum Master's waiting list for stalled `Verifying` claims | Captured answers reach the approval service through SP1 records. A2A tasks from consumer sessions | FL-06, FL-12, FL-29 |
| SP4 | Shows "soft enforced", "enforcement unknown since last contact" and the connector state | Nothing direct. Reports reach SP4 through SP1 events | FL-13 (through F.6) |
| SP5 | The final import before the switch, and the switch order | The connector half of the switch | FL-52 |
| SP6 | Packaging of the two connectors, the CLI that carries `connect` and `connect --reauth`, the pipeline stage for per-host contract tests and real-host runs | Connector content and the published host floors | FL-41, FL-43 |

- SP3 builds `connect` and `connect --reauth` as one module. SP6 ships it inside the CLI (D-240, Q22).
- A `connect` switch mode makes every repo edit of the connector switch as one AP-PROC change, after the final import (D-240, Q10).
- SP3 ships a loop driver that starts one host session per item. SP1 picks and claims atomically. SP2 gives the brakes and the parking notice (D-240, Q21).

### 2.2 Spikes

| Spike | What it settles in SP3 | Gates |
|---|---|---|
| S3 OpenCode fail-closed blocking | Whether OpenCode runs at level 2, or at level 1 shown as "soft enforced". The first OpenCode floor [new U17]. S3 lists OpenCode's real load paths, including files a plugin imports and symbolic links. The OpenCode protected-file list follows S3. Fallback if S3 shows that the connector cannot block a change on OpenCode: the drift hash catches it at session start and before a commit, and tracked work stops until the operator approves (D-250, B4-3) [D-250] | M3 |
| S4 Chat answer capture | The answer shapes, timeout and pre-filled detection on both hosts. The contract test. Fallback: web approval only for that host [new U18] | M3 |
| S6 Windows worktrees and line endings | Worktrees, long paths and hooks on Windows in M0. A full claim-to-Closed run with zero export diff in M3 [new U19] | M0, M3 |
| S8 MCP dual revision | The server serves the MCP revision each host speaks. SP3 consumes the result | M1 |
| Keycloak MCP sign-in in Claude Code and OpenCode | Whether the connectors sign in to Keycloak. Fallback if the spikes fail: machine clients use server-issued tokens (D-245, K1). Only the failing host's MCP path falls back (D-248, C7). A spike proves both device-code flows per host (D-248, C8). No ruling names that spike | Before the LLD (D-245, L1) |

- S3 and S4 also set the first published host floors for Claude Code and OpenCode (PD H.4, C.2.9).

## 3. Data owned

### 3.1 Owned: SP3 defines, writes and versions

| Data | Holds | Source |
|---|---|---|
| Connector packages | Hook configuration, the local connector command, at most three skills, plugin manifests | PD C.2.9, D.3.5 (P-12), F.10, [call K6] |
| Committed footprint per consumer repo | The pointer section and the plugin enable | D-30, D-59 |
| Per-host floor table per connector release | The oldest host version on which every enforcement hook passes its crash, timeout and bad-output tests. SP3 owns the versioned host-floor table (D-240, Q23) | PD C.2.9, G.4 |
| Per-host contract tests | Enforcement hooks and chat capture per supported host version | D-74, PD G.4 |
| Local journal per machine | Queued facts, each with the server epoch last seen. The journal is a purge holder: it scrubs on the purge command and confirms (D-240, Q3). One replay order per repo, with an age cap and a size cap (D-250, B4-11) [D-250] | F.4, PM §9.2, D-231, PD G.8 |
| Local connector state per machine | Server address, tokens, repo-to-project map, the highest server epoch seen, the last good contact time, the pending link operation id | D-59, D-218, F.4, D-121 R8. The central UI holds the settings of each connector and sends them at session start (D-245, U3). The UI shows when each connector last applied its settings (D-248, G29). No ruling names the message that reports it |
| Worktrees per machine | One per claimed item, removed after the retention period | D-104, [call C101] |

- The approval token sits in the OS credential store (D-240, B4).
- The location and format of the local connector state are open [new U15].
- The format and location of the local journal are open [new U16]. Its replay order and retention follow D-250 (B4-11): see 1.1 [D-250].

### 3.2 Read only or held for others

| Data | Owner | What SP3 does with it |
|---|---|---|
| Session brief | SP1 (FL-45) | Shows it at session start |
| Claim state, lease end, bound branch, worktree name | SP1 (F.2.4) | Enforces it through the server's `pre_tool` answer (F.4) |
| Approval requests and their stored hash | SP1 records, SP2 text | Pre-check and capture compare against them |
| Enforcement level, contract status, connector floor | SP1 (F.4, F.11) | Applies them in hooks |
| Approved state of protected files | SP1 (AP-PROC records) | Sends drift hashes. SP1 compares |
| Tokens | SP1 issues (F.8 Tokens). Changed by D-245 (K1): Keycloak identities, and SP1 checks tokens offline | Holds them on the machine |

## 4. Flows

| Flow | SP3 role | Note |
|---|---|---|
| FL-01 | Producer | Read tools from the host through the MCP config. Reads stay open below the floor (F.2) |
| FL-02 | Producer | `whats_next`. Also the loop picker (D-240, Q21) |
| FL-03 | Producer | Write tools. The framework adapters write through them under the connector's actor |
| FL-04 | Producer | Claim tools. The worktree-setup acknowledgment gives the connector the claim id (D-240, U6). Worktree setup follows `claim_take` (F.2.4) |
| FL-05 | Producer | Evidence tools. `verdict_report` never counts for Closed (D-141) |
| FL-06 | Producer | The A2A bridge tool on the server edge. SP2 owns the task contract |
| FL-07 | Producer | `feedback_propose` from a consumer session |
| FL-11 | Producer | Hook checks. SP1 owns the message fields (F.4) |
| FL-12 | Producer | Chat capture. S4 sets the contract test. The chat answer needs the operator's delegation for that machine (D-245, K6) |
| FL-13 | Producer | Contract, drift and install reports at connector start and on a timer. Connector start means each host session start (D-250, B4-6) [D-250] |
| FL-14 | Producer | `replay` from the local journal |
| FL-28 | Producer | `connect` submits the repo link and intake. `connect` shows a one-time code. The operator approves it on the signed-in web page. The server hands the token to the waiting client (D-240, Q8). Changed by D-248 (C8): enrolment uses Keycloak's device grant, whose user code is the one-time code of Q8. Machines use the device grant and service accounts (D-245, K1). An "add a machine" screen shows the command and the one-time code (D-245, U3) |
| FL-34 | Consumer | The lost-window refusal. The connector shows it and the agent claims again |
| FL-35 | Consumer | Client-side fencing. The answer to the first authenticated call carries the epoch (D-240, Q1). The connector receives the current epoch with its token at enrolment (D-241, R1) |
| FL-41 | Producer | `connect --reauth`. SP3 builds it. SP6 ships it in the CLI (D-240, Q22) |
| FL-43 | Content producer, packaging consumer | SP6 packages and signs the two connectors (F.10) |
| FL-45 | Consumer | Brief at session start, with sub-agent nudges and "soft enforced" |
| FL-52 | Producer of the reports | SP1 marks the switch passed from drift and contract reports (D-237 SP1 U9). A `connect` switch mode makes the repo edits (D-240, Q10) |
| FL-54 | Producer | Connector version on every hook message, the hook path major, the host version against the floor |
| FL-55 | Producer | Each queued record carries the epoch last seen (D-231) |
| FL-72 | Producer | Machine sign-in to Keycloak by the device grant. SP1 checks tokens offline (D-245, K1). Two Keycloak clients per connector, enrolled by device code (D-248, C8). Only the failing host's MCP path falls back (D-248, C7) |
| FL-73 | Consumer | The operator's delegation for this machine, which a chat answer needs (D-245, K6). Each answer is bound to its exact request, choices and revision (D-248, C4) |
| FL-59 | Producer | Host cost into reports (D-53). PD F.4 gains one host-spend observation with a version. SP3 reads it, SP1 records it with the cost record, SP4 shows it (D-240, Q19) |

## 5. Failure behaviour per boundary

| Boundary | Failure | Rule |
|---|---|---|
| Hook on a fail-closed host | A hook failure or timeout blocks. The deny text names the boundary and the last good contact | F.4, D-29, D-121 R8. Timeouts per host [new U17] |
| Host not fail-closed, or older than the floor | Level 1: the server refuses, hooks nudge. Hard block and chat approval off. "soft enforced" | D-10, D-29, PD C.2.9, S3 |
| Server unreachable | The per-consumer level decides. Block tracked work is the default. Claims and approvals never queue. A local repair screen covers a connector that cannot reach the server (D-245, U3). The CLI serves it as a small local page on the machine, so it works while SP1 is down (D-249, H9) | D-11, D-14, D-121 R9. The level is a server setting per connector actor, sent in the `session_start` answer and cached on the machine. With no cache: block (D-240, U8). Tracked work follows per-repo path lists captured at repo intake, with a default, changed under AP-PROC (D-240, U9) |
| Replay after an outage | Facts apply. State writes go to the replay inbox | D-121 R9 |
| Replay record refused or stuck | It stops only its repo. That repo shows "blocked" in the brief and on the health screen. The other repos replay on [D-250] | D-250 (B4-11) |
| Local journal at its age cap or size cap | No new tracked work starts on that machine. An unacknowledged record is never deleted, except by a purge or the operator's recorded discard [D-250] | D-250 (B4-11) |
| Replay after a restore | Every record from a lower epoch goes to the replay inbox, facts included | D-231 |
| Lost acknowledgment of a replayed record | A repeat has no second effect | D-121 R15 |
| Server with a lower epoch than the highest seen | The connector refuses it | F.4, [call C125]. Epoch source: D-240 (Q1), D-241 (R1) |
| Token refused after a restore | The deny text names the boundary. The operator runs `connect --reauth` on that machine. After a restore every machine client enrols again (D-245, K5) | PD G.6.1 step 6, D-121 R8 |
| Keycloak down for longer than the token life | Hooks stop | D-245 (K1) |
| Chat answer after the operator's delegation for that machine expired | The approval waits in the web inbox | D-245 (K6) |
| Chat answer after sign-out or revocation of the delegation, or with a text mismatch | The question goes to the web inbox | D-248 (C4) |
| MCP sign-in spike fails on one host | Only that host's MCP path falls back to a server-issued token. Its approval hook keeps its Keycloak identity | D-248 (C7) |
| Lost-window claim | "claim unknown after restore, claim again". The new claim binds the existing branch | F.4, D-234. Worktree reuse [new U20] |
| Connector below the project floor | Claims, writes and chat approvals refused with "update the connector". Reads stay open | F.2, F.11, PM §6.4.2 |
| Older tool listing, renamed tool | "tools changed, restart the host session". "renamed to X" for one minor version | F.11, [call C76] |
| Hook path version | The server serves the current and the previous major | F.11 |
| Contract check fails | Chat approval off for that host. The brief says so. The web works. A failed or unclear result at a host session start turns chat approval off for that session, even if an earlier session passed (D-250, B4-6) [D-250] | D-74, D-250 (B4-6) |
| OpenCode change that the connector cannot block | Fallback if spike S3 shows it: the drift hash catches the change at session start and before a commit. Tracked work stops until the operator approves [D-250] | D-250 (B4-3) |
| Config outside the repo changed | It cannot be protected. The change shows as drift in the brief and on the health screen [D-250] | D-250 (B4-3) |
| Capture without the request id | Refused | D-121 R6 |
| Shown text, choices or ids differ from the stored request | Chat approval refused for that request. Web approval | D-171. `pre_tool` also covers the host question tool: the server checks the request id and the text hash before the dialog (D-240, U7) |
| Question call with pre-filled answers | Denied | F.4 [call] |
| Timeout answer or unknown answer shape | Refused | F.4 [call] |
| Stale, Void or Late answer | Recorded, never applied | D-121 R6 |
| Protected file changed without approval | Drift event | D-132 |
| User-scope install | Refused | PM §9.2, [call C76] |
| Non-Active claim | The hook refuses a commit, push or merge, except the four listed writes | PM §6.4.2, D-121 R4 |
| Claim paused for membership | The hard block stops new edits. A merge waits | D-119, PM §6.4.2 |
| Worktree setup fails after the claim | A retry resumes the same claim id. Incomplete setup shows and is reconciled before a takeover | F.2.4. The acknowledgment is a named F.4 message with claim id, worktree id and machine. It is safe to repeat (D-240, U6) |
| Bound branch removed or renamed | Recreated, or "rename the branch back to <name>" | [call C66] |
| Worktree with unpushed commits at cleanup | Stays. The brief reports it | PD C.2.9, D-192 |
| Repo link interrupted | Resumes from its operation id | D-218 |
| Repo without test command, platform, adapter or report paths | Its work items cannot close | D-134, D-203 |
| Connector switch not yet passed | Claims on the repo's items refused | PD H.3.1, D-208, D-237 |
| Connector switch failed | "switch failed". The operator enables the tamheed plugin again. tamheed writes again | PD H.3.2, D-203, D-208 |
| Token revoked | The actor's claims end with reason Revoked. Hooks then refuse fenced work | PD G.2, [call C65] |
| Connector silent | "enforcement unknown since last contact" | D-171, D-178 |
| Go void | The release-finish hook refuses the tag | D-123, PM §6.5 |
| Promotion push while main is not at the expected head | The release-finish `pre_tool` check denies a push to main when the remote main is not at the expected head. The mirror stays the record | D-179, D-235, D-240 (U13) |
| Re-tag of a used version on another commit | Refused by the hook | PM §6.7, [call C71] |
| Session ends with no handoff | The server writes one from the journal | D-42 |
| Host model spend unreadable | Cost reads "Tamheed Agile Factory only". The label applies only when the host exposes no spend (D-240, Q19) | D-53 |

## 6. Security boundary

### 6.1 Walls, tokens and identities

| Wall or token | SP3 enforces | Source |
|---|---|---|
| Token wall | Each connector token is scoped to one project and is revocable. The connector uses the token of the project that the worktree maps to | PD G.1, D-15, D-218 |
| MCP token | Held in the host MCP configuration on the machine. It never approves. Changed by D-245 (K1, K3): every identity is a Keycloak identity, and machine tokens live 5 minutes (D-245, K1, K3). Each connector keeps two separate credentials, both Keycloak clients (D-248, C8) | D-26, PD G.2, D-248 |
| Operator delegation per machine | A chat answer needs the operator's Keycloak delegation for that machine, bound to the exact question. It lasts 12 hours. It lets one machine carry the operator's own answers and never lets an agent approve (D-248, C4) | D-245 (K6), D-248 (C4) |
| Approval token | Read only by hook scripts. Sent only on `approval_capture`. Never in env vars or MCP. The approval credential is its own Keycloak client and stays out of MCP (D-248, C8) | D-26, F.4, PD E.3.2, D-248 |
| Actor per machine | Each machine holds its own tokens. Each machine's token is its own actor (D-240, B5) | D-48, D-59, PD G.2 |
| Network reach | The connector calls the server on localhost by default. Remote access is a setting. Tailscale is the supported and recommended way, and a user's own private DNS name and certificate is the other way (D-245, M8). The product listens on the chosen private network address only when remote access is on (D-248, C9) | D-15, D-160, D-248 |
| Protected files | Changes need the operator's approval. The drift hash reports every change | D-70, D-132 |
| Guard rails, not a sandbox | Hooks and the agent share an OS user. The operator accepts this | D-34, PD D.4 (N21) |
| Agent-sent "approved" flag | Never proof. Only hook capture or the web proves an approval | D-16, PD D.4 (N10) |

- The approval token sits in the OS credential store on the machine (D-240, B4).
- `connect` and `connect --reauth` use the one-time code enrolment. No token text shows in the browser (D-240, Q8). Machines use the device grant (D-245, K1). Each connector enrols its two credentials by Keycloak's device code (D-248, C8).
- The connector supplies the session id and the version as MCP headers through a host header mechanism, proved by a new M0 probe (D-240, U4). Fallback if the probe fails on a host: claim tools take a session id that the brief supplies, and the server refuses an id that matches no open session of that token (D-241, U4).
- Deny texts and notices are in English in controlled English, with rule codes (D-240, U14).

### 6.2 G.3 threat rows (keys in `00-completeness.md`)

| Row | SP3 control | Source |
|---|---|---|
| T-03 | Two tokens. The hook captures the dialog answer with the server-built request id | D-26, D-16, D-34, D-121 R6 |
| T-04 | The capture carries the hash of the shown text, choices and ids. A mismatch goes to web approval | D-171 |
| T-05 | A contract test per host version in the pipeline and at each host session start. On a failed or unclear result chat approval is off for that session (D-250, B4-6) [D-250] | D-74, D-250 (B4-6) |
| T-06 | Deny question calls with answers. Refuse timeout answers and unknown shapes | F.4 [call] |
| T-10 | Contract and drift reports at start and on a timer, so silence is visible | D-171, D-178 |
| T-12 | Hard block on fail-closed hosts. Hooks refuse non-Active claim writes except the four listed | D-10, D-29, PM §6.4.2 |
| T-15 | The connector refuses a lower-epoch server | [call C125], F.4 |

## 7. Acceptance tests

| Test | Expected outcome | Source |
|---|---|---|
| H5-04 Connector silence | As PD H.5 row H5-04. SP3 side: a disabled plugin sends no report, and the brief and the control plane read "enforcement unknown since last contact" | D-178, D-171 |
| H5-07 Diverged main at promotion | As H5-07. SP3 side: the finish story runs under a consumer claim. The hook's report is a hint only. The release-finish hook denies the promotion push when the remote main is not at the expected head (D-240, U13) | D-179, D-180 |
| H5-08 Parallel merge failure | As H5-08. SP3 side: the merge hook decides per head. Only the owner's claim gets hook rights back. A blocked claim keeps its hook state | D-210, [call C122] |
| H5-12 Worktree setup fails after the claim | As H5-12. SP3 side: the connector retries with the same claim id and never takes a second claim | F.2.4 |
| H5-16 Stalled `Verifying` claim | As H5-16. The key was H5-15 before D-248 added the feedback row. SP3 side: the merge hook refuses a head with no PR pass. A takeover on the same branch gets a worktree | D-203, [call C109] |
| H5-11 on real connectors | As H5-11, run again in the M3 exit test: `connect --reauth` per machine, each connector passes its contract check, a lost-window claim is claimed again on its branch. Changed by D-248 (C2): M3 repeats the one-machine restore drill with real connectors. The two-machine drill is the standby add-on's exit test | D-236, D-234, D-248 |
| M3 exit | As PD H.2 row M3. Both hosts pass it (D-245, N5) | D-99, D-236 |
| Per-host contract | Each enforcement hook kind denies on crash, timeout and bad output on a fail-closed host. The results set the published floor | PD G.4, D-192 |
| Chat capture contract | A pre-filled call is denied. A timeout answer and an unknown shape are refused. A capture without a request id is refused. A mismatch goes to the web. Only `approval_capture` carries the approval token | D-74, D-26, D-171, S4 |
| Real-host end-to-end | A real host takes a seeded project through claim, PR, merge and Closed under the $5 cap | PD G.4, D-157 |
| Hard block [new U30] | Source edits without an active item are refused. Docs, specs and plans pass. Commits on an unbound branch, direct commits to the integration branch and main, and work outside the bound worktree are refused | D-57, D-101, D-104 |
| Non-Active claim writes [new U30] | Each of the four listed writes passes. Every other commit, push or merge is refused | PM §6.4.2 |
| Protected files [new U30] | A change without approval is refused or raises a drift event. The pointer section stays editable with an active item. On OpenCode, when the connector cannot block the change, the drift hash catches it at session start and before a commit, and tracked work stays stopped until the operator approves (D-250, B4-3) [D-250] | D-132, D-250 (B4-3) |
| Floors [new U30] | An older host build reads "soft enforced" with chat approval off. A connector below the project floor cannot claim or write and can still read | PD C.2.9, F.11 |
| Unreachable server [new U30] | The default level blocks tracked work. Level 1 queues facts. A claim or an approval never queues | D-11, D-14, D-121 R9 |
| Replay [new U30] | Facts apply. State writes reach the inbox. After a restore every lower-epoch record reaches the inbox. A repeated replay has no second effect | D-121 R9, D-231, D-121 R15 |
| Client fencing [new U30] | A connector that saw a higher epoch refuses a returning former home server | [call C125] |
| Worktree mapping [new U30] | Every worktree of a linked repo maps to the same project | D-218 |
| Worktree cleanup [new U30] | Removed after Closed plus the project's worktree retention, default 7 days (D-245, X5). Unpushed commits keep it and the brief says so. Windows read-only flags do not block removal | [call C101], D-192 |
| Bound-branch repair [new U30] | A removed bound branch is recreated. A renamed one is refused with the rename text | [call C66] |
| Repo link and intake [new U30] | Shared with the SP1 test of the same name: an interrupted link resumes to one approved link with its intake and one Chore enabler | D-187, D-203, D-218 |
| Connector switch [new U30] | Claims on the repo's items are refused until the drift and contract reports show the approved files. A failed switch reads "switch failed" and tamheed writes again | PD H.3.1, H.3.2, D-237 |
| Handoff [new U30] | Compaction and stop ask for a handoff. With none, the next brief shows the server-written one | D-42 |
| Windows run [new U30] | A full claim-to-Closed run on the Windows consumer gives zero export diff | S6 |
| Promotion pre-check | Test: the remote main moves after the pre-check, and the promotion fails against the old expected head | D-240 (U13) |
| First write after a restore | Test: the first write against a former home server that returns. The connector refuses the lower epoch before its first write | D-240 (Q1) |
| Chat delegation | A chat answer with no live delegation for that machine leaves the approval waiting in the web inbox. Sign-out, revocation or a text mismatch sends the question to the web inbox (D-248, C4) | D-245 (K6), D-248 (C4) |
| Local repair | A connector that cannot reach the server is repaired on its local repair screen. The CLI serves that screen as a small local page on the machine (D-249, H9) | D-245 (U3), D-249 (H9) |
| Coexistence with tamheed | SP3 never writes the heading text "## Tamheed progress tracking" or the note span markers of tamheed. A new legacy session opened after the switch does not bring the note back | D-240 (Q25), D-241 (R14) |

- Case specs for these tests are step 5 [new U30].

## 8. Unresolved decisions

### 8.1 Operator's

Ruled by D-240 (2026-12-04) and D-241 (2026-12-05). The Ruling column holds the accepted option of each row. The options and recommendations stay as the record of what was asked. A row id Qn, Bn or Rn names a row of `reviews/consolidated-batch.md`. An option letter after Qn is the letter of that batch row, not of the row in this table. "Changed by D-245 (row)" marks a row that the second ruling batch (2026-12-05) changes.

| Id | Item | Options | Recommendation | Ruling |
|---|---|---|---|---|
| U1 | Owner of the `connect` and `connect --reauth` code (register F11). F.1 gives `connect` to SP3. F.10 lists both as commands of the SP6 CLI | (a) SP3 builds both as one module. SP6 ships the module inside the `tamheed-agile-factory` CLI. (b) SP6 builds the CLI commands. SP3 gives host detection and file edits only. (c) A separate `connect` command in each connector package | (a): it keeps F.1 and F.10 both true with one code owner | Q22 (a), D-240 |
| U2 | Enrolment: how `connect` and `connect --reauth` get tokens and submit the repo link. F.8 needs an operator session, and a new machine has no token yet | (a) `connect` shows a one-time code. The operator approves the link (AP-PROC) and the machine's tokens on the signed-in web page. The server hands the tokens to the waiting `connect`. (b) The operator issues tokens in F.8 Tokens and pastes them into `connect`. The link request then goes with the new MCP token | (a): no token text passes through a clipboard, a chat or a host transcript | Q8 (a), D-240. Changed by D-245 (K1, U3): machines use the device grant and service accounts. An "add a machine" screen shows the command and the one-time code. Changed by D-248 (C8): two Keycloak clients per connector, enrolled by Keycloak's device code. The approval credential stays out of MCP. Enrolment also returns the server epoch |
| U3 | Storage of the approval token on the consumer machine. The MCP token sits in the connector MCP config (PD G.2) | (a) The OS credential store, read by the connector command. (b) An owner-only file outside the repo and outside the host configuration | (a): it keeps the token out of files the agent reads in normal work (D-26) | B4 (a), D-240 |
| U4 | How the server binds an MCP call to its host session and connector version. MCP calls go from the host to the server, not through the connector command (PD C.2.9). F.2 and PM §6.4.1 apply the floor and one active claim per session to them | (a) The server binds MCP calls of a token to the session that the latest `session_start` of that token opened. (b) The connector supplies session id and version as MCP headers through a host header mechanism, proved by a new M0 probe. (c) Claim tools take a session id that the brief supplies | (b): the session id then comes from the host, not the model, and two sessions on one machine stay apart | (b), D-240. Fallback (c) if the probe fails on a host, D-241. Changed by D-245 (K1): spikes test the MCP sign-in in Claude Code and OpenCode. Changed by D-248 (C7): only the failing host's MCP path falls back |
| U5 | How the server epoch reaches the connector. F.4 asks the connector to refuse a lower epoch. Live calls carry no epoch (D-237 SP1 U3). No answer carries one | (a) The `session_start` and `heartbeat` answers carry the server epoch. (b) Every hook answer carries it | (a): a returning server is caught within one heartbeat, and the change to F.4 stays small | Q1 (a), D-240. It amends D-237 U3. R1, D-241 |
| U6 | The acknowledgment of worktree setup that F.2.4 names. F.4 has no message for it | (a) A named F.4 message with claim id, worktree id and machine, idempotent per claim. (b) A progress fact inside `post_tool` | (a): H5-12 then tests one explicit, repeatable acknowledgment | (a), D-240. Safe to repeat. It also gives the connector the claim id |
| U7 | A server check of the question before the dialog shows. PD C.7 step 8 places the match there. F.4 runs it at capture | (a) `pre_tool` also covers the host question tool: the server checks the request id and the text hash before the dialog. (b) Local pre-check only. The match runs at capture | (a): a swapped question never reaches the operator's eyes (T-04) | (a), D-240. PD C.7 and F.4 are amended |
| U8 | Where the per-consumer unreachable level (D-11) is set | (a) A server setting per connector actor, sent in the `session_start` answer as the enforcement level is, and cached on the machine. With no cache: block. (b) A field in the committed connector settings, a protected file | (a): one source of truth, and a change is journaled | (a), D-240. Changed by D-245 (U3): the central UI holds the settings of each connector |
| U9 | Which paths count as source for the hard block and as tracked work when the server is unreachable. D-57 frees docs, specs and plans | (a) Per-repo path lists captured at repo intake, with a default, changed under AP-PROC. (b) A fixed default list in each connector release | (a): repos differ, and false blocks are measured (PD H.7) | (a), D-240 |
| U10 | The rule that turns hook events into agent hours (D-71) | (a) The sum of gaps between hook events of a session, each gap capped at 5 minutes, booked to the session's active claim. (b) The wall time of the Active claim less each gap over 15 minutes | (a): hook events are the only activity signal on both hosts | (a), D-240 |
| U11 | Who makes the repo edits of the connector switch (PD H.3.1 phase 4). PD D.3.5 (P-16, P-17) says the importer removes the span and writes the pointer. Where the importer runs is unset. The server holds no forge write credential (PD G.2, PM §6.7) | (a) As PD D.3.5: the SP5 importer makes the edits, and it runs where it can write the repo. (b) A `connect` switch mode on the consumer machine makes the edits as one AP-PROC change, after the final import. (c) The consumer agent makes the edits under the AP-PROC approval, and hooks allow only the approved files | (b): the edits are deterministic, need no LLM (D-121 R14) and need no repo write credential on the server | Q10 (b), D-240. PD D.3.5 P-16 is amended |
| U12 | The split of the unattended loop (CA-24) between SP2 and SP3 | (a) SP3 ships a loop driver that starts one host session per item, picks with `whats_next` and `claim_take`, and stops on a stop word, a brake or a parked item. SP2 owns the brakes. (b) The SP2 main agent drives the loop through A2A. SP3 only starts sessions | (a): only the consumer machine can start a host session | Q21 (a), D-240 |
| U13 | A hook check on the promotion push for H5-07. No source says who refuses the fast-forward. The server never prevents a merge (PM §6.7) | (a) The release-finish `pre_tool` check denies a push to main when the remote main is not at the expected head. (b) No hook check. Git itself rejects a push that is not a fast-forward, and the mirror records Diverged (D-235) | (a): it stops one repo before a partial promotion, and the mirror stays the record | (a), D-240. The mirror stays the record |
| U31 | Actor identity per machine. D-48 says one actor per token and also "one host in one repo". Tokens are per machine (D-59, PD G.6.1 step 6). The PM §6.4.1 claim record holds actor and machine apart | (a) Each machine's token is its own actor. (b) One actor per host and repo, with one token per machine under it | (a): revoking one machine's token then ends only that machine's claims ([call C65]) | B5 (a), D-240 |
| U14 | Language of deny texts and notices that hooks show | (a) English in controlled English, with rule codes. (b) English or Arabic per project | (a): the first reader is an agent, and D-19 sets controlled English | (a), D-240 |

### 8.2 Builder's

| Id | Item | Settled by |
|---|---|---|
| U15 | Location and format of the local connector state | Internal |
| U16 | Format, location and retention of the local journal, and replay order | Internal for format and location. Order and retention settled by D-250 (B4-11 b): one replay order per repo, with an age cap and a size cap. A stuck record stops only its repo. An unacknowledged record is never deleted, except by a purge or the operator's recorded discard [D-250] |
| U17 | Hook timeouts and fail-closed behaviour per host, and the first OpenCode floor | S3 |
| U18 | Answer shapes, timeout and pre-filled detection per host | S4 |
| U19 | Windows worktrees, long paths, line endings and read-only flags | S6. D-240 (B13) |
| U20 | Worktree location on disk, and reuse of a worktree for a takeover or a lost-window claim on the same machine | Internal |
| U21 | How the connector learns the claim id after `claim_take` | Internal. Settled by D-240 (SP3 U6). Settled by D-250 (B4-2): the repeatable worktree acknowledgment gives the connector the claim id [D-250] |
| U22 | The heartbeat timer while the host session is idle | Internal. Stays Builder's. Confirmed by D-250 (B4-23) [D-250] |
| U23 | Drift timer interval, and the OpenCode protected-file list (D-70 names the Claude Code files) | Internal for the drift timer interval. The OpenCode list settled by D-250 (B4-3 a): every `opencode.json` and `opencode.jsonc` at any depth, the same two files under each `.opencode/` directory, every `.opencode/plugins/` directory, and each local plugin directory that one of those files names. The list follows spike S3. Agents, commands and skills under `.opencode/` stay free. The AGENTS.md pointer section stays unlocked by an active item (D-132) [D-250] |
| U24 | Host version detection and the format of the floor table | S3, S4. Settled by D-240 (Q23) for the floor table. Settled by D-250 (B4-4): the host-floor table is in the signed release bundle, owned by SP3. Spikes S3 and S4 prove version detection [D-250] |
| U25 | Framework adapter triggers and detection | Internal |
| U26 | Reading host model spend per host | Internal. Settled by D-240 (Q19) for the spend observation. Settled by D-250 (B4-5): the host-spend observation and "unattributed host spend" (D-240 Q19, D-241 R13) [D-250] |
| U27 | The skills (three at most) and the pointer text | Internal |
| U28 | "Connector start" read as each host session start | Settled by D-250 (B4-6 a): each host session start runs the contract test. A failed or unclear result turns chat approval off for that host in that session [D-250] |
| U29 | Intake proposals: detected test command, platform, adapter and report paths for the operator to confirm | Internal |
| U30 | The new tests of section 7 join the step-5 case list | Internal. D-240 (B12) |


## Conflicts with SP1 or the register

| Id | Conflict | Evidence | Row |
|---|---|---|---|
| X1 | Resolved by D-240 (Q22). Finding before the ruling: The FL-41 client owner stays open. The register gives the server side to SP1 | Register F11. SP1 §2.1 puts `connect --reauth` under SP6. F.10 lists `connect` and `connect --reauth` as SP6 CLI commands. F.1 gives `connect` to SP3. D-237 has no ruling on it | U1 |
| X2 | Resolved by D-240 (Q10). Finding before the ruling: The owner part is resolved by register revision 3 (FL-52). The producer of the repo edits stays open | The register now reads owner SP1 (PD C.2.9, D-237 (SP1 U9)). It names SP3 as producer of the reports only (FL-13). PD D.3.5 (P-16, P-17) names the importer for the span and the pointer. Where the importer runs is unset. The server holds no forge write credential (PD G.2, PM §6.7) | U11 |
| X3 | Resolved by D-240 (Q1) and D-241 (R1). Finding before the ruling: Client fencing has no epoch source | F.4 asks the connector to refuse an epoch lower than the highest it saw. F.2 and F.4 say live calls and messages carry no epoch. No F.4 answer carries one. SP1 §5 relies on the connector's refusal | U5 |
| X4 | Resolved by D-240 (SP3 U6). Finding before the ruling: Worktree setup acknowledgment has no message | F.2.4 names the acknowledgment. F.4 lists no message for it. SP1 H5-12 cites F.2.4 only | U6 |
| X5 | Resolved by D-240 (SP3 U4). Finding before the ruling: MCP calls bypass the connector | PD C.2.9: MCP is remote HTTP from the host. F.2 applies the connector floor, and PM §6.4.1 one active claim per session, to MCP calls. The F.4 version rule covers hook messages only | U4 |
| X6 | Resolved by D-240 (SP3 U7). Finding before the ruling: Question match before or at capture | PD C.7 step 8 runs the match in the pre-check. F.4 `pre_tool` covers edits, writes, commits, pushes, merges and tags only, and F.4 runs the match at capture | U7 |
| X7 | Resolved by D-240 (SP3 U13). Finding before the ruling: H5-07 names a refusal with no named check | H5-07: "the fast-forward is refused". Git rejects a push that is not a fast-forward. PM §6.7: the server never prevents a merge and holds no forge write token. No hook rule covers the promotion push. The H5-07 wording can mean the git refusal only | U13 |
