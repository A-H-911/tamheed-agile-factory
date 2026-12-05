# Scenario sweep C: failure and recovery at every boundary

Status: SWEEP RESULT for operator review (2026-12-03). Generator: failure and recovery at every boundary.
Inputs: `01-process-model.md` and `decisions-log.md` (its precedence section first). Context: `02-scenario-sweep-plan.md`
(with the field input from the tamheed agent) and `tamheed-analysis/05-field-knowledge.md`.
This file changes neither input. A family rule or a resolution here is a proposal until the operator confirms it.
Sibling: `03-scenarios-a-crossings.md`. Where both sweeps answer one scenario, this file follows sweep A and cites it ("A F4").

## 0. How to read this

- Row ids are B<boundary>.<n>. They are not design calls. C1 to C56 stay the calls of 01.
- Each row says what fails, who detects it, who approves, who executes, and the effect on claims, branches, sprints, releases and approvals.
- H-D = a log row decides it, 01 holds a sentence for it (quoted), and all four facts are named. H-C = only a [call] in 01 does it.
  P = partly handled. N = not handled. Where no claim can exist, the claim fact is "none" and counts as present.
- 01 Appendix A marks D-11, D-14, D-15, D-26, D-87, F-05 and F-17 as N/A (another sub-project). A row that rests on them is P at best.
- Rank = likelihood x damage, each H, M or L. Sort: the product of H=3, M=2, L=1, then damage, then table order.
- Adds names what a resolution needs: state, field, table, tool, screen, check, setting, approval code, or nothing.
- "Detect" names who notices. For an operation the operator starts, it reads "Trigger: the operator".
- FC-n = a family rule of this sweep (§1). FR-n = a family rule of sweep A. QC-n = an operator question (§5).
  "Narrows D-xx" = the operator must confirm that part.

## 1. Family rules (proposed)

| FC | Rule | Changes |
|---|---|---|
| FC-1 | Compensate, never rewrite. History changes only by compensating events. The one exception is a purge, a separate audited operation (QC-2). A restore is disaster recovery, never an undo tool. | extends A FR-5 |
| FC-2 | Broken evidence opens a Bug. A failure that breaks verification evidence never edits a verdict and never reopens a Closed item. The server opens a Bug under the item (D-89 placement) with Severity 2, so defects-closed and rel-defects-closed count it. Triage may lower it with a reason. If triage confirms Environment, [call C34] converts it as today. It is never a Production Bug, because production did not change. | refines A FR-5 |
| FC-3 | Fail closed and wait. A move that needs data from a failed boundary waits. The refusal names the boundary and the time of the last good contact. Nothing passes on stale data. | new |
| FC-4 | A server-side outage never costs a claim. Lease time counts only while the server can accept heartbeats. A client-side outage expires the lease as D-102 says, and A FR-1 and FR-2 (fence and rescue ref) apply. | narrows D-102 |
| FC-5 | Queue facts, not decisions. At D-11 level 1, append-only facts replay always: hours, handoffs, cost, evidence links. A state write replays with its read revision and parks in a replay inbox on conflict. Claims and approvals never queue (A FR-7). | narrows D-11 |
| FC-6 | Degrade visibly. When enforcement is weaker than configured (hooks broken or off, a protected file changed, a connector out of range), the connector reads "soft enforced" (the D-29 term). The brief and the control plane say so, and the change is journaled. | extends D-29 |
| FC-7 | Git is fact, the store is the reading. Each git event the server did not cause becomes a journaled git event plus one reconciliation record. A git event alone never moves an item. Its only automatic effects are a Bug (FC-2) and a wait (FC-3). | with A FR-5, FR-8 |
| FC-8 | Approvals stay with the operator. A request never expires by time and is never auto-answered. Staleness follows A FR-6. No delegation in v1. A revoke is a new approval event that names the original, then A FR-7's inverse move. | with A FR-6, FR-7 |
| FC-9 | Least privilege for readers of untrusted text. An agent that reads repo content, item text or feedback cannot approve or change process, budget or settings. It writes only to the item of its task. MCP tools, hooks, gates, approvals and CI results never need an LLM. | new |
| FC-10 | Lifecycle work runs on a copy. Upgrade, rollback, restore, move and purge run on a copy, are checked, then swap atomically. The pre-change copy is kept. Nothing is deleted to make room. Each needs the operator's approval in the web UI (AP-OPS). | narrows D-34 (web only) |
| FC-11 | Derived is disposable, the store is not. The SQLite store is the truth (D-03, D-25). Exports, snapshots and reports are derived. A crash leaves them to be rebuilt from the store, never repaired by hand. Leftover temp files move to a quarantine folder and are reported. They are never auto-deleted (05: a `.tmp` cleanup would have deleted a crashed migration's only copy). | new |
| FC-12 | Outbound writes are idempotent. Every issue filing, snapshot push and deploy report carries a request id. A retry first checks whether the id already landed. | new |

## 2. Boundaries

Columns: Id | Scenario | Class | Today (cite, quote) | Resolution: detect, approve, execute, claim and branch | Adds | Rank.

### B1. Consumer host and connector hooks

| Id | Scenario | Class | Today | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|
| B1.1 | Host upgrade breaks chat approval capture | H-D | D-74. 01 §9: "When a host's contract check fails, chat approval is off for that host and the brief says so. Web approval always works." (see A H1) | Detect: the D-74 contract test at connector start and in the pipeline. Approve: none. Execute: the server turns chat approval off for that host. Claim and branch: none. An open chat question moves to the web queue | nothing | L x M |
| B1.2 | Host upgrade silently breaks the block, heartbeat or push hooks (they stop firing or fail open) | N | D-29 and D-74 cover weak hosts and approval capture only | Detect: extend the D-74 contract test to every enforcement hook kind, at connector start. The server also sees pushes with no hook ping (timer fetch, B3.1) and commits from no session (B3.11). Approve: none. Execute: FC-6. Claim: the lease lives only on heartbeats, so it expires (D-102). Commits made meanwhile reconcile as untracked work | a check per hook kind | M x H |
| B1.3 | Hooks disabled by hand, or a protected file edited | P | D-70. 01 §6.4: "Connector settings, hook scripts, MCP files and the pointer section are protected unless an item is active or the operator approves." | The protection lives inside the host only. Detect: the connector sends a hash of the protected files with each heartbeat. A change without an operator approval is a drift event. Approve: none. Execute: FC-6. Claim: unchanged. Note: D-70 lets any active item unlock these files. The connectors design should say whether hook scripts always need the operator (narrows D-70) | field (protected-file hash) | M x H |
| B1.4 | Connector and server version skew, or the wrong install loads | P | D-87 (N/A in 01). 05: a user-scope install record won over the repo record | Follow A FR-11 (version floor). Add: heartbeats are still accepted below the floor, so claims hold (FC-4). The connector reports which install loaded (scope and version). A user-scope install is refused with "install per repo". Approve: none. Execute: the operator upgrades | field (install scope) | H x M |
| B1.5 | Host session crashes mid-claim: a dead holder | H-D | D-102, D-42. 01 §6.4: "The session keeps the claim alive by heartbeat. After expiry another agent may take over the same branch and the last handoff." 01 §9: "Without one, the server writes it from the journal." | Detect: lease expiry on the server. Approve: none, so no operator word is needed as in the tamheed field. Execute: another agent takes over. Branch: pushed at every progress event (D-107). The connector cleans the stale worktree at its next start. A dead holder of a Paused or parked claim: A FR-3 and FR-4 | nothing | M x L |
| B1.6 | Connector token revoked or leaked | P | D-15, D-26 (N/A in 01) | Detect: the operator revokes it in the web UI. Execute: the server ends the actor's claims with end reason Revoked. Items stay Active for takeover with the journal handoff. Branch: stays. The approval token dies with it, so later chat answers from that host are refused (FC-8) | field (end reason Revoked) | L x H |
| B1.7 | Server upgrade leaves stale tool descriptions in running sessions until the host restarts | P | D-87 (N/A in 01). 05: a resumed or compacted session keeps the tool listing its process recorded | Detect: each call names the listing version the session holds. Execute: rules travel in tool results (D-87). A result to an older listing carries one line: "tools changed, restart the host session". The brief says the same. A renamed tool stays as an alias that answers "renamed to X" for one minor version. Approve: none. Claim: unchanged | field (listing version) | H x M |

Meanwhile (B1): Sprint and Flow behave the same. Releases are not touched. The unattended loop on a soft-enforced connector stops at its next pick and parks (D-41 brakes).

### B2. Connector and server

| Id | Scenario | Class | Today | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|
| B2.1 | Server unreachable or slow, level 2 block (D-11, D-14 default) | P | D-11, D-14 (N/A in 01). 01 §6.4: "Without an active work item, source edits and commits are blocked. Docs, specs and plans stay free." | Detect: the hook call fails or times out. Approve: none. Execute: the hook blocks source edits and commits. Docs stay free. Claim: FC-4. On reconnect an Expired claim is taken again if free (A FR-3), else A FR-2 rescue ref. Approvals: a chat answer given offline is not recorded, and the host says "answer in the web UI" (A FR-7) | nothing | H x M |
| B2.2 | Level 1 queue replay conflicts with newer revisions | P | D-11, D-31. 01 §4: "Every move names the revision it read and is refused if the item changed." | Detect: a replayed write is refused (D-31). The fate of the queue is not stated. FC-5: facts replay. A refused state write stops the queue for that item, and the rest parks in a replay inbox. The consumer agent re-reads, then re-applies or discards. A claim or approval made offline is refused locally with "this needs the server". Approve: none | table and tool (replay inbox) | M x M |
| B2.3 | Partition: one machine cut off, its lease expires, another agent takes over, the first comes back | P | D-102 allows takeover. Sweep A A3 and A4 | Follow A FR-1 and FR-2: the returning session is fenced. Its connector pushes once to `rescue/<ID>/<claim id>` and writes a handoff. The new owner keeps or drops it. Approve: none | nothing | M x M |

Meanwhile (B2): a sprint end during an outage follows the catch-up of B7.1. Release states wait (FC-3). The loop stops at the first refused call and does not pick while offline.

### B3. Server and git mirror, forge and CI

| Id | Scenario | Class | Today | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|
| B3.1 | Mirror fetch fails: network, forge outage, repo renamed | N | D-56. 01 §7.3: "The server reads commits from its read-only mirror and pins evidence commits under its own refs." Nothing on failure | Detect: fetch errors, sorted as transient, auth or not found. A timer fetch backs up the hook pings. Execute: FC-3 for every move that reads git (Resolved, PR passed, Closed, Shipped, claimability, scope cross-check). Approve: none. The operator is told after N failures, and at once for not found. Claim and branch: none. Resolved items wait, and claim debt names the cause | field (mirror health), setting (fetch timer), screen (health) | M x M |
| B3.2 | Deploy key expired or revoked | N | D-56 (read-only deploy key) | Detect: an auth error on fetch. Execute: FC-3 for that repo. The repo row reads "credential". Approve: the operator installs a new key. Claims: none | field (credential status) | M x M |
| B3.3 | PR state unknown: the forge API is down or has no credential | N | 01 §3.1: "Resolved means a pull request from its bound branch is open and the branch tests pass." The mirror holds git only | 01 never says where PR state comes from. Resolution: the server reads PR state from the forge API with a read-only token per repo. Connector PR events are hints only. Detect: a forge API error or a missing token. Execute: FC-3. Approve: the operator adds a token. Claims: none | field (forge read token per repo) | M x M |
| B3.4 | CI runner down | P | D-17. 01 §7.3: "A consumer without CI attaches the command, output and commit as evidence. The Verifier re-runs it where a runner exists." | Detect: no result within a run timeout. Execute: FC-3. Rule T and Closed wait, because only CI, the Verifier or the operator write results (D-85). The Verifier re-runs where it can. Approve: none. Claim: unchanged | setting (run timeout) | M x M |
| B3.5 | Force-push to the integration branch | P | D-107. 01 §6.4: "Agents push the branch at every progress event. The mirror pins every evidence commit under its own refs." | Follow A F6: each Closed item with an unreachable merge commit is regressed, plus one Impediment for the operator. This sweep adds: per-item Bugs (FC-2) open after the operator triages the Impediment, because one event hits many items. Claims: branches on the old tip rebase. New claims re-check that predecessors are merged (D-106) | table (git events) | L x H |
| B3.6 | A merge of a verified item reverted on the integration branch | N | 01 §3.4: "a later Not-met verdict never reopens a Closed story. The server opens a child Bug and marks the story" regressed. A revert is not covered | Follow A F4 (Bug, Severity 2, regressed counts as not delivered). Detect: a revert commit that names a pinned merge commit, or a consumer report. A scope decision instead: the operator closes the Bug as Won't fix with a Decision (§4.5). Sprint: the Bug joins under the seal level (D-89). Flow: the backlog by priority. Add for release branches: check rel-scope-in-tag, each scope item's merge commit is an ancestor of the release ref. It makes the 01 §6.5 cross-check a check | check (rel-scope-in-tag) | M x H |
| B3.7 | Merge without the Verifier's pass: forge UI, admin override, a human | P | D-105. 01 §6.4: "A hook blocks the merge of the pull request until the Verifier passed it. The consumer agent then merges its own pull request." | Follow A F2 (flag "unverified merge", no auto revert). The hook guards the host only. Closed of every type reads the PR pass record or a Verifier check of the merged range. A fail opens a Bug (FC-2). Claim: stays parked (A FR-4) | nothing beyond A | H x M |
| B3.8 | Tag deleted or moved | P | 01 §6.5: "One repo row per Area Path in scope: version, branch, base tag, tag, tag commit, deployed time. A version is never reused." | Follow A L1: Shipped and Deployed rest on the recorded tag commit. A tag-moved event and an advisory go to the operator, who restores the tag or cuts a new patch version. Re-tagging a used version on another commit is refused | nothing | L x M |
| B3.9 | Branch deleted by hand | P | 01 §6.5 Abandoned: "branch deleted without a tag, or cancel". D-107 pins | Detect: a pruned ref on fetch. A deletion after merge is normal and silent. A bound branch of a live claim: a git event and a brief line. The connector recreates it from its worktree, or from a bundle of pinned commits the server serves. A deleted PR branch closes the PR, and the Verifier moves the item back to Active (§4.3). A release branch: the server never abandons by itself. It asks the operator to abandon or restore | tool (pinned-commit bundle) | M x M |
| B3.10 | Repo history rewrite (filter-repo, squash) | N | nothing (A F6 names it with force-push) | Detect: many pinned commits become unreachable at once. Execute: FC-7, one Impediment, no per-item Bugs. Approve: the operator imports the commit map (old to new), and the server appends remap events. Verdicts stay untouched. Without a map the operator attests. A rewrite that removed a secret also purges the old pins (B8.2). Claims: each active claim pauses (D-119 pattern) until its agent rebases | table (remap events) | L x H |
| B3.11 | Commits with no item: hooks bypassed, a human, the forge editor, a bot | N | 01 §6.5: "Scope: the Done members of the child sprints plus the stabilization list, cross-checked with the pushed commits between the tags." A mismatch has no effect. A FR-8 | Follow A FR-8. Detect: on fetch, commits on the integration branch or main that no item merge covers, outside the free paths of D-57. Execute: one Untracked Change record per push. The Scrum Master reports it and the Planner proposes a match. The operator or the Planner links it to an item, or opens a retro Enabler story or Task (rule T and the Verifier still apply). Differs from A: the operator may accept a chore with a reason. A per-repo bot allowlist accepts bot commits at once. Sprint: a retro item joins as unplanned under the seal level. Flow: the backlog. Release: check rel-untracked, waivable (D-96) | table (Untracked Change), tool (reconcile), check (rel-untracked), setting (bot allowlist), screen (list) | H x H |

Meanwhile (B3): mirror failures never touch claims. Sprints: claim debt rises, and the sprint report names the cause. Releases: Ready, Shipped and Deployed wait (FC-3). The loop never picks an item whose evidence waits on a stale mirror.

### B4. Server and LLM providers

| Id | Scenario | Class | Today | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|
| B4.1 | Provider outage, rate limit or expired key | P | D-28 levels per agent (N/A in 01) | Detect: API errors. Execute: back off, then the next model of the same level if one is set, else the task waits (FC-3). An auth error tells the operator. Approve: none. FC-9: MCP tools, hooks, gates and approvals keep working. A2A answers wait. Claims: none, because the consumer agent uses its host's model. Resolved items wait for the Verifier | screen (provider status) | H x L |
| B4.2 | Budget exhausted (D-43) while the Verifier is needed | P | D-43. 01 §11: "At 100% paid models stop and local models run until the operator raises it" | Detect: the D-43 meter at 100% while Verifier tasks wait. Missing: no local model, or one too weak. Execute: each verdict records its model and level. No local model: verification waits, and the Scrum Master reports it. The operator verifies by hand (D-47) or raises the budget. A project may set a Verifier floor, below which the Verifier waits (narrows D-43). CI results continue. Sprint: items stay Resolved as claim debt. Flow: they wait. A Severity 1 hotfix: the brief asks the operator to verify by hand | field (model on verdicts), setting (floor) | M x M |
| B4.3 | A sub-agent misbehaves: loops, junk writes, cost spike, wrong verdicts. Kill switch | N | nothing | Detect: server brakes on write rate, refusal rate and cost rate per agent, or the operator. Execute: the agent is Paused. The operator pauses one agent or every agent of a project in the web UI or CLI. Nothing is deleted. Clean-up is FC-1 (close as Void in a batch). Wrong verdicts: the operator marks a window of that agent's verdicts disputed, and the Verifier or the operator re-verifies. A new Not-met on a Closed item opens a Bug (FC-2). Approve: the operator resumes the agent. Claims: an Analyst or Curator claim ends | state (agent Paused), setting (brakes), screen (kill switch), tool (re-verify window) | M x H |
| B4.4 | Prompt injection from repo content, item text or PR text | P | 01 §10: "Inbound text is untrusted. Only a read-only triage agent reads it." Feedback only. D-16: an agent-sent approved flag is never proof | FC-9 for every agent. A Met verdict must cite a run id or a pinned commit that the server resolves. Text alone never raises Met. Detect: brakes (B4.3) and the operator. Claims: none | field (tool scope per agent) | L x H |

Meanwhile (B4): approvals never depend on an LLM. Sprint close proceeds, with Carried outcomes for items still Resolved. Releases wait on rel-acs-met. The loop stops at 100% budget and parks (D-41 brakes).

### B5. Server and the GitHub feedback channel

| Id | Scenario | Class | Today | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|
| B5.1 | GitHub down, or the operator's token expired, at filing after AP-FILE | P | D-68. 01 §10: "The operator approves the exact text in the web UI behind a login. The server then files it with the operator's token (issues scope, stored per machine)." | Detect: the filing call fails. Execute: the item stays Proposed with "filing pending" and retries. The approval binds a hash of the exact text. A retry reuses it, and changed text needs a new AP-FILE. FC-12: the Request Ref sits in the body, and a retry first searches for it. A token error tells the operator. Claims: none | field (filing status) | M x L |
| B5.2 | Feedback goes silent after filing, or the issue is deleted, transferred or locked | N | D-66 keeps a released fix open. Nothing on silence | Detect: no maintainer signal for N days, or a poll that cannot read the issue. Execute: the item reads "no answer since <date>" or "lost", and the operator is told once. Approve: the operator withdraws (Closed Withdrawn), refiles, or posts a nudge comment through a new AP-FILE. A missing label is never read as a signal. Claims: none | setting (silence days) | M x L |
| B5.3 | A non-maintainer forges a signal | H-D | D-68. 01 §10: "A client acts only on maintainer-only signals. Only the issue author verifies or reopens." | Detect and execute: the client checks the author role and ignores the rest. Approve: none. Claims: none | nothing | L x M |
| B5.4 | A secret or tenant data slips past redaction and is filed | P | 01 §10: "The Screener builds the bundle (§3.23) and redacts tenant data, paths, tokens and personal data. Work item content never leaves." | Detect before filing: the B8.1 scan runs on the bundle, and the approval screen marks hits. Approve: the operator, on the marked text. After filing the server cannot recall the issue. The brief tells the operator to edit or delete it on GitHub and rotate the secret. A journal event records it | nothing beyond B8.1 | L x H |

Meanwhile (B5): no claim, sprint or release depends on this channel. A Patch release waits only for the operator's acceptance (D-65).

### B6. The operator

| Id | Scenario | Class | Today | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|
| B6.1 | Away a week under S1: approvals pile up, escalation | P | D-72, D-41, D-117. 01 §6.4: "A loop parks an item that waits for an approval." 01 §6.2: "Review never stalls work." | Detect: the Scrum Master sees requests that wait longer than a day. Missing: the next seal needs AP-SEAL, so Sprint mode stalls once the Review sprint's members are done. Away mode, approved before leaving: the next sprint is planned and its AP-SEAL given in advance, bound to its member list. It applies at the start date (extends A FR-7). A change of members, capacity or the Definition of Ready before then voids it. The seal level is S2 until an end date, then S1 again (AP-SEAL covers seal-level changes). Escalation: the Scrum Master ranks the queue by age and blocked hours in the web UI and in every brief. Severity 1 joins at once (D-72). Flow: only items of the approval set wait. Claims: none change. Releases: Go waits | field (end date of a seal level), state (scheduled seal), screen (approval queue) | H x M |
| B6.2 | Approval request expiry | P | [call C36]. 01 §9: "An approval record holds the code, item, revision, answer, channel (web or chat), host and time." | Detect: the item revision changes under a pending request. FC-8: a request never times out and is never auto-answered. Staleness follows A FR-6, and the Scrum Master re-asks once with the diff. Claims: none | nothing | M x M |
| B6.3 | Delegation to a deputy | N | D-02. 01 §2.2 names one operator in v1 | Refused in v1, with this message: "Tamheed Agile Factory v1 has one operator. Approvals cannot be delegated to a person or an agent. Use away mode, or answer in the web UI from any machine." | nothing | M x L |
| B6.4 | Revoking an approval after the fact | P | 01 §4.18 and §4.19 hold Closed (Revoked). 01 §8: "An expired or revoked Waiver stops waiving at once." | Follow A FR-7 (revoke runs the inverse move under its own rules). Add: the revoke is a new approval event that names the original (FC-8). Work done under it stays and reads "done under a revoked approval". A claimed item that loses its basis pauses its claim (D-119). A revoked seal uses AP-CANCEL. Go after Shipped cannot be revoked, so use rollback (B9.1) | nothing beyond A | M x M |
| B6.5 | The operator answers in chat and on the web at once | P | D-12. 01 §2.2: "Approvals come only from the operator, through the web UI or the consumer chat." 01 does not say the first answer wins | Follow A FR-7: the first answer the server receives wins. The later one is recorded as Late. Add the D-12 sentence to 01 | nothing | L x L |

Meanwhile (B6): Sprint mode stops new work at the seal. Flow mode keeps going on Approved items. A Severity 1 Bug always joins. The loop parks items that wait and takes the next one.

### B7. Storage and server lifecycle

| Id | Scenario | Class | Today | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|
| B7.1 | Server down for hours: crash, power, reboot, disk full, a dead server process | P | 01 §6.2: "After downtime it catches up at start and journals both times." That covers sprint ends only | Detect: the server's own start time and its write errors. FC-4: leases freeze while the server is down or cannot write. The catch-up also covers Waiver Expires. Disk full: the server turns read-only and tells the operator. ADK sessions paused for an approval resume per the D-35 spike. A dead server process must leave no lock behind. Call: an OS lock per project file that dies with the process. Spike it on Docker volumes (D-13). Connectors: D-11 levels | nothing beyond FC-4 | H x M |
| B7.2 | Home server M2 lost: backup and restore | P | F-05, D-03, D-38. 01 §9: "Commits follow write batches, at most one per minute per project, in the server's own snapshot repo." That repo is on the same disk | Trigger: the operator, after a loss. QC-1 picks the off-machine target. Restore on a new machine (FC-10): the store files, or a rebuild from the export. Mirrors are cloned again, and pins come from their backup bundle. Tokens are issued again, so every connector pairs again. The id counter starts above every id seen in the store, the export and the branch names ([call C23]). A restore event records the lost window. Work after the backup point reconciles as untracked work (B3.11). Claims are taken again. Shipped is read again from tags. The operator reports Deployed again | tool (restore), table (restore events), screen (backup age) | L x H |
| B7.3 | Point-in-time restore | N | 01 §9: "Nothing is deleted." | Trigger: the operator. FC-1: a restore to time T is disaster recovery only, with the B7.2 rules. Mistakes are undone by compensating events, never by a restore. Approve: the operator in the web UI (AP-OPS) | field (time on the restore tool) | L x H |
| B7.4 | Moving a project to another server | N | D-05 (one home server) | Trigger: the operator (FC-10). The old server freezes the project (connectors read it as offline, leases frozen) and exports the store, the snapshot and a pins bundle. The new server imports and checks counts and gate results. The old server keeps a tombstone that redirects connectors. Tokens are issued again | state (project Moving, Moved), tools (export, import) | L x M |
| B7.5 | Server upgrade whose migration fails | P | F-17 (N/A in 01). 05: migration is explicit and staged, and opening an old store is refused | Trigger: the operator (FC-10). Every project migrates on a copy. Detect: the copy check fails (integrity, counts, the same gate results). All swap, or none do, and the old version keeps running. Claims: leases freeze during the upgrade (FC-4) | screen (upgrade preflight report) | M x H |
| B7.6 | An upgrade must be rolled back after the swap: what a rollback deletes | N | 05: the field rolled back through git restore and clean, which deleted uncommitted files | Trigger: the operator (AP-OPS). QC-4 decides when it is allowed. In every option a rollback deletes nothing: the old version starts on the pre-upgrade copy, and the newer files move to quarantine (FC-11). It never runs a clean in a consumer repo. Writes made since the swap are the lost window: recorded, then reconciled from git (B3.11). Connectors on the newer version fall under A FR-11 | tool (rollback) | M x H |
| B7.7 | Crash in the middle of a multi-file write or git export: partial files, leftover sidecars | N | D-38 one file per table. [call C37] byte-stable export | Detect: a dirty snapshot tree or temp files at start. The store is safe (one SQLite transaction). FC-11 for the export: write all files to a temp folder, swap, then commit. At start a dirty snapshot tree is rebuilt from the store, never committed as is. Leftover sidecars go to quarantine and are reported. The connector writes its repo files (skill files, pointer) the same way and reports a partial write. Claims: none | nothing beyond FC-11 | M x H |
| B7.8 | Derived exports must be rebuilt (snapshot drift, a broken report) | P | [call C37]. 01 §9: "The export is byte-stable: canonical JSON with sorted keys, UTF-8 and LF." | Detect: a rebuild check after each upgrade and on demand. FC-11: one command rebuilds every derived output from the store. A correct rebuild gives zero diff. Any diff is a defect and is reported. A rebuild adds a new snapshot commit and never rewrites history (a purge is the exception). Approve: none | tool (rebuild exports) | M x M |
| B7.9 | SQLite file corrupt | N | D-25 | Detect: an integrity check at start and before each backup. Execute: the project goes offline (D-11 for its connectors), and the operator restores per B7.2. Other projects keep running | nothing beyond B7.2 | L x H |
| B7.10 | The off-machine copy fails or goes stale | N | nothing | Detect: a push error, or a backup older than one day. FC-12: the push retries with its request id. The health screen shows backup age and warns after one day | field (backup age) | M x M |

Meanwhile (B7): leases freeze while a project is offline (FC-4). Sprints catch up at start. Releases keep their states. Pending approvals are rows and survive. The loop does not restart by itself after a restore, a rollback or a move. The operator restarts it.

### B8. Data governance

| Id | Scenario | Class | Today | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|
| B8.1 | A secret or personal data pasted into an item: purge versus append-only history and snapshots | N | 01 §9: "Every write creates a revision with actor, session, channel and time. Nothing is deleted." The export spreads it within a minute | Detect: a scan on every write (secret patterns, optional e-mail and phone patterns) refuses the write. The operator may pass a false positive in the web UI. A miss: purge (QC-2), then rotate the secret. Purge is the operator's, web UI only, on a copy (FC-10). It leaves a tombstone with who, when, item, field and reason, never the content | tool (write scan, purge), table (purge records), code (AP-PURGE, web only, narrows D-34) | M x H |
| B8.2 | A secret in a commit message or code of a consumer repo | N | D-107 pins keep the commit | Detect: the B8.1 scan also runs on fetched commit messages and diffs, or the operator reports it. The consumer repo is outside the server. The operator rewrites it (B3.10) and rotates the secret. The purge removes the server's pins of the named commits and any copied commit text. Verdict records that cite them keep their row and read "commit purged" | nothing beyond B8.1 | M x M |
| B8.3 | Audit: who changed this, when, through which channel | H-C | [call C1], [call C36]. D-34 decides the approval channel only. 01 §9: "Every write creates a revision with actor, session, channel and time." and "An approval record holds the code, item, revision, answer, channel (web or chat), host and time." | Detect and execute: a query on the journal. Approve: none. After a purge the audit keeps who, when and why. Claims: none | nothing | L x L |
| B8.4 | A secret sent to a cloud LLM inside repo content | N | 01 §11: "Control-plane views plus an OpenTelemetry export without titles or text." That covers telemetry only | Detect and execute: the B8.1 scan masks hits in prompts to cloud providers. Local providers are exempt | nothing beyond B8.1 | M x M |

Meanwhile (B8): a purge does not touch claims, sprints or releases. Counts and states stay. Only text is replaced.

### B9. Release and deployment

| Id | Scenario | Class | Today | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|
| B9.1 | Rollback of a deployed release | N | nothing (A L5: Deployed stays, a rolled-back event) | Detect: the operator or a consumer agent reports the rollback with the deployment tool. Approve: QC-3. Execute: the server writes the event. Recommended: A L5, plus a "not in production" badge on scope items, a Production Bug with Found In Release that explains it, and a re-ship under a new version (01 §6.5). Sprint: the fix joins under the seal level, Severity 1 at once. Flow: by priority. Claims: none | table (deployments) | M x M |
| B9.2 | Deploy failure | P | [call C28]. 01 §6.5 Deployed: "a deployment is reported for every repo row" | Detect: the operator or a consumer agent reports a failed deployment. A deployment event carries an outcome. A failure keeps the release Shipped. A retry uses the same tag. A code fix ships as a new patch version. A Shipped version that will never deploy closes as Abandoned by the operator with a reason, and its scope counts in the next release | field (outcome on deployments) | M x M |
| B9.3 | Partial deploy across repos | P | [call C28] repo rows (A L3 reads the normal path as H-C). 01 §3.7: "Required at New: Found In Release, deployed in the repo of its Area Path." | Detect: a repo row stays undeployed past a set time. Production Bugs per repo already work. Missing: a release half deployed for ever. Execute: the release shows "deployed 1 of 2". The operator may close a repo row as Not deployed with a reason. The release then reads Deployed with that exception | field (repo row end value) | M x M |
| B9.4 | Hotfix during stabilization | P | [call C28]. 01 §6.5: "A hotfix keeps a merge-back advisory open until the integration branch has it." (A L2) | Follow A FR-9 (the advisory names every open release branch). Add: the advisory blocks. Check rel-hotfix-merged: every Hotfix shipped after the release's branch point is an ancestor of the release ref. Bug work on a release branch needs no AP-SEAL (D-109 names non-bug work only). Sprint and Flow behave the same | check (rel-hotfix-merged) | M x H |
| B9.5 | Several environments (staging, production) | P | D-45. 01 §3.7 holds Environment (multi-select) on a Production Bug | Detect: the deployment report names its environment. The project lists its environments and marks one as production. Deployment events name the environment. Only production moves a release to Deployed and allows Production Bugs. A bug found in staging is a normal Bug on the stabilization list | setting (environments), field (environment on deployments) | M x M |
| B9.6 | A tag without Go in tag-only mode | H-C | [call C31]. 01 §6.5: "In tag-only mode a tag made without Go still ships the release, with the checks run after the fact" | Detect: the tag on fetch. Approve: none, the advisory goes to the operator. Execute: the server. Claims: none | nothing | L x M |

Meanwhile (B9): claims are not touched. A Production Bug from a rollback blocks the next release (D-113) unless waived. The loop never deploys.

## 3. Counts and ranked gaps

Counts: H-D 3, H-C 2, P 29, N 20. Total 54.

Top 10 by likelihood x damage (sort as in §0):
1. B3.11 untracked work: H x H. FC-7, rel-untracked (also A FR-8).
2. B1.2 and B1.3 enforcement silently off (broken or disabled hooks): M x H. FC-6.
3. B8.1 a secret in an item, with no purge path: M x H. Write scan, QC-2.
4. B7.7 crash in the middle of an export: partial files, sidecars: M x H. FC-11.
5. B7.5 and B7.6 upgrade migration fails, or the upgrade must be rolled back: M x H. FC-10, QC-4.
6. B4.3 misbehaving sub-agent with no kill switch: M x H. Agent Paused state, brakes.
7. B3.6 verified merge reverted: M x H. A F4, rel-scope-in-tag.
8. B9.4 hotfix missing from the open release branch: M x H. rel-hotfix-merged.
9. B2.1 and B7.1 outages expire claims: H x M. FC-4.
10. B6.1 operator away under S1, Sprint mode stalls at the seal: H x M. Away mode.

Next by score: B1.7 stale tool descriptions, B3.7 merge without the Verifier, B1.4 version skew (all H x M).
Below the cut but irreversible, so they carry operator questions: B7.2 server loss (QC-1), B9.1 rollback (QC-3).

## 4. What the resolutions add

| Kind | Items |
|---|---|
| State | claim end reason Revoked (B1.6). Agent Paused (B4.3). Project Moving and Moved (B7.4). A scheduled seal (B6.1) |
| Field | protected-file hash, install scope, listing version (B1.3, B1.4, B1.7). Mirror health, credential status, forge read token (B3.1 to B3.3). Model and level on verdicts, tool scope per agent (B4.2, B4.4). Filing status (B5.1). End date of a seal level (B6.1). Backup age (B7.10). Outcome, environment, repo row end value on deployments (B9.2, B9.3, B9.5) |
| Table | replay inbox (B2.2). Git events and remap events (B3.5, B3.10). Untracked Change records (B3.11). Restore events (B7.2). Purge records (B8.1). Deployments (B9.1) |
| Tool | replay inbox (B2.2). Pinned-commit bundle (B3.9). Reconcile untracked (B3.11). Pause and resume agent, re-verify window (B4.3). Restore, rollback, export and import, rebuild exports (B7). Write scan and purge (B8.1) |
| Check | rel-scope-in-tag (B3.6), rel-untracked (B3.11), rel-hotfix-merged (B9.4) |
| Approval code | AP-PURGE, web only (B8.1). AP-OPS, web only, for upgrade, rollback, restore and move (FC-10). Both narrow D-34 |
| Screen | health (mirrors, credentials, forge, CI, providers, backups, connector enforcement). Approval queue. Untracked work list. Kill switch. Upgrade preflight report. Purge |
| Setting | fetch timer, run timeout, bot allowlist, brakes, Verifier floor, silence days, environments |

## 5. Operator questions

Only the irreversible effects are asked: server loss, purge, rollback of a release, and rollback of an upgrade.

QC-1 (B7.2). If the M2 is lost, everything on its disk is lost, including the snapshot repo. Where does the off-machine copy of each project live?
Options: (a) Recommended: push each project's snapshot repo to a private remote (never the public code repo), and copy the store files and mirror pins every night to a second fleet machine. (b) Only the private snapshot remote. A restore rebuilds from the export, and pins of deleted branches are lost. (c) Only nightly file copies to a second machine. No off-site git history.

QC-2 (B8.1, B8.2). A secret or personal data reached the append-only history. How far does a purge reach?
Options: (a) Recommended: the live store, every revision, derived copies (handoffs, evidence text), the mirror pins of named commits, and the snapshot history, rewritten and force-pushed. A tombstone keeps who, when, which field and why. Web approval only. (b) The live store and new snapshots only. Old snapshot commits keep the data. Rotation is the only remedy. (c) No purge in v1. The write scan refuses most cases, and a miss is handled by rotation and a Void item.

QC-3 (B9.1). A deployed release is rolled back in production. What does the record do?
Options: (a) Recommended: Deployed stays with a rolled-back event per repo row and environment. The operator or a consumer agent reports it, and the operator confirms it. Scope items get a "not in production" badge. A Production Bug explains the rollback. The fix ships under a new version. (b) As (a), but a consumer agent's report counts at once, with no operator confirmation. (c) An event that only the operator records, with no Production Bug required.

QC-4 (B7.6). After an upgrade, a serious defect shows up, and the new version has already written data. What may the operator do?
Options: (a) Recommended: fix forward with a patch release. Roll back to the pre-upgrade copy only when the store is unreadable, and record the lost window. (b) Allow a rollback to the pre-upgrade copy at any time. Writes since the upgrade are lost and reconciled from git. (c) Ship a down-migration with every release, so a rollback keeps the data.

## 6. Not covered here

Two hosts in one repo, a delta re-import from tamheed, web login security, and retention and archive belong to other sweeps (02 categories C, J and G).
Removing a wrong link and moving work between slices (field input) are crossings, not failures. Sweep A owns them.
