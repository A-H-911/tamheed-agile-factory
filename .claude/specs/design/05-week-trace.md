# Two-week trace of the process model (Flow and Sprint)

Status: INPUT for the review round (2026-12-03). A literal walk of `01-process-model/` parts 00 to 07 against `../decisions-log.md`.
Trace 1 (sections 1 to 5) ran against the spec before D-135 to D-148. Trace 2 (section 6) re-runs the same scenario against the revised parts.
Method: each step names the move, the actor, the rule it passes and the approval code. A move the text does not permit does not happen.
Flags: STALL = no permitted move. FORCE = a gate or check passes only with a force, a waiver or an omission. AMBIGUOUS = two readings, two outcomes. CONTRADICTION = the spec against a log row.
Mode column: B = both modes, F = Flow only, S = Sprint only. Flag ids point to the flag table in section 3.

## 1. Setting and assumptions

| Id | Assumption | Effect if the other reading holds |
|---|---|---|
| AS1 | One repo, git flow, integration branch `develop`. Seal level S1. Execution-plan rule off. No Execution Gates. No ADRs. | none |
| AS2 | The brief: 1 Epic, 1 Feature, 3 Requirement stories with 2 criteria each, 1 Non-functional story (NFR), 1 Decision, 1 Risk. No gaps, so no Issue[Question]. | none |
| AS3 | The NFR story has no criterion in the brief. The Analyst writes one (Source Kind Inferred), because AP-REQ needs at least one. | none |
| AS4 | Tasks: 2 per Requirement story, 1 for the NFR, 1 fix Task per bug, 1 per finish story. 11 Tasks in total. | counts of estimate asks only |
| AS5 | The story-2 Bug has Severity 2. | Severity 3 empties defects-closed for the Feature and Epic (flag F6): +2 AP-FORCE |
| AS6 | The typo is raised while story 3 is Active, not Resolved. | Resolved: the Verifier re-checks the PR (§6.4.1), +1 Verifier run |
| AS7 | Sprint mode: the NFR leaves Sprint 1 mid-sprint by AP-SEAL. Story 3 is the unfinished story at the Day 5 close (the typo approvals cost a day). | none |
| AS8 | Sprint 1 = Days 1 to 5. Sprint 2 = Days 8 to 12. Days 6, 7, 13, 14 are a weekend. | see flag S2 |
| AS9 | The CI pipeline writes the branch Pass that a Task needs before the PR check (flag A2, reading 1). | reading 2 is a STALL |
| AS10 | One AP-FORCE forces one move past all of its blocking rules. | one AP-FORCE per failing rule: about +20 |
| AS11 | The Planner asks the operator for an estimate per item while a kind has fewer than 3 Closed items. Task counts as a kind. | per kind: 6 asks, not 12 |
| AS12 | The Feature and the Epic close at the end of week 2. GitHub does not delete merged branches. | none |
| AS13 | An indeterminate release check is cleared by AP-FORCE on the move to Ready (§8: "a blocking rule can be forced only with AP-FORCE"). A Waiver does not apply, because §8 says it turns a fail into waived, and indeterminate is not a fail. The forced Ready also clears "blocks Go". | Waiver per check (§6.6 last bullet): +10 Flow, +9 Sprint. A second force at each Go: +4 |
| AS14 | Where two parts conflict, a sentence that names the case beats a general row. §6.5 names the finish story's missing parent, so A8 permits it. No sentence names the finish story's claim, and the §4.3 row is the rule of that move (§6.4.3 only defines the hard block), so S1 refuses it. | S1 read as permitting: Sprint -2 AP-FORCE |

## 2. Trace

### 2.1 Day 1: connect, intake, approvals (§6.9 steps 1 to 5)

| # | Mode | Move (from, to) | Who | Rule passed | Approval | Flag |
|---|---|---|---|---|---|---|
| 1 | B | project created, repo linked as Area Path, test command declared, mode picked | OP | §6.9.1 [D-09] [D-73] [D-134] | uncoded: repo link (D-59) | A13 |
| 2 | B | connector writes pointer, plugin enable, hooks, settings, `.mcp.json` | connector | §6.4.3 [D-132] | uncoded: protected files | A13 |
| 3 | B | (create) Test Suite[Regression], In Planning | SV | §4.10 | no | |
| 4 | B | (create) Epic, New | AN | §4.1, Objective | no | |
| 5 | B | (create) Feature, New. Test Suite[Feature] created | PL, SV | §4.2, parent Epic | no | A1 |
| 6 | B | (create) 4 User Stories, New (3 Requirement, 1 NFR) | AN | §4.3, parent Feature, Source Kind, Span, MVP | no | A1 |
| 7 | B | (create) 7 Acceptance Criteria, Design | AN | §4.14, Statement, Tests link | no | |
| 8 | B | (create) Decision (Tier Decision), Proposed. Each story Derives From it | AN | §4.15, §5 decision leg | no | |
| 9 | B | (create) Risk, New. New to Active. Story 1 Mitigates it | AN, PL | §4.16, Response Strategy | no | F4 |
| 10 | B | Epic New to Approved. Feature New to Approved | PL | §4.1 Exit Criteria and a child. §4.2 a child story | no | |
| 11 | B | Decision Proposed to Approved | MA | §4.15 | AP-DEC x1 | |
| 12 | B | 4 stories New to Approved, 7 criteria Design to Ready | MA | §4.3, §4.14, G-REQ-SRC, G-TRACE, G-COMPLETE | AP-REQ x4 | |
| 13 | B | Planner proposes estimates. Fewer than 3 Closed per kind, so it asks the operator for each story | PL, OP | §6.9.4 [call C5] | uncoded input x4 | A7 |
| 14 | B | operator sets capacity in hours per member per day | OP | §6.9.4 [D-51] | uncoded input x1 | |
| 15 | B | G-SET reports missing kinds in the brief | SV | §8 G-SET, blocks no move | no | |
| 16 | S | (create) Release R1, Planned. Test Plan, Active. Sprint 1 Planned to Planning with 4 members | PL, SV | §6.9.5, §4.9 | no | |
| 17 | S | Sprint 1 Planning to Active (sealed). R1 Planned to Active | OP, SV | §6.2 Definition of Ready, capacity, parent Release | AP-SEAL x1 | |

### 2.2 Story 1 in full (Day 2)

| # | Mode | Move (from, to) | Who | Rule passed | Approval | Flag |
|---|---|---|---|---|---|---|
| 18 | B | story 1 Approved to Active. Claim 1 Active. Branch `feature/<ID>-<slug>` and worktree created | CA | §4.3, §6.4: exclusive, no predecessors, bound branch. S: member of the Active sprint | no | |
| 19 | B | Feature Approved to Active. Epic Approved to Active | SV | §4.2, §4.1 | no | |
| 20 | B | (create) 2 Tasks, To Do. (create) 2 Test Cases, Design to Ready. Test Case 1a also Discharges the Risk | CA | §4.4 one parent. §4.11 Steps, Tests link. §5 the editor of the source adds its links | no | F4 |
| 21 | B | Planner estimates the Tasks. Fewer than 3 Closed Tasks, so it asks the operator | PL, OP | [D-116] [call C5] | uncoded input x2 | A7 |
| 22 | B | Tasks To Do to In Progress | CA | §4.4 holds the parent's claim | no | |
| 23 | B | push. The CI pipeline writes Pass at the branch head | CI | §7.3 [D-47] | no | A2 |
| 24 | B | Tasks In Progress to Closed | CA | §4.4 rule T, commit link [D-108] | no | |
| 25 | B | PR opened. Story Active to Resolved. Claim Paused (resolved) | CA | §4.3 PR open, branch tests pass, Tasks Closed. §6.4.1 | no | |
| 26 | B | PR check: trusted run at the PR head passes. Resolved to Resolved (PR passed). Claim back to Active | VE | §4.3, §6.4.3 [D-105] | no | |
| 27 | B | merge into `develop` (hook allows) | CA | §6.4.3 current head has a pass | no | |
| 28 | B | mirror sees the merge commit. Trusted run passes. Met verdicts on both criteria | VE | §6.7, §7.3 [D-134] | no | |
| 29 | B | story 1 Resolved to Closed. Claim 1 Ended | VE | §4.3 not the claimer, merged, run passes, criteria Met | no | |

Note on steps 25 to 29. The claim is Active again from the PR pass to Closed. One Active claim per session (§6.4.1) keeps the agent idle until step 29. Claiming story 2 at step 25 is allowed, but then story 1's claim stays Paused at the PR pass, the merge needs an Active claim, and the only way back is to release story 2's claim. "One at a time" is therefore enforced, and costs the Verifier wait twice per story.

### 2.3 Story 2 with a post-merge failure (Day 3)

| # | Mode | Move (from, to) | Who | Rule passed | Approval | Flag |
|---|---|---|---|---|---|---|
| 30 | B | steps 18 to 27 for story 2. Claim 2. 2 Tasks, 2 estimate asks (2 Tasks Closed so far) | CA, VE | as above | uncoded input x2 | A7 |
| 31 | B | trusted run at the merge commit fails on criterion 2b. Not-met verdict. Story Resolved to Active | VE | §4.3 post-merge run fails | no | |
| 32 | B | (create) Bug, New: parent story 2, Severity 2, Repro, Proposed Cause Implementation, Found In criterion 2b | VE | §4.5, §3.6, §7.1 parent open: follows the parent, no seal approval [D-90] | no | |
| 33 | B | Planner asks the operator for the Bug estimate | PL, OP | [call C5] | uncoded input x1 | A7 |
| 34 | B | Bug New to Active, under claim 2, on the story branch | CA | §4.5 follows its parent [call C52] | no | |
| 35 | B | (create) fix Task under the Bug. Reproducing Test Case, Regression = true. CI Pass. Task Closed | CA, CI | §4.4, §7.4 [D-91] | no | |
| 36 | B | second PR from the same branch. Bug Active to Resolved. Story Active to Resolved | CA | §4.5 fix Task Closed, reproducing test. §4.3 following Bug Resolved | no | |
| 37 | B | PR check passes (trusted run). Merge. Trusted run at the merge commit passes. Met on 2b | VE, CA | §6.4.3, §6.7 | no | |
| 38 | B | Bug Resolved to Closed (Fixed), Final Cause Implementation. Story 2 Resolved to Closed. Claim 2 Ended | VE | §4.5 rule T, story criteria Met. §4.3 | no | |

### 2.4 Story 3, the typo, and the NFR move (Days 4 and 5)

| # | Mode | Move (from, to) | Who | Rule passed | Approval | Flag |
|---|---|---|---|---|---|---|
| 39 | B | story 3 Approved to Active. Claim 3. 2 Tasks (4 Tasks Closed, so no ask) | CA | §4.3 | no | |
| 40 | B | OP asks for a one-word typo fix in criterion 3a. 3a is Ready, so its Statement is read-only | OP | §3.14. The only path is a successor | no | |
| 41 | B | (create) criterion 3a', Design. Tests story 3. Supersedes 3a | AN | §4.14, §5 same kind | no | |
| 42 | B | (create) Change Request, Proposed. Decided By the brief's Decision. Modifies 3a, Adds 3a' | AN | §4.18 needs Decided By and a target | no | A3 |
| 43 | B | CR Proposed to Approved. S: this also covers the seal | MA | §4.18 [D-124] | AP-CR x1 | |
| 44 | B | 3a Ready to Closed (Superseded) | AN | §4.14 under the approved CR | covered by AP-CR | |
| 45 | B | 3a' Design to Ready | MA | §4.14 "alone for a later criterion" | AP-REQ x1 | A4 |
| 46 | B | CR Approved to Closed (Merged). Plan Revision + 1 | SV | §4.18 every target revised | no | |
| 47 | F | story 3 PR, PR check, merge, post-merge run, Met on 3a' and 3b, Closed. Claim 3 Ended | CA, VE | as steps 25 to 29 | no | |
| 48 | F | Planner re-ranks the NFR to next week | PL, MA | [D-125] rank is free | no | |
| 49 | S | Planner proposes to remove the NFR from sealed Sprint 1. Scrum Master prepares, main agent asks | PL, SM, MA | §6.3 S1 remove a member | AP-SEAL x1 | A5 |
| 50 | S | Day 5: Sprint 1 Active to Review at the end date | SV | §6.2 | no | |
| 51 | S | outcomes proposed: stories 1 and 2 Done, story 3 Carried (high rank, 0 carries). Sprint report written | SM, VE | §6.3 [D-120] | no | A6 |
| 52 | S | Sprint 1 Review to Closed. Story 3 leaves the sprint: push, handoff, claim 3 Paused | OP, MA | §6.2, §6.3 [D-119] | AP-CLOSE x1 | |

### 2.5 Week 2: remaining work and release R1

| # | Mode | Move (from, to) | Who | Rule passed | Approval | Flag |
|---|---|---|---|---|---|---|
| 53 | S | Day 8: Sprint 2 sealed under R1 with story 3 and the NFR. Claim 3 resumes with a fresh lease | OP, SV | §6.2, §6.4.1 | AP-SEAL x1 | |
| 54 | S | story 3 PR, PR check, merge, post-merge run, Closed. Claim 3 Ended | CA, VE | as steps 25 to 29 | no | |
| 55 | B | NFR Approved to Active (claim 4), 1 Task, PR, PR check, merge, post-merge run, Met, Closed | CA, VE | §4.3 | no | |
| 56 | F | (create) Release R1, Planned. Test Plan Active. R1 Active at its start date | PL, SV | §6.5 Flow: start date | no | |
| 57 | B | release branch cut from `develop` and reported. R1 to Stabilizing. Scope frozen | CA, SV | §6.5 | no | |
| 58 | B | regression run on the release ref: 1 case (the story-2 Bug's test) passes | VE | §6.6, §7.4 | no | F5, C2 |
| 59 | S | Sprint 2 waits for its end date (Day 12). Then Review, outcomes Done x2, Review to Closed | SV, SM, OP | §6.2. rel-sprints-closed needs it | AP-CLOSE x1 | S2 |
| 60 | B | release checks: rel-e2e-met, rel-production-bugs, rel-untracked, rel-hotfix-merged and adrs-approved read indeterminate. F: also rel-sprints-closed. risks-discharged passes (steps 9 and 20). Ready is not entered | SV | §6.6, §8 empty population | | F1, F3, A12 |
| 61 | B | recorded omission of Decision[ADR] | OP | §8, §9 a process change | AP-PROC x1 | A14 |
| 62 | B | R1 Stabilizing to Ready, forced | OP | §8 a blocking rule forced | AP-FORCE x1 | F1 |
| 63 | B | Curator drafts notes in English and Arabic. Server proposes the version. R1 Ready to Go | MA, OP | §6.5 [D-52] [D-81] | AP-GO x1 | |
| 64 | B | Planner opens Enabler "Finish release" at Go, with no parent Feature, on the stabilization list | PL | §6.5 | no | A8 |
| 65 | B | that story is new scope. Go is void. R1 Go to Stabilizing. The tag is refused | SV | §6.5 [D-123] | | C1 |
| 66 | B | finish story New to Approved. Estimate ask (Enabler kind) | PL, OP | §4.3 Enabler, no approval | uncoded input x1 | |
| 67 | F | finish story Approved to Active, bound to the release branch (claim 5) | CA | §4.3, §6.4.3 Flow: Approved is enough | no | |
| 68 | S | the same claim is refused: no Active or Review sprint holds the story. Unblock: forced claim | OP | §4.3 needs sprint membership | AP-FORCE x1 | S1 |
| 69 | B | version and changelog Task, Test Case, CI Pass, Task Closed | CA, CI | §4.4 rule T [D-86] | no | A9 |
| 70 | B | PR to `main` and PR to `develop`. Story Resolved. 2 PR checks. 2 merges. 2 post-merge runs. Story Closed | CA, VE | §6.5, §6.7 | no | |
| 71 | B | checks recomputed. The same empty populations. R1 Stabilizing to Ready, forced again | OP | §8 | AP-FORCE x1 | F1, A10 |
| 72 | B | R1 Ready to Go (second answer) | MA, OP | §6.5 | AP-GO x1 | C1 |
| 73 | B | tag on the `main` merge commit (hook allows). R1 Go to Shipped | CA, SV | §6.5 | no | |
| 74 | B | production deployment reported. R1 Shipped to Deployed. Test Plan Closed | CA, SV | §6.5, §6.5.1. No approval to deploy | no | |

### 2.6 Production Bug and Patch release P1

| # | Mode | Move (from, to) | Who | Rule passed | Approval | Flag |
|---|---|---|---|---|---|---|
| 75 | B | (create) Production Bug, New: Found In Release R1 (deployed), Severity 3, Repro | OP | §4.6 | no | |
| 76 | B | New to Triaged: Found In story 1, reproduction, Priority | AN | §4.6 [D-112] | no | |
| 77 | B | (create) Release P1, kind Patch, Planned. Test Plan Active | PL, SV | §6.5 | no | A11 |
| 78 | B | OP schedules the Production Bug on P1's stabilization list. Hotfix branch reported. P1 to Stabilizing | OP, SV | §6.5 | uncoded input x1 | A11 |
| 79 | B | Triaged to Active, claim 6, branch `hotfix/<ID>-<slug>`. Estimate ask (Production Bug kind) | CA, OP | §4.6. F: the claim is enough. S: AP-SEAL under S1 | S: AP-SEAL x1. B: uncoded input x1 | A11 |
| 80 | B | fix Task, reproducing Test Case (Regression), CI Pass, Task Closed. PR into the hotfix branch. Active to Resolved | CA | §4.6 | no | |
| 81 | B | PR check. Merge. Post-merge run. Resolved to Closed (Fixed), Final Cause Implementation | VE, CA | §4.6, §6.4.3 merge target | no | |
| 82 | B | regression run: 2 cases pass | VE | §6.6 | no | |
| 83 | B | P1 checks: rel-defects-closed, rel-crs-merged, rel-acs-met, rel-e2e-met, rel-production-bugs, rel-untracked, rel-hotfix-merged, decisions-approved and risks-discharged read indeterminate | SV | §6.6, §8 | | F2 |
| 84 | B | P1 to Ready (forced). P1 to Go | OP, MA | §8, §6.5 | AP-FORCE x1, AP-GO x1 | |
| 85 | B | finish story at Go voids Go (as steps 64 to 65). Estimate ask. S: forced claim (claim 7) | PL, OP | §6.5 [D-123] | B: uncoded input x1. S: AP-FORCE x1 | C1, S1 |
| 86 | B | Task, PRs to `main` and `develop`, 2 PR checks, 2 merges, 2 post-merge runs. Story Closed | CA, VE | §6.5 | no | |
| 87 | B | P1 to Ready (forced again). P1 to Go. Tag. Shipped. Deployed | OP, MA, CA, SV | §8, §6.5 | AP-FORCE x1, AP-GO x1 | C1 |

### 2.7 End of week 2: Feature and Epic

| # | Mode | Move (from, to) | Who | Rule passed | Approval | Flag |
|---|---|---|---|---|---|---|
| 88 | B | Feature Active to Resolved | MA | §4.2 every child story and Bug Closed | no | |
| 89 | B | Feature Resolved to Closed: G-PROGRESS, decisions-approved, adrs-approved (omission), acs-met, defects-closed (Severity 2 Bug), wbs-done | VE | §4.2, §8 | no | F3, F6 |
| 90 | B | Epic Active to Resolved. Resolved to Closed with Gate Outcome Go. risks-discharged passes only because the Risk stayed Open with the Discharged By link of step 20 | MA, VE | §4.1, §8 | AP-EPIC x1 | F4 |

## 3. Flags

| Id | Type | Part, section | Finding | Effect in this trace |
|---|---|---|---|---|
| S1 | STALL | 02 §4.3, 04 §6.4.3, §6.5 | In Sprint mode §4.3 lets a story be claimed only as a member of the Active or Review sprint. §6.4.3 also allows a stabilization-list item, but §4.3 does not. The finish story is opened after the last child sprint closed. | Sprint: +2 AP-FORCE |
| S2 | STALL | 04 §6.2, §6.6 | A sprint reaches Review only at its end date and closes from Review. rel-sprints-closed needs every child sprint Closed. Cancel drops the members from scope. | Sprint mode fits in 14 days only if R1 Go, tag, deploy, the Production Bug and all of P1 happen on Days 12 to 14, two of them weekend days |
| F1 | FORCE | 04 §6.6, 05 §8 | An empty population reads indeterminate and blocks Go. rel-production-bugs, rel-untracked and rel-hotfix-merged count the failing set, so a clean release is empty. rel-e2e-met is empty with one repo. Flow: rel-sprints-closed has no child sprints. A Waiver turns only a fail into waived (§8). A recorded omission covers a type and kind, not a check. The exit is AP-FORCE (§8, AS13). | 2 AP-FORCE per release (with C1) |
| F2 | FORCE | 04 §6.6, 05 §8 | A Patch whose scope is one Production Bug also empties rel-acs-met, rel-crs-merged, rel-defects-closed, decisions-approved and risks-discharged. | folded into F1 |
| F3 | FORCE | 05 §8 adrs-approved | No ADR in the project reads indeterminate. It blocks Feature Closed, Epic Closed and release Ready. Exit: a recorded omission (AP-PROC) or AP-FORCE at each move. | +1 AP-PROC |
| F4 | FORCE | 05 §8 risks-discharged, 02 §4.16 | A Risk moved to Mitigated or Closed leaves the population, which then reads indeterminate. It blocks Epic Closed and release Ready. It passes only while the Risk stays Open with a Discharged By link. | 0 here (trap avoided), else +1 AP-FORCE |
| F5 | FORCE | 05 §7.4, 01 §3.12, 04 §6.6 | Only a bug-reproducing Test Case gets Regression = true by rule. Anyone who may edit a Test Case may set the flag, but nothing does so by default. A release with no earlier Bug then has an empty suite, and an empty suite blocks Go. R1 passes only because story 2 failed. | 0 here, else folded into F1 |
| F6 | FORCE | 05 §8 defects-closed | A Feature with no Severity 1 or 2 Bug reads indeterminate and blocks Feature and Epic Closed. | 0 here (AS5), +2 AP-FORCE at Severity 3 |
| A1 | AMBIGUOUS | 02 §4.3, 01 §3.4, 04 §6.9.2 | §4.3 needs a parent Feature at story create. §3.4 needs it only before Active. §6.9.2 creates stories first, then Features. | order changed: Feature first |
| A2 | AMBIGUOUS | 05 §7.3, 04 §6.9.7 | §7.3 says "the trusted run writes the result", and the trusted run runs only at the PR head and the merge commit. §6.9.7 says CI writes Pass results. Reading 2: a Task cannot close before the PR check, and the story cannot reach Resolved without closed Tasks. | reading 1 used. Reading 2 is a STALL |
| A3 | AMBIGUOUS | 02 §4.18, 01 §3.18 | A Change Request needs Decided By a Decision, even for a typo. Either link an unrelated Decision, or create one. Whether it must be Approved is not said. | +1 AP-DEC if a new Decision must be Approved |
| A4 | AMBIGUOUS | 02 §4.14, log D-124 | The typo needs AP-CR (supersede) and AP-REQ (successor to Ready). D-124 speaks of one approval. | 2 approvals counted, 1 if AP-CR covers both |
| A5 | AMBIGUOUS | 04 §6.3 | A mid-sprint removal under S1 has no named outcome. Returned needs no CR. Cut needs a CR. | +1 CR and AP-CR if Cut |
| A6 | AMBIGUOUS | 02 §4 AP-RPT, log D-83 | "Any report snapshot" needs AP-RPT. Which reports are snapshots (sprint report, daily report) is not said. | +2 (sprint reports) to +12 (daily reports too) |
| A7 | AMBIGUOUS | 04 §6.9.4, 00 §2.1 | "Hours per item of that kind": per item or per kind, and whether Task is a kind. Agents may not estimate, so every Task estimate comes from the Planner. | 12 asks counted, 6 per kind |
| A8 | AMBIGUOUS | 04 §6.5, 02 §4.3, 01 §3.4 | The finish story "needs no parent Feature". §4.3 create and §3.4 Active both require one. If refused, no item may merge the release branch into `main` (R7), which is a STALL for every release. | created (AS14), else STALL |
| A9 | AMBIGUOUS | 04 §6.5, log D-109 | Version and changelog commits are non-bug work on a release branch, which D-109 puts under AP-SEAL. §6.5 is silent for the finish story. | +2 AP-SEAL if D-109 applies |
| A10 | AMBIGUOUS | 04 §6.6 rel-regression-passed | "The latest run on the release ref" after the finish merges move the ref: does the earlier run still count? | +2 regression runs, and a fail voids Go again |
| A11 | AMBIGUOUS | 04 §6.5, 02 §4.6, log D-45, D-65 | Kind Patch is for feedback (D-65). D-45 sends a Production Bug fix into a sprint. §6.5 lets the operator schedule it on a Patch list. A Patch has no sprint, so in Sprint mode it never enters Active. §4.6 asks AP-SEAL under S1 even for a Patch-list item. | S: 1 AP-SEAL counted, 0 in the other reading |
| A12 | AMBIGUOUS | 04 §6.6 rel-crs-merged | Does a CR that targets a criterion "change an item in scope"? | population 1 or empty (forced anyway) |
| A13 | AMBIGUOUS | 04 §6.9.1, §6.4.3, 07 App. A, log D-59, D-132 | The repo-link approval (D-59, onboarding, marked out of scope in Appendix A) and the protected-file approval (D-132, §6.4.3) have no approval code and no record shape in §4. | 2 uncoded approvals |
| A14 | AMBIGUOUS | 05 §8, §9 | A recorded omission marks "a required type and kind". The template does not say whether ADR is required. | if not allowed: AP-FORCE at Feature, Epic and each release Ready |
| C1 | CONTRADICTION | 04 §6.5, log D-123 | The finish story is opened at Go and joins the stabilization list, which is release scope. D-123 voids Go on a scope change before the tag. So every Go voids itself. If "at Go" repeats on the new Go, the loop never ends. | +1 AP-FORCE and +1 AP-GO per release |
| C2 | CONTRADICTION | 05 §7.4, 04 §6.6, log D-45 | D-45 requires a regression E2E test for a release. No rule puts an E2E test in the suite or checks its Test Type. R1's regression run is one non-E2E case, and it passes. | R1 ships with no E2E regression |

## 4. Counts

### 4.1 Coded operator approvals (base readings: AS1 to AS12)

| Code | Flow | Sprint | Steps |
|---|---|---|---|
| AP-REQ | 5 | 5 | 12 (x4), 45 |
| AP-DEC | 1 | 1 | 11 |
| AP-CR | 1 | 1 | 43 |
| AP-PROC | 1 | 1 | 61 |
| AP-FORCE | 4 | 6 | 62, 71, 84, 87. S: also 68, 85 |
| AP-GO | 4 | 4 | 63, 72, 84, 87 |
| AP-EPIC | 1 | 1 | 90 |
| AP-SEAL | 0 | 4 | 17, 49, 53, 79 |
| AP-CLOSE | 0 | 2 | 52, 59 |
| Total coded | 17 | 25 | |

Of these, the flags cause 7 in Flow (AP-PROC 1, AP-FORCE 4, AP-GO 2) and 9 in Sprint (plus 2 forced claims).

### 4.2 Operator inputs with no approval code (same in both modes)

| Input | Count | Steps |
|---|---|---|
| repo-link approval (D-59), protected connector files (D-132) | 2 | 1, 2 |
| project set-up (create, mode, test command) | 1 | 1 |
| capacity | 1 | 14 |
| estimates while a kind has fewer than 3 Closed items | 12 | 13 (x4), 21 (x2), 30 (x2), 33, 66, 79, 85 |
| Production Bug scheduled on the Patch list | 1 | 78 |
| Total | 17 | |

### 4.3 Separate interactions (the operator answers each request when asked)

| Measure | Flow | Sprint |
|---|---|---|
| Coded approvals, one answer each (no batch answer exists in §9.1) | 17 | 25 |
| Uncoded inputs | 17 | 17 |
| Total separate answers | 34 | 42 |
| Distinct sittings (answers asked at the same moment grouped) | about 14 | about 18 |
| Range under the AMBIGUOUS readings (A3 to A7, A9, A11, A14) | 27 to 48 | 34 to 59 |

### 4.4 Other counts

| Measure | Flow | Sprint | Composition |
|---|---|---|---|
| Verifier runs | 22 | 24 | PR checks 10, post-merge decisions 8 (one is the story-2 failure), regression runs 2, Feature 1, Epic 1. S: +2 close-outcome reviews |
| Trusted test runs (sandbox, PR head or merge commit) | 22 | 22 | stories 10 (story 2 has 4), finish stories 8, Production Bug 2, regression 2. 20 if the two finish PRs share one head run |
| CI pipeline runs (branch Pass for Tasks) | 11 or more | 11 or more | at least one per Task |
| Change Requests | 1 | 1 | the typo (+1 if A5 reads Cut) |
| Claims | 7 | 7 | stories 1 to 3, NFR, finish R1, Production Bug, finish P1. The story-2 Bug uses claim 2. S: claim 3 pauses once and resumes |

## 5. Judgment

The workload is not acceptable for one operator. Four stories and one small bug cost 34 answers in Flow and 42 in Sprint, about 8 to 10 per story. The field review says an operator with this record already loosens rules that ask for less. About half of the answers do no governing work. They come from checks that read indeterminate on a clean state (7 to 9 forces, omissions and repeat Go answers) and from estimate asks on a new project (12). The real decisions (requirements, the Decision, the typo, the release Go, the Epic, and in Sprint mode the seals and closes) are about 10 in Flow and 16 in Sprint. Three changes would cut the most.
1. Let a check declare "pass when empty" (rel-production-bugs, rel-untracked, rel-hotfix-merged, rel-e2e-met, adrs-approved, defects-closed, risks-discharged), or "not applicable" by release kind. This removes every release AP-FORCE and the AP-PROC: -5 in both modes. The Sprint forced claims stay.
2. Keep the finish story out of release scope and out of the D-123 void, and let any stabilization-list item be claimed in Sprint mode. This removes the second Go and force per release and the forced claims: -4 in Flow, -6 in Sprint.
3. Add batch answers and default estimates: one answer for a recommended set (the Day-1 intake, a CR with its successor criterion, a sprint close with the next seal), and a per-kind default estimate the operator edits later. This removes 12 estimate asks and 5 to 6 approval answers: -17 in Flow, -18 in Sprint.
Changes 1 and 2 overlap (-7 in Flow, -9 in Sprint together). With all three, Flow drops to about 10 answers and Sprint to about 15 for the same two weeks.

## 6. Trace 2: the same scenario against the revised spec

Inputs: the revised parts 00 to 07, and log rows D-135 to D-148. Same setting, same method, same flag types as Trace 1.
Step numbers match Trace 1. "As T1" means the move, actor, rule and approval did not change.

### 6.1 Assumptions that changed

| Id | Assumption in Trace 2 | Effect if the other reading holds |
|---|---|---|
| AS5 | The story-2 Bug has Severity 2. It no longer matters: defects-closed is an absence check (§8, D-135). | none |
| AS9 | A Task closes on a trusted run at the branch head (§7.3). No CI branch Pass is needed. | none |
| AS10, AS13 | No longer needed. No check reaches Ready by force. | none |
| AS11 | The Planner sets every estimate from per-kind defaults and never asks (D-138). | none |
| AS15 | The typo is an editorial edit under D-137 (§3.1): the Verifier confirms the meaning is unchanged, the Analyst edits criterion 3a in place. The log wins over §3.14 (precedence rule of the log). | flag T2-C1: a CR with its successor criterion in one answer (+AP-CR, +AP-REQ, +1 answer, +1 CR) |
| AS16 | The consumer agent gives story 1's second Test Case Test Type e2e. Its Regression flag is true by default (§7.4). | flag T2-A9 |
| AS17 | Sprint 2 closes early on Day 10, when both members are Done (§6.2). The answer that closes Sprint 1 also seals Sprint 2 (D-136). | none |
| AS18 | Separate answers are counted twice: one answer per request, and with D-136 batching (one answer per set the main agent recommends). | none |

### 6.2 Trace

| # | Mode | Move (from, to) | Who | Rule passed | Approval | Flag |
|---|---|---|---|---|---|---|
| 1 | B | project created, mode picked, test command declared. Repo linked as Area Path | OP | §6.9.1, §4 AP-PROC (repo link) | AP-PROC x1 | |
| 2 | B | connector writes the pointer, plugin enable, hooks, settings and `.mcp.json` | connector, OP | §6.4.3 [D-132], §4 AP-PROC | AP-PROC x1 | |
| 3 to 10 | B | as T1. Feature before stories is now required only before Active (§3.4), so the §6.9.2 order works | AN, PL, SV | §4.3 (create) has no parent rule | no | |
| 9 | B | Risk New to Active. Story 1 Mitigates it. No Discharged By link is needed | AN, PL | §4.16 | no | |
| 11, 12 | B | Decision to Approved. 4 stories to Approved with 7 criteria to Ready. One recommended set | MA, OP | §4.15, §4.3, §4.14, §9.1 [D-136] | AP-DEC x1, AP-REQ x4 | |
| 13 | B | Planner sets estimates from per-kind defaults. The operator is not asked | PL | §6.9.4 [D-138] | no | |
| 14 | B | operator sets capacity | OP | §6.9.4 | uncoded input x1 | |
| 16, 17 | S | as T1. Sprint 1 sealed, R1 Active | PL, OP, SV | §6.2 | AP-SEAL x1 | |
| 18 to 22 | B | as T1. Tasks get Planner default estimates. Test Case 1b has Test Type e2e, so Regression = true | CA, PL | §4.4, §7.4 | no | T2-A9 |
| 23, 24 | B | CA asks for a trusted run at the branch head. Its Pass closes both Tasks | CA, VE | §7.3 [D-134] [D-108] | no | |
| 25 to 29 | B | as T1: Resolved, PR check, merge, post-merge run, Closed. Claim 1 Ended | CA, VE | §4.3 | no | T2-A4 |
| 29a | B | Risk State Open to Mitigated (story 1 Closed Mitigates it) | VE | §4.16 | no | |
| 30 to 38 | B | as T1 for story 2, the post-merge failure, the Bug and its fix. Task Pass from branch-head trusted runs | CA, VE | §4.3, §4.5, §7.3 | no | |
| 39 | B | as T1. Story 3 claimed | CA | §4.3 | no | |
| 40 to 46 | B | OP asks for the typo fix. AN proposes a wording-only edit of 3a. VE confirms the meaning is unchanged. AN edits 3a in place. Journaled as editorial, shown in the brief | OP, AN, VE | §3.1 [D-137] | no | T2-C1, T2-A1 |
| 47, 48 | F | as T1. Story 3 Closed on Day 4. NFR re-ranked, no approval | CA, VE, PL | §4.3, [D-125] | no | |
| 49 | S | NFR removed from Sprint 1. Outcome Returned. In the Scrum Master's daily set | PL, SM, OP | §6.3 S1, mid-sprint removal ends Returned [D-142] | AP-SEAL x1 | |
| 50, 51 | S | Day 5: Sprint 1 to Review. Outcomes: stories 1, 2 Done, story 3 Carried | SV, SM, VE | §6.2, §6.3 | no | |
| 52, 53 | S | one answer: Sprint 1 Closed with its report, Sprint 2 sealed with story 3 and the NFR. The carry lands in a sealed sprint, so claim 3 resumes at once if it paused | OP | §6.2, §6.3, §4 AP-RPT, §9.1 [D-136] | AP-CLOSE x1, AP-RPT x1, AP-SEAL x1 | |
| 54, 55 | B | story 3 (S) and the NFR (B) finish as T1, with branch-head runs for their Tasks | CA, VE | §4.3 | no | |
| 56 | F | R1 created, Planned to Active at its start date | PL, SV | §6.5 | no | |
| 59 | S | Day 10: every Sprint 2 member is Done. Sprint 2 to Review and Closed early, with its report. §6.2 names no actor for the early move to Review (SV assumed) | SV, OP | §6.2 early close | AP-CLOSE x1, AP-RPT x1 | |
| 57, 58 | B | release branch cut. R1 to Stabilizing. Regression run: 2 cases (the e2e case and the Bug's case) pass | CA, SV, VE | §6.5, §6.6 | no | |
| 60 | B | checks. Coverage, populated, pass: rel-scope-verified (4 stories), rel-acs-met (7 live criteria), rel-regression-passed (2 cases, 1 e2e). Absence, pass when empty: rel-e2e-met, rel-production-bugs, rel-untracked, rel-hotfix-merged, decisions-approved, adrs-approved, risks-discharged. F: rel-sprints-closed empty. S: rel-sprints-closed 2 Closed. R1 Ready | SV | §6.6, §8 [D-135] | no | T2-A2 |
| 61, 62 | B | not needed: no omission, no force | | | | |
| 63 | B | one answer: R1 Go, version 1.0.0, notes in English and Arabic, the release report | MA, OP | §6.5, §4 AP-GO, AP-RPT | AP-GO x1, AP-RPT x1 | |
| 64, 65 | B | finish story opened at Go. It is not release scope, so Go stays valid | PL | §6.5 | no | T2-A3 |
| 66 to 68 | B | finish story New to Approved (Enabler). Claimed in both modes: Sprint mode allows a stabilization-list item | PL, CA | §4.3 | no | T2-A5 |
| 69 | B | version and changelog Task. Branch-head trusted run. Task Closed. No AP-SEAL | CA, VE | §6.5, §7.3 | no | see 6.5 |
| 70 | B | PRs to `main` and `develop`. 2 PR checks. 2 merges. 2 post-merge runs. Finish story Closed on its Tasks and an evidence link (Enabler, no criterion) | CA, VE | §6.5, §3.4 Enabler rule | no | T2-A6, T2-A8 |
| 71, 72 | B | not needed. rel-regression-passed reads the last run before the finish merges, so Go stays valid | | §6.6 | | |
| 73, 74 | B | tag on the `main` merge commit. Shipped. Deployment reported. Deployed | CA, SV | §6.5 | no | |
| 75, 76 | B | as T1. Production Bug, Severity 3, Triaged with Found In story 1 | OP, AN | §4.6 | no | |
| 77 | B | P1, kind Patch, Planned. F: Active at its start date. S: no child sprint, so no Active entry | PL, SV | §6.5 table | no | T2-A7 |
| 78 | B | Production Bug scheduled on P1's stabilization list. Hotfix branch reported. P1 to Stabilizing | OP, SV | §6.5 "scheduling one needs AP-SEAL", §4.6 | AP-SEAL x1 | |
| 79 to 82 | B | claim 6, fix Task, branch-head run, PR check, merge into the hotfix branch, post-merge run, Closed (Fixed). Regression run: 3 cases pass | CA, VE | §4.6 | no | |
| 83, 84 | B | P1 checks. Coverage: rel-scope-verified (the Production Bug), rel-regression-passed (3 cases, 1 e2e) pass. rel-acs-met is not applicable for a Patch. Absence checks pass when empty. P1 Ready. One answer: Go 1.0.1, notes, report | SV, MA, OP | §6.6, §8 [D-135] | AP-GO x1, AP-RPT x1 | |
| 85 to 87 | B | finish story as steps 64 to 74. Tag 1.0.1. Shipped. Deployed | PL, CA, VE, SV | §6.5, §3.4 Enabler rule | no | T2-A8 |
| 88, 89 | B | Feature Resolved, then Closed. All Feature checks pass with no omission | MA, VE | §4.2, §8 | no | |
| 90 | B | Epic Resolved, then Closed. risks-discharged is empty (the Risk is Mitigated) and passes | MA, VE, OP | §4.1, §8 | AP-EPIC x1 | |

### 6.3 Flags in Trace 2

Every Trace 1 flag is resolved except the ones below. S1, S2, F1 to F6, A1 to A14, C1 and C2 no longer fire on this scenario.

| Id | Type | Part, section | Finding | Effect |
|---|---|---|---|---|
| T2-C1 | CONTRADICTION | 01 §3.14, §3.1 bullet 4, 02 §4.14, log D-137 | D-137 (and §3.1) allow a wording-only edit of approved text with no Change Request. §3.14 still says a Ready criterion's Statement is read-only and "a change is a successor". §3.1 says an immutable item changes only through a successor. §4.14 has no row for an editorial edit. | log wins: 0 approvals, but story 3's AP-REQ record still binds the old content hash (§9.1). Spec text: AP-CR and AP-REQ in one answer, 1 CR |
| T2-C2 | CONTRADICTION | 04 §6.5 (tagged D-145), log D-109 | D-109 puts "non-bug work on a release branch" under AP-SEAL. §6.5 exempts the finish story's version and changelog commits as "release work, not non-bug feature work". D-145 accepts the release design but does not state this exemption. See 6.5. | 0 approvals counted. +2 AP-SEAL under D-109 as written |
| T2-A1 | AMBIGUOUS | 04 §6.3 S1, log D-124, D-137 | In a sealed sprint S1 asks AP-SEAL for "change a member's scope", and scope is approved content. D-124 let the CR cover the seal. With no CR, it is not said whether an editorial edit needs AP-SEAL. | Sprint: +1 AP-SEAL (in the daily set) |
| T2-A2 | AMBIGUOUS | 05 §8 bullet 1 | "An empty check never reads as a pass" still stands above the D-135 bullet that lets an absence check pass when empty. | none if D-135 wins. Else every absence check blocks again |
| T2-A9 | AMBIGUOUS | 04 §6.6, 05 §7.4, 01 §3.12, §3.1 | rel-regression-passed needs a Ready e2e Test Case, and nothing asks for one before the cut. But Test Type is a plain field on a mutable Test Case, and whoever may move a Test Case may edit it. Relabelling any unit test as e2e passes the check with no approval. So D-45's E2E regression rests on a label nobody checks. | 0 approvals. The guard is weak, not a force |
| T2-A8 | AMBIGUOUS | 02 §4.3 Resolved to Closed, 01 §3.4, 05 §8 | The §4.3 row says "none live = indeterminate, forced only" with no kind qualifier. §3.4 says an Enabler closes on its Tasks and needs no criterion, and §8 names only requirement stories. The finish stories are Enablers. | 0 under the named-case reading. +2 AP-FORCE under the row reading |
| T2-A3 | AMBIGUOUS | 04 §6.5 | Scope is "the Done members plus the stabilization list". The finish story "is a stabilization-list item" but "not release scope". The named case wins. | none under that reading |
| T2-A4 | AMBIGUOUS | 05 §7.3, 04 §6.4.3 | The PR check "includes the trusted run at the PR head". It is not said whether a branch-head run at the same commit counts. | 30 trusted runs, or 20 with reuse |
| T2-A5 | AMBIGUOUS | 01 §3.4 bullet "Required at Active" | "At Active: a parent Feature and a claim" lacks the finish-story exception that the Parent line and §4.3 now carry. | none under the named-case reading |
| T2-A6 | AMBIGUOUS | 04 §6.4.3, §6.5 | "A stabilization-list item merges into the release branch", but the finish story's own branch is the release branch, and it merges into `main` and `develop`. Which merge closes it is not said. | none on counts |
| T2-A7 | AMBIGUOUS | 04 §6.5 state table | A Hotfix or Patch has no child sprint. In Sprint mode its Active entry is undefined, and Planned to Stabilizing is not listed as allowed. | none on counts |

Remaining from Trace 1 as a note, not a flag: one Active claim per session (§6.4.1) still keeps the agent idle from the PR pass to Closed.

### 6.4 Counts

| Code | Flow | Sprint | Steps |
|---|---|---|---|
| AP-PROC | 2 | 2 | 1, 2 |
| AP-REQ | 4 | 4 | 12 |
| AP-DEC | 1 | 1 | 11 |
| AP-SEAL | 1 | 4 | 78. S: also 17, 49, 52 |
| AP-CLOSE | 0 | 2 | 52, 59 |
| AP-GO | 2 | 2 | 63, 84 |
| AP-RPT | 2 | 4 | 63, 84. S: also 52, 59 (each in the same answer as AP-GO or AP-CLOSE) |
| AP-EPIC | 1 | 1 | 90 |
| AP-CR, AP-FORCE, AP-WV | 0 | 0 | |
| Total coded | 13 | 20 | |

| Measure | Flow | Sprint |
|---|---|---|
| Answers, one per request (AP-RPT shares the AP-GO or AP-CLOSE answer) | 11 | 16 |
| Answers with D-136 batching | 6: set-up, intake, Go R1, Patch scheduling, Go P1, Epic | 10: set-up, intake, seal 1, daily set (NFR), close 1 with seal 2, close 2, Go R1, Patch scheduling, Go P1, Epic |
| Uncoded operator inputs (project set-up, capacity) | 2 | 2 |
| Total answers, unbatched and batched | 13 and 8 | 18 and 12 |
| Under T2-C1 (spec text) and T2-A1 | +1 answer (CR set) | +1 or +2 |
| Verifier decisions | 23 | 25 |
| Trusted test runs | 30 (20 with reuse, T2-A4) | 30 (20) |
| Change Requests | 0 (1 under T2-C1) | 0 (1) |
| Claims | 7 | 7 |

Verifier decisions: PR checks 10, post-merge decisions 8, regression runs 2, Feature 1, Epic 1, the editorial check 1. Sprint adds 2 close-outcome reviews.
Trusted runs: stories 15 (story 2 has 6), finish stories 10, Production Bug 3, regression 2. The branch-head runs for Tasks add 8 against Trace 1.

Every gate and check reaches pass without a force, a waiver or an omission in both modes. This holds under two readings: D-135 wins over §8 bullet 1 (T2-A2), and the Enabler rule wins over the §4.3 Closed row (T2-A8). rel-regression-passed passes on an e2e label that nobody checks (T2-A9).

### 6.5 Judgment on A9 (finish-story commits need no AP-SEAL)

Sound in intent, with one gap. AP-GO already approves the version and both notes, so an AP-SEAL for the commits that write them would ask the same question twice. The gap: the exemption rests on the purpose of a commit ("release work"), and no hook or check can see purpose. The finish story's bound branch is the release branch. Any commit under its claim passes the hook, counts as covered for rel-untracked, and does not void Go. rel-regression-passed reads the run before the finish merges, so those commits get only the PR-check and post-merge runs, never the regression run. Two fixes close it: the Verifier's PR check for a finish story refuses a diff outside the version and changelog files, and D-109 in the log is reworded to "non-bug feature work" so that the spec and the log say the same thing.

### 6.6 Judgment

The workload is now acceptable for one operator. The same two weeks take 8 batched answers in Flow and 12 in Sprint (13 and 18 unbatched), against 34 and 42 in Trace 1. Every answer left is a real decision: set-up, intake, seals and closes, two Go answers, the Patch scheduling and the Epic. The open risks are T2-C1 and T2-C2, where the spec and the log disagree, and T2-A9, where the E2E regression rule can be met by relabelling a unit test.
