# Adversarial review of the process model v1

Status: REVIEW for the operator. It does not change the spec or the decisions log.
Scope: `01-process-model/` parts 00 to 07 and `../decisions-log.md`. Cited scenario rows were read only where a part cites them.
Not read: `tamheed-analysis/06` to `11`, `05`, `10` and the research files. Findings that rest on them say so.
Keys: B = Blocker, M = Major, m = Minor. Confidence H = High, M = Medium. "Exit" names the permitted move that escapes the problem, if any. Id M-18 is unused: that finding became m-13.

## Summary

| Section | Blocker | Major | Minor |
|---|---|---|---|
| 1 to 4: contradictions, deadlocks, unenforceable rules, gaps | 2 | 23 | 13 |
| 5: over-engineering items | 0 | 8 | 11 |
| 6: calls that are operator decisions | 0 | 7 | 4 |
| Total | 2 | 38 | 28 |

The main risks:
1. The empty-population rule, as the populations are written, blocks the normal happy path at Feature close, Epic close and release Go.
2. Release notes cannot be approved before Ready, but Ready needs them approved.
3. Many git-side rules are written as refusals that the server cannot perform. It has a read-only mirror and a read-only forge token.
4. Confirming Q1 accepts 83 design calls at once. C1 alone carries 193 tags.

## 1. Contradictions

**M-01 Spec-gap criterion breaks criterion immutability.** Severity M, confidence H.
- §7.2: the criterion "first Tests the Bug ... When the Bug is verified it also Tests the story". §3.14: "once Ready, the Statement, the Tests links ... are read-only". §5: "a criterion: exactly 1 subject".
- Effect: the second Tests link is illegal on a Ready criterion. §3.14 "Required at Ready" also lists no Bug subject.
- Exit: a successor criterion, which needs AP-AC again. Fix: let the spec-gap criterion Test the story from the start and exclude it from acs-met until the Bug closes.

**M-02 Test Case and criterion supersede use AP-SEAL, but D-124 defines scope as approved content.** Severity M, confidence H.
- §4.11 Test Case "Ready to Closed (Superseded) ... On a sealed member: AP-SEAL under S1". §4.14 does the same for criteria.
- §6.3: "A member's scope is its approved content" [D-124]. Test Cases are not in the approved-content list of §3.1. A criterion change is approved content, so it needs AP-CR, not AP-SEAL.
- Effect: under S1 every test rewrite in a sprint waits for the operator. Fix: Test Case supersede is free. Criterion supersede follows D-124 only.

**M-03 Removed is a second end state.** Severity M, confidence H.
- D-79: "Every type ends in one Closed state, and a Disposition field says why." §3.1: "Epic, Feature, User Story and Task also keep the Agile Removed state" [call C1].
- Effect: every rule, count and board needs two terminal readings. wbs-done and slices-closed already say "Closed or Removed". Fix: Removed becomes Closed with Disposition Cut or Removed, or the operator amends D-79.

**M-04 Production Bug cause rules conflict, and two causes have no close path.** Severity M, confidence H.
- §3.7: "Closed with zero stories needs Confirmed Cause = Environment". §7.2: Environment is "a Task or Issue[Impediment], not a Bug. A Bug already open closes as Converted".
- §3.7 "Disposition: as Bug" includes Converted, but §4.6 has no Converted row. A missing row is a forced move (AP-FORCE).
- §7.2: a requirement-gap Production Bug "stays a Production Bug until the new story is approved". No row then closes it, because the fix is the new story, not a fix Task.
- Fix: add Production Bug to Closed (Converted) by VE or OP for requirement gap and environment.

**M-05 Open minor stabilization items stop the release, and the rule that drops them cannot fire.** Severity M, confidence H.
- §6.5: "At Go, open Severity 3 and 4 items on the stabilization list return to the backlog" [call C68]. Scope includes the stabilization list (§6.5).
- §6.6 rel-scope-verified fails while any scope item "is not Closed as delivered". So the release never reaches Ready, and never Go, with those items open.
- If the drop did run at Go, D-123 voids Go when "scope ... changes, before the tag". Either way the rule is dead. Fix: let the Planner drop open Severity 3 and 4 items from the list before Ready is computed, and list them in the AP-GO request.

**m-01** §2.2 gives AN "Claims: Own items only (AN: Issue, CU: Lesson)" and §4.7 lets AN claim a Spike. §6.4.1 allows claims on stories, Spikes, Bugs and Production Bugs only. Confidence H.
**m-02** D-64 confirms the cause "at Resolved". §7.2 and §3.6 confirm it "at Closed". Confidence H.
**m-03** §3.4 "Parent: one Feature, required before Active". §4.3 create row requires the parent Feature at creation. Confidence H.
**m-04** Waiver "Approved to Closed (Revoked)" needs no approval (§4.19). Change Request revoke needs AP-FORCE (§4.18). Same act, two rules. Confidence H.
**m-05** Task Remaining Work feeds burndown. D-116 says consumer agents never estimate. C59 lets the claimer edit its item. Who updates Remaining Work is not stated. Confidence M.

## 2. Deadlocks and stalls

**B-01 Empty populations block the happy path.** Severity B, confidence H.
- §8: "An empty population reads indeterminate, unless a recorded omission covers it. Indeterminate blocks wherever the check blocks." §6.6: "An empty population reads indeterminate and blocks Go."
- D-22 is sound. The defect is in the population definitions. Two classes exist.
- Class 1, population = the violators, so the check can never pass: rel-production-bugs ("open Severity 1 and 2 Production Bugs") and rel-untracked ("commits ... that no item ... covers"). Clean state = empty = indeterminate. Dirty state = fail.
- Class 2, empty is the normal good case: defects-closed and rel-defects-closed (no severe bugs), risks-discharged (no open risks), rel-crs-merged (no Change Requests), rel-hotfix-merged (no hotfix), decisions-approved and adrs-approved (no Decisions or no ADRs), rel-e2e-met (a single-repo project has no split requirement), rel-sprints-closed (a Flow-mode Release has no child sprints, §6.5).
- Literal reading only: the execution-gate check population is "Active Execution Gates that gate the item". An item with no gate then reads indeterminate on every move the check guards.
- First release: "An empty regression suite blocks Go" (§8). Only fixed bugs set Regression automatically (§7.4). A project with no fixed bug has an empty suite unless someone flags cases by hand.
- Exits: AP-FORCE per Feature and Epic close, a Waiver per check per release, or a recorded omission. A recorded omission is per type and kind and needs AP-PROC (§9, C22), so it disables a check for good. All exits cost the operator approvals on every normal close.
- Fix: define each population as the items that must satisfy the check (for example "items in scope", then "0 of 14 have an open severe bug"). Keep indeterminate only for existence checks such as G-TRACE and acs-met.

**B-02 Release notes approval is circular.** Severity B, confidence H.
- §6.5: Ready = "every blocking release check passes". §6.6: rel-notes-approved fails when "a language is missing or not approved".
- §6.5: Go = "AP-GO: version confirmed, notes approved in both languages". D-81: notes "approved at Go".
- Effect: notes are approved only at Go, Go needs Ready, Ready needs approved notes. Exit: a Waiver per release, which then reports a D-81 check as "waived" forever (frozen at the tag).
- Fix: rel-notes-approved checks "drafted in both languages" at Ready. AP-GO approves them.

**M-06 Predecessors that never merge block claims forever.** Severity M, confidence H.
- §6.4.1: "An item is claimable only when every predecessor is merged into the integration branch." §5 allows predecessors of type Issue, Decision, Risk and Spike.
- A Decision, an Issue, a Risk or a research Spike with no code never merges. A Feature or Epic predecessor has no merge either.
- Exit: end the link, which defeats the dependency. Fix: "merged" for code items, "Closed as delivered" or "Approved" for the others. Define what a Feature-level link blocks.

**M-07 Flow mode cannot start Production Bugs.** Severity M, confidence M.
- §4.6 Triaged to Active: "A member of the Active sprint, or on a Hotfix or Patch stabilization list". Flow mode has no sprints. D-45: the fix "is scheduled into the current or a future sprint". §4.5 Bug New to Active also says "membership (§7.1)".
- The §4.3 story row limits its membership rule with "Sprint mode:". The §4.5 and §4.6 rows have no such qualifier.
- Imported projects start in Flow (D-73). Exit: the operator creates a Hotfix or Patch release for every Production Bug. Fix: in Flow mode, Triaged plus a claim is enough.

**M-08 The Verifier is the only path to a PR check and to Closed after a budget stop.** Severity M, confidence H.
- §4.3: "Resolved to Resolved (PR passed): VE". OP is not listed. D-105: the hook blocks the merge until "the Verifier has passed the PR".
- D-133 and §9.2: below the Verifier floor, "the brief asks the operator to verify by hand". No row lets the operator write the PR check.
- R14 says budget "cannot block" deterministic paths. The merge gate is LLM-gated in practice. Exit: raise the budget. Fix: add OP to the PR-check row.

**M-09 Nothing triggers the post-merge run.** Severity M, confidence M.
- §3.1: Closed needs "a passing CI run on the merge commit". The merge happens on the forge. D-17 triggers CI "by git hooks or by hand". Local hooks do not fire on a forge merge. §6.7 timer fetch only fetches.
- Effect: every item waits in Resolved until someone runs CI by hand. Fix: the server starts the pipeline when the mirror sees a new merge commit on a merge target.

**M-10 The away plan can collapse early.** Severity M, confidence M.
- §6.2.1: "A pre-sealed sprint whose members, capacity or Definition of Ready change before its start loses its pre-answer."
- Firm case: capacity edits are free after seal (§6.2), and a Planner estimate edit changes the Definition of Ready input (an Original Estimate). Either one voids a pre-sealed sprint, and its seal waits for the absent operator.
- Likely case: §6.3 lists a carry "into a sprint that is already sealed" in the close approval. D-120 proposes Carried by default. The carry lands at the end of sprint N, which is the start of N+1, so "before its start" is ambiguous.
- Fix: carries named by the away plan, and estimate or capacity edits, do not void the pre-answer.

**M-11 Claim state after Resolved is ambiguous.** Severity M, confidence M.
- §6.4.1: "A Resolved item parks its claim (Paused, owner kept) until the Verifier reports." §6.4.2: "A merge waits while the claim is Paused." R4 fencing accepts pushes only while the claim is Active.
- Read literally, a passed PR cannot merge and a PR with a conflict cannot be rebased. C63 lets the claimer return to Active only "until the Verifier's PR check passes".
- Scenario rows C2 and B4 support a fairer reading: the claim resumes after a pass. The model never says so. Fix: state that a PR pass returns the claim to Active, and that a Paused-for-membership claim is a different reason.

**M-12 A resumed claim can break one active claim per session.** Severity M, confidence M.
- A session parks story A at Resolved, then claims story B. The Verifier fails A, so A goes back to Active and its claim "resumes with one fresh lease" (§6.4.1).
- D-49: the server enforces "one active claim per agent session". The model does not say which claim wins. Fix: the resumed claim stays Paused until the owner calls resume.

**M-13 Fix Tasks under a following Bug cannot start.** Severity M, confidence M.
- §4.4 To Do to In Progress: "the same actor holds the claim on the parent". C52: a Bug that follows its story uses the story's claim, so the Bug has none.
- Effect: read literally, no fix Task can start, the Bug cannot resolve, and the story cannot resolve. Fix: "the claim that covers the parent".

**M-14 Project-scope Execution Gates freeze their own exits.** Severity M, confidence M.
- §3.22: "Scope Project gates every live item of the project". "An Active gate whose latest Outcome is not Go blocks one move of each gated item."
- A new gate has no outcome, so it blocks at once. A Done gate blocks entry to Resolved of Issues and Spikes that may be the work it waits on. Kill needs "a Change Request Removes the gated items", which is every item.
- Exit: the operator answers AP-GATE. Fix: Scope Project blocks backlog types only. A new gate starts at Hold with a reason, not "no outcome".

**m-06** A Change Request closes as Merged only when "every target was revised after the approval" (§4.18). A target that is never revised keeps it Approved, and rel-crs-merged blocks Go. Only an AP-FORCE revoke ends it. Confidence M.
**m-07** A Hypothesis Spike "closes when an Experiment or PoC that Derives From it is Closed" (§3.8), but no §4.7 row does that, and D-95 still asks for a derived Decision, story or Constraint. Confidence H.
**m-08** A Hotfix or Patch release has no child sprint, so in Sprint mode it never enters Active ("the first child sprint is sealed", §6.5). From-states of the release table are not given. Confidence M.
**m-09** D-76 fixes back-to-back dates. A sprint not sealed by its start date (operator away, no away plan) has no stated handling. Confidence M.

## 3. Unenforceable or unsatisfiable rules

**M-15 Git-side refusals the server cannot perform.** Severity M, confidence H.
- §6.4.2: "Every write, hook check, commit, push and merge names its claim id. It is accepted only while that claim is Active." "A non-Active claim allows ... one push to the rescue ref."
- §6.4.3: the hard block refuses "direct commits to the integration branch and main, and work outside the bound worktree". §6.5: "The tag is refused meanwhile."
- The server has a read-only mirror (D-56) and a read-only forge token (§6.7). It cannot refuse a push, a commit, a tag or a count of pushes. Only the local hook can, and only for tool calls on fail-closed hosts (D-29).
- Already conceded: §6.7 detects unverified merges and untracked commits. D-34 admits hook and agent share an OS user.
- Still stated as refusals with no detection path: commit and push fencing on non-Active claims, "one push" to the rescue ref, worktree confinement for shell commands. Fix: restate these as detect-and-flag, or add forge branch protection with a write-scoped token (an operator decision).

**M-16 Rule T trusts CI that runs on the agent's machine.** Severity M, confidence H.
- D-17: "The same pipeline runs on any dev machine." §7.3: "The claiming agent never writes a result."
- The model does not say where the CI token lives. If a pipeline on the consumer's machine writes results with a token that the agent's OS user can read, the D-34 argument applies to CI results too.
- Fix: only results from the home-server pipeline (or the Verifier) count for Closed. Dev-machine runs count for Resolved only, marked as such.

**M-17 Repos without CI cannot close a Task.** Severity M, confidence M.
- §7.3: "A consumer without CI attaches the command, output and commit as evidence. The Verifier re-runs it where a runner exists."
- Without a runner, no CI or Verifier result exists, so rule T never passes. The Verifier runs on the server, so a re-run means running repo code on the home server. A Windows-only repo cannot run on the Mac. Neither case is stated.
- Fix: name the runner per repo, and state the no-runner fallback (operator result, or a manual inspection result).

**m-13** §6.7: "A deleted pull request branch closes the pull request, and the Verifier moves the item back to Active." R4: "The branch always stays." The forge setting "delete head branch on merge" deletes every merged branch. The rule implies an open PR but names no "unmerged" condition. Confidence M.

**m-10** The agent hour is "active session time spent on the item, as the connector measures it" (§2.1, D-71). Parallel sub-agents, idle waits and two items in one session make it noise. C4 then uses estimates for velocity, so the measured hours drive capacity only. Confidence M.

## 4. Gaps for the first week

**M-19 Git-flow release finish and merge-backs have no owner.** Severity M, confidence H.
- R7: "Shared branches change only through an item's PR." The hard block refuses commits not on a bound branch. Shipped needs "the tag ... on main" (§6.5). rel-hotfix-merged blocks the next release until a merge-back lands.
- No item owns the release-to-main merge, the back-merge to develop, the hotfix merge-backs, or a version-bump or changelog commit on the release branch.
- Exit: the operator does them by hand and accepts the commits as chores (§6.7). Agents cannot do any of it. Fix: a release item (or the Release iteration itself) owns these PRs, with the same Verifier and merge-gate rules.

**M-20 No lightweight path for chores.** Severity M, confidence H.
- A dependency bump or a CI config change is a source edit, so the hard block needs an active item (D-57). The only fit is an Enabler story: a parent Feature, sprint membership with AP-SEAL under S1, a Task, a Test Case and a Pass.
- "Accepted chore" exists only after the fact, to unblock Go (§6.7). The model pushes agents to commit untracked. Fix: a Chore kind of Task or story with a standing parent per Area Path, exempt from seal approval, still under rule T.

**M-21 Gates and blocking rules have no stated scope or enforcement point.** Severity M, confidence H.
- §3.3: "Closed needs the Feature-scope blocking rules of §8". §8 names a scope for acs-met, slices-closed and wbs-done only.
- decisions-approved, adrs-approved and risks-discharged name no scope, so they read project-wide. Read that way, one Proposed Decision anywhere blocks every Feature and Epic close.
- The 8 G- gates have no move that they block. G-SET on a new project fails until every required type exists. The required types are not listed.
- Fix: a table of check by scope by blocking move.

**M-22 Approval volume, with no batch approval.** Severity M, confidence H.
- §9.1 binds each approval to one item's content hash. Only the close gate approves "the whole set" (D-120).
- A Feature of 10 stories needs 10 AP-REQ answers. Any edit of approved content, even a typo, needs a Change Request (D-124).
- §3.18 adds "at least one Decided By link", tagged [D-61] [call C1]. D-61 does not state it. Each change then needs a Decision item, and decisions-approved blocks while it stays Proposed, so in practice AP-DEC too. Bug Won't fix needs "an Approved Decision" outright (§4.5).
- D-83 lists "report snapshots" (AP-RPT). If the Scrum Master's daily standup report is a snapshot, the operator approves every day.
- Fix: a batch approval with one hash over a listed set. Scope AP-RPT to sprint and release reports. Drop the Decision leg from Change Requests (see section 5).

**M-23 Imported projects hit hard walls.** Severity M, confidence M.
- Production Bug "Required at New: Found In Release, deployed in the repo of its Area Path. Otherwise the server refuses it" (§3.7). An imported project has no deployed Release record, and a repo with no deploy reporting never gets one.
- In-flight branches do not follow `feature/<ID>-<slug>`, and "A renamed bound branch is refused" (§6.4.3). The model gives no way to bind an existing branch at import.
- An imported project has an empty regression suite (B-01). Fix: an import baseline release, and a bind-existing-branch move at claim.

**M-24 The first-week bootstrap path is not written down.** Severity M, confidence M.
- From an empty project to a first commit in Sprint mode needs: Epic, Feature, story, criterion, AP-REQ, a Release, a sprint, Planner estimates and capacity (no history for D-116), AP-SEAL, a claim, a branch, a worktree, a Task and a Test Case.
- Who creates a sprint, and what moves it into Planning, is not stated (§6.2). Fix: one worked bootstrap path, and a cold-start estimate rule.

**m-11** A Feature with an Execution Plan rule needs an "approved Execution Plan" (§3.3), but no AP code approves a plan (§4). SV auto-activates the Feature when a child goes Active, and the model does not say what happens when the plan is missing. Confidence H.
**m-12** A Severity 1 Production Bug "joins at once" (D-72), but Triaged needs Analyst triage and a Hotfix list needs the operator to schedule it (§4.6, §6.5). The urgent path still waits. Confidence M.

## 5. Over-engineering for v1

No cut below removes a Resolved to Closed verify step or the claimed versus verified split.

Group A: cuts that drop only a [call]. The operator can take these freely.

| # | Cut | Cost saved | Basis | Sev | Conf |
|---|---|---|---|---|---|
| A1 | Change Request needs no Decided By link. It carries its own rationale | 1 Decision item and, in practice, 1 AP-DEC per scope change | §3.18 [call C1]. D-61 does not state the link | M | H |
| A2 | Bug and Production Bug Won't fix by operator reason, no Approved Decision | 1 item and 1 approval per Won't fix | §4.5, §4.6 [call C1] | m | H |
| A3 | Drop rel-scope-in-tag and the bot allowlist | 1 blocking check, 1 per-repo list | §6.6 [call C69], §6.7 [call C70] | m | M |
| A4 | Approval request states cut from 6 to 3: Pending, Answered, Void. Keep the R6 record-and-re-ask with a diff | per-code covered-field lists in the template, 3 states, the Late revoke flow | §9.1 [call C72] | m | M |
| A5 | Execution Gate Scope Items only. Keep the D-63 kinds and outcomes | a project-wide blocking path (M-14) | §3.22 [call C16] | M | M |
| A6 | Drop the Hypothesis Spike auto-close. Keep the kind (D-61) | 1 rule with no transition row | §3.8 [call C11] | m | H |
| A7 | Test Suite states In Planning and In Progress become Active. Suites are derived anyway | 2 states, 3 transition rows | §4.10 [call C12] [call C13] | m | H |
| A8 | Defer as-of queries, Plan Revision stamps and the Introduced In and Retired In fields | a revision-replay engine, 2 system fields on every type, a project counter | §9 [call C74], §3.1 [call C1] | M | M |
| A9 | Stakeholder becomes a string list on the project. It stays project metadata (D-63) | 1 record kind with ids, a G-IDS reference check | §3.4 [call C53] | m | M |
| A10 | Drop Satisfies and fold Split From into Derives From | 2 link types and their endpoint rows | §5 [call C25] [call C29] | m | M |
| A11 | Flow metrics cut to cycle time, throughput and approval wait | 6 metrics and their views | §11 [call C47] | m | M |

Group B: cuts that reverse an operator row. The operator must reopen that row.

| # | Cut | Cost saved | Reverses | Sev | Conf |
|---|---|---|---|---|---|
| B1 | S1 only in v1. Defer S2 and S3 | 2 membership regimes, "under the seal level" branches in about 10 rows | D-72 | M | H |
| B2 | Defer Shared Steps and Shared Parameters | 2 types, 2 link types, 2 transition tables | D-84 | M | M |
| B3 | Away mode v1 = phone inbox plus one pre-sealed sprint | multi-sprint runway, auto-applied outcomes, pre-answer voiding (M-10) | D-131 | M | M |
| B4 | Feedback v1 = Outbound only, Proposed to Filed to Closed. Inbound waits for the product-side intake, which §10 already puts after v1 | Inbound direction, 3 states, maintainer-signal polling, silence notice | D-63, D-67 | m | M |
| B5 | AP-RPT only for sprint and release reports | a daily approval (M-22) | D-83 | M | H |
| B6 | rel-untracked and rel-hotfix-merged become advisories. Drop Untracked Change records and chore acceptance | 2 blocking checks, 1 record table, 1 screen, a Go blocker per stray commit | D-121 R7 | M | M |
| B7 | Lesson loses Promoted. A Skill is a Lesson kind approved on its own | 1 state, 1 approval per skill, the lessons-stranded advisory | D-83 | m | M |
| B8 | Defer project move (Moving, Moved, redirect). D-13 makes M2 home for every project | 2 project states, count checks, a redirect | D-121 R13 | m | M |

## 6. Calls that make operator-sized decisions

Counts from the parts: 83 call ids, 514 call tags, 667 decision tags. C1 has 193 tags. Appendix D: 168 rows, 48 settled by a call, 0 left open.
Q1 option (a) "confirm, with the calls as written" accepts all 83 at once. Ask Q1 per call group instead.

| Call | What it decides | Why it is the operator's | Sev | Conf |
|---|---|---|---|---|
| C1 | almost every state, field and transition, carried from files 06 and 09 | its content brings in Removed (M-03), the Decision leg on Change Requests and Won't fix (M-22), and Issue verification. Its sources were not read for this review | M | H |
| C4 | verified hours = baseline Original Estimate of Done members | velocity then measures estimates, not work. D-77 says "verified hours" without this meaning | M | H |
| C16 | Execution Gate scope, blocked moves, Redirect and Kill rules | a Project-scope gate can stop the whole project (M-14) | M | M |
| C22 | a recorded omission is a process change (AP-PROC) | with B-01 it turns empty checks into approvals | M | H |
| C28, C70 | the release check list, "Resolved counts as open", untracked-commit records | it sets what can stop a release | M | M |
| C67 | the close approval counts as AP-SEAL for the next sprint, and mode switches pause claims | it bundles two approvals the operator gave separately | m | M |
| C68 | Severity 3 and 4 items leave the release at Go | it changes scope at Go (M-05) | M | H |
| C72 | answers from a fenced session are valid, Late answers stay revocable | it widens approval trust beyond D-34 | m | M |
| C75 | server brakes pause agents and mark a window of verdicts "disputed" | an automatic action against verdicts | M | M |
| C78 | a secret scan refuses writes and masks prompts to cloud models | it can refuse an agent's work and changes what a cloud model sees | m | M |
| C44, C52 | a Task starts only under its parent's claim, a following Bug uses the story's claim | the claim model for Bugs (M-13) | m | M |
