# Tamheed Agile Factory process v1: transitions

Part of the process model. Read `00-index.md` first for status, precedence and tags.
The approval-code table and the tables of §4.1 to §4.24 are generated from `../process/process-definition.yaml` (D-204). Edit the definition, then run `uv run procdef.py render --write` in that folder. `procdef.py check` fails when a table differs.
Update 2026-12-03: the tables of this part are generated from the process definition (D-229). Eight cells became structured rows with no rule change.
Update 2026-12-03: Gate A cuts applied in this part (D-227): M-2, M-5, M-8, M-10, M-11, M-14, M-15a, M-16, M-17, M-18a, M-22, M-24, M-25 and M-26.

## 4. Transitions

- Every move names the revision it read and is refused if the item changed. Every move is journaled with actor and channel. [D-31] [call C85]
- A move that a table does not list is a forced move. It needs AP-FORCE and writes a forced-override event. [D-83] [call C85]
- A board drag and an MCP call run the same server transition with the same rules. [call C41]
- A change to approved content, or the removal of an approved item, needs AP-CR in Flow and Sprint mode (§3.1). [D-124]
- Approvals follow §9.1: they bind content, the first answer wins, and a revoke runs the inverse move. [D-121 R6] [D-12]
- "Who" names the actor that performs the move. The approval, when needed, always comes from the operator. [D-12] [call C3]

Approval codes. Each is one entry of the named approval set, or of the row named in the Tag column. [D-83]

| Code | Approval | Tag |
|---|---|---|
| AP-REQ | The requirement stories of one Feature to Approved, each with its Acceptance Criteria to Ready, in one approval. Each story and criterion keeps its own content hash. A later story or criterion goes under a new AP-REQ. A story with no parent Feature gets its own AP-REQ until it joins one. A criterion on a Feature goes to Ready in that Feature's AP-REQ | [D-83] [D-136] [D-227] [D-228] |
| AP-DEC, AP-CON | Decision to Approved, Constraint to Approved. A criterion on a Constraint goes to Ready in the Constraint's AP-CON | [D-83] [D-228] |
| AP-CR, AP-WV | Change Request to Approved, Waiver to Approved | [D-83] |
| AP-RISK, AP-LES | Risk State to Accepted, Lesson into Approved or Promoted, and out of them to Closed. Kind Lesson takes AP-LES only at promotion and when it leaves Promoted (§3.20) | [D-83] [call C21] [D-228] |
| AP-EPIC | Epic to Closed (go/no-go). A separate project go/no-go is dropped. When the Epic's go/no-go coincides with a release Go of the same scope, the AP-GO answer gives it, and no separate AP-EPIC is asked | [D-83] [D-109] [D-227] |
| AP-GATE | the outcome of a Human Required Execution Gate | [D-110] |
| AP-SEAL, AP-CLOSE | Sprint seal (AP-SEAL), and sprint close or cancel (AP-CLOSE). AP-SEAL also covers seal-level changes and non-bug feature work on a release branch (D-149). A sprint whose members are all Done closes with no AP-CLOSE (§6.2) | [D-83] [D-72] [D-109] [D-149] [D-227] |
| AP-GO | Release Go, with the version and the notes in English and Arabic | [D-83] [D-52] [D-81] |
| AP-FORCE, AP-PROC | Any forced move, except one that would pass rel-combined-e2e or rel-unverified-merge, or clear an "unapproved tag" mark (§8). Any process change, which includes a repo link to the project, a change to protected connector files and a Flow or Sprint mode switch | [D-83] [D-59] [D-73] [D-132] [D-176] [D-203] [D-209] [call C121] [D-227] |
| AP-FILE | Sending a Feedback report to the feedback server, in the web UI only, with a fresh sign-in | [D-68] [D-248] |
| AP-AWAY | An away plan: a ranked batch of ready items and up to N sprints sealed in advance. During the plan a close outcome applies automatically only when it matches the plan and the D-120 default rule (§6.2.1) | [D-131] [D-198] |
| AP-MOVE | Backlog restructuring moves above the project's daily cap (§6.8) | [D-199] [call C104] |
| AP-OPTOUT | A regression opt-out of a Bug's reproducing Test Case, as a one-tap answer in the inbox (§7.4) | [D-200] [call C105] |
| AP-OPS | Upgrade, rollback, restore, project move, purge or the final import of a migration, in the web UI only | [D-121 R13] [D-128] [D-240] |

#### 4.1 Epic
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AN, PL, OP | Objective | no | [call C85] [call C116] |
| New | Approved | PL | Exit Criteria, at least one child Feature | no | [call C85] |
| Approved | Active | SV | the first child Feature becomes Active | no | [call C85] |
| Active | Resolved | MA | every child Feature Closed | no | [call C85] |
| Resolved | Closed | VE, OP | Epic-scope blocking rules pass, Gate Outcome = Go | AP-EPIC, or the coincident AP-GO | [D-83] [D-22] [D-227] |
| Resolved | Active | VE | a rule fails, or the outcome is Hold or Redirect | no | [call C85] |
| New, Approved, Active | Closed (Removed) | PL | Disposition. An approved Epic, or one with an approved descendant, needs a Change Request that Removes it. Open children are moved or closed first | AP-CR if approved | [D-124] [D-121 R11] |
#### 4.2 Feature
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | PL, OP | parent Epic, Objective | no | [call C85] [call C116] |
| New | Approved | PL | at least one child User Story or Spike | no | [call C85] |
| Approved | Active | PL, SV | SV moves it when a child becomes Active | no | [call C85] [D-227] |
| Active | Resolved | MA | every child story, Spike and integration Bug Closed | no | [call C85] [D-64] |
| Resolved | Closed | VE, OP | Feature-scope blocking rules pass, not the claimer | no | [D-22] [D-47] |
| Resolved | Active | VE | a rule fails | no | [call C85] |
| New, Approved, Active | Closed (Removed) | PL | as Epic | AP-CR if approved | [D-124] |
#### 4.3 User Story
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AN (requirement), AR (Non-functional story only, co-authored with AN), PL (Enabler), RM (finish story, before candidate preparation), OP | Requirement story: Source Kind, Source Span, MVP | no | [call C85] [D-62] [D-179] [D-163] [call C116] |
| (create) | Active (standing Chore enabler) | SV | a repo is linked. No parent Feature, no claim, no seal | no | [D-187] [call C91] |
| New | Approved | MA | requirement story: at least one Acceptance Criterion moved to Ready with it, in the AP-REQ of its Feature, or in its own AP-REQ while it has no Feature. Enabler: PL, no approval | AP-REQ | [D-83] [D-227] [D-228] |
| New, Approved | Deferred | PL | Activation Trigger | no | [call C85] |
| Deferred | New | PL | trigger met | no | [call C85] |
| Deferred | Approved | PL | trigger met, and the approval still binds the current revision | no | [call C85] |
| Approved | Active | CA, OP | claim rules (§6.4): exclusive claim, predecessors merged, bound branch. A parent Feature, except for a finish story. Sprint mode: a member of the Active or Review sprint, or on a stabilization list | AP-SEAL if unplanned under S1 | [D-102] [D-106] [D-101] [D-72] [D-153] [call C116] |
| Active | Resolved | CA, OP (the claimer) | pull request open, branch tests pass. Every child Task Closed. Every following child Bug Resolved on this branch. Every other child Bug Closed, or Deferred at Severity 3 or 4 | no | [D-103] [call C85] [call C52] [call C116] |
| Resolved | Resolved (PR passed) | VE, OP | the Verifier records a PR check. When the Verifier cannot run, the operator may record it in the web UI as "operator-verified". Only a pass lets the hook allow the merge. CA then merges | no | [D-103] [D-105] [D-185] [call C51] |
| Resolved | Active | VE | the PR check or the post-merge run fails, or a child Bug opens. A claim blocked by an earlier failure waits instead (§6.4.1) | no | [call C85] [D-227] |
| Resolved | Active | CA, OP (the claimer) | before the Verifier's PR check passes | no | [call C63] [call C116] |
| Resolved | Closed | VE, OP | not the claimer. Merged into the integration branch, CI run on the merge commit passes. A requirement story needs every live Acceptance Criterion latest Met, with current evidence (§7.3). A requirement story with none live is indeterminate and closes only by force. An Enabler needs its Tasks and an evidence link | AP-FORCE if indeterminate | [D-103] [D-47] [D-83] [D-186] [call C85] |
| Closed | Active | OP | forced reopen only. A Not-met verdict opens a Bug instead | AP-FORCE | [D-83] [call C85] |
| New, Approved, Deferred, Active | Closed (Removed or Cut) | PL | Disposition. An approved story, and any sealed member, needs a Change Request that Removes it (Cut). Its claim ends, the main agent asks for push and handoff, and the branch stays | AP-CR | [D-124] [D-121 R5] [call C29] |
| Closed (Removed) | New | PL | reason. A requirement story needs AP-REQ again. The next claim reuses the branch | no | [call C62] |
#### 4.4 Task
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | To Do | CA, PL, OP | exactly one parent: User Story, Bug, Production Bug or Spike | no | [call C85] [call C116] |
| To Do | In Progress | CA, OP | this actor holds the claim that covers the parent: the parent's own claim, or the story's claim for a following Bug. A chore Task needs its own claim | no | [call C52] [D-187] [call C91] [D-153] [call C116] |
| In Progress | To Do | CA, OP (the claimer) | claim released | no | [call C85] [call C116] |
| In Progress | Closed | CA, OP (the claimer) | rule T. A commit or pull request link, or an inspection verdict for Documentation and Research. A chore Task: the claimer, while its claim is `Verifying`. PR check passed, merged, and a pass at the merge commit. This is the one close that a `Verifying` claim allows (§6.4.1) | no | [D-108] [D-85] [D-86] [D-187] [D-203] [call C91] [call C107] [call C116] |
| Closed | In Progress | SV | a later Fail, or a stale Pass, while the parent is not Closed | no | [call C85] |
| To Do, In Progress | Closed (Removed) | CA, OP (the claimer), PL | reason. The last fix Task of an open Bug cannot be removed | no | [call C85] [call C116] |
#### 4.5 Bug
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | CA, VE, PL, OP, SV | parent (§7.1), Severity, Repro Steps, Proposed Cause | no | [D-45] [D-64] [call C116] |
| New | Active | CA, OP | Sprint mode: membership (§7.1). Flow mode: a claim. A Bug that follows its parent is worked under the parent's claim on the parent's branch. Otherwise it needs its own claim (§6.4) | AP-SEAL if own member under S1 | [D-90] [D-89] [D-102] [D-72] [call C52] [call C43] [D-153] [call C116] |
| New | Deferred | PL | Activation Trigger, Severity 3 or 4 only | no | [call C85] |
| Deferred | New | PL | trigger met | no | [call C85] |
| Active | Resolved | CA, OP (the claimer) | pull request open, branch tests pass. At least one fix Task, all Closed. A reproducing Test Case Tests the Bug | no | [D-103] [D-45] [call C116] |
| Resolved | Active | VE | verification fails | no | [call C85] |
| Resolved | Active | CA, OP (the claimer) | before the Verifier's PR check passes | no | [call C63] [call C116] |
| Resolved | Closed (Fixed) | VE, OP | not the fixer. PR check passed, merged, post-merge run passes (rule T). A following Bug closes on its story's merge and run. A Final Cause that VE or OP set while Resolved. The parent story's live criteria still Met | no | [D-103] [D-105] [D-64] [D-47] [call C52] |
| New, Deferred, Active | Closed (Won't fix) | PL | Decided By an Approved Decision. A sealed member also needs a Change Request | AP-DEC on the Decision | [call C85] |
| New | Closed (Duplicate, Cannot reproduce) | PL, VE | Duplicate Of a Bug, or Resolution text | no | [call C85] |
| New | Closed (Void) | the author | nothing depends on it. A voided Severity 1 member ends as Cancelled | no | [call C61] |
| New, Active | Closed (Converted) | VE, OP | the cause is a requirement gap or environment (§7.2). VE or OP sets the Final Cause in this move | no | [D-64] [D-203] [call C34] |
#### 4.6 Production Bug
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | OP, CA, AN | Found In Release deployed in the repo of its Area Path, otherwise refused. Repro Steps, Severity | no | [D-88] [D-45] |
| New | Triaged | AN, AR (design-gap cause) | Found In one or more User Stories, or none while the cause is Environment. Reproduction on record. Priority | no | [D-112] [call C55] [D-163] |
| New | Closed (Cannot reproduce, Duplicate) | VE | Resolution text, or Duplicate Of a Production Bug. The Analyst makes no close (§3.1) | no | [call C85] [D-203] [call C114] [D-227] |
| New | Closed (Void) | the author, PL (an item that the Analyst created, §3.1), OP (an item that the Analyst created, §3.1) | nothing depends on it | no | [call C61] [call C114] |
| New, Triaged, Active | Closed (Converted) | VE, OP | VE or OP sets the Final Cause in this move. Requirement gap: the approved new story Derives From it. Environment: a Task or Issue holds the work | no | [D-64] [D-203] [call C34] |
| Triaged | Active | CA, OP | claim rules (§6.4). Sprint mode: a member of the Active sprint, or on a Hotfix or Patch stabilization list. Flow mode: the claim is enough | AP-SEAL to put it on a sprint under S1 or on a Hotfix or Patch list. Severity 1 after the fact | [D-102] [D-72] [D-109] [D-45] [call C43] [D-153] [call C116] |
| Triaged | Deferred | PL | Activation Trigger, Severity 3 or 4 only | no | [call C85] |
| Deferred | Triaged | PL | trigger met | no | [call C85] |
| Active | Resolved | CA, OP (the claimer) | pull request open, branch tests pass. At least one fix Task, all Closed. A reproducing Test Case Tests it | no | [D-103] [D-45] [call C116] |
| Resolved | Active | VE | verification fails | no | [call C85] |
| Resolved | Active | CA, OP (the claimer) | before the Verifier's PR check passes | no | [call C63] [call C116] |
| Resolved | Closed (Fixed) | VE, OP | not the fixer. PR check passed, merged into the merge target (§6.4), post-merge run passes. A Final Cause that VE or OP set while Resolved. The Found In stories' live criteria Met | no | [D-103] [D-105] [D-64] [call C49] |
| New, Triaged, Deferred | Closed (Won't fix) | PL | Decided By an Approved Decision | AP-DEC on the Decision | [call C85] |
#### 4.7 Spike
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AR (Experiment, PoC), AN (Research about needs, users or the domain), PL, OP | parent Feature, Spike Kind | no | [call C85] [D-166] [call C116] [D-227] |
| New | Active | CA, OP, AN (research kinds) | claim rules (§6.4). A Spike with code, technical kinds included, runs under a code claim of a consumer agent or the operator. The Architect owns a technical Spike and never claims it (§3.8). AN takes an assignment claim for Research without code. Experiment and PoC: Metric and Threshold | AP-SEAL if unplanned under S1 | [D-102] [call C85] [D-72] [D-203] [call C113] [D-153] [call C116] |
| Active | Resolved | the claimer | Outcome not Pending, Findings set, child Tasks Closed. With code: pull request open, branch tests pass | no | [call C85] [D-103] |
| Resolved | Active | VE | findings rejected | no | [call C85] |
| Resolved | Active | CA, OP (the claimer) | a Spike with code, before the Verifier's PR check passes | no | [call C63] [call C116] |
| Resolved | Closed (Completed) | VE, OP | not the claimer. A Decision, User Story or Constraint Derives From it. With code: merged, post-merge run passes | no | [D-95] [D-47] [D-103] |
| New, Active | Closed (Abandoned) | PL, AR (technical kinds) | reason. A sealed member follows the seal level | AP-SEAL under S1 | [call C85] [D-72] [D-166] [call C114] |
#### 4.8 Issue
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AN, PL (not Impediment, except one with Dependency = true), CA, OP, SM (Impediment only) | Issue Kind. Question: Source Kind and Source Span | no | [call C85] [D-117] [D-165] [call C116] [D-227] |
| New | Active | AN, PL, SM (Impediment only) | Question: Assigned To and Due Date | no | [call C85] [D-117] |
| Active | Resolved | the assignee (a Question, or an Impediment with Dependency = true), the claimer of a blocked item (other Impediments), OP (other Impediments) | Resolution. Decided By only when scope or design changes. A sub-agent works under an assignment claim (§6.4.1) | no | [D-94] [D-192 B3] [D-203] [call C115] [D-227] [D-228] |
| Resolved | Active | VE | resolution rejected | no | [call C85] |
| Resolved | Closed | VE, OP | not the resolver. A Question closed as Invalidated: a Risk or Issue Derives From it | no | [D-47] [call C24] [D-227] |
| New, Active | Closed (Withdrawn) | PL, OP | reason | no | [call C85] |
#### 4.9 Test Plan
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Active | SV | a Release iteration is created | no | [D-84] [call C12] |
| Active | Closed | SV | the Release is Deployed (Completed) or Abandoned | no | [call C12] |
#### 4.10 Test Suite
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | In Planning | SV, VE, OP | a Feature is created (Feature kind), or the project is created (Regression kind) | no | [D-84] [call C13] [call C116] |
| In Planning | In Progress | SV | the first run includes the suite | no | [call C12] |
| In Planning, In Progress | Closed | SV, PL | its Feature is Closed. The regression suite never closes | no | [call C12] |
#### 4.11 Test Case
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Design | CA, VE, AN, OP | Test Type, a Tests link | no | [call C85] [call C116] |
| Design | Ready | CA, VE | Steps or Automation Ref. A case that VE created or readied reads "Verifier-written" (§3.12) | no | [call C85] [D-200] [call C105] |
| Ready | Ready (regression opt-out) | MA (applies what VE proposes) | a Bug's reproducing case, with a reason. Regression becomes false | AP-OPTOUT | [D-91] [D-200] [call C105] |
| Ready | Closed (Superseded) | CA, VE | a successor Supersedes it. A Test Case is not approved content | no | [call C85] [D-124] |
| Ready | Closed (Retired) | PL | every tested item is Closed, or a reason | no | [call C85] |
| Design | Closed (Void) | the author, PL (a case that the Analyst created, §3.1), OP (a case that the Analyst created, §3.1) | none | no | [call C85] [call C114] |
#### 4.12 Shared Steps
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Design | CA, VE, OP | Steps | no | [call C12] [call C116] |
| Design | Ready | CA, VE | none | no | [call C12] |
| Design, Ready | Closed | PL, VE | no Ready Test Case uses it | no | [call C12] |
#### 4.13 Shared Parameters
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Active | CA, VE, OP | Parameters | no | [call C12] [call C116] |
| Active | Closed | PL, VE | no Ready Test Case references it | no | [call C12] |
#### 4.14 Acceptance Criterion
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Design | AN, OP | Statement, a Tests link | no | [call C85] [call C116] |
| Design | Ready | MA | in the same AP-REQ as its story or Feature, or in a new AP-REQ for a later criterion. A criterion on a Constraint goes to Ready with the Constraint | AP-REQ, or AP-CON for a Constraint | [D-83] [D-227] [D-228] |
| Ready | Ready (editorial edit) | AN | the Verifier checks that the meaning is unchanged. The approval record re-binds to the new hash. No AP-SEAL | no | [D-137] |
| Ready | Closed (Superseded) | VE | a successor Supersedes it. This changes approved content, so a Change Request covers it, and the seal too | AP-CR | [D-124] [D-61] [call C114] |
| Ready | Closed (Retired) | PL | the tested item is Closed, and the criterion is not a regression criterion | no | [call C85] [call C15] |
| Design | Closed (Void) | the author, PL (a criterion that the Analyst created, §3.1), OP (a criterion that the Analyst created, §3.1) | none | no | [call C85] [call C114] |
#### 4.15 Decision
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Draft (ADR only) | AR, OP | The Architect, or the operator as product owner, creates and drafts. MA only relays an Architect draft to the operator, who approves | no | [call C85] [D-163] [D-203] [D-201] [D-153] [call C116] |
| (create) | Proposed | AR, OP | The Architect, or the operator as product owner, creates and drafts. MA only relays an Architect draft to the operator, who approves | no | [call C85] [D-163] [D-203] [D-201] [D-153] [call C116] |
| Draft | Proposed | AR, OP (the author) | ADR: Context, Consequences, Confirmation | no | [call C85] [D-163] [call C116] |
| Proposed | Approved | MA | ADR content becomes read-only | AP-DEC | [D-83] [D-61] |
| Proposed | Deferred | AR, OP | reason | no | [call C85] [D-163] |
| Deferred | Proposed | AR, OP | reason | no | [call C85] [D-163] |
| Proposed | Closed (Rejected) | OP | none | no | [call C85] |
| Approved | Implemented | VE | every item that Implements it is Closed, or the Confirmation check passes | no | [call C85] |
| Approved, Implemented | Closed (Superseded) | SV | a successor of the same Tier is Approved and Supersedes it | no | [D-61] |
| Approved, Implemented | Closed (Obsolete) | OP | reason | AP-FORCE | [call C85] |
#### 4.16 Risk
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AR, CA, OP | Probability, Impact | no | [call C85] [D-163] [D-153] [call C116] |
| New | Active | AR | Response Strategy. Risk State = Open | no | [call C85] [D-163] |
| Risk State Open | Mitigated | VE | a Mitigates link from a Closed work item or an Approved Decision | no | [call C85] |
| Risk State Open | Materialized | AR, VE | a Related link to a Bug, Production Bug or Issue | no | [D-93] [D-163] |
| Risk State Open or Materialized | Accepted | MA | none | AP-RISK | [D-83] |
| Risk State any | Retired | VE | the Architect proposes it with a reason that the cause is gone, and the Verifier agrees | no | [call C85] [D-163] [D-231] |
| Active | Closed | VE | Risk State Mitigated, Accepted or Retired, or Discharged By a criterion or test with a latest Met or Pass | no | [call C85] |
| New | Closed (Rejected) | AR, OP | Disposition | no | [call C85] [D-163] |
#### 4.17 Constraint
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | AR, AN, OP | Constraint Kind | no | [call C85] [D-163] [call C116] |
| New | Approved | MA | Success Metric: Measure and Target. Its criteria in Design go to Ready in the same approval | AP-CON | [D-83] [D-228] |
| New | Closed (Rejected) | OP | none | no | [call C85] |
| Approved | Closed (Superseded, Obsolete, Void) | SV | a same-kind successor is Approved and Supersedes it, or a Change Request Removes it at Merged | AP-CR on the Change Request | [D-61] [call C85] |
#### 4.18 Change Request
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Proposed | PL, AN, MA, CA, OP | Decided By, at least one Adds, Modifies or Removes link, and the Change Set (§3.18) | no | [D-61] [D-192 B4] [D-203] [call C85] [call C116] [D-227] |
| Proposed | Approved | MA | none | AP-CR | [D-83] |
| Proposed | Closed (Rejected) | OP | none | no | [call C85] |
| Approved | Closed (Merged) | SV | every entry of the approved Change Set is applied to its targets (§3.18). Plan Revision + 1 | no | [D-183] [D-192 B4] [call C85] |
| Approved | Closed (Revoked) | OP | reason. The revoke follows §9.1. Applied entries stay and read "done under a revoked approval". When at least one entry applied, the item reads "partly applied, revoked", and the Planner proposes one compensating Change Request (§3.18) | no | [D-192 m1] [D-211] [call C102] [call C123] |
#### 4.19 Waiver
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Proposed | PL, MA, VE, OP | Rule, Justification, Expires. Release check: Applies To Release | no | [D-96] [call C116] |
| Proposed | Approved | MA | the approver is not the working agent | AP-WV | [D-83] [D-96] |
| Proposed | Closed (Rejected) | OP | none | no | [call C85] |
| Approved | Closed (Expired) | SV | Expires reached. The check reads fail again | no | [D-96] [call C85] |
| Approved | Closed (Revoked) | OP | reason. The revoke follows §9.1. The check reads fail again | no | [D-192 m1] [call C102] |
#### 4.20 Lesson
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Proposed | CU, CA, VE, OP | Statement. Kind Lesson: Learned From or Source Event | no | [D-97] [call C116] [D-227] |
| Proposed | Approved | MA | Convention and Skill only. Content becomes read-only | AP-LES | [D-83] [D-228] |
| Proposed | Promoted | MA | kind Lesson only. A Skill Lesson Derives From it, born Approved. Content becomes read-only | AP-LES | [D-228] |
| Approved | Promoted | MA | a Convention. A Skill Lesson Derives From it, born Approved | AP-LES | [D-83] [call C85] [D-228] |
| Approved, Promoted | Closed (Superseded, Obsolete) | MA | reason | AP-LES | [call C21] |
| Proposed | Closed (Rejected) | OP | none | no | [call C85] |
#### 4.21 Deferred Work
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Open | CA, PL, AN, OP | Activation Trigger, and a Carries link from the deferring item | no | [D-63] [call C116] |
| Open | Activated | PL | trigger met. A new work item Derives From it | no | [D-63] [call C10] |
| Activated | Closed (Done) | SV | the derived item is Closed as delivered | no | [call C10] |
| Open | Closed (Won't do, Superseded) | PL, OP | reason. An Invariant At Stake needs OP | no | [call C10] |
#### 4.22 Execution Gate
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | New | PL, AN, OP | Gate Kind, Definition, Scope | no | [D-63] |
| New | Active | PL | at least one Gates link, or Scope = Project | no | [D-144] |
| Active | Active (outcome Hold or Redirect) | VE (not Human Required) | gate-decision event. Redirect needs a Change Request | no | [D-144] [D-110] |
| Active | Active (outcome Hold or Redirect) | OP (Human Required) | gate-decision event. Redirect needs a Change Request | AP-GATE | [D-144] [D-110] |
| Active | Closed (Passed) | VE (not Human Required) | outcome Go | no | [D-144] [D-110] |
| Active | Closed (Passed) | OP (Human Required) | outcome Go | AP-GATE | [D-144] [D-110] |
| Active | Closed (Killed) | OP | outcome Kill. A Change Request Removes the gated items | AP-CR | [D-144] |
| New, Active | Closed (Superseded, Void) | PL, OP | reason | no | [D-144] |
#### 4.23 Feedback
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Proposed | SR (Outbound), CA (Outbound), OP (Outbound), any sub-agent (Outbound), SV (Inbound intake) | report bundle (§10). The Screener redacts it | no | [D-67] [call C18] [call C116] |
| Proposed | Filed | SV | the operator approved the exact text in the web UI. The installation sends the report to the feedback server. Filed = the server's receipt. An item of Feedback Kind Security never takes this move | AP-FILE | [D-68] [D-240] [D-248] |
| Proposed | Filed (encrypted route) | SV | Feedback Kind Security only. AP-FILE approved the exact redacted text and the private destination before encryption. The installation encrypts the report and sends it on the separate route. Filed = the server's receipt. A retry sends the stored encrypted bytes under the same request id. The report then uses the same states as an ordinary report. Only maintainers with the security role see it | AP-FILE | [D-246] [D-248] [D-249] |
| Filed | Received | SV | the feedback server reports Received. Only a maintainer role sets it | no | [call C18] [D-248] |
| Filed | Accepted | SV | the feedback server reports Accepted. Only a maintainer role sets it | no | [call C18] [D-248] |
| Received | Accepted | SV | the feedback server reports Accepted. Only a maintainer role sets it | no | [D-203] [call C18] [D-248] |
| Received | Closed (Declined) | SV | the feedback server reports Declined. Only a maintainer role sets it | no | [call C18] [D-248] |
| Accepted | Released | SV | the notes of a tagged release name the report id, and the feedback server reports Released. For Feedback Kind Security, Released is set through the maintainer-only record, never through public release notes | no | [D-65] [call C18] [D-248] [D-249] |
| Released | Closed (Verified) | VE, OP | re-run on the upgraded version. The reporting installation marks it verified through the feedback server | no | [D-66] [D-248] |
| Released | Filed | OP | the reporting installation reopens it through the feedback server | no | [D-248] |
| Proposed | Closed (Rejected, Duplicate, Converted) | OP | reason. Local tool: Proposed to Accepted by OP, Closed (Retired) later | no | [call C18] |
| Filed, Received, Accepted, Released | Closed (Withdrawn) | OP | the reporting installation withdraws the report through the feedback server | no | [call C18] [D-121 R6] [D-248] |
| Proposed | Filing Pending | SV | AP-FILE approved the text, and the send failed, the encryption failed, or the feedback server refused the receipt. The installation keeps the report | no | [D-121 R15] [call C18] [D-248] |
| Filing Pending | Filed | SV | a retry under the same request id gets the server's receipt. An identical retry returns the first receipt. Different text under the same request id is refused and needs a new AP-FILE approval and a new request id | no | [D-121 R15] [D-248] |
| Filing Pending | Closed (Withdrawn) | OP | at any time, with feedback sending on or off. The report is withdrawn here at once, and its queued dispatch and retries stop in the same step. A report that was never sent never leaves the installation. When a send was tried and its reply was lost, or a send was in flight, the installation checks the server by request id, and only if the server got the report does it also withdraw it there. A later status poll never reopens the report. If the server refuses the withdrawal, the screen shows that | no | [D-249] [D-250] [D-251] |
| Filed, Received, Accepted | the same (no answer) | SV | no maintainer status for 14 days. The operator is told once | no | [call C18] [D-240] [D-248] |
#### 4.24 Document (kind Prompt)
| From | To | Who | Server rule | Approval | Tag |
|---|---|---|---|---|---|
| (create) | Draft | AN, PL, CU, OP | Prompt Kind, Body, Epic for a Phase prompt | no | [D-111] [call C116] |
| Draft | Approved | MA | the scans pass | operator approval | [D-111] [call C54] |
| Approved | Superseded | SV | an approved successor Supersedes it | no | [D-111] |
