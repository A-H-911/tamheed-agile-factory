> SUPERSEDED: the current process model is the folder `01-process-model/` (start at `00-index.md`). This file is the earlier single-file version, kept for history.

# Tamheed Agile Factory process v1: the work item model

Status: DESIGN DRAFT for operator review. It re-presents the model as D-36 asks, for confirmation [open Q1]. Sub-project 1, server core (D-99).
Sources in precedence order: `decisions-log.md`, then `tamheed-analysis/11`, `09`, `07` and `08`, then `06`. Files `10` and `05` are input.
Tags: [D-xx] or [F-xx] = an operator decision says it. [call Cn] = a design call (Appendix C). [open Qn] = the operator must decide. A [call] is a proposal, not a decision.
Text carried over from the proposal files `06` to `09` and `11` without a log row is a [call], with its source in Appendix C.

## 1. Summary

1. The process is "Tamheed Agile Factory process". It inherits Azure DevOps Agile as a model only, with its own store and link types.
2. One unit of effort: the hour. An agent hour is active session time. No story points exist.
3. Default types in use: Epic, Feature, User Story, Task, Bug, Issue, Test Plan, Test Suite, Test Case, Shared Steps, Shared Parameters.
4. Custom types: Production Bug, Spike, Acceptance Criterion, Decision, Risk, Constraint, Change Request, Waiver, Lesson, Deferred Work, Execution Gate, Feedback, and project-defined register types.
5. A requirement is a User Story of kind Requirement or Non-functional. Constraint keeps constraints, invariants and success metrics.
6. Acceptance Criterion is immutable once Ready and is the subject of Met verdicts. Test Case holds tests with Pass or Fail results.
7. Merged types (Decision and ADR, Lesson and Convention and Skill, Spike kinds, Issue kinds) use kind-aware rules.
8. Hierarchy: Epic > Feature > User Story > Task, User Story > Bug > Task, Feature > Spike. Production Bug has no parent.
9. A claim is exclusive and binds one branch per item. Verified needs the merge into the integration branch and a passing run on the merge commit. Only the Verifier or the operator sets it.
10. One ranked product backlog per project. Each repo is an Area Path. Each project runs in Flow or Sprint mode.
11. Sprints are sealed with a baseline. Seal level S1 is the default. A Release iteration groups sprints. Hotfix and Patch releases have none.
12. Releases need blocking checks with populations, including a regression run. A Waiver can waive a check, never silently.
13. Every check reports its population. An empty population never reads as a pass.
14. History is append-only: revisions, verdicts, membership events and approvals with their channel. The git export is byte-stable.
15. Feedback about Tamheed Agile Factory itself is a governed item that the operator approves before it is filed on the public channel.

## 2. Units and actors

### 2.1 The hour

| Rule | Tag |
|---|---|
| The hour is the only unit of effort. Story points do not exist in any type, metric or report. | [D-77] |
| One agent hour is the active session time spent on the item, as the connector measures it. | [D-71] |
| Original Estimate, Remaining Work and Completed Work are real numbers in hours, on the capacity scale: agent active session time. Velocity and burndown use the same scale. | [D-77] [D-115] |
| The Planner proposes each estimate from past actual hours of similar items. The operator can edit it. Consumer agents never estimate their own work. A backlog item carries its own Original Estimate, which the Definition of Ready needs. | [D-116] [call C5] |
| When an item has Tasks, its Remaining Work is the sum of its Tasks. Its own value is then read-only. | [call C5] |
| The server writes Completed Work for agents from connector measurement. The operator enters own hours in the web UI. | [D-71] [call C5] |
| Capacity is hours per member per day, per sprint, for agents and the operator. | [D-51] |
| Capacity members are the operator and the consumer agent actors. Sub-agents are not capacity members. | [call C6] |
| Velocity counts verified hours only. | [D-77] |
| Verified hours of a sprint = the baseline Original Estimate of members whose outcome is Done. Completed Work shows beside it. | [call C4] |
| Cost is a separate measure, in USD. | [D-43] |

### 2.2 Actors

| Code | Actor | Claims | Writes verdicts | Sets a verified state | Tag |
|---|---|---|---|---|---|
| CA | Consumer agent: one actor per connector token, sessions recorded below it | Yes | No. It attaches evidence | No | [D-48] [D-47] |
| MA | Main agent: plans, answers "what next", applies approved moves, refuses moves that break rules | No | No | No | [D-06] |
| AN, PL, CU, SR | Analyst, Planner, Curator, Screener sub-agents | Own items only (AN: Issue, CU: Lesson) | No | No | [call C3] |
| VE | Verifier sub-agent | No | Yes | Yes, never on an item it claimed | [D-47] |
| OP | The operator, one person in v1 | Yes | Yes | Yes, never on an item it claimed | [D-02] [D-47] |
| CI | The container pipeline | No | Test results only | No | [D-47] [D-17] |
| SM | Scrum Master sub-agent, behind the main agent | No | No | No | [D-117] |
| SV | Server rule (automatic move) | No | No | No | [call C3] |

- The claiming actor never sets a verified state on its own item. [D-47]
- Approvals come only from the operator, through the web UI or the consumer chat. [D-12] [D-34]
- The Scrum Master runs the events (standup report, planning with the Planner, review with the Verifier, retrospective with the Curator), watches flow health, guards the sealed sprint and chases what waits on the operator. In Flow mode it is the flow manager. [D-117]
- The Scrum Master reads everything and writes only Impediment issues, reports, notifications and outcome proposals. It never sets scope, priority or verdicts, never approves, and never writes code or estimates. Its nudges reach consumer agents only through the main agent's session brief. [D-117] [D-118]

## 3. Work item types

### 3.1 Common rules

- The process template is "Tamheed Agile Factory process". A project copies a server-wide template and may customise its copy. [D-55] [D-39]
- Types, fields, states and link types are rows. Custom field values live in a JSON column. [D-25]
- State categories: P = Proposed, IP = In Progress, R = Resolved, C = Completed, X = Removed. [call C1]
- Every type ends in one Closed state, and a Disposition field says why. [D-79]
- Epic, Feature, User Story and Task also keep the Agile Removed state for work dropped from scope. [call C1]
- Where a type has both, Resolved is the claimed state and Closed is the verified state. [D-54] [D-47]
- For a claimed backlog item, Resolved means a pull request from its bound branch is open and the branch tests pass. Closed means merged into the project's integration branch with a passing CI run on the merge commit. [D-103] [D-114]
- A Research Spike with no code change has no pull request. Its Resolved and Closed rest on its Findings. [call C49]
- A Closed item with a non-delivery Disposition (Rejected, Duplicate, Won't fix, Void and similar) never counts as done. [call C1]
- Field types: string, int, real, datetime, bool, identity, html, picklist, item reference. A field listed without a type is a picklist when values are given, otherwise html. [call C20] [call C1]
- Custom fields can hold a list of strings or a multi-select picklist from v1. Queries and the export handle lists natively. [D-82]
- Every type has the system fields Id, Title, Description, State, Area Path, Iteration Path, Assigned To, Tags (list), Created By, Created Date, Changed By, Changed Date, Revision, Source Alias (the tamheed id on import), Disposition, and Introduced In and Retired In (int, Plan Revision stamps the server writes at creation and at Closed). [call C1] [D-82]
- Merged types keep each contract through kind-aware rules: immutability, link endpoints, and supersede within the same kind. [D-61]
- No type has a database trigger. Every cascade is a server rule and is journaled. [call C40]
- An approved item that is immutable changes only through a successor that Supersedes it. [D-61] [call C1]

- Backlog levels: Phases = Epic, Features = Feature, Requirements = User Story, Bug, Production Bug and Spike, Iteration = Task. Every other type is off the backlog. [call C2] [call C1] [D-88]

### 3.2 Epic (phase)

Purpose: an ordered roadmap phase with exit criteria. Level: Phases. Parent: none. Claimed: Resolved. Verified: Closed. [call C2]
- States: New (P), Approved (P), Active (IP), Resolved (R), Closed (C), Removed (X). [call C1]
- Fields: Objective (html), Exit Criteria (html), Gate Outcome (picklist: Go, Hold, Redirect, Kill), Target Date (datetime), Stack Rank (real). [call C1] [call C17]
- Required: Objective at New. Exit Criteria at Approved. Disposition at Removed. [call C1]
- Rules: Closed needs the Epic-scope blocking rules of §8 and the go/no-go approval with Gate Outcome = Go. [D-83] [D-22]
- Rules: an Epic is never a sprint member. Its hours are a roll-up of its subtree. [call C29] [call C5]
### 3.3 Feature (slice)

Purpose: a vertical increment of a phase. Level: Features. Parent: one Epic, required at creation. Claimed: Resolved. Verified: Closed. [call C2]
- States: as Epic. [call C1]
- Fields: Objective (html), Execution Plan (html), Execution Plan Approved (bool, set by the approval of the plan), Target Date, Stack Rank. [call C1]
- Rules: Closed needs the Feature-scope blocking rules of §8. No approval. [D-22] [D-83]
- Rules: leaving Approved for Active needs an approved Execution Plan when the project turns execution-plan-approved on. [call C1]
- Rules: the server creates one Test Suite for each Feature. [D-84]
- Rules: a Feature is never a sprint member. [call C29]
### 3.4 User Story (requirement, non-functional requirement, enabler)

Purpose: a requirement the product owner accepts, or enabler work. Level: Requirements. Parent: one Feature, required before Active. Claimed: Resolved. Verified: Closed. [D-23] [call C1]
- Story Kind: Requirement, Non-functional, Enabler. A "requirement story" means kind Requirement or Non-functional. [D-62] [call C8]
- States: New (P), Approved (P), Deferred (P), Active (IP), Resolved (R), Closed (C), Removed (X). [call C1]
- Fields: Story Kind (picklist), Value Area (picklist), Source Kind (picklist: Brief, Clarification, Code, Inferred, Feedback), Source Span (string), Rationale (html), Verification Method (picklist), MVP (bool), Requested By (list of item references to Stakeholder records), Priority (int 1 to 4), Risk (picklist), Original Estimate, Remaining Work, Completed Work (hours), Activation Trigger (html), Breaking Change (bool), Release Note EN and Release Note AR (html). [call C1] [call C7] [call C9] [D-63] [D-82]
- Required at every state for a requirement story: Source Kind, a non-blank Source Span, MVP. [D-62] [call C1]
- Rules: a Stakeholder is a project metadata record (name, role, interest) with an id in the project namespace. It is not a work item. Requested By references it, and G-IDS checks the reference, so provenance keeps a target. [D-63] [call C53]
- Required at Approved for a requirement story: at least one Acceptance Criterion moved to Ready in the same approval. [D-83] [D-62]
- Required at Deferred: Activation Trigger. At Active: a parent Feature and a claim. At Removed: Disposition. [call C1]
- Rules: a requirement that spans slices is split into one story per slice. Each copy keeps the source fields and Derives From the first. [D-80]
- Rules: Closed needs every live Acceptance Criterion that Tests the story to have a latest verdict of Met. None live reads indeterminate and needs a forced move. [call C1] [D-83]
- Rules: a later Not-met verdict never reopens a Closed story. The server opens a child Bug and marks the story "regressed". [call C1]
- Rules: an Enabler story closes on its Tasks and an evidence link. It needs no Acceptance Criterion. [call C1]
- Rules: every live MVP requirement story needs a decision leg (§8 G-TRACE). [D-92]
- Disposition: Completed, Superseded, Accepted with deviation, Void, Rejected, Obsolete, Cut, Split. [call C1]
### 3.5 Task

Purpose: one unit of work under a backlog item. Level: Iteration. Parent: exactly one User Story, Bug, Production Bug or Spike, required at creation. [call C1] [D-45]
- The consumer agent closes its own Task, only under rule T. A Task has no separate verified state. The parent is verified, and it needs every child Task Closed. [D-108] [D-85] [D-86]
- States: To Do (P), In Progress (IP), Closed (C), Removed (X). [call C1]
- Fields: Activity (picklist: Development, Testing, Documentation, Research, Design, Deployment), Original Estimate, Remaining Work, Completed Work (hours). [call C1] [D-77]
- Required at Closed: rule T (§7.3), and a commit or pull request link unless Activity is Documentation or Research. [D-85] [D-86]
- Rules: every Task needs at least one Test Case that Tests it. One Test Case may test several Tasks. [D-86]
- Rules: a Documentation or Research Task uses an inspection check that the Verifier writes. [D-86]
- Rules: a plan task from a planning framework becomes one Task. [D-59]
- Rules: a later Fail moves a Closed Task back to In Progress while its parent is open. [call C1]
- Disposition: Completed, Removed. [call C1]
### 3.6 Bug

Purpose: a defect found before the release is deployed. Level: Requirements. Claimed: Resolved. Verified: Closed. [D-45]
- Parent: one User Story at creation. An integration-gap Bug has the Feature where the stories meet as parent. [D-45] [D-64]
- States: New (P), Deferred (P), Active (IP), Resolved (R), Closed (C). [call C1]
- Fields: Severity (picklist 1 to 4, required), Priority, Repro Steps (html), Proposed Cause and Confirmed Cause (picklist: Implementation, Specification gap, Requirement gap, Integration gap, Design gap, Environment), Activation Trigger, Original Estimate, Remaining Work, Completed Work, Rework (bool, derived), Breaking Change, Release Note EN and AR. [D-64] [call C1]
- Required: Severity and Repro Steps at New. Activation Trigger at Deferred, Severity 3 or 4 only. [call C1]
- Required at Resolved: at least one fix Task, all Closed, and a reproducing Test Case that Tests the Bug. [D-45] [call C1]
- Rules: a Bug that fails an existing criterion has a Found In link to that Acceptance Criterion. [call C1] [call C27]
- Required at Closed as Fixed: rule T, a Confirmed Cause, and the parent story's live Acceptance Criteria still Met. [D-85] [D-64] [call C1]
- Disposition: Fixed, Won't fix, Duplicate, Cannot reproduce, Converted. [call C1] [call C34]
### 3.7 Production Bug (custom)

Purpose: a bug found after a release is deployed. Level: Requirements. Parent: none. Claimed: Resolved. Verified: Closed. [D-45] [D-88]
- States: New (P), Triaged (P), Deferred (P), Active (IP), Resolved (R), Closed (C). [call C1]
- Fields: the Bug fields, plus Found In Release (item reference to a Release iteration), Environment (multi-select), Reported By (identity). Found In Version is derived. [D-88] [call C1] [D-82]
- Required at New: Found In Release, deployed in the repo of its Area Path. Otherwise the server refuses it with "open a Bug". [D-45] [D-88]
- Required at Triaged: Found In links to one or more User Stories, a confirmed reproduction, Priority. Zero stories is allowed only while the cause is Environment. [D-112] [call C55]
- Required at Resolved and Closed: as Bug. The stories are reached through Found In. Closed with zero stories needs Confirmed Cause = Environment. [D-85] [D-112]
- Rules: every Production Bug links to its User Story. Its fix is scheduled into the current or a future sprint by priority. [D-45]
- Disposition: as Bug. [call C1]
### 3.8 Spike (hypothesis, experiment, proof of concept, research)

Purpose: timeboxed research that answers a question. Level: Requirements. Parent: one Feature, required before Active. Claimed: Resolved. Verified: Closed. [D-61] [call C1]
- Spike Kind: Hypothesis, Experiment, PoC, Research. [D-61] [call C11]
- States: New (P), Active (IP), Resolved (R), Closed (C). [call C1]
- Fields: Spike Kind, Hypothesis (html), Metric (string), Threshold (string), Method (html), Target Date (timebox), Outcome (picklist: Validated, Invalidated, Inconclusive, Pending), Findings (html, append-only), Original Estimate, Remaining Work, Completed Work. [call C1]
- Required at Active: Metric and Threshold for Experiment and PoC. Threshold is then read-only. [call C1]
- Required at Resolved: Outcome not Pending, Findings set, child Tasks Closed. [call C1]
- Required at Closed as Completed: a Decision, User Story or Constraint that Derives From the Spike. [D-95]
- Rules: a Hypothesis Spike closes when an Experiment or PoC that Derives From it is Closed. Its Outcome comes from that Spike. [call C11]
- Disposition: Completed, Abandoned, Superseded. [call C1]
### 3.9 Issue (question, assumption, dependency, impediment)

Purpose: a RAID item that is not a risk. Level: off the backlog. Claimed: Resolved. Verified: Closed. [D-61] [call C1]
- Issue Kind: Question, Assumption, Dependency, Impediment. [D-61]
- States: New (P), Active (IP), Resolved (R), Closed (C). [call C1]
- Fields: Issue Kind, Due Date, Resolution (html), Risk If Wrong (html), Source Kind, Source Span. [call C1]
- Required at Active for a Question: Assigned To and Due Date. [call C1]
- Required at Resolved: Resolution text. A Decided By link is needed only when the answer changes scope or design. [D-94]
- Required at Closed as Invalidated (Assumption): a new Risk or Issue that Derives From it. [call C24]
- Rules: an active Dependency or Impediment needs at least one Successor link to the work it blocks. [call C1]
- Disposition: Answered, Validated, Invalidated, Delivered, Broken, Withdrawn, Superseded. [call C1]
### 3.10 Test Plan

Purpose: the test plan of one Release. Level: off the backlog. Claimed and verified: none. [D-84]
- States: Active (IP), Closed (C). The Agile "Inactive" state is named Closed. [D-79] [call C12]
- Fields: Release (item reference, unique), Area Paths (list), Release Ref (string). [call C12] [D-82]
- Rules: the server creates one Test Plan when a Release iteration of any kind is created. Test runs belong to the plan. [D-84] [call C12]
- Rules: the plan includes the suites of the Features in release scope and the regression suite. Inclusion is a membership row, not a link. [call C13]
- Disposition: Completed, Abandoned. [call C12]
### 3.11 Test Suite

Purpose: a group of Test Cases. Level: off the backlog. Claimed and verified: none. [D-84]
- Suite Kind: Feature (one per Feature), Regression (one per project), Static. [D-84] [call C13]
- States: In Planning (IP), In Progress (IP), Closed (C). [call C12] [D-79]
- Fields: Suite Kind, Feature (item reference), Query (string, for derived membership). [call C13]
- Rules: a Feature suite holds the Test Cases that Test an item in the Feature subtree, plus manual additions. [call C13]
- Rules: the regression suite is a Test Suite. It holds every Ready Test Case with Regression = true. [D-84] [D-91]
- Disposition: Completed, Void. [call C12]
### 3.12 Test Case

Purpose: a test of an item, with Pass or Fail results. Level: off the backlog. Claimed and verified: none. [D-61]
- States: Design (P), Ready (IP), Closed (C). [call C1]
- Fields: Test Type (picklist: unit, integration, e2e, manual, inspection), Steps (html), Automation Ref (string), Regression (bool), Regression Opt-out Reason (html). [call C1] [D-91] [D-86]
- Required at Ready: Steps or Automation Ref, Test Type, and at least one Tests link. No approval. [call C1]
- Rules: a result record holds Pass or Fail, the run id, the commit, and the writer. Only CI, the Verifier or the operator write results. Results append, and the latest counts. [D-85] [call C14]
- Rules: a Bug's reproducing Test Case has Regression = true. The Verifier may opt it out with a reason. [D-91]
- Disposition: Superseded, Retired, Void. [call C1]
### 3.13 Shared Steps and Shared Parameters

Purpose: reusable steps and parameter sets for Test Cases. Level: off the backlog. Claimed and verified: none. [D-84]
- Shared Steps states: Design (P), Ready (IP), Closed (C). Field: Steps (html). [call C12]
- Shared Parameters states: Active (IP), Closed (C). Field: Parameters (list of named value rows, JSON). [call C12]
- Rules: a Test Case uses them through the Test Case / Shared Steps and References links (§5). [D-84] [call C27]
### 3.14 Acceptance Criterion (custom)

Purpose: one verifiable criterion of a requirement. Level: off the backlog. Claimed and verified: none. Verdicts live in records. [D-61]
- States: Design (P), Ready (IP), Closed (C). [call C1]
- Fields: Statement (html, Given, When, Then), Verification Method (picklist), Source Kind, Source Span, Regression Criterion (bool). [call C1] [call C15]
- Required at Ready: a Tests link to exactly one User Story, Constraint or Feature, and the approval. [D-83] [call C1]
- Rules: once Ready, the Statement, the Tests links and every link it holds to its subject are read-only. A change is a successor that Supersedes it. [D-61] [call C1]
- Rules: a verdict record holds Met, Partial, Not-met or Pending, evidence links, the writer and the commit. Verdicts append, and the latest counts. [D-61] [call C14]
- Rules: a criterion added for a specification gap on a Closed story first Tests the Bug (§7.2). [call C15]
- Disposition: Superseded, Retired, Void. [call C1]
### 3.15 Decision (decision, ADR)

Purpose: a project decision, or a one-way-door architecture decision. Level: off the backlog. Claimed and verified: none. [D-61]
- Tier: Decision, ADR. [D-61]
- States: Draft (P), Proposed (P), Deferred (P), Approved (IP), Implemented (R), Closed (C). [call C1]
- Fields: Tier, Decision (html), Rationale (html), Context (html), Consequences (html), Confirmation (html), Options Considered (list of strings), Source Kind, Source Span. [call C1] [D-82]
- Required: Tier = Decision is never in Draft. Tier = ADR needs Context, Consequences and Confirmation before Proposed. [call C1]
- Rules: an ADR's content is read-only in Approved and Implemented. It changes only by a same-tier successor. [D-61]
- Rules: Tier freezes once the Decision is approved. An approved Decision-tier item changes only while an Approved Change Request Amends it. Amends refuses an ADR-tier target. [D-114] [D-61]
- Rules: a proposed decision is never shown as approved. [call C1]
- Disposition: Superseded, Rejected, Obsolete. [call C1]
### 3.16 Risk (custom)

Purpose: a risk register entry. Level: off the backlog. Claimed and verified: none. [call C1]
- States: New (P), Active (IP), Closed (C). Risk State is a second axis inside Active. [call C1]
- Fields: Risk State (Open, Mitigated, Materialized, Accepted, Retired), Probability, Impact, Response Strategy, Mitigation (html), Source Kind, Source Span. [call C1]
- Rules: Risk State Accepted needs the approval. [D-83]
- Rules: Materialized needs a Related link to the Bug, Production Bug or Issue. [D-93]
- Rules: Mitigated needs a Mitigates link from a Closed work item or an Approved Decision. [call C1]
- Disposition: Mitigated, Accepted, Retired, Discharged, Rejected. [call C1]
### 3.17 Constraint (custom)

Purpose: a hard limit, an invariant or a success metric. Level: off the backlog. Claimed and verified: none. [D-62]
- Constraint Kind: Constraint, Invariant, Success Metric. A non-functional requirement is a User Story instead. [D-62]
- States: New (P), Approved (IP), Closed (C). [call C1]
- Fields: Constraint Kind, Statement (html), Rationale, Enforcement (html, Invariant), Measure and Target (string, Success Metric), Verification Method, Area Paths (list), Source Kind, Source Span. [call C1] [D-82]
- Rules: Approved needs the approval. Success Metric needs Measure and Target first. [D-83] [call C1]
- Disposition: Superseded, Obsolete, Rejected, Void. [call C1]
### 3.18 Change Request (custom)

Purpose: an approved change to the plan (scope change). Level: off the backlog. Claimed and verified: none. [D-61]
- States: Proposed (P), Approved (IP), Closed (C). [call C1]
- Fields: Change Summary (html), Sprint (item reference, when a sealed sprint changes), Plan Revision (int, set at Merged). [call C1]
- Required at Proposed: at least one Decided By link, and at least one Adds, Modifies, Removes or Amends link. [D-61] [call C1]
- Rules: Approved needs the approval. A target changes only while its Change Request is Approved. [D-83] [call C1]
- Rules: the server closes it as Merged when every target was revised after the approval. The project Plan Revision then goes up by one. [call C1]
- Disposition: Merged, Rejected, Revoked. [call C1]
### 3.19 Waiver (custom)

Purpose: the operator's waiver of one readiness or release check. Level: off the backlog. Claimed and verified: none. [D-61] [D-96]
- States: Proposed (P), Approved (IP), Closed (C). [call C1]
- Fields: Rule (picklist of check names), Applies To Release (item reference), Justification (html), Expires (datetime), Approver (identity, set by the approval). [D-96] [call C1]
- Required at Proposed: Rule, Justification, Expires. A release check also needs Applies To Release. [D-96]
- Rules: Approved needs the approval. The approver is never the working agent. [D-83] [D-47]
- Rules: a waived check reads "waived" in every report, never pass and never silent. [D-96]
- Disposition: Expired, Revoked, Rejected. [call C1]
### 3.20 Lesson (lesson, convention, skill)

Purpose: knowledge that binds future sessions. Level: off the backlog. Claimed and verified: none. [D-61]
- Lesson Kind: Improve, Sustain, Convention, Skill. [D-61]
- States: Proposed (P), Approved (IP), Promoted (R), Closed (C). [call C1]
- Fields: Statement, Context, Recommendation, Rationale (html), Category (multi-select), Pinned (bool), Source Event (journal event id), Skill Name, Skill Trigger, Skill Body, Skill Level (Project, User), Upstreamed To (string). [call C1] [D-82]
- Required at Proposed for Improve and Sustain: a Learned From link or a Source Event. Conventions and Skills may stand alone. [D-97]
- Rules: Approved and Promoted need the approval. Content is read-only in both. [D-83] [call C1]
- Rules: leaving Approved or Promoted for Closed also needs the approval. [call C21]
- Rules: Promoted needs a Skill Lesson that Derives From it. The Skill is born Approved in the same approval. [call C1]
- Rules: a Convention may Mitigate a Risk. A Skill records Upstreamed To. The opt-in lessons-stranded advisory lists Approved lessons and Skills that are neither promoted nor upstreamed. [D-61] [D-22] [call C1]
- Rules: the server holds the skill text. The connector writes the file. Learned skill files from a framework enter as Proposed Lessons. [call C1] [D-59]
- Disposition: Superseded, Obsolete, Rejected. [call C1]
### 3.21 Deferred Work (custom)

Purpose: scope deferred with a trigger, not yet an item of its own. Level: off the backlog. Claimed and verified: none. [D-63]
- States: Open (P), Activated (IP), Closed (C). [D-63] [call C10]
- Fields: Activation Trigger (html, required), Invariant At Stake (item reference to a Constraint of kind Invariant), Severity. [D-63] [call C20]
- Rules: the work item that deferred the scope Carries it. [D-63]
- Rules: Activated needs a new work item that Derives From it. Closed as Done needs that item Closed as delivered. [call C10]
- Rules: an existing item that is parked uses its own Deferred state. Deferred Work is only for scope that has no item yet. [call C10]
- Disposition: Done, Won't do, Superseded. [call C10]
### 3.22 Execution Gate (custom)

Purpose: a Ready, Done, checkpoint or approval gate that blocks items. Level: off the backlog. Claimed and verified: none. [D-63]
- Gate Kind: Ready, Done, Checkpoint, Approval. [D-63]
- States: New (P), Active (IP), Closed (C). [call C16]
- Fields: Gate Kind, Definition (html), Scope (picklist: Project, Items), Human Required (bool), Outcome (Go, Hold, Redirect, Kill). [D-63] [call C16]
- Rules: the gate Gates its items. Scope Project gates every live item of the project. [D-63] [call C16]
- Rules: an Active gate whose latest Outcome is not Go blocks one move of each gated item. Ready blocks entry to Active. Done and Checkpoint block entry to Resolved. Approval blocks entry to Closed. [call C16]
- Rules: each outcome is a gate-decision event. The latest counts. A Human Required outcome is an approval (AP-GATE), through the same channels and record. [call C16] [D-110]
- Rules: Redirect and Kill need a Change Request on the gated items. [call C16]
- Disposition: Passed, Killed, Superseded, Void. [call C16]
### 3.23 Feedback (custom)

Purpose: a report about Tamheed Agile Factory itself, or a governed local tool. Level: off the backlog. Claimed and verified: none. [D-63] [D-67]
- Direction: Outbound (a client server's own report) or Inbound (an intake item in the product's own project). [call C18]
- Feedback Kind: Defect, Friction, Feature request, Docs, Local tool. Security reports never become public items. [call C18] [D-69]
- States: Proposed (P), Filed (IP), Received (IP), Accepted (IP), Released (R), Closed (C). [call C18]
- Fields: Feedback Kind, Versions (list), Request Ref, Types And States Involved (list), Redacted Log (html), Trace Ids (list), Repro Steps, Expected, Actual, Issue Number (int), Install Id, Fixed In Version. [D-67] [D-82] [call C18]
- Rules: section 10 holds the lifecycle and the trust rules. [D-63]
- Disposition: Verified, Declined, Rejected, Duplicate, Withdrawn, Converted, Retired. [call C18]
### 3.24 Project-defined register types

Purpose: a register that a project declares with its own fields. Each entry is an item of that type. [call C1] [F-04]
- Creating or changing a register type is a process change and needs the approval. [D-83]
- Default states: Proposed (P), Approved (IP), Closed (C). Default links: Related only, unless the declaration adds more. [call C19]
- Fields: the declared fields, list-valued where declared. [D-82]
- Transitions: Proposed to Approved to Closed, by PL or OP under the declared rules. [call C19]
### 3.25 Document (kind Prompt)
Purpose: a kickoff, phase or situational prompt that an agent runs. Level: off the backlog. A document record, not a work item. [D-111]
- Fields: Prompt Kind (Kickoff, Phase, Situational), Status (Draft, Approved, Superseded), Body (html), Epic (item reference, the phase link), Skill Binding (optional item reference to a Lesson[Skill]). [D-111] [call C20]
- Rules: Approved needs the operator's approval. A change is a new Document that Supersedes it. [D-111] [call C54]
- Rules: scans run before approval: dangling ids, plain English, and status claims in kickoff text. [D-111] [call C54]
- Rules: the server never hands a kickoff to an agent unless it is Approved. A fresh agent's brief lists the approved-prompt roster. [D-111] [D-30]

## 4. Transitions

- Every move names the revision it read and is refused if the item changed. Every move is journaled with actor and channel. [D-31] [call C1]
- A move that a table does not list is a forced move. It needs AP-FORCE and writes a forced-override event. [D-83] [call C1]
- A board drag and an MCP call run the same server transition with the same rules. [call C41]
- "Who" names the actor that performs the move. The approval, when needed, always comes from the operator. [D-12] [call C3]

Approval codes. Each is one entry of the named approval set, or of the row named in the Tag column. [D-83]

| Code | Approval | Tag |
|---|---|---|
| AP-REQ, AP-AC | Requirement story to Approved, with its Acceptance Criteria to Ready in the same approval | [D-83] |
| AP-DEC, AP-CON | Decision to Approved, Constraint to Approved | [D-83] |
| AP-CR, AP-WV | Change Request to Approved, Waiver to Approved | [D-83] |
| AP-RISK, AP-LES | Risk State to Accepted, Lesson into Approved or Promoted | [D-83] |
| AP-EPIC | Epic to Closed (go/no-go). A separate project go/no-go is dropped | [D-83] [D-109] |
| AP-GATE | the outcome of a Human Required Execution Gate | [D-110] |
| AP-SEAL, AP-CLOSE, AP-CANCEL | Sprint seal, close and cancel. AP-SEAL also covers seal-level changes, a sprint date change after seal, and non-bug work on a release branch | [D-83] [D-72] [D-109] |
| AP-GO | Release Go, with the version and the notes in English and Arabic | [D-83] [D-52] [D-81] |
| AP-FORCE, AP-PROC, AP-RPT | Any forced move, any process change, any report snapshot (the Scrum Master writes the reports) | [D-83] [D-117] |
| AP-MODE | Flow or Sprint mode switch | [D-73] |
| AP-FILE | Filing a Feedback item, in the web UI only | [D-68] |

#### 4.1 Epic
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AN, PL | Objective | no | [call C1] |
| New | Approved | PL | Exit Criteria, at least one child Feature | no | [call C1] |
| Approved | Active | SV | the first child Feature becomes Active | no | [call C1] |
| Active | Resolved | MA | every child Feature Closed or Removed | no | [call C1] |
| Resolved | Closed | VE, OP | Epic-scope blocking rules pass, Gate Outcome = Go | AP-EPIC | [D-83] [D-22] |
| Resolved | Active | VE | a rule fails, or the outcome is Hold or Redirect | no | [call C1] |
| New, Approved, Active | Removed | PL | Disposition. An Approved descendant needs a Change Request that Removes it | AP-CR if needed | [call C1] |
#### 4.2 Feature
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | PL | parent Epic, Objective | no | [call C1] |
| New | Approved | PL | at least one child User Story or Spike | no | [call C1] |
| Approved | Active | PL, SV | approved Execution Plan when that rule is on. SV moves it when a child becomes Active | no | [call C1] |
| Active | Resolved | MA | every child story, Spike and integration Bug Closed or Removed | no | [call C1] [D-64] |
| Resolved | Closed | VE, OP | Feature-scope blocking rules pass, not the claimer | no | [D-22] [D-47] |
| Resolved | Active | VE | a rule fails | no | [call C1] |
| New, Approved, Active | Removed | PL | as Epic | AP-CR if needed | [call C1] |
#### 4.3 User Story
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AN (requirement), PL (Enabler) | parent Feature. Requirement story: Source Kind, Source Span, MVP | no | [call C1] [D-62] |
| New | Approved | MA | requirement story: at least one Acceptance Criterion moved to Ready with it. Enabler: PL, no approval | AP-REQ, AP-AC | [D-83] |
| New, Approved | Deferred | PL | Activation Trigger | no | [call C1] |
| Deferred | New or Approved | PL | trigger met. Approved only if the approval still binds the current revision | no | [call C1] |
| Approved | Active | CA | claim rules (§6.4): exclusive claim, predecessors merged, bound branch. Sprint mode: a member of the Active or Review sprint | AP-SEAL if unplanned under S1 | [D-102] [D-106] [D-101] [D-72] |
| Active | Resolved | CA | pull request open, branch tests pass. Every child Task Closed. Every following child Bug Resolved on this branch. Every other child Bug Closed, or Deferred at Severity 3 or 4 | no | [D-103] [call C1] [call C52] |
| Resolved | Resolved (PR passed) | VE | the Verifier checks the pull request and records a PR check. Only a pass lets the hook allow the merge. CA then merges | no | [D-103] [D-105] [call C51] |
| Resolved | Active | VE | the PR check or the post-merge run fails, or a child Bug opens | no | [D-103] [call C1] |
| Resolved | Closed | VE, OP | not the claimer. Merged into the integration branch, CI run on the merge commit passes. Every live Acceptance Criterion latest Met. None live = indeterminate, forced only | AP-FORCE if indeterminate | [D-103] [D-47] [D-83] |
| Closed | Active | OP | forced reopen only. A Not-met verdict opens a Bug instead | AP-FORCE | [D-83] [call C1] |
| New, Approved, Deferred, Active | Removed | PL | Disposition. A sealed member needs a Change Request that Removes it (Cut) | AP-CR | [call C29] |
#### 4.4 Task
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | To Do | CA, PL | exactly one parent: User Story, Bug, Production Bug or Spike | no | [call C1] |
| To Do | In Progress | CA | the same actor holds the claim on the parent | no | [call C44] |
| In Progress | To Do | CA | claim released | no | [call C1] |
| In Progress | Closed | CA | rule T. A commit or pull request link, or an inspection verdict for Documentation and Research | no | [D-108] [D-85] [D-86] |
| Closed | In Progress | SV | a later Fail, or a stale Pass, while the parent is not Closed | no | [call C1] |
| To Do, In Progress | Removed | CA, PL | reason. The last fix Task of an open Bug cannot be removed | no | [call C1] |
#### 4.5 Bug
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | CA, VE, PL, SV | parent (§7.1), Severity, Repro Steps, Proposed Cause | no | [D-45] [D-64] |
| New | Active | CA | membership (§7.1). A Bug that follows its parent is worked under the parent's claim on the parent's branch. Otherwise it needs its own claim (§6.4) | AP-SEAL if own member under S1 | [D-90] [D-89] [D-102] [D-72] [call C52] |
| New | Deferred | PL | Activation Trigger, Severity 3 or 4 only | no | [call C1] |
| Deferred | New | PL | trigger met | no | [call C1] |
| Active | Resolved | CA | pull request open, branch tests pass. At least one fix Task, all Closed. A reproducing Test Case Tests the Bug | no | [D-103] [D-45] |
| Resolved | Active | VE | verification fails | no | [call C1] |
| Resolved | Closed (Fixed) | VE, OP | not the fixer. PR check passed, merged, post-merge run passes (rule T). A following Bug closes on its story's merge and run. Confirmed Cause. The parent story's live criteria still Met | no | [D-103] [D-105] [D-64] [D-47] [call C52] |
| New, Deferred, Active | Closed (Won't fix) | PL | Decided By an Approved Decision. A sealed member also needs a Change Request | AP-DEC on the Decision | [call C1] |
| New | Closed (Duplicate, Cannot reproduce) | PL, VE | Duplicate Of a Bug, or Resolution text | no | [call C1] |
| New, Active | Closed (Converted) | VE, OP | the cause is a requirement gap or environment (§7.2) | no | [D-64] [call C34] |
#### 4.6 Production Bug
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | OP, CA, AN | Found In Release deployed in the repo of its Area Path, otherwise refused. Repro Steps, Severity | no | [D-88] [D-45] |
| New | Triaged | AN | Found In one or more User Stories, or none while the cause is Environment. Reproduction confirmed. Priority | no | [D-112] [call C55] |
| New | Closed (Cannot reproduce, Duplicate) | AN, VE | Resolution text, or Duplicate Of a Production Bug | no | [call C1] |
| Triaged | Active | CA | claim rules (§6.4). A member of the Active sprint, or on a Hotfix or Patch stabilization list | AP-SEAL under S1, after the fact at Severity 1 | [D-102] [D-72] [D-45] |
| Triaged | Deferred | PL | Activation Trigger, Severity 3 or 4 only | no | [call C1] |
| Deferred | Triaged | PL | trigger met | no | [call C1] |
| Active | Resolved | CA | pull request open, branch tests pass. At least one fix Task, all Closed. A reproducing Test Case Tests it | no | [D-103] [D-45] |
| Resolved | Active | VE | verification fails | no | [call C1] |
| Resolved | Closed (Fixed) | VE, OP | not the fixer. PR check passed, merged into the merge target (§6.4), post-merge run passes. Confirmed Cause. The Found In stories' live criteria Met | no | [D-103] [D-105] [D-64] [call C49] |
| New, Triaged, Deferred | Closed (Won't fix) | PL | Decided By an Approved Decision | AP-DEC on the Decision | [call C1] |
#### 4.7 Spike
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AN, PL | parent Feature, Spike Kind | no | [call C1] |
| New | Active | CA, AN | claim rules (§6.4). Experiment and PoC: Metric and Threshold | AP-SEAL if unplanned under S1 | [D-102] [call C1] [D-72] |
| Active | Resolved | the claimer | Outcome not Pending, Findings set, child Tasks Closed. With code: pull request open, branch tests pass | no | [call C1] [D-103] |
| Resolved | Active | VE | findings rejected | no | [call C1] |
| Resolved | Closed (Completed) | VE, OP | not the claimer. A Decision, User Story or Constraint Derives From it. With code: merged, post-merge run passes | no | [D-95] [D-47] [D-103] |
| New, Active | Closed (Abandoned) | PL | reason. A sealed member follows the seal level | AP-SEAL under S1 | [call C1] [D-72] |
#### 4.8 Issue
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AN, PL, CA, SM (Impediment only) | Issue Kind. Question and Assumption: Source Kind and Source Span | no | [call C1] [D-117] |
| New | Active | AN, PL, SM (Impediment only) | Question: Assigned To and Due Date | no | [call C1] [D-117] |
| Active | Resolved | the assignee | Resolution. Decided By only when scope or design changes | no | [D-94] |
| Resolved | Active | VE | resolution rejected | no | [call C1] |
| Resolved | Closed | VE, OP | not the resolver. Invalidated Assumption: a Risk or Issue Derives From it | no | [D-47] [call C24] |
| New, Active | Closed (Withdrawn) | PL, OP | reason | no | [call C1] |
#### 4.9 Test Plan
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Active | SV | a Release iteration is created | no | [D-84] [call C12] |
| Active | Closed | SV | the Release is Deployed (Completed) or Abandoned | no | [call C12] |
#### 4.10 Test Suite
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | In Planning | SV, VE | a Feature is created (Feature kind), or the project is created (Regression kind) | no | [D-84] [call C13] |
| In Planning | In Progress | SV | the first run includes the suite | no | [call C12] |
| In Planning, In Progress | Closed | SV, PL | its Feature is Closed or Removed. The regression suite never closes | no | [call C12] |
#### 4.11 Test Case
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Design | CA, VE, AN | Test Type, a Tests link | no | [call C1] |
| Design | Ready | CA, VE | Steps or Automation Ref | no | [call C1] |
| Ready | Closed (Superseded) | CA, VE | a successor Supersedes it. On a sealed member: a scope change under the seal level | AP-SEAL under S1 | [call C1] [D-72] |
| Ready | Closed (Retired) | PL | every tested item is Closed or Removed, or a reason | no | [call C1] |
| Design | Closed (Void) | the author | none | no | [call C1] |
#### 4.12 Shared Steps
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Design | CA, VE | Steps | no | [call C12] |
| Design | Ready | CA, VE | none | no | [call C12] |
| Design, Ready | Closed | PL, VE | no Ready Test Case uses it | no | [call C12] |
#### 4.13 Shared Parameters
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Active | CA, VE | Parameters | no | [call C12] |
| Active | Closed | PL, VE | no Ready Test Case references it | no | [call C12] |
#### 4.14 Acceptance Criterion
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Design | AN | Statement, a Tests link | no | [call C1] |
| Design | Ready | MA | in the same approval as its story, or alone for a later criterion | AP-AC | [D-83] |
| Ready | Closed (Superseded) | AN, VE | a successor Supersedes it. On a sealed member: a scope change under the seal level | AP-SEAL under S1 | [D-61] [D-72] |
| Ready | Closed (Retired) | PL | the tested item is Closed or Removed, and the criterion is not a regression criterion | no | [call C1] [call C15] |
| Design | Closed (Void) | the author | none | no | [call C1] |
#### 4.15 Decision
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Draft (ADR) or Proposed | AN, PL, MA | Tier = Decision cannot be Draft | no | [call C1] |
| Draft | Proposed | AN, PL | ADR: Context, Consequences, Confirmation | no | [call C1] |
| Proposed | Approved | MA | ADR content becomes read-only | AP-DEC | [D-83] [D-61] |
| Proposed | Deferred, and back | PL, OP | reason | no | [call C1] |
| Proposed | Closed (Rejected) | OP | none | no | [call C1] |
| Approved | Implemented | VE | every item that Implements it is Closed, or the Confirmation check passes | no | [call C1] |
| Approved, Implemented | Closed (Superseded) | SV | a successor of the same Tier is Approved and Supersedes it | no | [D-61] |
| Approved, Implemented | Closed (Obsolete) | OP | reason | AP-FORCE | [call C1] |
#### 4.16 Risk
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AN, PL, CA | Probability, Impact | no | [call C1] |
| New | Active | PL | Response Strategy. Risk State = Open | no | [call C1] |
| Risk State Open | Mitigated | VE | a Mitigates link from a Closed work item or an Approved Decision | no | [call C1] |
| Risk State Open | Materialized | AN, VE | a Related link to a Bug, Production Bug or Issue | no | [D-93] |
| Risk State Open or Materialized | Accepted | MA | none | AP-RISK | [D-83] |
| Risk State any | Retired | PL | the cause is gone, reason | no | [call C1] |
| Active | Closed | VE | Risk State Mitigated, Accepted or Retired, or Discharged By a criterion or test with a latest Met or Pass | no | [call C1] |
| New | Closed (Rejected) | PL, OP | Disposition | no | [call C1] |
#### 4.17 Constraint
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AN | Constraint Kind | no | [call C1] |
| New | Approved | MA | Success Metric: Measure and Target | AP-CON | [D-83] |
| New | Closed (Rejected) | OP | none | no | [call C1] |
| Approved | Closed (Superseded, Obsolete, Void) | SV | a same-kind successor is Approved and Supersedes it, or a Change Request Removes it at Merged | AP-CR on the Change Request | [D-61] [call C1] |
#### 4.18 Change Request
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Proposed | PL, AN, MA, CA | Decided By, and at least one Adds, Modifies, Removes or Amends link | no | [D-61] [call C1] |
| Proposed | Approved | MA | none | AP-CR | [D-83] |
| Proposed | Closed (Rejected) | OP | none | no | [call C1] |
| Approved | Closed (Merged) | SV | every target revised after the approval. Plan Revision + 1 | no | [call C1] |
| Approved | Closed (Revoked) | OP | reason | AP-FORCE | [call C1] |
#### 4.19 Waiver
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Proposed | PL, MA, VE | Rule, Justification, Expires. Release check: Applies To Release | no | [D-96] |
| Proposed | Approved | MA | the approver is not the working agent | AP-WV | [D-83] [D-96] |
| Proposed | Closed (Rejected) | OP | none | no | [call C1] |
| Approved | Closed (Expired) | SV | Expires reached. The check reads fail again | no | [D-96] [call C1] |
| Approved | Closed (Revoked) | OP | reason | no | [call C1] |
#### 4.20 Lesson
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Proposed | CU, CA, VE | Statement. Improve and Sustain: Learned From or Source Event | no | [D-97] |
| Proposed | Approved | MA | content becomes read-only | AP-LES | [D-83] |
| Approved | Promoted | MA | a Skill Lesson Derives From it, born Approved | AP-LES | [D-83] [call C1] |
| Approved, Promoted | Closed (Superseded, Obsolete) | MA | reason | AP-LES | [call C21] |
| Proposed | Closed (Rejected) | OP | none | no | [call C1] |
#### 4.21 Deferred Work
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Open | CA, PL, AN | Activation Trigger, and a Carries link from the deferring item | no | [D-63] |
| Open | Activated | PL | trigger met. A new work item Derives From it | no | [D-63] [call C10] |
| Activated | Closed (Done) | SV | the derived item is Closed as delivered | no | [call C10] |
| Open | Closed (Won't do, Superseded) | PL, OP | reason. An Invariant At Stake needs OP | no | [call C10] |
#### 4.22 Execution Gate
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | PL, AN, OP | Gate Kind, Definition, Scope | no | [D-63] |
| New | Active | PL | at least one Gates link, or Scope = Project | no | [call C16] |
| Active | Active (outcome Hold or Redirect) | VE, or OP if Human Required | gate-decision event. Redirect needs a Change Request | AP-GATE if Human Required | [call C16] [D-110] |
| Active | Closed (Passed) | VE, or OP if Human Required | outcome Go | AP-GATE if Human Required | [call C16] [D-110] |
| Active | Closed (Killed) | OP | outcome Kill. A Change Request Removes the gated items | AP-CR | [call C16] |
| New, Active | Closed (Superseded, Void) | PL, OP | reason | no | [call C16] |
#### 4.23 Feedback
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Proposed | SR, CA, any sub-agent (Outbound). SV intake (Inbound) | report bundle (§10). The Screener redacts it | no | [D-67] [call C18] |
| Proposed | Filed | SV | the operator approved the exact text in the web UI. Filed with the operator's token | AP-FILE | [D-68] |
| Filed | Received, Accepted | SV | a maintainer-only signal on the public issue | no | [D-68] [call C18] |
| Received | Closed (Declined) | SV | a maintainer-only signal | no | [call C18] |
| Accepted | Released | SV | a published release names the fixed version | no | [D-65] [call C18] |
| Released | Closed (Verified) | VE, OP | re-run on the upgraded version. The issue author confirms | no | [D-66] [D-68] |
| Released | Filed | OP | the issue author reopens | no | [D-68] |
| Proposed | Closed (Rejected, Duplicate, Converted) | OP | reason. Local tool: Proposed to Accepted by OP, Closed (Retired) later | no | [call C18] |
| Filed | Closed (Withdrawn) | OP | the author closed the issue | no | [call C18] |
#### 4.24 Document (kind Prompt)
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Draft | AN, PL, CU | Prompt Kind, Body, Epic for a Phase prompt | no | [D-111] |
| Draft | Approved | MA | the scans pass | operator approval | [D-111] [call C54] |
| Approved | Superseded | SV | an approved successor Supersedes it | no | [D-111] |

## 5. Links

Topology: tree = one parent, no cycles. dependency = directed, no cycles. network = no direction. directed = direction, cycles allowed. [call C1]
"Work" = Epic, Feature, User Story, Task, Bug, Production Bug. Spike is named where a rule allows it. Brackets name a kind. "Read by" names the rules and gates that read the link. [call C27]

| Link (forward / reverse) | Origin | Topology | Source | Target | Cardinality | Read by | Tag |
|---|---|---|---|---|---|---|---|
| Child / Parent | ADO | tree | Epic, Feature, User Story, Bug, Production Bug, Spike | Feature of Epic. User Story, Spike of Feature. Bug of User Story, or of Feature at Cause Integration. Task of User Story, Bug, Production Bug, Spike | one parent per child | hierarchy, wbs-done, slices-closed, G-TRACE work leg | [D-45] [D-64] [D-88] [call C1] |
| Related | ADO | network | any | any | many | Risk Materialized only | [D-93] [call C24] |
| Successor / Predecessor | ADO | dependency | predecessor: Work, Spike, Issue, Decision, Risk | successor: Work, Spike, Issue[Question], Decision | many | claimability, active Dependency and Impediment | [D-106] [call C27] |
| Duplicate / Duplicate Of | ADO | tree | Bug, Production Bug, Feedback | the same type | one original | Closed as Duplicate | [call C27] |
| Tests / Tested By | ADO | dependency | Test Case | Task, Bug, Production Bug, User Story, Constraint, Decision, Risk, Issue[Assumption], Spike, Acceptance Criterion | a Task: 1 or more. A case: many | rule T | [D-85] [D-86] |
| Tests / Tested By | ADO | dependency | Acceptance Criterion | one User Story[Requirement, Non-functional], Constraint or Feature, plus a Bug for a spec gap | a criterion: exactly 1 subject | acs-met, G-TRACE, story Closed | [D-61] [call C15] |
| Test Case / Shared Steps | ADO | dependency | Test Case | Shared Steps | many | none | [D-84] |
| References / Referenced By | ADO | dependency | Test Case | Shared Parameters | many | none | [D-84] |
| Derives From / Derived Into | TAF | directed | see the list below | see the list below | many | D-80 split, D-92, D-95, Lesson Promoted, Deferred Work | [D-80] [D-92] [D-95] |
| Mitigates / Mitigated By | TAF | directed | Work, Spike[Experiment, PoC], Decision, Test Case, Acceptance Criterion, Constraint, Issue[Assumption], Lesson[Convention] | Risk | many | Risk Mitigated | [D-61] [call C27] |
| Implements / Implemented By | TAF | directed | Work | Decision, Constraint, User Story[Requirement, Non-functional], Issue[Assumption], Acceptance Criterion | many | G-TRACE decision leg, Decision Implemented | [D-92] [call C27] |
| Satisfies / Satisfied By | TAF | directed | Work, Spike[PoC] | User Story[Requirement, Non-functional], Constraint, Acceptance Criterion | many | none in v1 | [D-61] [call C25] |
| Discharges / Discharged By | TAF | directed | Test Case, Acceptance Criterion | Risk, Issue[Assumption, Question], Spike[Hypothesis]. Never Issue[Dependency, Impediment] | many | risks-discharged, Risk Closed | [D-61] [call C27] |
| Supersedes / Superseded By | TAF | dependency | any | the same type and the same kind (Tier, Story Kind, Constraint Kind, Lesson Kind, Spike Kind, Issue Kind, Gate Kind) | one successor | immutability, Closed as Superseded | [D-61] |
| Adds, Modifies, Removes / Added By, Modified By, Removed By | TAF | directed | Change Request | Work, Spike, Constraint, Acceptance Criterion, Test Case, Risk, Issue, Deferred Work, Execution Gate | 1 or more targets in total | Merged, Cut, rel-crs-merged | [D-61] [call C27] |
| Amends / Amended By | TAF | directed | Change Request | Decision[Decision tier]. An ADR-tier target is refused | many | Decision change rule | [D-61] [D-114] |
| Waives / Waived By | TAF | directed | Waiver | any item in the rule's population | 0 or more. None = the whole rule | every waivable check | [D-96] [call C35] |
| Decided By / Decides | TAF | directed | any | Decision | many | Won't fix, Change Request, G-TRACE, Issue answer that changes scope | [D-92] [D-94] |
| Found In / Revealed | TAF | directed | Bug, Production Bug | Bug: Acceptance Criterion, Test Case, Task, User Story (each story of an integration gap). Production Bug: User Story | Production Bug: 1 or more, 0 only for cause Environment | Triaged, defects-closed | [D-112] [D-64] |
| Learned From / Taught | TAF | directed | Lesson[Improve, Sustain] | Bug, Production Bug, Decision, Risk, Feature, User Story, Task, Spike | 1 or more, or a Source Event | Lesson create | [D-97] [call C27] |
| Split From / Split Into | TAF | directed | any work item | the same type | one original | outcome Split | [call C29] |
| Carries / Carried By | TAF | directed | Work | Deferred Work | one carrier | deferred-work-carried advisory | [D-63] |
| Gates / Gated By | TAF | directed | Execution Gate | any live item | many | gate check | [D-63] [call C16] |

Derives From endpoints, kind-aware. [D-61] [call C27]
- User Story[Requirement, Non-functional] to: Decision, the first split story, Constraint, Issue[Assumption, Question], Spike, Bug or Production Bug (requirement gap), Feedback[Inbound]. [D-80] [D-95] [call C27]
- Constraint to: Decision, Constraint, Issue[Assumption], Spike. Acceptance Criterion to: Decision, Constraint. [call C27]
- Decision to: Decision (an ADR from a Decision-tier item), Spike, Issue[Question]. Issue to: Decision, Issue[Assumption]. [call C27]
- Risk to: Issue[Assumption] (an invalidated assumption). Spike[Experiment, PoC] to: Spike[Hypothesis]. [call C24] [call C11]
- Lesson[Skill] to: Lesson[Improve, Sustain, Convention]. Any work item to: Deferred Work (activation), Feedback[Inbound] (intake). [D-63] [call C39]

Other link rules.
- Artifact links (not work links): commit, pull request, branch, tag, build, document page, hyperlink. [call C1]
- The Branch artifact link binds an item to its one branch. It is set at the first claim and kept on takeover. [D-101] [call C50]
- Dropped Agile link types: Affects (CMMI only) and the cross-organization links. One project lives on one home server. [D-05] [call C1]
- A kind-aware endpoint is checked at write and swept by G-REL. A supersede across kinds is refused. [D-61]
- An item-reference field is checked like a link by G-IDS. [call C20]

### 5.1 Measuring link use

- No census of link use in field data exists. This document therefore names no zero-use link from data. [call C26]
- Each preview import counts links per type in its fidelity report. The control plane counts live links per type. [D-40] [call C26]
- A link type with zero use across the field imports, and no v1 rule that reads it, is proposed for removal as a process change. [D-83] [call C26]
- Satisfies is the one candidate today. 06 read it only in the work leg of non-functional constraints. D-62 moved that population to stories, whose work leg is the parent link. No v1 rule reads it. [D-62] [call C25]
- If Satisfies is dropped, the importer maps tamheed `satisfies` to Implements. [call C25]
- The new links (Split From, Carries, Gates, Shared Steps, References) have no field data by construction. That alone is no reason to drop them. [call C26]
- The share of Related links is measured too. A high share points at a missing typed link. [call C24]

## 6. Backlog, iterations and releases

### 6.1 Backlog, mode and cadence

- One ranked product backlog per project. Each linked repo is an Area Path. A per-repo backlog is a filtered view. [D-75] [D-09]
- Each project runs in Flow mode (no sprints) or Sprint mode. [D-73]
- Imported tamheed projects start in Flow mode. A switch needs AP-MODE. A switch back to Flow needs no Active sprint. [D-73] [call C29]
- One fixed sprint length per project. Sprints run back to back. All dates use the project time zone. [D-76] [call C29]
- No named teams in v1. One implicit team per project. [D-50]

### 6.2 Sprint lifecycle

- States: Planned, Planning, Active (sealed), Review, Closed, Cancelled. Iterations are not work items, so their end states keep these names. [call C29]
- Seal needs AP-SEAL, the Definition of Ready of each member, the capacity check, and a parent Release in Sprint mode. [D-83] [D-51] [call C28]
- Definition of Ready default: source fields set, at least one Ready Acceptance Criterion for a requirement story, an Original Estimate in hours. [call C48] [D-77]
- The server moves Active to Review at the end date. After downtime it catches up at start and journals both times. [call C29]
- Review never stalls work. Late work is marked late. Sprint N+1 may be sealed while N is in Review. [call C29]
- Close needs AP-CLOSE, an outcome for every member, and the sprint report. Cancel needs AP-CANCEL. [D-83] [call C29]
- The Scrum Master prepares the seal and close approvals, flags unplanned work and drift, writes the sprint report and proposes each outcome with the Verifier. The main agent asks the operator. [D-117] [D-118]
- Members: User Story, Spike and Production Bug. A Bug is a member per §7.1. Tasks and criteria follow their parent. [D-89] [D-90] [call C29]
- Never members: Epic, Feature and every off-backlog type. [call C29]

### 6.3 Seal levels and membership

| Level | Add a member | Remove a member | Change a member's scope | Tag |
|---|---|---|---|---|
| S1 Strict (default) | AP-SEAL | AP-SEAL | AP-SEAL | [D-72] |
| S2 By reason | agent reason, journaled, flagged unplanned | agent reason, journaled | agent reason, reported as drift | [D-72] [call C29] |
| S3 Change control | Change Request Adds | Change Request Removes | Change Request Modifies | [D-72] [call C29] |

- A Severity 1 Bug or Production Bug joins at once as "unplanned urgent". The operator approves it afterwards. A rejection returns it to the backlog. [D-72]
- The seal writes a baseline once: member ids and revisions, Original Estimates, ranks, and criterion ids and revisions. [call C29]
- A membership event is one row per change: added, removed, carried in, or dispositioned. It holds actor, channel and approval reference. Current membership is derived. The server writes every event. Consumer agents never move items between sprints. [call C29] [D-120]
- Outcomes: Done (Closed as delivered while a member), Carried, Returned, Split, Cut, Cancelled. Each membership ends with exactly one. [call C29]
- At close the Scrum Master, with the Verifier, proposes Carried when the item is still high on the backlog and has fewer than 3 carries. Otherwise it proposes Returned, or Split when part is done. The Planner fits carried items into the next sprint's hours. The operator approves the whole set at the close gate, and a mid-sprint move under the seal level. [D-120]
- Cut needs a Change Request that Removes the item, in every seal level. [call C29]
- When a claimed item leaves the Active sprint, the main agent asks its agent to push and write a handoff. The claim becomes Paused, the hard block stops new edits on that branch, and the branch stays. Work resumes when the item is in an active sprint again. [D-119] [call C56]

### 6.4 Claims, branches and the hard block

- One active claimer per item, server-wide across machines. The server enforces one active claim per agent session. Column limits are advisory. [D-102] [D-49]
- A claim sits on a User Story, Spike, Bug or Production Bug. One agent owns a story and does its Tasks on its branch. Parallel work inside a story means a split. [D-101]
- An item is claimable only when every predecessor is merged into the integration branch. The operator may allow stacking per item through Stacking Allowed (bool, operator only). [D-106] [call C51]
- Claiming creates or reuses one branch per item: `feature/<ID>-<slug>` for a story or spike, `bugfix/` for a Bug, `hotfix/` for work on a Hotfix. [D-101] [call C49]
- The merge target is the project's integration branch: develop by default, main for tag-only repos. On a Hotfix it is the hotfix branch, and the merge-back carries it to the integration branch. [D-114] [D-103] [call C49]
- A claim record holds item, actor, session, machine, branch, worktree id, start, heartbeat, lease end, end, end reason, the claim it took over, and its state (Active, Paused, Expired, Ended). [D-102] [D-104] [D-119] [call C50] [call C56]
- The session keeps the claim alive by heartbeat. After expiry another agent may take over the same branch and the last handoff. [D-102]
- The loop's picker claims atomically, so parallel loops never take the same item. A loop parks an item that waits for an approval. [D-102] [D-41]
- On one machine the connector creates one git worktree per claimed item. [D-104]
- Agents push the branch at every progress event. The mirror pins every evidence commit under its own refs. [D-107]
- A hook blocks the merge of the pull request until the Verifier passed it. The consumer agent then merges its own pull request. [D-105]
- Without an active work item, source edits and commits are blocked. Docs, specs and plans stay free. [D-57]
- Connector settings, hook scripts, MCP files and the pointer section are protected unless an item is active or the operator approves. [D-70]
- The hard block refuses commits on a branch not bound to the session's item, direct commits to the integration branch and main, and work outside the bound worktree. [D-101] [D-104]
- Sprint mode: the active item is a member of the Active or Review sprint, or on a stabilization list, and its Area Path is the repo. Flow mode: it is Approved or Active. [call C43]

### 6.5 Release iterations

- A release is a group of sprints that deploys to production. It is an iteration of kind Release, parent of its sprints. [D-45] [call C28]
- In Flow mode a Release has no child sprints. Its scope comes from verified items and commits. [D-73] [call C28]
- Kind Hotfix: no sprints, for a Severity 1 Production Bug at once. Kind Patch: no sprints, for feedback accepted on the same day. [D-65] [call C30]
- One repo row per Area Path in scope: version, branch, base tag, tag, tag commit, deployed time. A version is never reused. [call C28]
- Scope: the Done members of the child sprints plus the stabilization list, cross-checked with the pushed commits between the tags. [D-56] [call C28]
- The stabilization list holds Bugs found by the regression run and Production Bugs the operator schedules on a Hotfix or Patch. [D-45] [call C28]

| State | Entered when | Who | Tag |
|---|---|---|---|
| Planned | created with dates, goal and kind | PL, OP | [call C28] |
| Active | the first child sprint is sealed. Flow mode: the start date | SV | [call C28] |
| Stabilizing | a release or hotfix branch is reported. Tag-only: the Planner starts stabilization on main | SV, PL | [D-78] [call C31] |
| Ready | every blocking release check passes. It returns to Stabilizing when one fails again | SV | [D-22] [call C28] |
| Go | AP-GO: version confirmed, notes approved in both languages | MA | [D-83] [D-52] [D-81] |
| Shipped | the tag is reported on main for every repo row. Shipped In rows are written | SV | [D-78] [call C28] |
| Deployed | a deployment is reported for every repo row | CA, OP | [call C28] |
| Abandoned | branch deleted without a tag, or cancel | OP | [call C28] |

- Git flow first: release and hotfix branches, tags on main. A repo without git flow uses tag-only mode: a tag on main marks a release. [D-78] [F-16]
- In tag-only mode a tag made without Go still ships the release, with the checks run after the fact and an "unapproved tag" advisory. [call C31]
- A hotfix keeps a merge-back advisory open until the integration branch has it. [call C28] [D-114]
- Version proposal: any Breaking Change = major, any requirement story = minor, otherwise patch. Hotfix and Patch are always patch. The operator confirms or overrides at Go. [D-52] [call C32]
- Release notes come in English and Arabic. Both are required and approved at Go. The Curator drafts them from scope items. [D-81] [call C28]

### 6.6 Release checks

| Check | Population | Fails when | Tag |
|---|---|---|---|
| rel-scope-verified | items in scope | any is not Closed as delivered. Resolved counts as open | [call C28] |
| rel-defects-closed | Severity 1 and 2 Bugs whose parent is in scope, and Production Bugs whose Found In story is in scope | any is not Closed | [D-45] [call C28] |
| rel-crs-merged | Change Requests that change an item in scope | any is not Closed as Merged | [call C28] |
| rel-acs-met | live Acceptance Criteria that Test an item in scope | a latest verdict is not Met | [D-61] [call C28] |
| rel-regression-passed | the regression suite in the Area Paths in scope | a case has no Pass in the latest run on the release ref | [D-45] [D-91] [call C28] |
| rel-sprints-closed | child sprints (Release kind only) | a child sprint is not Closed | [call C28] |
| rel-notes-approved | notes in English and Arabic | a language is missing or not approved | [D-81] |
| rel-ci-green (opt-in) | pipeline runs for the release ref | the latest run failed | [call C28] |
| rel-production-bugs | open Severity 1 and 2 Production Bugs in the release's Area Paths | any is open, unless an approved Waiver names this release | [D-113] [D-96] |

- An empty population reads indeterminate and blocks Go. [D-22]
- The regression run is a test run under the Release's Test Plan, against the regression suite. [D-84] [D-91]
- Any release check can be waived only through an approved Waiver that names the release and the check. [D-96]

## 7. Bugs

### 7.1 Placement and membership

| Case | Placement | Membership | Tag |
|---|---|---|---|
| Bug found in a sprint | child of the User Story it breaks. Its fix Task is a child of the Bug | see the next rows | [D-45] |
| Parent story open (New to Active) | stays under the story | follows its parent, like a Task. No seal approval | [D-90] |
| Parent story Resolved | the Verifier moves the story back to Active | follows its parent | [call C1] |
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
| Design gap | an Issue[Question] plus a Change Request that Amends or a successor that Supersedes the Decision. Code fixes are Bugs under the stories | the amended decision approved, then the Bugs | rework, decision-quality count | [D-64] |
| Environment | a Task or Issue[Impediment], not a Bug. A Bug already open closes as Converted | the Task's rule T | neither | [D-64] [call C34] |

- The reporter or the Analyst proposes the cause at triage. The Verifier or the operator confirms it at Closed, never the Analyst. [D-64]
- A change to requirement gap during the fix re-parents the open fix Tasks to the new story, journaled. The Planner proposes the new story's estimate in hours. [call C33] [D-116]
- After deployment, a requirement gap stays a Production Bug until the new story is approved. Its Found In then points at the new story. [call C33]
- A change of cause away from Integration re-parents the Bug to one story. [call C33]
- A specification-gap criterion on a Closed story needs AP-AC. It first Tests the Bug, so a Closed Feature does not fail acs-met. When the Bug is verified it also Tests the story and stays as a regression criterion. [D-83] [call C15]

### 7.3 Rule T (tested proof)

- An item passes rule T when a Test Case Tests it and the latest result of each is Pass. [D-85]
- CI or the Verifier wrote each result against the latest commit linked to the item or its Tasks, or a later commit on that branch. [D-85] [call C1]
- The claiming agent never writes a result. A Pass older than the latest commit does not count. [D-85] [call C1]
- Rule T applies to Task, Bug and Production Bug. [D-85]
- D-103 tightens rule T for verified states: the passing run is taken against the merge commit and recorded with verified_by = ci. A branch pass supports Resolved and Task Closed only. [D-103] [D-114]
- Only CI, the Verifier or the operator write verdicts, so an agent's own Met never advances a requirement. [D-114] [D-85]
- Every Task needs at least one Test Case. A Documentation or Research Task uses an inspection result by the Verifier. [D-86]
- The server reads commits from its read-only mirror and pins evidence commits under its own refs. Evidence cites pushed work only. [D-56] [D-107]
- A consumer without CI attaches the command, output and commit as evidence. The Verifier re-runs it where a runner exists. [D-17] [call C1]

### 7.4 Regression membership

- Every fixed bug's reproducing Test Case is flagged Regression. The Verifier may opt one out with a reason. [D-91]
- The regression suite is the Test Suite of every Ready Test Case with Regression = true. [D-84] [D-91]

## 8. Gates and readiness

- Each check returns pass, fail, waived or indeterminate, with its population. An empty check never reads as a pass. [D-22]
- An empty population reads indeterminate, unless a recorded omission covers it. Indeterminate blocks wherever the check blocks. [D-22] [call C22]
- v1 runs the 8 gates and the 7 blocking rules below, plus the execution-gate check. The 29 advisories are opt-in per process template. [D-22] [D-63]
- Special indeterminate readings: G-PROGRESS before any verdict reads "not started". A requirement story with no live criterion is indeterminate at Closed. An empty regression suite blocks Go. [D-22] [call C1] [call C28]
- The judgment gates of tamheed become Verifier advisories, named as advisory. [call C1]

| Check | Kind | Population | Fails when | Tag |
|---|---|---|---|---|
| G-IDS | gate | all links, item-reference fields, verdict and result records, membership events | an endpoint is missing | [D-22] [call C20] |
| G-DEC-STATUS | gate | Decisions | a state is outside the set, or Tier Decision is in Draft | [D-22] [call C1] |
| G-REQ-SRC | gate | requirement stories | Source Kind is empty or Source Span is blank | [D-22] [D-62] [call C1] |
| G-TRACE | gate | live MVP requirement stories | no parent Feature, no Ready Acceptance Criterion that Tests it, or no decision leg (Implements, Derives From or Decided By) | [D-22] [D-62] [D-92] [call C1] |
| G-SET | gate | each required type and kind of the process | a required kind has no item and no recorded omission | [D-22] [call C22] |
| G-PROGRESS | gate | live Acceptance Criteria, once any verdict exists | a live criterion has no verdict | [D-22] [D-61] [call C1] |
| G-COMPLETE | gate | text fields of live items | a placeholder remains, or a clarification marker cites no live Issue[Question] | [D-22] [call C1] |
| G-REL | gate | all links | a link breaks the kind-aware endpoint table of §5 | [D-22] [D-61] [call C1] |
| decisions-approved | blocking | live Decision[Decision] | any is Proposed | [D-22] [call C1] |
| adrs-approved | blocking | live Decision[ADR] | any is Draft or Proposed | [D-22] [call C1] |
| acs-met | blocking | live Acceptance Criteria that Test an item in scope (project, Epic, Feature) | a latest verdict is not Met | [D-22] [D-61] [call C1] |
| defects-closed | blocking | Severity 1 and 2 Bugs whose parent is in scope, and Production Bugs whose Found In story is in scope | any is not Closed | [D-22] [D-45] [D-88] [call C1] |
| risks-discharged | blocking | Active Risks with Risk State Open or Materialized | one has no Discharged By link | [D-22] [call C1] |
| slices-closed | blocking | an Epic's child Features | any is not Closed or Removed. Resolved counts as open | [D-22] [call C1] |
| wbs-done | blocking | an Epic's or Feature's descendant stories, Bugs, Spikes and Tasks, except Deferred | any is not Closed or Removed | [D-22] [call C1] |
| execution-gate | blocking, added by D-63 | Active Execution Gates that gate the item | the latest outcome is not Go | [D-63] [call C16] |
| rule T | transition | Test Cases that Test the item | §7.3 | [D-85] [call C1] |

- Blocking rules run at query time and on the Resolved to Closed move of an Epic or Feature. [call C1]
- A blocking rule can be forced only with AP-FORCE. The force writes its own audit event. [D-83] [call C1]
- A Waiver turns a fail into waived for its Waives targets. Without Waives links it covers the population at approval time only. Items that join later are not waived. [D-96] [call C35]
- An expired or revoked Waiver stops waiving at once. [D-96] [call C1]
- Release checks are in §6.6. [D-22]

## 9. Journal and history

- Every write creates a revision with actor, session, channel and time. Nothing is deleted. An item ends Closed and is superseded, never erased. [D-31] [call C1]
- Create and update are separate operations. Each write returns a marker: inserted, updated or unchanged. [call C38]
- Verdict records (criteria) and result records (tests) append. The latest counts. Each holds the writer, its class (human, agent, ci), the method, the commit, evidence and the run id. [D-61] [D-85] [call C14]
- Membership events, gate decisions, claim records, PR checks, handoffs and cost events append to the typed journal. [call C29] [D-102] [call C51] [D-42] [D-43]
- At compaction and stop the connector asks for a handoff. Without one, the server writes it from the journal. [D-42]
- An approval record holds the code, item, revision, answer, channel (web or chat), host and time. The journal records the channel of each approval. [D-34] [call C36]
- Chat approvals are trusted for every gate. When a host's contract check fails, chat approval is off for that host and the brief says so. Web approval always works. [D-34] [D-74]
- One id namespace per project across all types. An id is never reused. Source Alias keeps the tamheed id. [call C23]
- A recorded omission marks a required type and kind as absent on purpose, with a reason. Recording one is a process change. [call C22] [D-83]
- Related is the one untyped escape hatch. No rule reads it except Risk Materialized. [D-93] [call C24]
- A Closed sprint is read-only. Corrections are compensating events. [call C29]
- Git export: one deterministic JSONL file per table, rows sorted by id. Commits follow write batches, at most one per minute per project, in the server's own snapshot repo. [D-38] [D-03]
- The export is byte-stable: canonical JSON with sorted keys, UTF-8 and LF. An idle round trip gives zero diff. [call C37]

## 10. Feedback channel

- Feedback is a governed channel. Each feedback the operator accepts as the product owner leads to a new release. [D-63]
- Reports reach the product through the issue form of the product's public code repo. Security reports use private vulnerability reporting. [D-67] [D-69]
- An Outbound Feedback item lives in the server catalog, not in a tenant store. An optional Project Ref names the project that raised it. [call C18]
- The Screener builds the bundle (§3.23) and redacts tenant data, paths, tokens and personal data. Work item content never leaves. [D-67] [call C18]
- The operator approves the exact text in the web UI behind a login. The server then files it with the operator's token (issues scope, stored per machine). A chat approval is not enough. [D-68]
- A client acts only on maintainer-only signals. Only the issue author verifies or reopens. The client tracks the issue number returned at filing. [D-68] [call C18]
- A released fix that nobody can re-run stays Released until the operator or a Verifier confirms it. No automatic close. [D-66]
- A Local tool item is never filed. The operator accepts it, and it closes as Retired. [call C18]
- Product side, after v1: an intake adapter on the product's own project polls new issues and creates Inbound Feedback in Proposed. [call C39]
- Inbound text is untrusted. Only a read-only triage agent reads it. The brief shows counts and issue numbers only. [call C42]
- Triage converts accepted feedback. Defect becomes a Production Bug. Docs or Friction becomes a Task or Bug. Feature request becomes a requirement story. The new item Derives From the Feedback, which closes as Converted. [call C39]
- Feedback accepted on the same day ships together in one Patch release. Severity 1 ships in a Hotfix at once. A feature request ships in a normal Release. [D-65] [call C45] [call C32]

## 11. Boards and metrics

- One board per backlog level plus a sprint taskboard. Columns are states, with editable labels in English and Arabic. [D-54] [D-19]
- Resolved shows as "Claimed" and Closed as "Verified". On the taskboard a Task's Closed shows as "Done". [D-54] [call C41]
- Off-backlog types have no board in v1. Removed is off every board. Production Bug Triaged sits in the Ready column. [call C41]
- Column WIP limits are advisory. The server enforces one active claim per session. [D-49]
- Swimlanes are derived: Expedite (Severity 1 Bug or Production Bug, unplanned urgent), then one lane per repo. [call C41]

| Metric | Definition | Tag |
|---|---|---|
| Velocity | verified hours (§2.1), split into new work and rework | [D-77] [call C4] |
| Capacity | hours per member per day, times working days, per sprint | [D-51] |
| Burndown | Remaining Work hours against the baseline, with the capacity line | [D-77] [call C47] |
| Claim debt | Original Estimate hours of members in Resolved at sprint end | [D-77] [call C47] |
| Flow metrics | scope drift, carry-over, cumulative flow, cycle time, lead time from creation, claim-to-verify time, verification failure rate, approval wait, throughput | [call C47] |
| Cost | per agent, item and sprint. Daily and monthly budget per project. Warning at 80%. At 100% paid models stop and local models run until the operator raises it | [D-43] |
| Host cost | included when the connector can read it. The rest is marked "Tamheed Agile Factory only" | [D-53] |

- Every metric shows its population. No members reads "no data", never 0. [D-22]
- The session brief carries at most three metric lines. [D-30] [call C46]
- Control-plane views plus an OpenTelemetry export without titles or text. [D-18] [call C47]

## Appendix A. Coverage of the operator decisions

| Rows | Applied in, or N/A |
|---|---|
| F-01, F-11 | §2.2 uses the roles. The rest is N/A: product-level design and the agents sub-project |
| F-02, F-05, F-17 | §9 (one store and id namespace per project, export). Isolation, backup, restore and upgrades are N/A: server core sub-project |
| F-03, F-13, D-07, D-11, D-14, D-58 | N/A: connectors sub-project |
| F-04, F-08, D-21 | §3, §4 and §5 |
| F-06, D-18 | §11. The views and telemetry are N/A: web control plane sub-project |
| F-07, D-24, D-32 | N/A: documentation and tests run through all sub-projects |
| F-09, D-19 | §11 (bilingual labels), §6.5 (notes). The UI is N/A: web control plane sub-project |
| F-10, D-08, D-27, D-28, D-35, D-37 | N/A: agents sub-project |
| F-12, D-04, D-40 | §3.1 (Source Alias), §5.1 (link counts in preview imports). The utility is N/A: migration sub-project |
| F-14, F-15, D-13, D-20, D-33 | N/A: distribution sub-project. F-15 also §10 (the intake polls, no GitHub CI) |
| F-16, D-52, D-56, D-78, D-81 | §6.5, §7.3 |
| F-18, D-01 | N/A: product-level design (capability map, rationale) |
| D-02, D-17, D-47, D-48 | §2.2, §7.3. The pipeline is N/A: distribution sub-project |
| D-03, D-31, D-38, D-42 | §9, §4 |
| D-06, D-83 | §2.2, §4 |
| D-09, D-50, D-73, D-75, D-76 | §6.1 |
| D-10, D-29, D-41, D-57, D-70 | §6.4. Hooks are N/A: connectors sub-project. Adopt (D-41) is N/A: migration sub-project |
| D-12, D-16, D-34, D-74 | §9, §4. D-34 relaxes D-16 |
| D-05, D-15, D-26, D-87 | N/A: server core and connectors (home server, tokens, MCP revisions). D-05 also §5 (cross-organization links dropped) |
| D-22, D-92 | §8, §6.6 |
| D-23, D-36 | §3. D-61 to D-63 settle D-23. This document re-presents the model for D-36, see [open Q1] |
| D-25, D-39, D-55, D-79, D-82 | §3.1 |
| D-30, D-43, D-49, D-53, D-54 | §11, §6.4 |
| D-44, D-45, D-88, D-89, D-90 | §3.6, §7.1, §6.5 |
| D-46, D-60 | §5 (closed by D-85 to D-97), Appendix B |
| D-51, D-71, D-77 | §2.1 |
| D-59, D-98 | §3.5, §3.20. Onboarding is N/A: connectors sub-project |
| D-61, D-63, D-64, D-72, D-84 | §3 and §5, §3.21 to §3.23 and §10, §7.2, §6.3, §3.10 to §3.13 |
| D-62, D-80 | §3.4, §3.17, §8 |
| D-65, D-66, D-67, D-68, D-69 | §10, §4.23 |
| D-85, D-86, D-91 | §7.3, §7.4, §6.6 |
| D-93, D-94, D-95, D-96, D-97 | §3.16, §3.9, §3.8, §3.19 and §8, §3.20 |
| D-99, D-100 | N/A: build order and design location. This document is sub-project 1 |
| D-108, D-109, D-110, D-111 | §3.5, §4, §3.22, §3.25, §4.24 |
| D-115, D-116, D-117, D-118, D-119, D-120 | §2.1, §2.2, §4.8, §6.2, §6.3, §6.4, §7.2 |
| D-112, D-113, D-114 | §3.7, §6.6, §3.15, §6.4, §7.3 |
| D-101, D-102, D-104, D-106, D-107 | §6.4, §5, §7.3, §9. Hooks and worktrees are N/A: connectors sub-project |
| D-103, D-105 | §3.1, §4.3, §4.5 to §4.7, §7.3 |

## Appendix B. Dispositions of the review findings

Keys: 10-Qa.b = file 10, question a, finding line b. 05-Cn = the n-th correction bullet of the 05 verification section. 05-Mn = the n-th "missing knowledge" bullet.

| Key | Finding (paraphrased) | Disposition | Where or why |
|---|---|---|---|
| 10-Q1.1 | criteria and tests merged break criterion immutability | adopted | §3.14, own type [D-61] |
| 10-Q1.2 | verdicts key on the criterion only | adopted | §3.14 verdicts, §3.12 results |
| 10-Q1.3 | NFR off the backlog loses requirement rules | adopted | §3.4 [D-62] |
| 10-Q1.4 | Decision and ADR immutability must follow Tier | adopted | §3.15, Tier freezes [D-114] |
| 10-Q1.5 | scope change and waiver fuse two contracts | adopted | §3.18, §3.19 [D-61] |
| 10-Q1.6 | a waiver is rule, approver, expiry, reported waived | adopted | §3.19, §8 |
| 10-Q1.7 | gate as a field loses kind, outcome, scope, blocking | adopted | §3.22 [D-63] |
| 10-Q1.8, 10-Q1.9 | deferred work loses trigger, invariant and the carries edge | adopted | §3.21, §5 Carries [D-63] |
| 10-Q1.10, 10-Q1.11 | supersede across merged kinds, kind-specific endpoints | adopted | §5 kind-aware table [D-61] |
| 10-Q1.12 | lesson merge loses the confirm gate, the six learned-from targets, upstreaming, convention mitigates | adopted | §3.20, §5 (the six targets kept, plus three) |
| 10-Q2.1 | a defect need not break a story | rejected | D-45, D-88 to D-90 decide placement. D-64 causes cover gaps |
| 10-Q2.2a | keep severity and the blocking rule on open severe defects | adopted | §3.6, §8 defects-closed |
| 10-Q2.2b | make the defect parent optional | rejected | D-45 and D-64 require a parent. Only Production Bug has none (D-88) |
| 10-Q2.3, 05-C5 | feedback as metadata is too light, local tools governed as feedback | adopted | §3.23 (kind Local tool), §10 [D-63] |
| 10-Q2.4 | prompts as rows, with an approved kickoff guard | adopted | §3.25 [D-111] |
| 10-Q2.5 | stakeholder as metadata breaks provenance | adopted | §3.4: Requested By references a Stakeholder record [call C53] |
| 10-Q2.6, 05-M7 | list-valued fields from day one | adopted | §3.1 [D-82] |
| 10-Q2.7 | milestone as an iteration node | adopted | a dated label that never gates [call C2] |
| 10-Q2.8, 10-Q2.9 | Risk as its own type, work breakdown item to Task | adopted | §3.16, §3.5 |
| 10-Q3.1, 05-M1 | keep the claimed state, never done, a proposed decision never shown approved, guarded closing, force by the operator | adopted | §3.2 to §3.4, §8. Task has no claimed state of its own: rule T stands in (§7.3) |
| 10-Q3.2 | verdicts append, latest counts, commit, writer class | adopted | §9 |
| 10-Q3.3, 10-Q3.5 | one id namespace and its gate, recorded omissions | adopted | §9 [call C23], G-IDS, G-SET [call C22] |
| 10-Q3.4 | disposition, reason link, introduced and retired | adopted | §3.1 Disposition, Plan Revision stamps, Decided By |
| 10-Q3.6a | keep Related as the one untyped escape hatch | adopted | §9, §5 [call C24]. D-93 is its only rule |
| 10-Q3.6b | measure link use before adding custom link types | adopted | §5.1 [call C26]. Satisfies is the drop candidate [call C25] |
| 10-Q3.7, 05-C3 | do not copy the auto-advance trigger | adopted | §3.1, no triggers [call C40] |
| 10-Q3.8, 05-M4 | byte-stable export | adopted | §9 [D-38] [call C37] |
| 05-C1 | silent overwrite, create flag, write marker | adopted | §9 [call C38] |
| 05-C2, 05-C4, 05-C6, 05-C7, 05-C8, 05-C9, 05-C10, 05-M5 | file swap, user-scope install, stale tool listings, locks, release overhead and line ends, prompt-only discipline, graph tool, staged migration | adopted (other sub-project) | migration (D-40), connectors (D-87), server core (D-31, D-25), distribution, D-10. The export uses LF (§9) |
| 05-C11, 05-C12 | the unattended loop ran once on a fixture, adopt usage unknown | adopted | §6.4 parking [D-41]. Adopt is deferred [D-41] |
| 05-M2, 05-M3 | approved items superseded never edited, waivers reported waived, force audits itself | adopted | §3.14, §3.15, §8 |
| 05-M6 | a huge resume file led to handoffs | adopted | §9 handoff [D-42] |
| 05-M8 | measure, do not quote | adopted | §5.1 names no number without a census |
| 10-R2.Q1a | stakeholder as a provenance target | adopted | §3.4 [call C53] |
| 10-R2.Q1b | list fields, severe-defect rule, supersede never delete, measure each custom link | adopted | §3.1, §8, §9, §5.1 |
| 10-R2.Q1c | a Bug links the criterion it fails, criterion immutability locks its links | adopted | §3.6, §3.14 |
| 10-R2.Q1d | Lesson upstreamed-to, lessons-stranded, Convention mitigates Risk | adopted | §3.20 |
| 10-R2.Q2 | prompt documents with status, phase link, skill binding, scans, roster, emit refusal | adopted | §3.25 [D-111] |
| 10-R2.Q3a | redaction inside the approved text, a home for local-tool rows | adopted | §10, §3.23 [D-68] |
| 10-R2.Q3b | Production Bug Found In zero or many stories, open severe ones block the next release | adopted | §3.7, §6.6 [D-112] [D-113] |
| 10-R2.Q3c | Tier freeze, Amends refuses ADR, merge-commit verdicts by ci, integration branch per project, agent Met | adopted | §3.15, §7.3, §6.4 [D-114] |

## Appendix C. Design calls and open questions

### C.1 Design calls (proposals, not decisions)

| Id | Call | Source |
|---|---|---|
| C1 | Carry the states, fields, rules and workflows of 06 §3.6 and 09 §2 where no log row decides. Keep Removed on Epic, Feature, User Story and Task, as 06 Q1 option A did | 06, 09 |
| C2 | Phase = Epic, slice = Feature, work breakdown item = Task. A milestone is a dated iteration label that never gates | 06 Q4, 10 |
| C3 | Actor codes and sub-agent roles. The server (SV) moves items only by rule | 09 §2, 08 §3.2 |
| C4 | Verified hours = the baseline Original Estimate of Done members. Completed Work shows beside it | new |
| C5 | Backlog items carry an Original Estimate that the Planner proposes (D-116). Task sums replace it once Tasks exist. The server writes agent Completed Work. The operator enters own hours | 08 C8, recast by D-77 |
| C6 | Capacity members are the operator and the consumer agents, not the sub-agents | new |
| C7 | Priority runs from 1 to 4 | 06 §2.3 conflict |
| C8 | "Requirement story" means Story Kind Requirement or Non-functional | reading of D-62 |
| C9 | Source Kind gains the value Feedback | 11 §B |
| C10 | A parked item uses its Deferred state. Deferred Work holds deferred scope with no item yet. Activation creates an item that Derives From it | 09, D-63 |
| C11 | Spike Kind Hypothesis, closed through the Experiment or PoC that Derives From it | 10 Q1 |
| C12 | One Test Plan per Release of every kind, created by the server. Test Plan and Test Suite end in Closed. States of Shared Steps and Shared Parameters | D-84, D-79 |
| C13 | Plan and suite membership is a row or a query, not a link. Feature and regression suites are derived | new |
| C14 | Test results append like verdicts and carry a run id | 09 §1.3, 10 Q3 |
| C15 | A spec-gap criterion first Tests the Bug, then also the story, and stays as a regression criterion | 11 §A3 |
| C16 | Execution Gate: the Gates link replaces applies-to and blocked-by. The kind picks the blocked move. The latest outcome counts. Redirect and Kill need a Change Request | 10 Q1 |
| C17 | Epic go/no-go stays an approval on Epic Closed, with a Gate Outcome field | 06 §3.6 |
| C18 | Feedback is one type: Outbound in the server catalog, Inbound in the product's project. Its states, kinds, bundle and trust rules | 11 §B3 to §B5 |
| C19 | Register type defaults: Proposed, Approved, Closed, Related links only | 06 §3.6 |
| C20 | An item-reference field type, checked by G-IDS | new |
| C21 | Leaving Approved or Promoted also needs the lesson approval | 06 §3.6, 05 |
| C22 | An empty population reads indeterminate unless a recorded omission covers it. Recording one is a process change | 06 §3.8, 10 Q3 |
| C23 | One integer id namespace per project. Ids are never reused | 10 Q3 |
| C24 | Related stays untyped. 09's invalidated-assumption Related becomes Derives From. The Related share is measured | 10 Q3, 09 §4C |
| C25 | Satisfies is the drop candidate. If dropped, the importer maps it to Implements | 06 §3.7, D-62 |
| C26 | Measure link use in preview imports and live. Drop only by a process change. New links are not dropped for lack of data | 10 Q3 |
| C27 | The kind-aware endpoint table | 09 §4, 02 §4 |
| C28 | Release iteration: states, repo rows, scope, stabilization list, release checks, notes drafting, merge-back advisory | 09 §1.4, 08 §2 |
| C29 | Sprint lifecycle, baseline, membership events, outcomes, S2 and S3 detail, members. Iterations keep their own end states | 07 §2 to §6 |
| C30 | A Patch release kind with no sprints | 11 §B7, D-65 |
| C31 | Tag-only mode: the Planner starts stabilization on main. A tag without Go ships with later checks and an advisory | 08 §2.3 |
| C32 | Version rule: Breaking = major, requirement story = minor, else patch. Hotfix and Patch = patch | 08 §2.6, 11 §B7 |
| C33 | Reclassification of the cause during the fix | 11 §A4, in hours |
| C34 | An environment cause closes an open Bug as Converted | 11 §A2 |
| C35 | A whole-rule Waiver covers the population at approval time only | 05 parked plan |
| C36 | The fields of the approval record | 09, D-34 |
| C37 | Canonical JSON, sorted keys, UTF-8, LF, zero diff on an idle round trip | 10 Q3, 05-M4 |
| C38 | Separate create and update operations, with a write marker | 05-C1 |
| C39 | Product-side intake as Inbound Feedback, and its conversion | 11 §B6, §B7 |
| C40 | No triggers. Cascades are journaled server rules | 10 Q3 |
| C41 | Board placement, labels, swimlanes, pending marker, one transition for drag and MCP | 08 §1 |
| C42 | Inbound text is untrusted and only a read-only triage agent reads it | 11 §B6 |
| C43 | The hard block membership check, including the stabilization list | 07 §5, 09 |
| C44 | A Task starts only under its parent's claim | 08 §3.3 |
| C45 | Severity 1 feedback ships in a Hotfix at once | 11 §B7 |
| C46 | At most three metric lines in the brief | 08 §4.2 |
| C47 | Metric definitions in hours, and no titles or text in telemetry | 08 §4.2, D-77 |
| C48 | The default Definition of Ready | 07 §2 |
| C49 | Branch prefix, and the Hotfix merge target. A Research Spike without code needs no pull request | reading of D-101, D-103 |
| C50 | The claim record fields, and the Branch artifact link as the item-branch binding | D-101, D-102 |
| C51 | A PR check record by the Verifier. Stacking Allowed as an operator-only field | D-105, D-106 |
| C52 | A Bug that follows its open parent story uses the story's claim and branch, and closes on the story's merge | D-49, D-90, D-101, D-103 |
| C53 | A Stakeholder metadata record with a namespace id, referenced by Requested By | 10 second review, D-63 |
| C54 | A prompt Document is a record, not a work item (D-79 does not apply). Its approval is the operator's. The scans include status claims | 10 second review, D-111 |
| C55 | Zero Found In stories is allowed at Triaged while the proposed cause is Environment | reading of D-112 |
| C56 | Claim states Active, Paused, Expired and Ended. A Paused claim keeps its branch and owner and is not taken over | reading of D-102, D-119 |

### C.2 Open questions

| Id | Question | Options (recommended first) |
|---|---|---|
| Q1 | Do you confirm this model as the v1 process (D-36)? | (a) Recommended: confirm, with the calls as written. (b) Confirm after the changes you list. (c) Another review round first |
