# Workflows and link rules

Status: PROPOSAL

This file applies D-45 and D-46 to `06-work-item-model.md`, `07-backlog-iterations.md` and `08-boards-releases-teams-metrics.md`. Where they conflict with D-45, this file wins. It does not edit them. Section 5 lists each change they need.
Sections 1 to 3 use the recommended answers of section 4 as proposed defaults. Nothing here is decided until the operator answers section 4.

## Summary

1. Hierarchy: Epic > Feature > User Story > Task, and User Story > Bug > Task. A Spike sits under a Feature. Feature > Bug is removed (D-44).
2. A new custom type, Production Bug, records a bug found after a release is deployed. It has no parent. It links Found In to one User Story and names its Release.
3. A Bug never reopens a Closed User Story. The story, its closed sprint and that sprint's velocity do not change. The Bug becomes its own sprint member.
4. A Bug under a story that is still open in the current sprint follows its parent, as a Task does. It needs no seal approval and adds no points.
5. "Tested" means: a Ready Test Case of kind Test is linked by Tested By, and its latest verdict is Pass. CI or the Verifier writes that verdict against the latest commit.
6. A Task needs this proof to close. A Bug and a Production Bug need it to close, and each needs at least one fix Task, with all fix Tasks Closed.
7. A later Not-met verdict no longer moves a Closed story back to Active. The server opens a Bug under the story and marks the story "regressed".
8. A Release is now the 07 Release iteration, a parent of sprints. It holds one version, branch and tag per repo. It replaces the 08 release record (08 C1).
9. Release states: Planned, Active, Stabilizing, Ready, Go, Shipped (tagged), Deployed, Abandoned. A Production Bug can name a Release only once its repo is deployed.
10. A regression E2E run is a blocking release check (rel-regression-passed). A bug that the run finds is a normal Bug under the story it breaks.
11. A hotfix is a Release of kind Hotfix with no sprints. Its scope is the Production Bugs that the operator puts on it. The regression check applies to it too.
12. Section 2 gives a transition table and a state diagram for each of the 14 types. Production Bug is new. Task states get names. The other state sets stay as in 06.
13. Section 3 gives six end-to-end flows: intake, sprint, bug in a sprint, release, production bug, and change request.
14. Section 4 proposes the link rules in four areas and asks 12 operator questions. The questions test the points most likely to be wrong.
15. Section 5 lists 31 changes to 06, 07 and 08. No new approval transition is added. Approval 15 now also admits Production Bug work.

## 1. The rules applied

### 1.1 Hierarchy and placement
```text
Epic (phase)
└─ Feature (slice)
   ├─ User Story (Requirement or Enabler)
   │  ├─ Task
   │  └─ Bug ─── Task (fix)
   └─ Spike ─── Task (optional)
Production Bug ─── Task (fix)   no parent. Found In ─▶ one User Story. Found In Release ─▶ a Deployed Release
Off the backlog: Test Case, Issue, Decision, Risk, Constraint, Change Request, Lesson. Iterations: Release or Hotfix > Sprint
```

| Type | Backlog level | Parent | Sprint membership (07 §3) |
|---|---|---|---|
| Epic | Phases | none | not a member |
| Feature | Features | Epic, required at creation | not a member |
| User Story | Requirements | Feature, required before Active | member |
| Spike | Requirements | Feature, required before Active | member |
| Bug | Requirements | User Story, required at creation | follows the parent while the parent is open and a member of the Active or Review sprint. Otherwise its own member (1.2) |
| Production Bug | Requirements | none | always its own member |
| Task | Iteration (taskboard) | exactly one of User Story, Bug, Production Bug, Spike, required at creation | follows the parent |

- **Production Bug fields.** The Bug fields (Severity, Repro Steps, Activation Trigger, Story Points, Breaking Change, Release Note in English and Arabic), plus Found In Release (required), Priority (required at Triaged), Environment and Reported By. Disposition: Fixed, Won't fix, Duplicate, Cannot reproduce. Found In Version (08 §2.4) is derived, not stored.
- **Why no parent.** The story is Closed and shipped. A child would pull a shipped subtree back into readiness checks. A link keeps the trace and leaves history alone. Proposed default, see Q-B1.

### 1.2 A Bug under a User Story that is already Closed
Decision: the story stays Closed. The closed sprint stays as it is.

| Story state when the Bug is found | Story | Bug membership | Story Points |
|---|---|---|---|
| New, Approved or Deferred | No change | Follows the parent (on the backlog) | None of its own |
| Active, a member of the Active or Review sprint | Stays Active. It cannot be claimed while the Bug is open | Follows the parent | None. The story points cover it |
| Resolved (claimed) | The Verifier moves it back to Active. This counts as a verification failure (08 §4.2) | Follows the parent | None |
| Closed, in any earlier sprint or release | Stays Closed. It shows an "open defect" badge, or "regressed" when a verdict caused the Bug | Its own member: the current Active sprint under the seal level, or the product backlog by Priority and Severity | Its own, counted as rework when verified |

- **Which sprint.** The Planner proposes the current Active sprint or the next Planning. Under S1 a Severity 1 Bug joins the Active sprint at once as unplanned urgent, and the operator approves it afterwards (07 §5). The other severities follow the seal level.
- **Velocity.** 07 makes the baseline write-once (07 §2), a Closed sprint read-only (07 §4), and each outcome final (07 §6). The old sprint keeps its Done outcome and its velocity. The Bug's points count in the sprint where it is verified, as a "rework" part of velocity (change 26).
- **Why not reopen.** A reopen changes a verified state after the fact. It falsifies the old Done outcome and the claim-to-verify metrics, and it earns the story's points twice.
- **Exceptions.** A Closed Feature or Epic does not reopen either. rel-defects-closed and an advisory show the Bug. Only a forced transition (A9) reopens a Closed story. A changed requirement is a Change Request (flow 3f). Proposed default, see Q-B2 and Q-B3.

### 1.3 How "tested" is enforced (rule T)
An item passes rule T when:
1. At least one Ready Test Case of Case Kind Test Tests the item, and the latest verdict of each is Pass.
2. CI (method auto-test) or the Verifier wrote each verdict. The claimer and consumer agents never write verdicts (08 §3.2).
3. Each verdict's against-commit is the latest commit linked to the item or its Tasks, or a later commit on that branch. The connector reports ancestry.

| Type | Rule T is checked on | Additional rule |
|---|---|---|
| Task | In Progress to Closed | A Task with no code change (Activity Documentation or Research) uses Test Type inspection. The Verifier writes that verdict |
| Bug | Resolved to Closed (Fixed) | A reproducing Test Case Tests the Bug. Its Regression field is true by default. The parent story's live acceptance Test Cases still have a latest verdict of Met |
| Production Bug | Resolved to Closed (Fixed) | As Bug. The story is reached through Found In, not through a parent link |

- **No consumer CI.** The consumer agent attaches the test command, output and commit as evidence. The Verifier reads it, re-runs the tests when a runner exists (D-17), and writes the verdict.
- **Stale or later Fail verdicts.** A Pass older than the latest commit does not count. A later Fail moves a Closed Task back to In Progress while its parent is open. After the parent is Closed, it opens a Bug (1.2).
- **Task has no verified state.** Its parent is verified, and that needs every child Task Closed. So every verified story or bug rests on tested Tasks. Proposed default, see Q-A1 and Q-A2.

### 1.4 Release as an iteration (resolves 08 C1)
- A Release is the 07 Release iteration kind, the parent of sprints. In Sprint mode a sprint needs a parent Release before seal. Kinds: **Release** (child sprints) and **Hotfix** (no sprints).
- **Repo rows.** One row per Area Path in scope, with version, branch, base tag, tag, tag commit and deployed time. This keeps the 08 semver per repo (D-09). In Flow mode (07 §2, every imported project) a Release has no child sprints, and its scope comes from commits (08 §2.4).
- **Kept from 08:** semver proposal (08 §2.6), git flow events (08 §2.3), readiness checks with populations (08 §2.5), Go approval before the tag (A13), Shipped In rows, notes in English and Arabic (A14), and the hotfix merge-back advisory. **Scope:** The Done members of the child sprints, plus the stabilization list, cross-checked with the commits between the tags. A commit of an item that is not verified fails rel-scope-verified.
- **Stabilization list.** A Bug that the regression run finds enters the list. A Production Bug that the operator schedules on a Hotfix enters the list too. The 07 §5 hard block also admits a listed item and its Tasks, for commits on that Release's branch. If a sprint is Active, the item also joins it under the seal level. If no sprint is Active, the item has no sprint, and its points count as release rework.
- **Regression run.** It is a test run record, not a Test Plan (06 Q10 stays A). The suite is every Ready Test Case with Regression = true in the Area Paths in scope. The run's verdicts carry its run id. **New checks:** rel-regression-passed: population = the suite. It fails when a case has no Pass in the latest run on the release ref. An empty suite reads indeterminate and blocks Go (D-22). rel-sprints-closed: fails when a child sprint is not Closed. It applies only to a Release with child sprints.
- **Deployed.** The connector reports a deployment where the host can (O-05), or the operator records it in the web UI. A bug found between tag and deploy is a normal Bug. The operator deploys anyway, or abandons the version. A version number is never reused. A Production Bug needs only its own repo row to be deployed.
- **Brownfield (D-41).** At adoption the Analyst creates one Release per repo in state Deployed, flagged baseline, with the current production tag or "unversioned". A production bug in code that has no story first gets an inferred User Story[Requirement] (Source Kind = Code). That story stays New until the operator approves it (A1).
- **Unattended loop (D-41).** An item that waits for an approval is parked with a pending marker, and the loop takes the next ready item. The loop stops only when no work is ready. Severity 1 work never waits (07 §5).

| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | Planned | PL, OP | dates, goal, kind | no |
| Planned | Active | SV | the first child sprint is sealed. Flow mode: the start date | G-seal |
| Active | Stabilizing | SV | the connector reports `release/X.Y.Z` for a repo in scope. A Hotfix is created here from `hotfix/X.Y.Z` | no |
| Stabilizing | Ready | SV | every blocking check passes, including rel-regression-passed and rel-sprints-closed | no |
| Ready | Stabilizing | SV | a check fails again (a new Bug or a new commit) | no |
| Ready | Go | MA | version bump confirmed, notes approved in both languages | A13, A14 |
| Go | Shipped | SV | the connector reports tag `vX.Y.Z` on main for every repo row. Shipped In rows written | no |
| Shipped | Deployed | CA (connector report), OP | a deployment is reported for every repo row | no |
| Planned, Active, Stabilizing, Ready, Go, Shipped | Abandoned | OP | branch deleted without a tag, or cancel. Open sprints follow 07 cancel | G-cancel |
```mermaid
stateDiagram-v2
    [*] --> Planned
    [*] --> Stabilizing : hotfix branch
    Planned --> Active : first sprint sealed
    Active --> Stabilizing : release branch
    Stabilizing --> Ready : checks pass
    Ready --> Stabilizing : check fails
    Ready --> Go : A13 and A14
    Go --> Shipped : tag on main
    Shipped --> Deployed : deployment reported
    Planned --> Abandoned
    Active --> Abandoned
    Stabilizing --> Abandoned
    Ready --> Abandoned
    Go --> Abandoned
    Shipped --> Abandoned : never deployed
```

## 2. State workflows

- **Who.** CA = consumer agent (the claimer if it claimed). MA = main agent. AN = Analyst. PL = Planner. VE = Verifier. CU = Curator. OP = operator. SV = server rule. CI = the pipeline, as verdict writer.
- **Approval IDs from 06 §3.8.** A1 Requirement story Approved. A2 Test Case Ready (batched with A1). A3 Decision Approved. A4 Constraint Approved. A5 Change Request Approved. A6 Risk State Accepted. A7 Lesson into or out of Approved or Promoted. A8 Epic Closed (go/no-go). A9 any forced transition. A10 project Go/No-Go. A11 process change. A12 standup report Approved. From 08 §6: A13 Release Go. A14 release notes Approved. A15 work other than bug fixes on a release or hotfix branch. A16 cost budget raised.
- **07 iteration gates:** G-seal, G-close, G-cancel, G-dates, G-mode. "no" = no operator proof. "dialog" = the operator's reject answer in the same approval dialog. A move that a table does not list needs A9. Every move uses the D-31 revision check and is journaled.
- [C] = claimed state, [V] = verified state. Only VE or OP sets [V], never the claimer (08 Q3 A). State sets stay as in 06, except the new Production Bug and the Task state names that 06 left unread.

### 2.1 Epic
| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | New | AN, PL | Objective | no |
| New | Approved | PL | Exit Criteria, at least one child Feature | no |
| Approved | Active | SV | the first child Feature becomes Active | no |
| Active | Resolved [C] | MA | every child Feature Closed or Removed | no |
| Resolved | Closed [V] | VE | Epic-scope blocking rules pass (06 §3.8), Gate Outcome = Go | A8 |
| Resolved | Active | VE | a rule fails, or Gate Outcome is Hold or Redirect | no |
| New, Approved, Active | Removed | PL | Disposition. With an Approved descendant: a Change Request Removes it | A5 if needed |
```mermaid
stateDiagram-v2
    New --> Approved
    Approved --> Active
    Active --> Resolved : claimed
    Resolved --> Closed : verified with A8
    Resolved --> Active : rule fails
    New --> Removed
    Approved --> Removed
    Active --> Removed
```
### 2.2 Feature
| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | New | PL | parent Epic, Objective | no |
| New | Approved | PL | at least one child story or Spike | no |
| Approved | Active | PL, SV | an approved Execution Plan when execution-plan-approved is on. SV moves it when a child becomes Active | no |
| Active | Resolved [C] | MA | every child story and Spike Closed or Removed | no |
| Resolved | Closed [V] | VE | Feature-scope blocking rules pass (06 §3.8, with changes 10 and 11) | no |
| Resolved | Active | VE | a rule fails | no |
| New, Approved, Active | Removed | PL | Disposition. With an Approved descendant: a Change Request Removes it | A5 if needed |
```mermaid
stateDiagram-v2
    New --> Approved
    Approved --> Active
    Active --> Resolved : claimed
    Resolved --> Closed : verified
    Resolved --> Active : rule fails
    New --> Removed
    Approved --> Removed
    Active --> Removed
```
### 2.3 User Story
| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | New | AN (Requirement), PL (Enabler) | parent Feature. Requirement: Source Kind and Source Span | no |
| New | Approved | MA | Requirement: at least one acceptance Test Case, moved to Ready in the same approval. Enabler: PL, no approval | A1 + A2 |
| New, Approved | Deferred | PL | Activation Trigger | no |
| Deferred | New or Approved | PL | trigger met. Approved only if the approval still binds the current revision | no |
| Approved | Active | CA | claim rules (08 §3.3). Sprint mode: a member of the Active or Review sprint | seal level if unplanned |
| Active | Resolved [C] | CA | every child Task Closed. Every child Bug Closed, or Deferred with Severity 3 or 4. An evidence link | no |
| Resolved | Active | VE | verification fails, or a child Bug is opened | no |
| Resolved | Closed [V] | VE, OP | not the claimer. Every live acceptance Test Case has a latest verdict of Met. None live = indeterminate | A9 if indeterminate |
| Closed | Active | OP | forced reopen only. A Not-met verdict opens a Bug instead (1.2) | A9 |
| New, Approved, Deferred, Active | Removed | PL | Disposition. A sealed member needs a Change Request Removes (07 §6 Cut) | A5 if sealed |
```mermaid
stateDiagram-v2
    New --> Approved : A1 and A2
    New --> Deferred
    Approved --> Deferred
    Deferred --> New
    Deferred --> Approved
    Approved --> Active : claim
    Active --> Resolved : claimed
    Resolved --> Active : rejected or child Bug
    Resolved --> Closed : verified
    Closed --> Active : forced A9 only
    New --> Removed
    Approved --> Removed
    Deferred --> Removed
    Active --> Removed
```
### 2.4 Task
States (named here, unread in 06): To Do, In Progress, Closed, Removed. Claimed: Closed, after rule T. Verified: none. The parent is verified.

| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | To Do | CA, PL | exactly one parent: User Story, Bug, Production Bug or Spike | no |
| To Do | In Progress | CA | the same actor holds the claim on the parent | no |
| In Progress | To Do | CA | claim released | no |
| In Progress | Closed [C] | CA | rule T (1.3). A commit or PR link, or Test Type inspection | no |
| Closed | In Progress | SV | a later Fail or stale verdict while the parent is not Closed | no |
| To Do, In Progress | Removed | CA, PL | reason. The last fix Task of an open Bug cannot be removed | no |
```mermaid
stateDiagram-v2
    ToDo --> InProgress : start
    InProgress --> ToDo : release claim
    InProgress --> Closed : claimed, rule T passes
    Closed --> InProgress : later Fail verdict
    ToDo --> Removed
    InProgress --> Removed
```
### 2.5 Bug
| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | New | CA, VE, PL, SV | parent User Story, Severity, Repro Steps. From a regression run or a Not-met verdict: Found In the failing Test Case | no |
| New | Active | CA | membership (1.2): follows the parent, its own member, or on a stabilization list | seal level if its own member |
| New | Deferred | PL | Activation Trigger. Severity 3 or 4 only | no |
| Deferred | New | PL | trigger met | no |
| Active | Resolved [C] | CA | at least one fix Task, all Closed. A reproducing Test Case Tests the Bug | no |
| Resolved | Active | VE | verification fails | no |
| Resolved | Closed [V] Fixed | VE, OP | not the fixer. Rule T. The parent story's live acceptance cases are still Met | no |
| New, Deferred, Active | Closed Won't fix | PL | Decided By an Approved Decision. Cut from a sealed sprint also needs a Change Request Removes | A3 on the Decision |
| New | Closed Duplicate | PL, VE | Duplicate Of a Bug | no |
```mermaid
stateDiagram-v2
    New --> Active : claim
    New --> Deferred
    Deferred --> New : trigger met
    Active --> Resolved : claimed, fix Tasks closed
    Resolved --> Active : rejected
    Resolved --> Closed : verified, Fixed
    New --> Closed : Duplicate or Won't fix
    Deferred --> Closed : Won't fix
    Active --> Closed : Won't fix
```
### 2.6 Production Bug (new custom type)
States: New, Triaged (custom, Proposed category), Deferred, Active, Resolved, Closed. Claimed: Resolved. Verified: Closed.

| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | New | OP, CA, AN | Found In Release is deployed in the repo of the story's Area Path, otherwise refused ("open a Bug"). Repro Steps, Severity | no |
| New | Triaged | AN | Found In exactly one User Story. Reproduction confirmed. Priority | no |
| New | Closed Cannot reproduce | AN, VE | Resolution text | no |
| Triaged | Active | CA | a member of the Active sprint, or on a Hotfix stabilization list. Severity 1 joins at once under S1 | seal level |
| Triaged | Deferred | PL | Activation Trigger. Severity 3 or 4 only | no |
| Deferred | Triaged | PL | trigger met | no |
| Active | Resolved [C] | CA | at least one fix Task, all Closed. A reproducing Test Case Tests it | no |
| Resolved | Active | VE | verification fails | no |
| Resolved | Closed [V] Fixed | VE, OP | not the fixer. Rule T. The Found In story's live acceptance cases are Met | no |
| New, Triaged, Deferred | Closed Won't fix | PL | Decided By an Approved Decision | A3 on the Decision |
| New, Triaged | Closed Duplicate | PL, VE | Duplicate Of a Production Bug | no |
```mermaid
stateDiagram-v2
    New --> Triaged : story and release linked
    New --> Closed : Cannot reproduce, Duplicate or Won't fix
    Triaged --> Active : scheduled and claimed
    Triaged --> Deferred
    Deferred --> Triaged : trigger met
    Active --> Resolved : claimed, fix Tasks closed
    Resolved --> Active : rejected
    Resolved --> Closed : verified, Fixed
    Triaged --> Closed : Won't fix or Duplicate
    Deferred --> Closed : Won't fix
```
### 2.7 Spike
| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | New | AN, PL | parent Feature, Spike Kind | no |
| New | Active | CA, AN | claim rules. Experiment and PoC: Metric and Threshold. Threshold becomes read-only | seal level if unplanned |
| Active | Resolved [C] | claimer | Outcome not Pending, Findings set, child Tasks Closed | no |
| Resolved | Active | VE | findings rejected | no |
| Resolved | Closed [V] | VE, OP | not the claimer. A follow-up Derives From it (Q-D1) | no |
| New, Active | Closed Abandoned | PL | reason. A sealed member follows the seal level | seal level |
```mermaid
stateDiagram-v2
    New --> Active : claim
    Active --> Resolved : claimed, findings recorded
    Resolved --> Active : rejected
    Resolved --> Closed : verified
    New --> Closed : Abandoned
    Active --> Closed : Abandoned
```
### 2.8 Test Case
No claimed or verified state. Verdicts are append-only records. Only CI, VE and OP write them.

| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | Design | AN (Acceptance), CA, VE (Test) | Case Kind, Statement, a Tests link | no |
| Design | Ready | MA | Acceptance Criterion: in the same approval as its story | A2 |
| Design | Ready | CA, VE | Test: Steps and Test Type set | no |
| Ready | Closed Superseded | AN, VE | a successor Supersedes it. On a sealed member: seal level scope change | seal level |
| Ready | Closed Retired | PL | every tested item is Closed or Removed, or a reason | no |
| Design | Closed Void | the author | none | no |
```mermaid
stateDiagram-v2
    Design --> Ready : A2 or Test kind
    Ready --> Closed : Superseded or Retired
    Design --> Closed : Void
```
### 2.9 Issue
| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | New | AN, PL, CA | Issue Kind. Question and Assumption: Source Kind and Source Span | no |
| New | Active | AN, PL | Question: Assigned To and Due Date | no |
| Active | Resolved [C] | the assignee (AN, OP or CA) | Resolution, or a Decided By link | no |
| Resolved | Active | VE | resolution rejected | no |
| Resolved | Closed [V] | VE, OP | not the resolver. Invalidated Assumption: a link to a new Risk or Issue | no |
| New, Active | Closed Withdrawn | PL, OP | reason | no |
```mermaid
stateDiagram-v2
    New --> Active
    Active --> Resolved : claimed, answered
    Resolved --> Active : rejected
    Resolved --> Closed : verified
    New --> Closed : Withdrawn
    Active --> Closed : Withdrawn
```
### 2.10 Decision
No claimed or verified state. Approved and Implemented bind execution.

| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | Draft or Proposed | AN, PL, MA | Tier = Decision cannot be Draft | no |
| Draft | Proposed | AN, PL | ADR: Context, Consequences, Confirmation | no |
| Proposed | Approved | MA | ADR content becomes read-only | A3 |
| Proposed | Deferred | PL, OP | reason | no |
| Deferred | Proposed | PL | none | no |
| Proposed | Closed Rejected | OP | none | dialog |
| Approved | Implemented | VE | every item that Implements it is Closed, or the Confirmation check passes | no |
| Approved, Implemented | Closed Superseded | SV | a same-tier successor is Approved and Supersedes it | no |
| Approved, Implemented | Closed Obsolete | OP | reason | A9 |
```mermaid
stateDiagram-v2
    [*] --> Draft : ADR tier
    [*] --> Proposed : Decision tier
    Draft --> Proposed
    Proposed --> Approved : A3
    Proposed --> Deferred
    Deferred --> Proposed
    Proposed --> Closed : Rejected
    Approved --> Implemented
    Approved --> Closed : Superseded or Obsolete
    Implemented --> Closed : Superseded or Obsolete
```
### 2.11 Risk
State is New, Active or Closed. Risk State is a second axis inside Active.

| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | New | AN, PL, CA | Probability, Impact | no |
| New | Active | PL | Response Strategy. Risk State = Open | no |
| Risk State Open | Mitigated | VE | a Mitigates link from a Closed work item or an Approved Decision | no |
| Risk State Open | Materialized | AN, VE | a Related link to a Bug, Production Bug or Issue | no |
| Risk State Open or Materialized | Accepted | MA | none | A6 |
| Risk State any | Retired | PL | the cause is gone, reason | no |
| Active | Closed | VE | Risk State Mitigated, Accepted or Retired. Or a Discharged By Test Case with a latest Pass or Met | no |
| New | Closed Rejected | PL, OP | Disposition | no |
```mermaid
stateDiagram-v2
    New --> Active
    New --> Closed : Rejected
    state Active {
        [*] --> Open
        Open --> Mitigated
        Open --> Materialized
        Open --> Accepted : A6
        Materialized --> Accepted : A6
        Open --> Retired
        Materialized --> Retired
    }
    Active --> Closed : Mitigated, Accepted, Retired or discharged
```
### 2.12 Constraint
| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | New | AN | Constraint Kind. Non-functional: Source Kind and Source Span | no |
| New | Approved | MA | Non-functional and Success Metric: Measure and Target | A4 |
| New | Closed Rejected | OP | none | dialog |
| Approved | Closed Superseded | SV | a successor is Approved and Supersedes it | no |
| Approved | Closed Obsolete or Void | SV | an Approved Change Request Removes it, at Merged | A5 |
```mermaid
stateDiagram-v2
    New --> Approved : A4
    New --> Closed : Rejected
    Approved --> Closed : Superseded or removed by a Change Request
```
### 2.13 Change Request
| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | Proposed | PL, AN, MA, CA | Scope Change: a Decided By link and at least one Adds, Modifies, Removes or Amends link. Waiver: Rule, Justification, Expires | no |
| Proposed | Approved | MA | none | A5 |
| Proposed | Closed Rejected | OP | none | dialog |
| Approved | Closed Merged | SV | Scope Change: every target was revised after the approval. Plan Revision + 1 | no |
| Approved | Closed Expired | SV | a Waiver reaches Expires | no |
| Approved | Closed Revoked | OP | reason | A9 |
```mermaid
stateDiagram-v2
    Proposed --> Approved : A5
    Proposed --> Closed : Rejected
    Approved --> Closed : Merged, Expired or Revoked
```
### 2.14 Lesson
| From | To | Who | Server rule or gate | Approval |
|---|---|---|---|---|
| (create) | Proposed | CU, CA, VE | Statement. A Learned From link or a Source Event | no |
| Proposed | Approved | MA | content becomes read-only | A7 |
| Approved | Promoted | MA | a Skill-kind Lesson Derives From it. The Skill is born Approved in the same approval | A7 |
| Approved, Promoted | Closed Superseded or Obsolete | MA | reason | A7 |
| Proposed | Closed Rejected | OP | none | dialog |
```mermaid
stateDiagram-v2
    Proposed --> Approved : A7
    Approved --> Promoted : A7
    Approved --> Closed : A7
    Promoted --> Closed : A7
    Proposed --> Closed : Rejected
```

## 3. End-to-end flows

### 3a. Intake: a request or brief becomes backlog items
```mermaid
sequenceDiagram
    participant OP as Operator
    participant MA as Main agent
    participant AN as Analyst
    participant PL as Planner
    participant SV as Server
    OP->>MA: brief, through a consumer agent or the web UI
    MA->>AN: extract
    AN-->>OP: one Issue Question per gap
    OP-->>AN: answers, stored as Resolutions
    AN->>SV: Requirement stories, acceptance cases, Constraints, Decisions, Risks
    PL->>SV: slice into Epics and Features, rank
    OP-->>SV: one batch of A1 with A2, A3, A4
```
1. The main agent opens an A2A task (D-37). The Analyst opens an Issue[Question] per gap and never invents a requirement. Answered text gets Source Kind = Clarification.
2. The Analyst drafts stories with acceptance cases, Constraints, Decisions and Risks. The Planner slices them into Epics and Features.
3. The operator approves in one batch (A1 with A2, A3, A4). The Planner then registers Risks and approves Epics and Features.

### 3b. Sprint: plan, seal, build, claim, verify, review, close
```mermaid
flowchart TD
    P["Planning: members by DoR, capacity, parent Release"] --> S{"G-seal"}
    S -->|approved| A["Active: baseline frozen"]
    A --> C["Consumer agent claims a story, opens Tasks"]
    C --> T["CI or Verifier writes Pass, Task Closed under rule T"]
    T --> R["Story Resolved, claimed"]
    R --> V{"Verifier: cases Met, children Closed"}
    V -->|fail| C
    V -->|pass| D["Story Closed, outcome Done"]
    A --> E["End date: server moves the sprint to Review"]
    E --> RV["Verifier proposes one outcome per member"]
    RV --> CL{"G-close"}
    CL --> X["Closed: report, Curator drafts Lessons"]
```
1. The Planner proposes members within capacity (08 §3.4) and the DoR. The operator seals (G-seal).
2. A consumer agent claims a member and opens Tasks. Each Task closes under rule T. The agent claims the story, and the Verifier closes it or sends it back.
3. At the end date the sprint enters Review. Late work continues. The operator closes it (G-close) after every member has an outcome.

### 3c. Bug during a sprint
```mermaid
sequenceDiagram
    participant CA as Consumer agent
    participant SV as Server
    participant CI as CI or Verifier
    participant VE as Verifier
    CA->>SV: create Bug as child of the broken story
    SV->>SV: apply the 1.2 membership and story rules
    CA->>SV: reproducing Test Case that Tests the Bug
    CA->>SV: fix Task under the Bug, commits linked to it
    CI->>SV: verdict Pass at the new commit
    CA->>SV: fix Task Closed, then Bug Resolved
    VE->>SV: Bug Closed as Fixed, story cases still Met
```
1. A consumer agent or the Verifier finds a failure. A Bug opens under the story it breaks, and 1.2 decides its membership.
2. The agent adds a reproducing Test Case[Test] and a fix Task under the Bug. Commits link to the Task.
3. A Pass at the new commit closes the Task under rule T. The agent claims the Bug, and the Verifier closes the Bug as Fixed after it checks that the story's acceptance cases are still Met.

### 3d. Release: group of sprints, regression E2E, Go, tag, deploy, notes
```mermaid
flowchart TD
    PL["Release Planned, sprints grouped"] --> AC["Active: child sprints run"]
    AC --> BR["Release branch reported: Stabilizing"]
    BR --> RR["Regression E2E run on the release ref"]
    RR --> Q{"Every case Pass?"}
    Q -->|no| BG["Normal Bug under the broken story, on the stabilization list"]
    BG --> FX["Fix as in flow 3c"]
    FX --> RR
    Q -->|yes| CK{"All readiness checks pass?"}
    CK -->|no| BR
    CK -->|yes| RD["Ready: semver proposed, notes drafted"]
    RD --> GO{"A14 notes, A13 Go"}
    GO --> TG["Tag per repo: Shipped, Shipped In rows"]
    TG --> DP["Deployment reported: Deployed"]
```
1. The Planner groups sprints under a Release. The first seal makes it Active. A release branch per repo makes it Stabilizing. CI or the Verifier runs the regression suite. Each failure becomes a normal Bug under the story that the failing case Tests. If the case Tests no story, the Planner picks one or asks the operator.
2. Fixes follow flow 3c on the release branch. The run repeats until every case and check passes. The server proposes the version. The Curator drafts the notes, and a model drafts the Arabic text. The operator approves the notes (A14) and Go (A13).
3. The tag makes the Release Shipped. A deployment report makes it Deployed. The 08 merge-back advisory stays open until develop has any hotfix.

### 3e. Production bug after deployment
```mermaid
sequenceDiagram
    participant OP as Operator
    participant AN as Analyst
    participant PL as Planner
    participant SV as Server
    participant VE as Verifier
    OP->>SV: report, or a consumer agent reports from logs
    SV->>SV: refuse unless the Release is deployed in that repo
    AN->>SV: reproduce, Found In story, Severity, Priority, Triaged
    PL->>SV: schedule by priority
    OP-->>SV: approve the urgent add afterwards, or open a Hotfix
    VE->>SV: rule T passes, Closed as Fixed
    SV->>SV: Shipped In row when the Hotfix or next Release ships
```
1. The operator or a consumer agent reports the bug. Without a Deployed Release it must be a normal Bug. The Analyst reproduces it, links Found In to one User Story, and sets Severity and Priority (Triaged).
2. The Planner schedules it by priority: Severity 1 at once under S1 (07 §5), others into the current sprint under the seal level or the next Planning. For an urgent fix the operator opens a Hotfix, and the bug goes on its stabilization list.
3. The fix follows flow 3c. It ships in the Hotfix, after its regression run and Go, or in the next Release. Shipping is not a state: Shipped In rows record it, and an advisory lists Fixed Production Bugs not yet shipped.

### 3f. Change request: scope change and waiver
```mermaid
flowchart TD
    N["Plan must change, or a rule cannot pass"] --> K{"Change Kind"}
    K -->|Scope Change| SC["Targets and Decided By"]
    K -->|Waiver| WV["Rule, Justification, Expires, targets or Release"]
    SC --> AP{"A5"}
    WV --> AP
    AP -->|rejected| RJ["Closed Rejected"]
    AP -->|approved| AA["Approved"]
    AA --> TG["Targets revised"]
    TG --> MG["Closed Merged, Plan Revision + 1"]
    AA --> WR["Rule reads waived"]
    WR --> EX["Closed Expired, or revoked by the operator"]
```
1. The Planner drafts a Scope Change with its target links and the Decision behind it. A Cut needs one in every seal level, and S3 needs one for every sealed change.
2. A Waiver names the Rule, its targets or Release, a justification and an expiry date. The operator approves or rejects either kind (A5).
3. A Scope Change lets its targets change only while Approved. The server closes it as Merged and increments Plan Revision. A Waiver closes at Expires, or earlier when revoked.

## 4. Link rules by area (for operator review, D-46)

### 4A. Test Case links
| Link | From | To | Required | Cardinality | When required |
|---|---|---|---|---|---|
| Tests | Test Case[Acceptance] | User Story[Requirement] | yes | a case: exactly 1 target. A story: 1 or more live cases | at case creation, and at A1 for the story |
| Tests | Test Case[Acceptance] | Constraint, Feature | optional | exactly 1 target | none |
| Tests | Test Case[Test] | Task | yes | a Task: 1 or more. A case: 1 or more Tasks | Task to Closed (rule T) |
| Tests | Test Case[Test] | Bug, Production Bug | yes | 1 or more reproducing cases | Active to Resolved |
| Tests | Test Case[Test] | Test Case[Acceptance] | optional | many to many | an automated check of a criterion |
| Tests | Test Case[Test] | User Story, Constraint, Decision, Risk, Issue[Assumption], Spike | optional | many to many | G-TRACE for MVP requirements (06 §3.8) |
| Found In | Bug | Test Case | required for some | exactly 1 | a Bug from a regression run or a Not-met verdict |
| Discharges | Test Case | Risk, Issue, Spike | optional | many to many | risks-discharged for open Risks |
| Supersedes | Test Case | Test Case of the same kind | required on supersede | one successor | a Ready case changes |
| Regression (field) | Test Case[Test] | the regression suite | default true for a reproducing case | none | none |

**Q-A1.** How is "tested" proven for a Task, a Bug and a Production Bug?
- A. **(Recommended)** A Tested By link from a Ready Test Case[Test] with a latest Pass verdict by CI or the Verifier, at or after the latest commit.
- B. A verdict record attached directly to the item, with evidence, and no Test Case.
- C. The consumer agent attaches test output. The Verifier checks it only when it verifies the parent.

**Q-A2.** Does every Task need its own Tested By link?
- A. **(Recommended)** Yes, at least one. One Test Case may test several Tasks. Documentation and research Tasks use an inspection case.
- B. No. A Task is tested through its parent's acceptance Test Cases.
- C. Only Tasks that change code. Other activities are exempt.

**Q-A3.** Does a Bug's reproducing test join the regression suite?
- A. **(Recommended)** Yes, always. The Verifier can opt it out with a reason.
- B. Only for Severity 1 and 2 bugs.

### 4B. Task, Story, Feature, Bug and Production Bug parent rules
| Link | From (parent) | To (child) | Required | Cardinality | When required |
|---|---|---|---|---|---|
| Child | Epic | Feature | yes | a Feature: exactly 1 parent | at creation |
| Child | Feature | User Story, Spike | yes | exactly 1 parent | before Active |
| Child | User Story | Task | optional | many Tasks | none |
| Child | User Story | Bug | yes | a Bug: exactly 1 parent | at creation |
| Child | Bug, Production Bug | Task | yes | 1 or more fix Tasks | before Resolved |
| Child | Spike | Task | optional | many Tasks | none |
| Child | Feature | Bug | removed | none | D-44 |
| Found In | Production Bug | User Story | yes | exactly 1 | at Triaged |
| Related | Production Bug | User Story | optional | 0 or more | other stories it affects |
| Found In Release (field) | Production Bug | a Release deployed in the story's repo | yes | exactly 1 | at creation |
| Duplicate Of | Bug, Production Bug | the same type | required for Duplicate | exactly 1 | Closed as Duplicate |

**Q-B1.** Where does a Production Bug sit?
- A. **(Recommended)** On the requirement backlog with no parent. Found In links exactly one User Story. Found In Release names the Deployed Release.
- B. As a child of the User Story, like a Bug.
- C. As a child of the story's Feature, with a Found In link to the story.

**Q-B2.** A Bug is found under a story that is already Closed. What happens?
- A. **(Recommended)** The story stays Closed. The Bug is its own member in the current sprint (seal level) or on the backlog. Its points count as rework.
- B. The story reopens to Active and joins the current sprint (07 §8 #7 as written).
- C. A new User Story opens for the fix, and the Bug becomes its child.

**Q-B3.** A Bug is found under a story that is open in the Active sprint. Does it need a seal approval?
- A. **(Recommended)** No. It follows its parent like a Task and has no points of its own.
- B. Yes. It is an unplanned member under the seal level, with its own points.

### 4C. Decision, Risk and Issue
| Link | From | To | Required | Cardinality | When required |
|---|---|---|---|---|---|
| Decided By | Bug, Production Bug | Decision (Approved) | yes | exactly 1 | Closed as Won't fix |
| Decided By | Change Request[Scope Change] | Decision | yes | 1 or more | at creation |
| Decided By | Issue | Decision | optional | 0 or 1 | Resolved by a decision, not by Resolution text |
| Implements, Derives From or Decided By | live MVP User Story[Requirement] | Decision | yes, any one | 1 or more | G-TRACE (06 §3.8) |
| Derives From | Decision[ADR] | Decision[Decision] | yes | exactly 1 | a promotion |
| Derives From | Decision | Spike | optional | 0 or more | a decision based on spike findings |
| Supersedes | Decision | Decision of the same tier | yes | one successor | Closed as Superseded |
| Mitigates | Work, Decision, Test Case, Constraint | Risk | yes | 1 or more | Risk State Mitigated |
| Discharges | Test Case | Risk | yes | 1 or more | risks-discharged, for an Open or Materialized Risk |
| Related | Risk | Bug, Production Bug, Issue | yes | 1 or more | Risk State Materialized |
| Successor | Issue[Impediment or Dependency] | Work | yes | 1 or more | while the Issue is Active |
| Related | Issue[Assumption] | Risk or Issue | yes | 1 or more | Closed as Invalidated |

**Q-C1.** Must every live MVP Requirement story link to a Decision (the G-TRACE decision leg)?
- A. **(Recommended)** Yes, as 06 §3.8 says. Implements, Derives From or Decided By all count.
- B. Only at Feature level. A story inherits its Feature's decision.

**Q-C2.** How does a materialized Risk point at what happened?
- A. **(Recommended)** A Related link to the Bug, Production Bug or Issue, plus Risk State = Materialized (06 as written).
- B. A new link type, Materialized As.
- C. As A. In addition, every Severity 1 or 2 Production Bug must open or link a Risk.

**Q-C3.** How is an Issue[Question] resolved?
- A. **(Recommended)** Resolution text. A Decided By link is needed only when the answer changes scope or design.
- B. Always through a Decision.

### 4D. Change Request, Lesson and Spike
| Link | From | To | Required | Cardinality | When required |
|---|---|---|---|---|---|
| Adds, Modifies, Removes | Change Request[Scope Change] | Work, Constraint, Test Case, Risk, Issue | yes | 1 or more targets in total (Amends counts) | at creation |
| Removes | Change Request[Scope Change] | a sprint member | yes | 1 per Cut | a Cut (07 §6), in every seal level |
| Adds, Modifies | Change Request[Scope Change] | a sprint member | yes under S3 | 1 per change | a change to a sealed sprint under S3 |
| Amends | Change Request[Scope Change] | Decision[Decision] | optional | 0 or more | an Approved Decision-tier item changes |
| Waives | Change Request[Waiver] | any item | optional | 0 or more | no link = the whole Rule |
| Applies To Release (field) | Change Request[Waiver] | Release | yes for release rules | exactly 1 | Rule is a rel- check |
| Learned From | Lesson[Improve or Sustain] | Bug, Production Bug, Decision, Risk, Feature, User Story, Task, Spike | yes, or a Source Event | 1 or more | at creation |
| Derives From | Lesson[Skill] | Lesson | yes | 1 or more | Promoted |
| Derives From | Spike | Spike | optional | exactly 1 | an experiment of a hypothesis Spike |
| Derives From | Decision, User Story, Constraint | Spike | yes, any one | 1 or more | Spike to Closed (Q-D1) |

**Q-D1.** Must a finished Spike feed into something?
- A. **(Recommended)** Yes. A Decision, User Story or Constraint must Derive From it before it closes as Completed.
- B. Advisory only: "spike without follow-up".
- C. No rule.

**Q-D2.** Can the regression run or another release check be waived?
- A. **(Recommended)** Yes, through a Change Request[Waiver] with Applies To Release and approval A5.
- B. No. Release checks can never be waived.

**Q-D3.** Must each Lesson link to its source?
- A. **(Recommended)** An Improve or Sustain Lesson needs a Learned From link or a Source Event.
- B. A Learned From link is always required.

## 5. Changes to 06, 07 and 08

| # | File | Section | Old | New | Reason |
|---|---|---|---|---|---|
| 1 | 06 | Summary 3, §3.2, §3.6, §3.10 | 6 custom WITs. No Production Bug | 7 custom WITs. Production Bug type (1.1, 2.6) and a states row with Triaged | D-45 |
| 2 | 06 | §3.5, §3.7 Child / Parent, §3.9 diagram | Feature > Bug > Task. FE parent of BG. BG Found In FE | User Story > Bug > Task. Production Bug > Task, with no parent. Feature to Bug removed | D-44, D-45 |
| 3 | 06 | §3.6 User Story | a later Not-met verdict moves a Closed story to Active | the story stays Closed with a "regressed" badge. The server opens a child Bug | 1.2 |
| 4 | 06 | §3.6 User Story | Closed needs live acceptance cases Met | also every child Task Closed, and every child Bug Closed or Deferred with Severity 3 or 4 | D-45 |
| 5 | 06 | §3.6, §3.10 Task | states unread. Parent User Story, Spike or Bug | To Do, In Progress, Closed, Removed. Parent adds Production Bug. Closed needs rule T | D-45 |
| 6 | 06 | §3.6 Bug | Found In required. Fixed needs a commit link | parent User Story required. Found In optional (required from a regression run). Resolved needs a fix Task. Closed needs rule T | D-45 |
| 7 | 06 | §3.6 Test Case and verdict record | Ready only with the story's approval. No run id. Verdict writer not defined | Test kind enters Ready without approval. New field Regression. Verdicts carry a run id. Only CI, the Verifier and the operator write them | 1.3, 08 C7 |
| 8 | 06 | §3.7 Found In | Bug to Epic, Feature, User Story, Task, Test Case | Bug to Task or Test Case. Production Bug to User Story | D-44, D-45 |
| 9 | 06 | §3.7 other links | Tested By, Duplicate, Learned From, Related have Bug ends only. Decision[ADR] is the only Decision source of Derives From | Production Bug added to each. Learned From adds Spike. Any Decision may Derive From a Spike | D-45, Q-D1 |
| 10 | 06 | §3.8 defects-closed | Bugs Found In the scope | Bugs whose parent story is in scope, plus Production Bugs whose Found In story is in scope | parent moved |
| 11 | 06 | §3.8 wbs-done | descendant stories and Tasks | descendant stories, Bugs and Tasks, excluding Deferred | Bug in subtree |
| 12 | 07 | §2 Iteration | Release is an optional parent | required before seal. Kinds Release and Hotfix. Repo rows | D-45, 08 C1 |
| 13 | 07 | §2 backlog, §3 members | User Story, Bug, Spike. A Bug is always a member | adds Production Bug, always a member. A Bug follows an open member parent | 1.2 |
| 14 | 07 | §5 urgent exception | Severity 1 Bug | Severity 1 Bug or Production Bug | D-45 |
| 15 | 07 | §5 hard block | a member of the Active or Review sprint | also an item on the stabilization list of a Release in Stabilizing, Ready or Go, on that branch | 1.4 |
| 16 | 07 | §6 Cut | state Removed | Bug and Production Bug: Closed as Won't fix, with a Change Request Removes | no Removed state |
| 17 | 07 | §8 edge 7 | the reopened item joins the current sprint | no reopen. A child Bug joins the current sprint or the backlog | 1.2 |
| 18 | 07 | §10 store, §11 Q5 | iteration columns only. Release level: no, later (recommended) | kind hotfix, a release_repo table, stabilization list events. Release level: yes, in v1 | D-45 |
| 19 | 08 | Summary 7 to 10, §2.2, §8 Q1, §9 C1 | Release record per repo. Q1 A recommended. C1 open | Release iteration with one row per repo. C1 resolved | D-45 |
| 20 | 08 | §2.3 git flow | record states Planned to Abandoned | Release iteration states with Active and Deployed (1.4) | D-45 |
| 21 | 08 | §2.4 fields, §9 C3 | Found In Version on Bug. C3 open | Found In Release on Production Bug. The version is derived. C3 resolved | D-45 |
| 22 | 08 | §2.4 scope | commits between two tags | Done members of child sprints plus the stabilization list, cross-checked with commits | D-45 |
| 23 | 08 | §2.5 readiness | 6 checks | adds rel-regression-passed and rel-sprints-closed. rel-defects-closed population as row 10 | D-45 |
| 24 | 08 | §1.2, §1.4 | Bug row. Expedite = Severity 1 Bug | Production Bug row (Triaged in the Ready column). Expedite adds Severity 1 Production Bug | D-45 |
| 25 | 08 | §1.6, §7 edge 8 | a Verified card moves back to Active with a "reopened" badge | it stays Verified with a "regressed" badge and a child Bug. After deployment: a Production Bug | 1.2 |
| 26 | 08 | §4.2 velocity | verified points of members | split into new work and rework (Bug and Production Bug points) | 1.2 |
| 27 | 08 | §5 store | release, release_scope_event, shipped_in by release | release_repo, test_run, shipped_in keyed by release iteration and Area Path | 1.4 |
| 28 | 08 | §6 approval 15 | non-bug work on a release branch | work other than Bugs, Production Bugs and their Tasks | D-45 |
| 29 | 08 | §9 C8 | Story Points on Bug and Spike | also on Production Bug | D-45 |
| 30 | 06 | §3.6 rules | not stated | Bugs defer only at Severity 3 or 4. A later Fail reopens a Closed Task. A Spike closes only with a follow-up Derives From. Decision to Implemented needs its implementers Closed. Risk Mitigated needs a Mitigates link. Materialized may point at a Production Bug. Removing an Epic or Feature with an Approved descendant needs a Change Request Removes | section 2, section 4 |
| 31 | 06, 08 | 06 §3.1, 08 Q3, 08 §2.5 | any actor other than the claimer verifies. A Waiver has no release target | only the Verifier or the operator verifies (08 Q3 A, used here as the default). New Waiver field Applies To Release | 1.3, Q-D2 |
