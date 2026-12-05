# Scenario sweep A: crossings between state machines

Status: SWEEP RESULT for operator review (2026-12-03). Generator: crossings between state machines.
Inputs: `01-process-model.md` and `decisions-log.md` (its precedence section first). Plan: `02-scenario-sweep-plan.md`.
This file changes neither input. A family rule or a resolution here is a proposal until the operator confirms it.

## 0. How to read this

- Class: H-D = a decision row handles it (D-xx cited, the 01 sentence quoted). H-C = only a [call] in 01 handles it. P = partly handled. N = not handled.
- Handled needs four facts: who triggers, who approves, who executes, and what happens to an active claim and its branch. One missing fact = P. Where no claim can exist, the fourth fact is "n/a" and counts as present.
- 01 tags some sentences with a D row and a call. Such a row is H-D only when the log row itself states the fact. Otherwise it is H-C.
- Mode: S = Sprint mode, F = Flow mode, S+F = the same answer in both. Each table ends with a Flow line.
- Rank = likelihood/damage, each H, M or L. Sort: the product of H=3, M=2, L=1, then damage, then table order.
- Adds starts with what a resolution adds: state, field, table, tool, screen, or nothing.
- Who executes is always an actor that can act. The mirror is read-only (D-56): it detects and flags. It never blocks a push, closes a PR or reverts. Hooks block, and hard-block only on fail-closed hosts (D-29).
- FR-n = a family rule (§2). Q-n = an operator question (§6). "Narrows D-xx" = the operator must confirm that part.

## 1. The state machines

| Code | Machine | States | In 01 |
|---|---|---|---|
| WI | work item | work items (New, Approved, Active, Resolved, Closed, Removed), verified types (Closed only by VE or OP), records (criteria, decisions, waivers: immutable once approved) | §3, §4 |
| CL | claim | Active, Paused, Expired, Ended | §6.4, [call C56] |
| BR | branch and PR | none, open, PR check passed, merged, reverted, deleted | §6.4, §7.3 |
| SP | sprint | Planned, Planning, Active, Review, Closed, Cancelled | §6.2 |
| RL | release | Planned, Active, Stabilizing, Ready, Go, Shipped, Deployed, Abandoned. Kinds Release, Hotfix, Patch | §6.5 |
| MB | membership | planned, unplanned (urgent), outcomes Done, Carried, Returned, Split, Cut, Cancelled | §6.3 |
| AP | approval | pending, given (chat or web), revoked, stale against a revision | §4 codes, §9 |
| WV | waiver | Proposed, Approved, Closed (Expired, Revoked, Rejected) | §3.19, §4.19 |
| CN | connector and session | online, offline (D-11 level 1 or 2), version-skewed | §9, D-11, D-74, D-87 |
| MO | project mode | Flow, Sprint (AP-MODE) | §6.1 |

Pairs with no row, and why: WV × CL and WV × BR (a waiver binds checks, never a claim or a branch). WV × CN (covered by AP × CN).
MB × CN and SP × CN (the server writes membership and runs the sprint clock, [call C29] catches up after downtime). CL × AP (H4: approvals bind items, not claims).

## 2. Family rules (proposed)

| FR | Rule | Changes | Settles |
|---|---|---|---|
| FR-1 | Claim fencing. Every consumer write, hook check, commit, push and merge names its claim id. The server and the hooks accept it only while that claim is Active. A hook caches a claim at most until its lease end. | narrows D-11 (a fenced replay is refused) | A3 A4 A8 |
| FR-2 | A non-Active claim allows reads only. Paused, Expired and Ended claims allow reads, docs, a handoff and one push to `rescue/<ID>/<claim id>`. No edit, commit, push to the bound branch, PR change or merge. | extends D-119: its push and handoff come first, then Paused blocks push and merge | A3 A4 B4 |
| FR-3 | Expired never revives. Paused resumes with a fresh lease. The same session re-claims on the normal path. When a Paused claim's item is workable again, it gets one lease. No heartbeat in it = Expired, and anyone may take over. The operator may end any Active or Paused claim, with a reason. | replaces [call C56] "is not taken over" | A2 A8 C3 D7 N2 |
| FR-4 | A claim lives as long as its item's work. It ends (Ended) at Closed or Removed. Resolved parks it (Paused, owner kept) until the PR check or the post-merge run reports. At the end the hooks block edits at once, the branch stays pinned, and the brief flags an open PR as orphaned. | narrows D-102 (a parked claim does not expire) | C1 C2 C3 C7 |
| FR-5 | History changes only by compensating events. A git event or a date never moves a verified item or a shipped release backward. A revert, a lost merge commit, a moved tag, a rollback or a late check failure writes an event, opens a Bug or an Impediment, and marks the item regressed. Release checks freeze at the tag. | extends [call C1], [call C29] | F4 F5 F6 F8 L1 L5 M2 |
| FR-6 | An approval binds content and context. The request names the item, a hash of the fields its code covers, and the context state (sprint, release or item state). A content change before the answer makes it Stale, a context change makes it Void. A stale answer is recorded, never applied. The main agent re-asks with a diff. Derived fields never stale a request. | narrows D-31 for approvals | G1 G2 G5 H4 I1 I2 I4 |
| FR-7 | Approvals are live and first-wins. An answer reaches the server live or not at all. It never queues. The first answer the server receives wins. A later answer is recorded as Late and shown with a revoke action. Revoke runs the inverse move under that move's own rules. A filed issue and a pushed tag cannot be undone, and their requests say so. | narrows D-11, names the clock of D-12 | A4 G3 G4 G9 H2 |
| FR-8 | Every change to a shared branch comes through an item. The integration, release and hotfix branches change only by a PR from a branch bound to an item. The mirror flags any other commit as untracked, and an untracked commit blocks Go until an item adopts it. A revert is a Bug on the reverted item. | extends D-101 | F2 F4 F6 |
| FR-9 | The merge target is the branch the item ships from: the integration branch by default, the release branch for a stabilization-list item, the hotfix branch for a Hotfix or Patch item. Closed follows the merge into that target and a passing run on its merge commit. Merge-back advisories name develop and every open release branch. | narrows D-103 (Closed before develop has it) | E1 E5 L2 |
| FR-10 | Leaving workable scope is a remove. A move that takes a sealed member out of workable states (Deferred, outcome Cancelled, release Abandoned, a mode switch) is a remove under the seal level, and its claim pauses as D-119 says. | extends D-119, D-72 | D3 E3 E4 J2 N1 |
| FR-11 | Connector version floor. The server refuses claims, writes and chat approvals from a connector below the project's minimum version, with "update the connector to <version> or later". | extends D-87 | A5 H3 |
| FR-12 | Undo by retraction. A link, test result, verdict or report snapshot is never deleted. A retraction event ends it, with actor, reason and channel. Only the writer's class or the operator retracts. Rules read live ones only. A link an immutable record holds changes only by a successor. A retraction that changes a sealed member's scope follows the seal level. A retraction that removes the proof an item moved on marks it unproven, and the Verifier re-checks it (FR-5). | extends §9 "Nothing is deleted" | C10 F8 G8 |
| FR-13 | One move, one transaction. A move writes the item revision, links, journal events and claim, membership and approval rows in one store transaction, or writes nothing. The git export writes temp files, renames them, and commits only a complete set. | extends D-25, D-38 | O5 O6 |
| FR-14 | Structure moves never touch work state. Moving a story or Spike to another Feature, or a Feature to another Epic, changes only the parent link (PL, journaled). Claims, branches, membership, verdicts and release scope stay. Roll-ups and Feature suites recompute. Refused when the target is Resolved, Closed or Removed, or when an immutable criterion would lose its subject. Not a scope change under the seal level. | new (01 has no re-parent rule), reads D-72 scope | C12 K5 |

## 3. The three required scenarios

### 3.1 Laptop sleeps, claim expires, takeover, the laptop wakes (row A3)

Setup: agent X on a laptop holds the Active claim on story 42, branch `feature/42-export`, worktree W. The laptop sleeps.

| Step | What 01 says | Gap |
|---|---|---|
| Heartbeats stop and the lease ends | The claim is Expired (D-102, [call C56]) | none |
| Agent Y (another actor, on another machine) claims 42 | "After expiry another agent may take over the same branch and the last handoff." (D-102). The new claim names the old one ([call C50]) | Commits X made after its last progress push exist only on the laptop |
| The laptop wakes. X edits and commits | "Without an active work item, source edits and commits are blocked." (D-57). Unbound branches and other worktrees are refused (D-101, D-104) | Holds only if the hook asks the server. A cached claim lets X go on |
| X pushes | nothing | A push is not a commit. A force-push drops Y's commits from the remote. The mirror keeps pinned evidence only (D-107) |
| X's connector reports hours | An agent hour is active session time on the item (D-71) | Hours after the lease end are not excluded |

Class P in both modes. Rank H/H. Resolution:
- FR-1: X's next edit, commit or push is refused with "Claim on 42 passed to Y at <time>. Stop. Save your work with rescue." The cache rule makes this hold at wake.
- FR-2: X may push once to `rescue/42/<claim id>`. A git pre-push hook in W allows only that ref. Git runs it on every host. Y's brief lists the rescue ref, and Y decides what to cherry-pick.
- Only the Active claimer may force-push a bound branch. On a soft-enforced host (D-29) the mirror flags a forced update of a bound branch, and the brief shows it to Y and the operator.
- Hours after the lease end count for nobody. Assigned To moves to Y. Membership is per item, so the sprint does not change. Flow mode: the same.
- Grace: the loop's picker waits one more lease before it takes an Expired claim. The operator or a named agent may take over at once. A short nap then costs no takeover.
- Offline variant (A4): at level 1 the connector warns at lease end. On reconnect the replay meets the fence, and commits go to the rescue ref.
- Adds: field (claim id on every write and as a commit trailer), the rescue ref name, a brief line.

### 3.2 One story, changes in two repos (row F1)

Setup: project P links repos `api` and `web`. Story 77 needs an endpoint in `api` and a button in `web`. What 01 fixes:
- An item has one Area Path, and "Each linked repo is an Area Path." (D-75). One branch per item, bound at the first claim (D-101, [call C50]). One worktree per claim (D-104).
- One actor per connector, that is one host in one repo (D-48). "The server enforces one active claim per agent session." (D-49).
- Sprint mode hard block: "its Area Path is the repo" ([call C43]). Closed needs one merge into the integration branch and a passing run on it (D-103, D-114).
- So the `web` session has no active item, and D-57 blocks it. A Task under 77 does not help: a Task starts only under its parent's claim by the same actor ([call C44]).
- Sprint mode: if the work is split by hand, the two stories can land in different sprints, one Done and one Carried. Flow mode: release scope comes from verified items ([call C28]), so one half can ship alone.
- An end-to-end criterion may Test the Feature (§5). But rel-acs-met reads items in scope, and a Feature is never a member, so no release check reads it.

Class N in both modes. Rank H/H. Resolution: Q-1. Under its recommended option 77 stays one requirement story in the repo the user sees, with every criterion,
the end-to-end one included. The Planner adds an Enabler story under the same Feature for each other repo, as a Predecessor of 77 (D-106). An Enabler needs no criterion
(§3.4), so G-TRACE and AP-REQ still pass. 77 is claimable only after the enablers merge, and rel-acs-met reads its criteria. An enabler may ship first. Adds: nothing.

### 3.3 Late, stale or conflicting approvals (rows G1 to G8, H1 to H4, I1 to I4)

| Case | Today | With FR-6 and FR-7 |
|---|---|---|
| The Analyst edits a criterion Statement while AP-REQ is pending | D-31 refuses the move. [call C36] stores the revision. Nobody re-asks | Stale. The main agent re-asks with the diff |
| A Task update changes the story's Remaining Work roll-up | D-31 refuses here too, so approvals churn | Not stale. Derived fields are not covered |
| The sprint leaves Active, the release goes back to Stabilizing, or the item is Removed | not stated | Void, with the reason |
| Web says yes, then chat says no, or the reverse | D-12 (log): "The first answer wins. Both show the result." 01 lacks this sentence and names no clock | First by server receipt. The second is Late, shown with a revoke action |
| The operator answers in chat while the connector is offline | D-11 level 1 would queue and replay it | Never queued. The host shows "not recorded, answer in the web UI" |
| The operator wants to undo an approval that already ran | Only Waiver and Change Request have Revoked | Revoke runs the inverse move. AP-FILE and a pushed tag cannot be undone |

Covered fields per code, for example: AP-REQ = story text, source fields, criterion Statements. AP-SEAL = member ids and baseline. AP-CLOSE = the outcome set.
AP-GO = version, notes, scope and check results. AP-WV = Rule, release, Justification, Expires.
Adds: state (request states Pending, Answered, Stale, Void, Late, Revoked), field (content hash and context on the [call C36] record),
screen (pending approvals with a diff, late-answer notice), table (covered fields per code, in the process template).

## 4. Crossing tables

### 4.1 Claim × connector and session (CL × CN)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| A1 | The laptop sleeps. The lease is still valid at wake | S+F | H-D | D-102: "The session keeps the claim alive by heartbeat." | none | none | nothing | - |
| A2 | The laptop sleeps past the lease. Nobody takes over. It wakes | S+F | P | D-102, [call C56] | Can an Expired claim revive? Not stated | FR-3. The new claim names the old one | nothing | H/L |
| A3 | Sleep past the lease, takeover, the laptop wakes and works on the same branch | S+F | P | D-102, D-57, D-101 (§3.1) | cached hook state, push and force-push, unpushed commits, hours | FR-1, FR-2, rescue ref, grace (§3.1) | field (claim id on writes) | H/H |
| A4 | Offline at level 1 (queue and replay). The lease expires offline, another agent takes over, then replay | S+F | P | D-11, D-31 | Offline heartbeats fail, so the lease always ends. The queue holds claim writes | FR-1 refuses the replay. FR-2 rescue ref. FR-7: claims and approvals never queue. Warning at lease end | nothing | M/H |
| A5 | The connector is older than the server rules. Its hook lacks a new check | S+F | N | D-87 keeps tools stable. No floor | An old hook allows what the server now forbids | FR-11 | field (minimum connector version per project) | M/H |
| A6 | A second session of the same actor (new window, or restart after a crash) | S+F | P | D-49: "The server enforces one active claim per agent session." | Hand-over between sessions of one actor not stated | The claim moves only when the old session ended or expired, or by an explicit resume call | tool (resume_claim) | M/M |
| A7 | Work moves to another machine on purpose | S+F | P | D-107: "Agents push the branch at every progress event." | No release operation. The other machine is another actor (D-48) | Release call: push, handoff, claim Ended (reason released). The other machine claims normally | tool (release_claim) | M/L |
| A8 | Dead or stuck holder: the heartbeat runs, but nothing moves for hours | S+F | P | D-117: the Scrum Master watches "stale or expired claims" | Who ends an Active claim | FR-3: the operator ends it with a reason. FR-1 then fences the old session | nothing | M/M |

Flow: the same answers. A re-claim in A2 needs no membership check in Flow mode.

### 4.2 Claim × branch and PR (CL × BR)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| B0 | Claim when the item's branch is none yet | S+F | H-D | D-101: "Claiming creates or reuses one branch per item" | none | none | nothing | - |
| B1 | The bound branch is deleted by hand while the claim is Active | S+F | N | none | The binding points at nothing | The mirror flags it and opens an Impediment. The brief asks the claimer to re-push from W or the pinned refs. No state moves | nothing | M/M |
| B2 | The bound branch is renamed by hand | S+F | P | D-101 refuses commits on an unbound branch | binding repair | Refused in v1 with "rename the branch back to <name>" | nothing | L/L |
| B3 | The Verifier passed the PR. Then new commits land on it | S+F | P | D-105: "A hook blocks the merge of the pull request until the Verifier passed it." | The PR check binds no commit. A pass covers code nobody reviewed | The PR check holds the head commit. A new head makes it stale. The merge hook needs a pass on the current head | field (head commit on the PR check) | H/H |
| B4 | The claim is Paused (item left the sprint). The PR has a pass. The agent merges | S | N | D-119 stops "new edits" only | A merge is not an edit. The item would close outside any sprint | FR-2. The item waits in Resolved until it is a member again | nothing | M/M |
| B5 | Takeover while the old owner's PR is open | S+F | P | D-105: "The consumer agent then merges its own pull request." | "Own" after a takeover | Reading of D-105: own = the current claimer. The PR check stays valid if the head did not move (B3) | nothing | M/L |
| B6 | The claimer rebases and force-pushes its own branch | S+F | H-D | D-107: "The mirror pins every evidence commit under its own refs." | none (other pushers: A3) | none | nothing | - |
| B7 | A Research Spike with no code reaches Resolved with no branch or PR | S+F | H-C | [call C49]: "A Research Spike with no code change has no pull request." | none | none | nothing | - |

Flow: the same. In Flow mode B4 arises only from a park (FR-4), and the PR check result resumes the claim.

### 4.3 Claim × work item state (CL × WI)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| C1 | The item is Removed (or Cut) while its claim is Active | S+F | P | §4.3 Removed row, [call C29] | claim and branch fate | FR-4 | nothing | M/M |
| C2 | The item is Resolved and waits for the Verifier. The session stops and the lease ends | S+F | P | D-103, D-102 | Claim life after Resolved not stated. Anyone could take over and merge | FR-4: Resolved parks the claim | nothing | H/M |
| C3 | The Verifier moves the item back to Active (failed check or run, or a child Bug) | S+F | P | §4.3 Resolved to Active, [call C1] | Who works it next | FR-4 resumes the owner. FR-3 if the owner is gone. The branch is reused (D-101) | nothing | H/L |
| C4 | Forced reopen from Closed to Active (AP-FORCE) | S+F | P | §4.3 Closed to Active row | Active needs a claim (§3.4), but no claimer is named | The reopen names a claimer, or lands in Approved | nothing | L/M |
| C5 | The main agent or a sub-agent edits a claimed item | S+F | H-D | D-31: "Every move names the revision it read and is refused if the item changed." | none. Scope edits follow D8 | none | nothing | - |
| C6 | A predecessor link is added to a claimed item | S+F | P | D-106: "An item is claimable only when every predecessor is merged into the integration branch." | checked at claim only | Check again at Resolved, refused with "wait for <id> or ask for stacking" | nothing | L/M |
| C7 | An Execution Gate turns Hold or Kill on a claimed item | S+F | P | [call C16] | claim fate | Hold: the claim goes on, the gated move is refused. Kill: the Change Request Removes the item, then FR-4 | nothing | L/M |
| C8 | A following child Bug opens while the story's claim is Expired | S+F | H-C | [call C52]: the Bug "is worked under the parent's claim on the parent's branch." | none. A takeover takes both | none | nothing | - |
| C9 | A record changes under a claim: a Ready criterion is superseded while its story is Resolved | S+F | P | §4.14 Superseded row (AP-SEAL under S1) | claim fate and PR check | The claim goes on. The new criterion has no verdict, so Closed waits. The Verifier re-checks the PR | nothing | M/M |
| C10 | A wrong link (Predecessor, Tests, Found In) must go while the item is claimed or sealed | S+F | N | §9: "Nothing is deleted." | no remove operation for a link | FR-12 | field (retracted by, reason) | H/M |
| C11 | A predecessor ends without delivery (Removed, Won't fix, Superseded) while its successor waits | S+F | N | D-106: claimable when "every predecessor is merged" | A stale dependency blocks for good | A predecessor that ends without delivery stops blocking. The Planner gets a notice. The link stays as history | nothing | M/M |
| C12 | A claimed or sealed story moves to another Feature | S+F | N | §5 Child/Parent: one parent per child | no re-parent rule | FR-14 | tool (reparent) | M/M |

Flow: the same. C9 needs no AP-SEAL in Flow mode.

### 4.4 Claim × membership and sprint (CL × MB × SP)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| D1 | A claimed item leaves the Active sprint mid-sprint | S | H-D | D-119: "The claim becomes Paused, the hard block stops new edits on that branch, and the branch stays." | none | none | nothing | - |
| D2 | The sprint goes from Active to Review with claimed unfinished items | S | H-C | [call C29]: "Review never stalls work. Late work is marked late." | none | none | nothing | - |
| D3 | Close gives outcome Returned or Cancelled to a claimed item | S | P | D-119, D-120 | Cancelled does not say where the item goes | FR-10: Cancelled = Returned for placement. The claim pauses | nothing | L/M |
| D4 | Close gives outcome Carried while sprint N+1 is already sealed | S | P | D-120: the operator "approves the whole set at the close gate" | Carry-in changes the N+1 baseline | The close approval lists the carry-ins and counts as AP-SEAL for N+1. The baseline gets an amendment event. The claim stays Active | nothing | M/M |
| D5 | An unplanned add under S1 waits for AP-SEAL. The agent wants to claim it | S | H-D | D-41: "A loop parks an item that waits for an approval." | none | none | nothing | - |
| D6 | A Severity 1 Bug joins at once, is claimed, then the operator rejects it | S | P | 01 §6.3 "A rejection returns it to the backlog", tagged D-72 | D-72 does not say this and no call carries it | Make it a call. D-119 then pauses the claim | nothing | L/L |
| D7 | A Paused claim's item is back in an Active sprint, but its owner is gone for good | S | N | [call C56]: "A Paused claim keeps its branch and owner and is not taken over" | deadlock | FR-3 | nothing | M/M |
| D8 | A sealed member changes while claimed: new Task, Test Case, criterion, more hours | S | P | D-72, §6.3 S1 row: a scope change needs AP-SEAL | Scope not defined. Every Task could need AP-SEAL | Scope = live criteria, Test Cases (as §4.11 says) and the requirement text. Tasks and hours are not scope (reads D-72) | nothing | H/M |
| D9 | A claim on a member of a Planned or Planning sprint | S | H-C | [call C43]: "Sprint mode: the active item is a member of the Active or Review sprint" | none. Refused until seal | none | nothing | - |

Flow: no membership, so D1 to D9 do not apply. A Flow item is workable while Approved or Active ([call C43]). Its claim pauses only by FR-4 or FR-10.

### 4.5 Claim × release (CL × RL)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| E1 | A regression Bug on the stabilization list is claimed. Where does it merge? | S+F | N | §6.4 names the integration branch and Hotfix only | The fix lands on develop, or Closed waits for the release finish while rel-defects-closed blocks Ready | FR-9 | nothing | H/M |
| E2 | A Severity 1 Production Bug on a Hotfix | S+F | H-C | [call C49]: "On a Hotfix it is the hotfix branch" | none | none | nothing | - |
| E3 | The release is Abandoned while stabilization items are claimed | S+F | N | [call C28] Abandoned row only | items, claims, branches off a dead release branch | FR-10. Items return to the backlog. The new owner rebases onto develop | nothing | L/M |
| E4 | Go is approved while a Severity 3 or 4 stabilization Bug is claimed | S+F | N | rel-defects-closed covers Severity 1 and 2 only | The Bug stays on a shipped release's list | The Go approval moves open list items to the backlog. FR-10 pauses claims | nothing | M/L |
| E5 | A Production Bug on a Patch list | S+F | N | §6.4 has no Patch branch prefix or merge target | branch and merge target | FR-9: `hotfix/` prefix, the Patch's hotfix branch | nothing | M/M |

Flow: the same. A Flow release has no child sprints ([call C28]), but it has the same stabilization list.

### 4.6 Work item × branch and PR (WI × BR)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| F1 | One story needs changes in two repos of one project (§3.2) | S+F | N | D-75, D-101, D-103, D-48 | The hard block refuses the second repo. No path | Q-1 | nothing (option a) | H/H |
| F2 | A PR is merged by hand before the Verifier passed it | S+F | P | D-105 | The mirror sees the merge. Its meaning is not stated | FR-8: flagged "unverified merge". Closed needs a PR check on the merged range. No auto revert | field (unverified-merge flag) | M/M |
| F3 | The post-merge run fails | S+F | H-C | §4.3: "the PR check or the post-merge run fails", [call C1] | none. C2 and C3 cover the claim | none | nothing | - |
| F4 | A Closed item's merge is reverted on develop before the release | S+F | N | [call C1] covers Not-met verdicts only | rel-scope-verified still reads it as delivered | FR-5, FR-8: the revert is a Bug (Severity 2 by default). The story stays Closed, marked regressed. Regressed = not delivered for release checks | nothing | M/H |
| F5 | The same revert after the release is Shipped or Deployed | S+F | N | none | The shipped record must not change | FR-5. The Bug joins the next release. Its notes say "reverted" | nothing | L/H |
| F6 | Force-push or history rewrite on the integration branch drops a merge commit | S+F | N | D-107 keeps the evidence only | A Closed item whose code is gone | FR-5, FR-8: each Closed item with an unreachable merge commit is regressed. An Impediment for the operator | nothing | L/H |
| F7 | Someone commits to the branch of a Closed item | S+F | H-D | D-57: "Without an active work item, source edits and commits are blocked." | none. A human bypass is untracked (FR-8) | none | nothing | - |
| F8 | A wrong test result or verdict (wrong commit or run) is recorded, and an item moved on it | S+F | N | §9: results "append. The latest counts." [call C14] | no withdraw. Only a new run overrides | FR-12, FR-5: the result is retracted. The item keeps its state, marked unproven, and the Verifier re-runs | field (retraction on results) | M/H |

Flow: the same answers.

### 4.7 Work item × approval (WI × AP)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| G1 | The answer arrives after the item's content changed (§3.3) | S+F | P | D-31, [call C36] | what stales it, who re-asks | FR-6 | state (request states), field (content hash) | H/H |
| G2 | A roll-up or bookkeeping field changes while an approval is pending | S+F | P | D-31 refuses any changed revision | Every Task update stales the story's approvals | FR-6: derived fields never stale | table (covered fields per code) | H/M |
| G3 | Chat and web give conflicting answers | S+F | P | D-12 (log): "The first answer wins. Both show the result." | 01 lacks the sentence. No clock. The fate of the second answer | FR-7. Add the sentence to 01 §9 | screen (late-answer notice) | M/M |
| G4 | The operator revokes an approval after the move ran | S+F | N | only Waiver and Change Request have Revoked | no general revoke | FR-7 | nothing | M/M |
| G5 | The item is Removed, Superseded or Closed while its approval is pending | S+F | P | D-31 | the request stays open | FR-6: Void | nothing | M/L |
| G6 | AP-FILE: the bundle text changes after the approval, before filing | S+F | H-D | D-68, §10: "The operator approves the exact text in the web UI behind a login." | none. Builder: refuse on a hash mismatch | none | nothing | - |
| G7 | A wrong approval: the chat dialog names another item than the request | S+F | P | D-16, D-34 | The agent writes the dialog text | The server builds the dialog text with the request id and a summary. The hook refuses a capture without that id. A misclick is G4 | field (request id in the dialog) | M/H |
| G8 | A wrong report snapshot (AP-RPT) must be withdrawn | S+F | P | [call C29]: "Corrections are compensating events." (Closed sprints only) | no withdraw for snapshots | FR-12: an approved successor snapshot replaces it. The old one stays, marked withdrawn | nothing | L/M |
| G9 | A wrong Feedback report must be withdrawn after Received or Accepted | S+F | P | §4.23: Withdrawn only from Filed, when "the author closed the issue" | no Withdrawn from later states | The operator closes the public issue as author. The item closes as Withdrawn from any open state. The public issue stays (FR-7) | nothing | L/M |

Flow: the same. AP-SEAL and AP-CLOSE do not occur in Flow mode.

### 4.8 Approval × connector (AP × CN)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| H1 | The host contract check fails while a chat approval is pending | S+F | H-D | D-74: "When a host's contract check fails, chat approval is off for that host and the brief says so." | none | none | nothing | - |
| H2 | A chat answer is captured while the connector is offline at level 1 and replays later | S+F | N | D-11 queues and replays | A stale yes could apply hours later | FR-7 | nothing | M/H |
| H3 | A version-skewed connector captures answers without the content hash | S+F | N | none | FR-6 cannot check the answer | FR-11 | nothing | L/H |
| H4 | The operator answers in the chat of a session whose claim was taken over | S+F | P | D-34 | Is an answer from a fenced session valid? | Valid: an approval is the operator's act, not the claim's. FR-6 still checks it | nothing | M/L |

Flow: the same answers.

### 4.9 Approval × sprint and release (AP × SP, AP × RL)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| I1 | AP-SEAL for an unplanned add is pending when the sprint goes to Review or Closed | S | N | none | The request outlives its sprint | FR-6: Void. The item stays on the backlog | nothing | M/L |
| I2 | AP-CLOSE is pending while members still close in Review | S | P | D-120 | The operator sees an old outcome set | FR-6: the request binds the outcome set and re-asks on change | nothing | M/M |
| I3 | Go is given. Then a blocking check fails before the tag (Severity 1 Production Bug, Waiver expired or revoked, F4 revert), or scope or version changes | S+F | N | §6.5 Ready "returns to Stabilizing when one fails again" covers Ready only ([call C28]) | Go stays valid on a failing release | Q-2 | nothing | M/H |
| I4 | AP-GO arrives after the release went back to Stabilizing | S+F | P | §6.5 Ready row, [call C28] | the request is not voided | FR-6: Void | nothing | M/M |
| I5 | AP-MODE to Flow is pending while a sprint becomes Active | S | H-C | [call C29]: "A switch back to Flow needs no Active sprint." | none | none | nothing | - |

Flow: I3 and I4 apply the same. I1, I2 and I5 do not occur.

### 4.10 Membership × work item (MB × WI)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| J1 | A member is verified (Closed) during Review | S | H-C | [call C29]: Done = "Closed as delivered while a member" | none | none | nothing | - |
| J2 | A sealed member is moved to Deferred | S | P | §4.3 Deferred row has no seal check | It leaves the sprint outside the seal level | FR-10 | nothing | L/M |
| J3 | Outcome Split at close | S | P | D-120, [call C29] Split From | which piece keeps the id, branch and claim | The original keeps the merged part and its branch. The rest is a new item Split From it, unclaimed, with a new branch | nothing | M/M |
| J4 | A child Bug opens on a Closed story mid-sprint | S | H-D | D-89: the story "stays Closed with its sprint history" with an open-defect badge | none | none | nothing | - |

Flow: no membership. J4 in Flow: the Bug goes to the backlog (D-89). J3 in Flow: a split is a Planner move with the same pieces.

### 4.11 Sprint × release (SP × RL)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| K1 | The release is Abandoned with Planned or Active child sprints | S | N | [call C28] Abandoned row | Seal needs a parent Release. Children are orphaned | The operator's abandon move names the release that adopts open child sprints. An Active sprint keeps running | nothing | L/M |
| K2 | A child sprint is Cancelled | S | P | rel-sprints-closed fails when "a child sprint is not Closed" | Cancelled never reads Closed, so Ready is blocked for good | Cancelled counts as ended for rel-sprints-closed | nothing | M/M |
| K3 | The release branch is cut while a child sprint is still Active | S | P | [call C28] commit cross-check, D-109 | Items Done after the cut are not on the release branch | The cut freezes scope. Later Done items move to the next release, unless AP-SEAL allows non-bug work on the release branch (D-109) | nothing | M/M |
| K4 | A sprint is sealed under a release past Stabilizing | S | P | [call C28] seal needs a parent Release | allowed parent states | Seal only under a Planned or Active release | nothing | L/L |
| K5 | Epics are restructured (a Feature moves Epic, Epics merge or split) while sprints and claims are active | S+F | N | §4.1 Removed row (AP-CR for an Approved descendant) | no move rule | FR-14. An emptied Epic is Removed as Superseded. Features are never members, so sprints and claims stay | tool (reparent) | L/M |

Flow: "In Flow mode a Release has no child sprints." ([call C28]). K3 still applies: the cut freezes scope the same way. K5 in Flow: claims stay, no sprint exists.

### 4.12 Release × branch and deployment (RL × BR)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| L1 | A release tag is deleted or moved after Shipped | S+F | N | none | The shipped record points at a lost tag | FR-5: the release keeps its recorded tag commit. A tag-moved event and an advisory | nothing | L/M |
| L2 | A hotfix lands while a normal release is Stabilizing | S+F | P | [call C28]: "A hotfix keeps a merge-back advisory open until the integration branch has it." | The open release branch is not named | FR-9 | nothing | L/M |
| L3 | Partial deploy: one repo row deployed, another not | S+F | H-C | [call C28]: Deployed when "a deployment is reported for every repo row" | none | none | nothing | - |
| L4 | Tag-only repo: a tag without Go | S+F | H-C | [call C31]: "a tag made without Go still ships the release" | none | none | nothing | - |
| L5 | A Deployed release is rolled back (the previous tag is deployed again) | S+F | N | none | Rollback is not a state or an event | FR-5: Deployed stays. A rolled-back event per repo row. Production Bugs found in it stay valid | nothing | L/H |
| L6 | A deployment is reported while the release is at Go, before the tag | S+F | P | [call C28] Deployed row | order not stated | Refused with "tag the release first" | nothing | L/M |

Flow: the same answers.

### 4.13 Waiver × release, work item and approval (WV × RL, WV × WI, WV × AP)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| M1 | A Waiver expires between Ready and Go | S+F | H-C | §8: "An expired or revoked Waiver stops waiving at once." D-96 names expiry only, [call C1] | none | none | nothing | - |
| M2 | A Waiver expires after the release Shipped | S+F | N | none | Reports on the shipped release turn to fail | FR-5: release checks freeze at the tag | field (check snapshot at Shipped) | M/L |
| M3 | An item joins the population after a whole-rule Waiver | S+F | H-C | [call C35]: "Items that join later are not waived." | none | none | nothing | - |
| M4 | A waived item is superseded or split | S+F | P | [call C35] | the successor | The successor is a new population member, not waived | nothing | L/L |
| M5 | AP-WV is given in chat | S+F | H-D | D-34, §9: "Chat approvals are trusted for every gate." | none | none | nothing | - |

Flow: the same. A Waiver expiry after Go and before the tag is row I3.

### 4.14 Project mode × claims and sprints (MO × CL, MO × SP)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| N1 | Flow to Sprint switch while items are claimed and Active | F to S | N | D-73, [call C43] | After the switch the hard block refuses work outside an Active sprint | FR-10: the AP-MODE request lists claimed items. The first sprint is sealed in the same approval, or the claims pause | nothing | M/M |
| N2 | Sprint to Flow switch with Paused claims | S to F | N | [call C29] | Paused claims have no trigger to resume | FR-3: Approved or Active is workable in Flow, so they resume | nothing | L/L |

Flow: each row is a switch between the modes, so each row names both.

### 4.15 Connector × work item and branch (CN × WI, CN × BR)

| # | Scenario | Mode | Class | Citation | Gap | Resolution | Adds | Rank |
|---|---|---|---|---|---|---|---|---|
| O1 | Offline replay of an item write whose revision changed | S+F | H-D | D-31: "Every move names the revision it read and is refused if the item changed." | none | none | nothing | - |
| O2 | The "fetch now" ping is lost while offline. The mirror misses a push | S+F | P | D-56 | no fallback fetch | The mirror also fetches on a timer. The ping only speeds it up | nothing | M/L |
| O3 | A create repeats an existing key: Source Alias on re-import, a second Test Plan for a Release, a Skill Name (silent overwrite) | S+F | P | [call C38]: "Create and update are separate operations." Ids are server-made ([call C23]) | refusal on a unique key not stated | Refused with "exists as <id>. Use update." | nothing | M/M |
| O4 | A create times out and the connector retries it | S+F | P | [call C38], [call C23] | A second item with a new id | The create carries a request id. A repeat returns the first item, marker unchanged | field (request id) | M/M |
| O5 | The server crashes in the middle of a move (revision, links, journal, claim or membership rows) | S+F | P | D-25 (SQLite), [call C40] | Atomicity of one move not stated | FR-13 | nothing | M/H |
| O6 | The server crashes in the middle of the git export (several JSONL files) | S+F | P | D-38, [call C37] | partial files in the snapshot repo | FR-13. At start a dirty snapshot tree is reset to its last commit and exported again | nothing | M/M |

Flow: the same answers.

## 5. Counts, ranked gaps and findings on 01

Counts: H-D 12, H-C 12, P 44, N 28. Total 96.

Top gaps by rank (§0 sort):
1. A3 laptop wakes after a takeover, H/H. FR-1, FR-2.
2. B3 PR check binds no commit, H/H. Field: head commit.
3. F1 one story in two repos, H/H. Q-1.
4. G1 approval answered after the content changed, H/H. FR-6.
5. A4 offline replay after the lease expired, M/H. FR-1, FR-7.
6. A5 connector version skew, M/H. FR-11.
7. F4 revert of a Closed item before the release, M/H. FR-5, FR-8.
8. F8 a wrong test result or verdict cannot be withdrawn, M/H. FR-12.
9. G7 a chat dialog names another item than the request, M/H. Request id in the dialog.
10. H2 chat approval queued offline, M/H. FR-7.
Next: I3 (Go after a failed check, Q-2), O5 (crash in a move, FR-13), C2 (claim life after Resolved), C10 (wrong link).

Findings on 01 (no change made here):
- 01 lacks D-12's "The first answer wins" (§2.2, §9).
- 01 §6.3 tags "A rejection returns it to the backlog" as D-72. D-72 does not say it, and no call carries it.
- 01 tags these with a D row that does not state the fact: §4.3 Resolved to Active on a failed run (D-103), §6.5 Ready return (D-22), §8 "stops waiving at once" (D-96).
- §6.4 gives no branch prefix or merge target for a Patch release, or for a stabilization-list item.

Field input in 02 (tamheed agent), where each item lands: silent overwrite O3, O4. Crash in a multi-file write O5, O6. Stale or dead holder A2, A8, D7.
Wrong link C10. Wrong report F8, G8, G9. Stale dependency C11. Moves between Features and Epics C12, K5. Wrong approval G4, G7. Parallel sessions A6.

## 6. Operator questions

Q-1 (row F1). One story needs changes in two repos of the same project. One branch per item (D-101) and one actor per repo (D-48) refuse this today. How should it work?
- (a) Recommended: the story stays in one repo with all its criteria. Each other repo gets an Enabler story that must merge first. Nothing new is needed.
- (b) Split into one requirement story per repo, as D-80 splits per slice. An end-to-end criterion on the Feature and a new release check stop half a requirement from shipping.
- (c) One story may span repos: one branch, PR and merge per repo. Closed needs every merge and run. This reopens D-48, D-101 and D-104.

Q-2 (row I3). Go is approved, then a blocking check fails, or the scope or version changes, before the tag. A tag cannot be taken back once pushed. What happens?
- (a) Recommended: Go becomes void. The release returns to Stabilizing and needs Go again. The release-finish hook refuses the tag meanwhile. A tag pushed anyway ships with the "unapproved tag" advisory, as tag-only mode does.
- (b) Go stands. The failure shows on the release as a post-Go advisory.
- (c) Go becomes void only for open Severity 1 and 2 defects (D-113). Other failures as (b).
