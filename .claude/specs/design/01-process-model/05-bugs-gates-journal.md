# Tamheed Agile Factory process v1: bugs, gates, journal and operations

Part of the process model. Read `00-index.md` first for status, precedence and tags.
Update 2026-12-03: Gate A cuts applied in this part (D-227): M-5, M-16, M-19, M-20, M-26, M-28 and M-29.

## 7. Bugs

### 7.1 Placement and membership

| Case | Placement | Membership | Tag |
|---|---|---|---|
| Bug found in a sprint | child of the User Story it breaks. Its fix Task is a child of the Bug | see the next rows | [D-45] |
| Parent story open (New to Active) | stays under the story | follows its parent, like a Task. No seal approval | [D-90] |
| Parent story Resolved | the Verifier moves the story back to Active | follows its parent | [call C85] |
| Parent story Closed | the story stays Closed with its sprint history and shows an "open defect" badge | own member of the current sprint under the seal level, or the backlog. Its hours count as rework | [D-89] |
| Integration gap | child of the Feature where the stories meet, with Found In to each story | own member | [D-64] |
| Found in the release regression run | a normal Bug under the story it breaks, on the stabilization list | as above | [D-45] |
| Found after the release is deployed | Production Bug, no parent. Found In one or more stories, Found In Release | always its own member, or on a Hotfix or Patch list | [D-88] [D-45] |

### 7.2 Causes

| Cause | Where it lives | What verifies it | Counts as | Tag |
|---|---|---|---|---|
| Implementation | Bug under the story | the criterion Met again, plus rule T | rework | [D-64] |
| Specification gap | Bug under the story, plus a new Acceptance Criterion | the new criterion Met, plus rule T | rework, spec-gap count on the story | [D-64] |
| Requirement gap | a new requirement story through a Change Request Adds. The Bug closes as Converted and the story Derives From it | the new story's criteria | new scope | [D-64] [call C33] |
| Integration gap | Bug under the Feature (§7.1) | an integration criterion plus a regression test | rework at Feature level | [D-64] |
| Design gap | an Issue[Question] plus a Change Request that Modifies or a successor that Supersedes the Decision. Code fixes are Bugs under the stories | the changed decision approved, then the Bugs | rework, decision-quality count | [D-64] [D-227] |
| Environment | a Task or Issue[Impediment], not a Bug. A Bug already open closes as Converted | the Task's rule T | neither | [D-64] [call C34] |

- The reporter or the Analyst proposes the cause at triage. The Architect proposes a design-gap cause. [D-163]
- The Verifier or the operator sets the Final Cause, never the Analyst. For Closed as Fixed it sets it while the Bug is Resolved. For Closed as Converted it sets it in the Converted move (§4.5, §4.6). Every close as Fixed or Converted needs it. [D-64] [D-192 m1] [D-203]
- A change to requirement gap during the fix re-parents the open fix Tasks to the new story, journaled. The Planner sets the new story's estimate in hours. [call C33] [D-138]
- After deployment, a requirement gap stays a Production Bug until the new story is approved. Then it closes as Converted, and the story Derives From it. [call C33] [call C34]
- A change of cause away from Integration re-parents the Bug to one story. [call C33]
- A specification-gap criterion on a Closed story needs AP-REQ. It Tests the story from the start. acs-met and the story's checks skip it until the Bug is Closed. It then stays as a regression criterion. [D-83] [call C15]

### 7.3 Rule T (tested proof)

- An item passes rule T when a Test Case Tests it and the latest result of each is Pass. [D-85]
- The runner reports a result per Test Case: the case revision, its Automation Ref, and Pass, Fail or Skipped. A Skipped, missing or unmapped case is unproven, never Pass. [D-171]
- CI or the Verifier wrote each result against the latest commit linked to the item or its Tasks, or a later commit on that branch. [D-85] [call C85]
- An agent may record a verdict marked "agent-reported", with evidence. It counts for progress and coverage views, never for Closed or rule T. [D-141]
- A Pass older than the latest commit does not count. [D-85] [call C85]
- Rule T applies to Task, Bug and Production Bug. [D-85]
- D-103 tightens rule T for verified states. The passing run is taken against the merge commit. It is recorded as a result with verified_by = ci (writer class ci). A branch pass supports Resolved and Task Closed only. A chore Task is the exception: its Closed needs the pass at its merge commit (§6.4.3). [D-103] [D-114] [D-187] [D-203]
- CI writes results only, never verdicts. Only the Verifier or the operator write verdicts that count, so an agent's own Met never advances a requirement. [D-114] [D-85] [D-47] [D-203]
- A Met verdict needs one of two kinds of evidence. The first is a linked Test Case that Tests the criterion and has a current Pass. [D-186] [D-147]
- The second is an inspection record by the Verifier or the operator. It says what was checked, and it names the criterion revision and the commit. [D-186] [call C90]
- A bare commit citation never raises Met. Text alone never raises Met. [D-186] [D-121 R14]
- A current Pass is the latest live result for the current case revision, and it is a Pass. Its pinned Shared Steps and Shared Parameters revisions, command, result adapter and test image (§3.12) must also still be the current ones. Each check that reads Met reads its evidence again at that time. [call C90] [D-218] [call C127]
- Result order: for one case revision, a result on a later commit in ancestry wins. On the same commit, the result of the newer valid attempt wins. Arrival time never decides. [D-192 M5]
- Results on commits of two lines that neither descends from the other never replace each other. Each check reads the result on the commit it needs. [call C95]
- Verdicts follow the same order, through the commit that each verdict names. [D-192 M5]
- Every Task needs at least one Test Case. A Documentation or Research Task uses an inspection result by the Verifier. [D-86]
- The server reads commits from its read-only mirror and pins evidence commits under its own refs. Evidence cites pushed work only. [D-56] [D-107]
- The trusted run: the Verifier runs the repo's declared test command in a Docker sandbox on the home server. It runs from the mirror, at the PR head and at the merge commit. Agents cannot forge it. [D-134]
- Each repo declares its test command at onboarding, with the declared result adapter and the report paths (`../06-product-design/04-interfaces.md` F.5.1). A repo without them cannot close work items until it has them. [D-134] [D-203]
- Each repo also declares its test platform at onboarding. The default runner is the Docker sandbox on the home server. [D-151]
- A repo that needs another platform runs on a server-controlled runner of that platform, on the same machine or another. The runner has its own identity, pulls from the mirror, and is never the consumer agent. Until a matching runner registers, the affected verification stays blocked and visible. [D-151] [D-245]
- Trusted runs on the home server use a second Docker daemon, apart from the server's own. The launcher cannot reach the server's daemon or volumes. The Windows runner uses a low-privilege account. [D-168]
- Jobs run unprivileged, with no daemon sockets or runner credentials inside, and no writable state shared across projects. On Windows the token-holding service is separate from the test process. The trust covers the operator's own repos and their dependencies, not hostile third-party code. [D-177]
- Each trusted run starts in a fresh container or a clean workspace at the exact commit. It has no network, except a per-repo allowlist that the operator sets. [D-152]
- The run has no access to server data or to other repos. It runs under CPU, memory and time limits. [D-152]
- Test output that a consumer attaches is evidence only. The trusted run writes the result. [D-134] [D-17]
- For a Task, the claimer asks for a trusted run at the branch head. Its Pass closes the Task under rule T. A chore Task needs the pass at its merge commit instead (§6.4.3). [D-134] [D-108] [D-203] [call C85]
- A wrong result or verdict is retracted by an event, never removed. An item that already moved on it keeps its state, is marked "unproven", and the Verifier re-checks it. A new Not-met on a Closed item opens a Bug. [D-121 R1] [D-121 R3]

### 7.4 Regression membership

- Every fixed bug's reproducing Test Case is flagged Regression. The Verifier may propose an opt-out with a reason. It applies only after the operator's one-tap approval (AP-OPTOUT), which the inbox shows. There is no web brief. [D-91] [D-200] [call C105] [D-240]
- The Verifier keeps its right to write and ready Test Cases. Each case it created or readied reads "Verifier-written". [D-200] [call C105]
- Every Verifier-written Test Case that a release uses is audited by the operator when it is readied (§11), besides the sample of Closed stories. [D-213] [D-226] [call C120]
- The audit of Verifier-written tests has a per-release cap of 3, set at Gate A on estimates. Above the cap, known-bad checks run on the rest. [D-220] [D-225] [D-226]
- The regression suite is the Test Suite of every Ready Test Case with Regression = true. [D-84] [D-91]
- A Test Case of Test Type e2e has Regression = true by default, so the release regression run holds end-to-end tests. Only the Verifier or the operator may set Test Type e2e on a case in the regression suite. [D-45] [call C85]

## 8. Gates and readiness

- Each check returns pass, fail, waived, not applicable or indeterminate, with its population. How an empty population reads follows D-135 below. [D-22] [D-135]
- An absence check looks for something bad and passes when its population is empty. A coverage check needs evidence and stays indeterminate when empty. [D-135]
- Absence checks: decisions-approved, defects-closed, risks-discharged, wbs-done, execution-gate, and the release checks rel-defects-closed, rel-crs-merged, rel-sprints-closed, rel-production-bugs, rel-untracked, rel-unverified-merge, rel-hotfix-merged and rel-scope-in-tag. [D-135] [D-189] [call C86] [D-227]
- Coverage checks: G-TRACE, acs-met, rule T, rel-scope-verified, rel-acs-met, rel-regression-passed and rel-combined-e2e. Indeterminate blocks wherever the check blocks. rel-acs-met also reads the split-requirement criteria (§6.6) and stays a coverage check. [D-135] [call C86] [D-227]
- rel-acs-met reads "not applicable" for a Hotfix or Patch, because the release kind has no stories. rel-sprints-closed reads "not applicable" for them too, because they have no sprints. [D-135] [call C86] [D-232]
- v1 runs the 6 gates and the 5 blocking rules below, plus the execution-gate check. [D-22] [D-63] [D-227]
- Special readings: a live criterion with no verdict yet fails acs-met and shows "not started". With no live criterion at all, acs-met and rel-acs-met are indeterminate when the scope holds a requirement story (for a Feature or Epic, in its subtree). They read "not applicable" when the scope holds no requirement story and no split requirement. An example is a Feature with only Enabler stories and Spikes. [D-228] [D-232] [D-233] A requirement story with no live criterion is indeterminate at Closed. An empty regression suite blocks Go. [D-22] [call C86] [D-145] [D-227]
- The judgment gates of tamheed become Verifier advisories, named as advisory. They stay, because the cut of the opt-in catalog does not reach them. [call C86] [D-228]
- Rules, gates and checks read live links, results and verdicts only. A retracted one no longer counts. [D-121 R1]
- Every check that blocks a move or a release leaves legacy-settled items (§6.5) out of its population. A legacy-settled item never blocks a gate and never counts as evidence of delivery. G-IDS and G-REL still read them. When the exclusion alone leaves a coverage check empty, the check reads "not applicable", not indeterminate. [D-215] [call C124] [D-227]
- A release marked "unapproved tag" blocks the next Go and its own deploy record (§6.5). This is a block, not a check, so no Waiver and no AP-FORCE clears it. Only the operator's acceptance or rollback clears it, and acceptance waits while rel-combined-e2e or rel-unverified-merge fails. [D-209] [D-176] [D-189] [call C121]

| Check | Scope and population | Fails when | Blocks | Tag |
|---|---|---|---|---|
| G-IDS | project: links, item-reference fields, verdict and result records, membership events | an endpoint is missing | no move. Writes refuse a missing endpoint. The sweep covers imports and restores | [D-22] [call C20] [call C86] |
| G-REL | project: all links | a link breaks the kind-aware endpoint table of §5 | no move. Writes refuse a bad link | [D-22] [D-61] [call C86] |
| G-DEC-STATUS | project: Decisions | a state is outside the set, or Tier Decision is in Draft | no move. Writes refuse a bad state | [D-22] [call C86] |
| G-REQ-SRC | one requirement story | Source Kind is empty or Source Span is blank | the story's move to Approved | [D-22] [D-62] [call C86] |
| G-TRACE | one live MVP requirement story. Any other story reads "not applicable" | no parent Feature, no Ready Acceptance Criterion that Tests it, or no decision leg (Implements, Derives From or Decided By) | the story's move to Approved | [D-22] [D-62] [D-92] [call C86] [D-232] |
| G-COMPLETE | text fields of one item | a placeholder remains, or a clarification marker cites no live Issue[Question] | the item's move to Approved or Ready | [D-22] [call C86] |
| decisions-approved | Decision items of both Tiers that an item in scope Implements, Derives From or is Decided By | one is not Approved or Implemented. Deferred, Rejected and Superseded fail | Feature and Epic move to Closed, release Ready | [D-22] [D-183] [call C86] [D-227] |
| acs-met | live Acceptance Criteria that Test an item in scope (an Epic's or Feature's subtree, or a release) | a latest verdict is not Met, or its evidence is not current (§7.3). A live criterion with no verdict fails it | Feature and Epic move to Closed, release Ready (rel-acs-met) | [D-22] [D-61] [D-186] [call C86] [D-227] |
| defects-closed | Severity 1 and 2 Bugs whose parent is in scope, and Production Bugs whose Found In story is in scope | any is not Closed | Feature and Epic move to Closed | [D-22] [D-45] [D-88] [call C86] |
| risks-discharged | Active Risks with Risk State Open or Materialized that an item in scope links to by Related or Mitigates | one lacks current trusted discharge evidence: a Discharged By criterion whose latest live verdict is Met with current evidence, or a Discharged By Test Case with a current Pass (§7.3) | Epic move to Closed, release Ready | [D-22] [D-183] [call C86] [D-231] |
| wbs-done | an Epic's or Feature's descendant Features, stories, Bugs, Spikes and Tasks, except Deferred | any is not Closed. Resolved counts as open | that Epic's or Feature's move to Closed | [D-22] [call C86] [D-227] |
| execution-gate | Active Execution Gates that gate the item | the latest outcome is not Go | the move its Gate Kind names (§3.22) | [D-63] [D-144] |
| rule T | Test Cases that Test one Task, Bug or Production Bug, each with a result bound to its current case revision | a case has no Pass for its current revision. Skipped, missing or unmapped counts as no Pass | Task move to Closed, Bug and Production Bug move to Closed | [D-85] [D-108] [D-171] |

- A blocking rule can be forced only with AP-FORCE. The force writes its own audit event. rel-combined-e2e can never be forced or waived. rel-unverified-merge can never be forced or waived either. Only the Verifier's check or the operator's acceptance clears it (§6.6). [D-83] [D-176] [D-189] [D-203] [call C86] [D-227]
- A Waiver turns a fail into waived for its Waives targets. Without Waives links it covers the population at approval time only. Items that join later, and the successor of a waived item, are not waived. [D-96] [call C35]
- An expired or revoked Waiver stops waiving at once. Checks frozen at a release tag do not change. [call C86] [D-121 R3]
- Release checks are in §6.6. [D-22]

## 9. Journal and history

- Nothing is removed. Corrections append. Links end, records are voided, and results, verdicts and report snapshots are retracted by an event with actor, reason and channel. A purge is the one audited exception (§9.2). [D-121 R1]
- Every write creates a revision with actor, session, channel and time. An item ends Closed and is superseded, never removed. [D-31] [call C87] [D-121 R1]
- Only the original writer's principal, acting in the same delegated role, or the operator retracts a record. A consumer agent never retracts a Verifier verdict. Identity is kept across token rotation. A retraction that changes a sealed member's scope follows the seal level. [D-121 R1] [call C87]
- Only the server writes. Every reader and writer has its own token. Nothing opens the database file. [D-121 R10]
- One move is one store transaction: the item revision, links, journal events and claim, membership and approval rows, or nothing. [D-25] [call C73]
- An operation that writes both the server catalog and a project store carries one operation id. After an interruption it resumes from the id, and a repeated step changes nothing. [D-218]
- Approvals, claims and jobs record the process-definition version in force for the project. Jobs are trusted run attempts and sub-agent tasks. The version is that of the machine-readable process definition (D-204). [D-218] [call C127]
- Sprints, releases, process templates and the membership of a sprint or release carry a revision too. A write names the revision it read, and the server refuses it if that revision changed. [D-31] [D-192 M4]
- A write that depends on a rule across items (a seal, a Go, a batch approval) checks that rule again in the same transaction. [D-192 M4]
- Create and update are separate operations. Each write returns a marker: inserted, updated or unchanged. A create that repeats a unique key (Source Alias, a Release's Test Plan, a Skill Name) is refused with "exists as <id>. Use update." A create carries a request id, and a repeat returns the first item. [call C73]
- Verdict records (criteria) and result records (tests) append. The latest live one counts, in the order of §7.3. Each holds the writer, its class, the method, the model and level for an agent, the commit, evidence and the run id. The class is human, agent or ci for a result, and human or agent for a verdict: CI never writes a verdict. [D-61] [D-85] [call C87] [D-147] [D-203]
- Membership events, gate decisions, claim records, PR checks, git events, handoffs and cost events append to the typed journal. [call C29] [D-102] [call C51] [call C71] [D-42] [D-43]
- At compaction and stop the connector asks for a handoff. Without one, the server writes it from the journal. [D-42]
- One id namespace per project across all types. An id is never reused. Source Alias keeps the tamheed id. A legacy id marker in imported text resolves through Source Alias. [call C23] [D-121 R2] [D-218]
- Related is the one untyped escape hatch. No rule reads it except Risk Materialized. [D-93] [call C24]
- A Closed sprint is read-only. Corrections are compensating events. [call C29] [D-121 R1]
- A sprint or release report freezes as a snapshot. It is the record of AP-CLOSE or AP-GO, or of an automatic close (§6.2). It has no approval of its own. The daily report is not a snapshot. A wrong snapshot is replaced by a successor snapshot, and the old one stays, marked withdrawn. [D-121 R1] [call C87] [D-227]
- Read tools query fields, links, kinds and membership within the token's project. An as-of parameter rebuilds the state at a past time from revisions. Ended links and retracted records show as they were then. [call C74]
- Each item has an append-only Discussion field. No rule reads it. Claimer, creator and assignee follow an item. Agents receive changes in the brief through the main agent. [call C74] [D-118]
- Work item templates are not in v1. A request receives "Copy an item, or create it with field values." [call C74]
- Git export: one deterministic JSONL file per table, rows sorted by id. Commits follow write batches, at most one per minute per project, on the project's branch of the server's own snapshot repo (§9.2). [D-38] [D-03] [D-184]
- The export is byte-stable: canonical JSON with sorted keys, UTF-8 and LF. An idle round trip gives zero diff. [call C37]
- Exports are rebuilt from the store and written as a complete set. A dirty snapshot tree at start is rebuilt, never committed as is. Leftover temp files are quarantined and reported, never removed. [D-121 R10]
- A rebuild of every derived output runs from one command. Any diff on a sound store is a defect. [D-121 R10] [call C77]

### 9.1 Approvals

- An approval record holds the code, item, revision, answer, channel (web or chat), host, time and process-definition version (§9). The journal records the channel of each approval. [D-34] [D-218] [call C72]
- Chat approvals are trusted for every gate. When a host's contract check fails, chat approval is off for that host and the brief says so. Web approval always works. [D-34] [D-74]
- A chat answer also needs the operator's Keycloak delegation for that machine. The delegation lasts 12 hours and lets one machine carry the operator's own answers. Each answer is bound to its exact request, choices and revision. Expiry, sign-out, revocation or a text mismatch sends the question to the web inbox. The delegation never lets an agent approve. [D-245] [D-248]
- AP-FILE, AP-OPS and the lost-holder attestation need a fresh sign-in. [D-245]
- An approval binds a content hash and its context. A stale answer is recorded, never applied, and the main agent re-asks with a diff. [D-121 R6]
- Request states: Pending, Answered, Stale (content changed), Void (context changed: the sprint, release or item state moved), Late, Revoked. Derived fields never stale a request. Each code lists its covered fields in the process template. [D-121 R6] [call C72]
- One answer may approve a set that the main agent recommends. Examples: the day-1 intake batch, a Change Request with its successor criterion, and a sprint close with the next seal. A release Go with its notes and version is one too. [D-136]
- Each item of a set keeps its own content hash. The operator can untick items before answering. [D-136]
- When the answer arrives, the server checks the ticked subset again in one transaction. It checks each content hash and each rule that the ticked items need from each other. [D-192 M13]
- If one check fails, the server applies no item of the subset. The main agent asks again with a diff. [D-192 M13]
- The first answer the server receives wins. Both channels show the result. A later answer is recorded as Late and shown with a revoke action. [D-12] [D-121 R6]
- Approvals never queue offline, never time out and are never auto-answered. The one bounded exception is an away plan (§6.2.1). [D-121 R6] [D-131]
- An approval is never delegated to an agent. The Keycloak delegation of one machine carries only the operator's own answers. [D-248]
- The operator grants the delegation in the web UI after a fresh sign-in, for one machine. The server keeps it; nothing on the machine holds it. It ends at 12 hours, at sign-out in the web UI, or by a revoke on the machine's screen. [D-252]
- Before the dialog shows, a pre-check asks the server whether the question may be answered in chat: a live delegation for this machine, and a request type that is not web-only. If not, or if the pre-check fails or times out, the question goes to the web inbox. At capture the server checks again the machine, the request, its type, the choices, the revision and the delegation. [D-252]
- A spike tests, per host and operating system, whether a model-run command can read the approval credential or call the capture path without the operator. Where either works or stays unproved, chat approval is off on that host and system (web approval only). If it fails everywhere, chat approval returns to the operator for a redesign. A failed chat-capture check alone only turns chat approval off. [D-252]
- An answer given in the chat of a fenced session is valid, because an approval is the operator's act, not the claim's. Its content hash still applies. [call C72]
- The server builds the chat question text, with the request id. The hook refuses a capture without that id. [D-121 R6]
- The hook also checks that the shown question matches the stored text, choices and ids. On a mismatch the approval goes to the web UI. [D-171]
- A revoke is a new event followed by the inverse move under that move's own rules. Work done under it stays and reads "done under a revoked approval". A claimed item that loses its basis pauses its claim. [D-121 R6] [D-121 R5] [call C72]
- A sent feedback report and a pushed tag cannot be undone, and their requests say so [D-246]. A shipped Go is undone only by a rollback (§6.5.1). [D-121 R6] [D-129]
- AP-FILE binds a hash of the exact text. A retry reuses the approval while the text is unchanged. [D-68] [D-121 R6]
- Requests wait in the web queue, ranked by the Scrum Master by age and blocked hours. [D-117] [call C72]

### 9.2 Recovery and operations

- Fail closed, and say so. A failed boundary refuses with its name and the time of the last good contact. Weaker enforcement shows as "soft enforced" in the brief and the control plane. [D-121 R8] Since D-252 that label is left only for a host with no hooks at all (D-29 level 1). [D-252] A host build older than the floor, not in the floor table, or failing its enforcement-hook checks, does not run "soft enforced": its sessions are quarantined on the server, as for a failed self-check (rule below), and a rollback to an old build is quarantined the same way. [D-252]
- Hooks are fail-closed only when configured and proved per host version: on Claude Code every enforcement hook sets `onFailure: "block"`, and a per-host contract test proves it. A version that fails is not supported. [D-252]
- Keycloak down while the server is up: an unexpired, non-denied token keeps working. After it expires, the session is fail-closed: no claim, no write, no tracked work. The "queue facts" level is not used, because the server is reachable. A chat answer that cannot be captured waits in the web inbox. The brief and the health screen say "sign-in service down". The Active claim's heartbeat stops, so its lease runs out. [D-252]
- The connector reports which install loaded (scope and version). A user-scope install is refused. A contract check per enforcement hook kind runs at each host session start. A failed or unclear result turns chat approval off for that host in that session; web approval stays. [D-250] A session sends its initialization and contract report before its first tracked write. A failed enforcement-hook check, or no report, quarantines the session: SP1 refuses its claims and writes, while reads, repair, handoff and the rescue push stay open, and an Active claim of the session pauses. Quarantine is per session id: a new session that passes its checks starts clean, and missing or unverifiable proof keeps the quarantine, also under a new session id. On OpenCode the first tracked action of each new session waits until the session is initialized. The user-scope refusal holds whichever install scope wins the host's load. [D-252] A changed hash of the protected files without an approval is a drift event. [D-121 R8] [call C76]
- A call from an older tool listing receives "tools changed, restart the host session". A renamed tool answers "renamed to X" for one minor version. [D-87] [call C76]
- Offline replay: facts (progress, evidence, hours, handoffs, cost) replay directly, except after a restore (next rule). State writes replay with their revision into a replay inbox for review. Claims and approvals never queue. [D-121 R9] Offline replay covers only the facts that the connector records. MCP calls go from the host to the server directly, so MCP writes never queue; the next brief lists what is unsent or unknown. [D-252] Records replay in local write order, one order per repo. A refused or stuck record stops only its repo, which shows "blocked". An age cap and a size cap are settings; at either cap no new tracked work starts on that machine. An unacknowledged record is deleted only by a purge or the operator's recorded discard. [D-250]
- Each record that a connector or a runner queued carries the server epoch that it last saw. After a restore, a record from a lower epoch never applies directly, facts and trusted-run results included. It goes to the replay inbox and counts as evidence only after a review applies it. Reason: the revision numbers that it names can be issued again for other content. [D-231]
- An agent that reads untrusted text (repo content, issues, feedback) cannot approve or change process, budget or settings. [D-121 R14]
- Deterministic paths (state moves, gates, rule T, approvals) never need an LLM, so an exhausted budget or a model outage cannot block them. [D-121 R14]
- A provider outage backs off, then uses the next model of the same level, else the task waits. [D-121 R8] [D-43]
- The daily and monthly budget defaults are provisional until the first field release measures real cost. Each project budget reserves a slice for the Verifier that other agents cannot use. Verification waits only when that reserve is spent. [D-174]
- Each project sets a Verifier floor. When the budget stops paid models, a model at or above the floor may be missing. Then verification waits and CI results continue. The brief asks the operator to do the verification by hand or to raise the budget. [D-133]
- A verification by hand is an operator PR check (§6.4.3) or an operator inspection record (§7.3). The journal and the reports mark it "operator-verified". Only the operator PR check, bound to the head commit, satisfies the merge hook. An inspection record is criterion evidence only and never unlocks a merge. [D-185] [D-133] [D-203]
- Server brakes on write, refusal and cost rate per sub-agent pause a misbehaving agent. Repeated loops: the same tool, argument hash and result hash 5 times in one hour pause the sub-agent, with one-click resume. [D-250] The operator may pause one agent or every agent of a project, and resume them. Wrong verdicts of a window are marked disputed and re-verified. [D-147]
- Process changes never rewrite item data. A field retires with its values kept, read-only. A state retires through a migration plan with a target state per item. A disabled type refuses create. A new required field applies at the next move, never backwards. [D-121 R12]
- Risky operations run on a copy, then swap atomically, remove nothing, and need web approval (AP-OPS). They are upgrade, rollback, restore, project move and purge. A purge is the one audited exception to "remove nothing" (§9): it removes the named content and keeps only a tombstone. [D-121 R13] [D-128]
- The server pushes the snapshots to the backup destination, never to the public code repo. Each project has its own branch there. [D-127] [D-155] [D-184] [D-248]
- The backup destination holds the project snapshots, the catalog copy, the recovery manifest and the id ledger. A standby machine, when present, receives copies. When they disagree, the backup destination is authoritative. [D-248]
- Store files and mirror pins are copied every night to the backup destination, when one is set. The backup destination is optional. The operator sets it in the UI. It is private, with access control and encryption. [D-127] [D-245]
- An install with no backup destination runs, with a permanent warning. [D-245]
- Agent sessions are declared rebuildable and are not copied. After a restore each agent resumes from its last handoff and the journal. [D-218] [call C126]
- The server catalog is also copied at least hourly to the backup destination. The health screen warns when that copy is older than one hour. [D-203] [call C112] [D-245]
- Snapshot pushes run at least hourly and after each write batch. The recovery promise follows the newest complete copy that passed a check. With no destination there is no protection against machine loss. With a destination, the promise names the age of the newest complete copy that passed a check [D-248]. With the standby add-on, claims are available again within 4 hours, by a restore on the standby machine. The 4-hour target shows only with a tested standby. The clock and the meaning of "available" are in the D-234 rule below. [D-182] [D-234] [D-245]
- Snapshot pushes carry a request id and are checked before a retry. The health screen shows backup age. It warns when the last pushed snapshot is older than one hour. [D-121 R15] [D-182] [D-192 M7] [call C77]
- One restore drill must pass before the build goes past its first milestone. On one machine the drill is a same-machine restore from the backup destination into isolated staging, with the original fenced. With the standby add-on, the standby machine is the restore target, and the two-machine loss drill is the exit test of the add-on. [D-191] [D-245]
- Milestone M3 repeats the one-machine restore drill with real connectors. The drill record keeps the loss, the confirmation, the lost window, the first claim and the last repo able to claim. Only the outage notice drops. [D-248]
- The 4-hour limit starts when the operator confirms the loss. It ends when every linked repo can claim again. A repo can claim again when two things are true. Its connector passed its contract check on the restored server. A claim on one of its items, or a test claim, succeeded. The drill record also shows the loss, the outage notice and the first new claim. [D-182] [D-234]
- Before a restore, the operator powers off or cuts the network of a home server that still answers, so two servers never write at once. Fencing by epoch covers a server that returns later. [D-234]
- A restore takes the newest recovery manifest whose every part is present and whose digests verify. If that manifest is incomplete, it takes the one before. [D-171] [D-234]
- The hourly recovery manifest holds digests and references only: each project's snapshot head and the list of pinned commit ids. The catalog copy sits next to it [D-245]. The server writes it next to the catalog copy on the backup destination and pushes it to the snapshot repo [D-245]. A restore rebuilds the mirror from the forge and the nightly pin copy. A pinned commit that neither source holds reads "unknown". The Verifier then runs that evidence again. [D-127] [D-171] [D-236]
- The server writes the ledger to the backup destination at each event when it is reachable: each id reservation, each purge record, each approval revocation, and the epoch. A restore reads the ledger there. [D-183] [D-178] [D-234] [D-245]
- Ids come from ranges reserved ahead. A new range waits for the destination's acknowledgment when a destination is set. With no destination, ranges are local. Changing or removing the destination first transfers the id high mark durably. [D-248]
- When the server cannot reach the backup destination, it takes ids from the range that it has [D-245] [D-248]. A purge waits. A revocation applies at once and shows "not yet off-site" until the server writes it. [D-234]
- When the reserved range runs out, the server refuses a new item with "id reservation needs the backup destination". Other work goes on. [D-236] [D-248]
- With the standby add-on, after a failover the former standby machine is the home server [D-245]. Snapshot pushes go on. Until the operator names a new standby machine, the health screen and the brief show "no second machine" every day. [D-234]
- A claim granted after the backup point does not exist on the restored server. The connector answers "claim unknown after restore, claim again". A new claim on the item binds the branch already on the forge, as a takeover does, and its commits count after the usual checks. Commits that no new claim picks up stay untracked work. [D-234]
- The pull request of an item can merge in the lost window. The server then treats the item as an imported merged code item (§6.5). The agent claims the item again. The item uses the merge commit that is already on its merge target, and it needs no new pull request. It waits in Resolved while the Verifier runs current evidence on that commit. A pass closes it. A fail returns it to Active. [D-218] [D-236]
- With the standby add-on, once a week the standby machine checks that it is ready as the restore target [D-245]. It fetches the snapshot repo and builds a staging copy from the newest manifest. It runs the integrity check and one sandbox job. The health screen shows the result. A failure also goes to the brief. [D-191] [D-236]
- A restore is disaster recovery, never an undo. It records the lost window. Work after the backup point reconciles from git as untracked work. Each item also has an immutable internal identity. A restore never reissues an id that was ever shown outside the server. The server reserves id ranges ahead. When a destination is set, it stores each new range on the backup destination before it shows the first id of the range [D-248]. A restore starts above the highest reserved range. [D-183] [D-231]
- A restore with no trusted ledger opens a new id namespace and keeps the old ids as aliases. The restored content stays marked "not reconciled" until the operator confirms the purges and revocations that came after the backup. [D-245]
- After a restore every session ends, every machine client enrols again, and recovery codes are void. The first access needs a local reset with OS access. The operator then enrols a new factor. [D-121 R1] [D-121 R13] [D-218] [call C77] [D-245]
- A restore raises the server epoch. A former home server that returns with a lower epoch is fenced: it refuses writes, claims and approvals, and connectors and runners refuse it. A same-machine restore fences the original before activation. [D-218] [call C125] [D-245]
- An integrity check runs at start and before each backup. A corrupt store takes only its project offline until a restore. [call C77]
- A server-side outage freezes leases. Disk full turns the server read-only and tells the operator. [D-121 R4] [call C77]
- A project move freezes the project on the old server (Moving) and imports it on the new one. It checks counts and gate results, and leaves a redirect (Moved). [D-121 R13] [call C77]
- After a bad upgrade the fix goes forward in a patch release. A rollback to the pre-upgrade copy happens only when the store is unreadable, and the lost window is recorded. Newer files move to quarantine. [D-130] [D-121 R13]
- A purge reaches the live store, every revision, derived copies and mirror pins of named commits. A tombstone keeps who, when, which field and why, never the content. Web approval only (AP-OPS). [D-128]
- The purge also reaches the agent sessions, the LLM-call logs, the runner logs and workspaces, and the stored messages of the push notification (ntfy) server. [D-192 M20]
- The purge rewrites and force-pushes only the branch of its own project in the snapshot repo. The branches and recovery manifests of other projects stay valid. [D-184] [D-128]
- The same purge run also replaces or scrubs the copies on the backup destination and, with the standby add-on, on the standby machine: the nightly store copies and the hourly catalog copy [D-245]. The purge does not leave them until the next nightly copy. The purge record blocks any older copy from a restore. [D-128] [D-193] [call C118]
- A purge cleans only the copies that Tamheed Agile Factory holds. A force-push does not remove old commits from the forge. They stay reachable by commit id and in other clones. [D-193]
- A secret that reached the store, a snapshot or the forge counts as exposed. The purge flow and the brief tell the operator to rotate it first. [D-193]
- When old commits stay cached on the forge, the purge flow tells the operator to ask the forge support to clear them. [D-193]
- Before approval the purge flow lists the copies it cannot reach, such as a delivered phone notification or a cloud model provider's log. [call C99]
- A scan on every write refuses secret patterns. The operator may pass a false positive in the web UI. The same scan runs on fetched commits and masks hits in prompts to cloud providers. [call C78]
