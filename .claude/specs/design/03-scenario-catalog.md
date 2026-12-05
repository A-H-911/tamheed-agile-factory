# Scenario catalog: consolidated result of the sweep

Status: FOR OPERATOR DECISION. Sources: `03-scenarios-a-crossings.md` (A, 96 rows), `03-scenarios-b-operations.md`
(B, 56 rows), `03-scenarios-c-failures.md` (C, 54 rows), and the tamheed agent's field input in `02-scenario-sweep-plan.md`.

## Totals (206 scenarios)

| Class | A | B | C | Total |
|---|---|---|---|---|
| Handled by a decision | 12 | 2 | 3 | 17 |
| Handled only by an author's call | 12 | 7 | 2 | 21 |
| Partly handled | 44 | 30 | 29 | 103 |
| Not handled | 28 | 17 | 20 | 65 |

## Merged family rules (35 proposals in the three files, merged to 15)

Each rule names its sources and the decisions it narrows. A rule that narrows a decision needs the operator.

| Id | Rule | Sources | Narrows |
|---|---|---|---|
| R1 | **Nothing is erased. Corrections append.** Links end, records are voided, results, verdicts and report snapshots are retracted by an event. A purge is the one audited exception. A restore is disaster recovery, never an undo. | B FR-1, FR-2, A FR-12, C FC-1 | none |
| R2 | **Identity is fixed.** Id, project and type never change. A type change is a conversion (Converted plus Derives From). Kind freezes at approval. | B FR-3 | none |
| R3 | **Git is fact, and Closed is frozen.** A revert of a verified merge, a lost merge, a moved tag or a production rollback opens a Bug (Severity 2, normal placement) and marks the item "regressed". It never edits a verdict or reopens a Closed item. Release checks freeze at the tag. | A FR-5, B FR-9, C FC-2, FC-7 | none |
| R4 | **Claim fencing.** Every write, hook check, commit, push and merge names its claim id and is accepted only while that claim is Active. A non-Active claim allows reads, docs, a handoff and one push to a rescue ref. An Expired claim never revives. A Paused claim resumes with one fresh lease. A server-side outage freezes leases, a client outage lets them expire. The operator may end any claim. The branch always stays. | A FR-1 to FR-3, B FR-4, C FC-4 | D-11, D-102 |
| R5 | **Claims follow workability.** A Resolved item parks its claim (Paused, owner kept) until the Verifier reports. A claim ends at Closed or Removed. Leaving workable scope (Deferred, Cancelled, Abandoned, a mode switch) is a removal under the seal level and pauses the claim. | A FR-4, FR-10, B FR-4 | D-102, D-72 |
| R6 | **Approvals bind content and are live.** An approval binds a content hash and its context. A stale answer is recorded, never applied, and re-asked with a diff. Approvals never queue offline, the first answer the server receives wins, they never time out, are never auto-answered and are never delegated in v1. A revoke is a new event followed by the inverse move. The server builds the chat question text, with the request id. | A FR-6, FR-7, G7, C FC-8 | D-12, D-31, D-11 |
| R7 | **Shared branches change only through an item's PR.** The Verifier's PR check binds the head commit, so later pushes need a new check. The merge target is the branch the item ships from (release branch for stabilization, hotfix branch for Hotfix and Patch). An untracked commit on a shared branch blocks Go until the operator accepts it as a chore or an item claims it. A hotfix not merged back blocks the next release. | A FR-8, FR-9, B3, C B3.11, B9.4 | D-101, D-103 |
| R8 | **Fail closed, and say so.** A failed boundary refuses with its name and the time of the last good contact. Weaker enforcement shows as "soft enforced" in the brief and the control plane. Below a connector version floor, claims, writes and chat approvals are refused with "update the connector". | C FC-3, FC-6, A FR-11 | D-87 |
| R9 | **Offline replay.** Facts (progress, evidence) always replay. State writes replay with their revision into a replay inbox for review. Claims and approvals never queue. | C FC-5, A FR-7 | D-11 |
| R10 | **One writer, derived exports.** Only the server writes. Every reader and writer has its own token. Nothing opens the database file. Exports are rebuilt from the store, written as a complete set, and leftover temp files are quarantined, never deleted. | B FR-7, A FR-13, C FC-11 | none |
| R11 | **Structure changes are explicit.** Bulk edits are many single writes, each with its own rules and revision check. A container with live contents retires only with a named target. Paths and iterations are referenced by id, so a rename changes a label. Moving a story to another Feature, or a Feature to another Epic, changes only the parent link: claim, branch, membership and scope stay. | B FR-5, FR-6, A FR-14 | none |
| R12 | **Process changes never rewrite item data.** A field retires with its values kept. A state retires through a migration plan. A disabled type refuses create. | B FR-8 | none |
| R13 | **Risky operations run on a copy.** Upgrade, rollback, restore, project move and purge run on a copy, then swap atomically, delete nothing, and need web approval only. | C FC-10 | D-34 |
| R14 | **Untrusted text has no power.** An agent that reads untrusted text (repo content, issues, feedback) cannot approve or change process, budget or settings. Deterministic paths (state moves, gates, rule T) never need an LLM, so an exhausted budget or a model outage cannot block them. | C FC-9 | D-43 |
| R15 | **Outbound writes are idempotent.** Issue filing, snapshot pushes and deploy reports carry a request id and are checked before a retry. | C FC-12 | none |

## Operator questions (single cases no rule decides, or that cannot be undone)

| Id | Question | Recommended |
|---|---|---|
| Q1 | A story that needs changes in two repos | It stays in one repo. Each other repo gets an Enabler story that must merge first. Nothing new needed. |
| Q2 | Go approved, then a check fails or scope or version changes before the tag | Go becomes void, the release returns to Stabilizing, the tag is refused until a new Go. |
| Q3 | Approved content changed or removed outside a sealed sprint (today nothing stops it) | Any change to approved content, and any removal of an approved item, needs a Change Request you approve, in both modes. Rank, tags and estimates stay free. |
| Q4 | Who restructures the backlog (re-parent, move repo, rank) | The Planner proposes, the main agent applies, no approval. Sealed members keep membership. Closed items never move. A claimed item never changes repo. You see every change in the daily report. |
| Q5 | What a project-local tool may do | Read only, with its own read-only token or the git export. |
| Q6 | M2 lost: where does the off-machine copy live | Each project's snapshot repo pushed to a private remote (never the public code repo), plus nightly copies of store files and mirror pins to a second fleet machine. |
| Q7 | A secret or personal data reached the append-only history | Purge the live store, every revision, derived copies, mirror pins and the snapshot history (rewritten and force-pushed). A tombstone keeps who, when, which field and why. Web approval only. |
| Q8 | A deployed release is rolled back in production | Deployed stays, with a rolled-back event per repo and environment, confirmed by the operator. Scope items get a "not in production" badge. A Production Bug explains the rollback. The fix ships under a new version. |
| Q9 | A serious defect after an upgrade that already wrote data | Fix forward with a patch release. Roll back to the pre-upgrade copy only when the store is unreadable, and record the lost window. |

## Builder fixes (no operator decision needed)

- Add Stack Rank to User Story, Bug, Production Bug and Spike (the backlog, the seal baseline and D-120 read a rank).
- Add D-12's "first answer wins" and the D-72 rejection rule to `01` with their sources.
- Re-tag the three decision tags in `01` that rest only on calls.
- Fold the remaining P and N rows that R1 to R15 and Q1 to Q9 settle into `01`, split into parts because it is at its 1000-line cap.
