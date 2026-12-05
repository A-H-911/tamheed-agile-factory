# Tamheed Agile Factory process v1: links

Part of the process model. Read `00-index.md` first for status, precedence and tags.
Update 2026-12-03: Gate A cuts applied in this part (D-227): M-3, M-6, M-7, M-18a, M-20, M-24, M-25, M-26 and M-28.

## 5. Links

Topology: tree = one parent, no cycles. dependency = directed, no cycles. network = no direction. directed = direction, cycles allowed. [call C27]
Origin: ADO = a link type of the Azure DevOps Agile process. TAF = a link type that Tamheed Agile Factory adds. [D-239]
"Work" = Epic, Feature, User Story, Task, Bug, Production Bug. Spike is named where a rule allows it. Brackets name a kind. "Read by" names the rules and gates that read the link. [call C27]

| Link (forward / reverse) | Origin | Topology | Source | Target | Cardinality | Read by | Tag |
|---|---|---|---|---|---|---|---|
| Child / Parent | ADO | tree | Epic, Feature, User Story, Bug, Production Bug, Spike | Feature of Epic. User Story, Spike of Feature. Bug of User Story, or of Feature at Cause Integration. Task of User Story, Bug, Production Bug, Spike | one parent per child | hierarchy, wbs-done, G-TRACE work leg | [D-45] [D-64] [D-88] [call C27] [D-227] |
| Related | ADO | network | any | any | many | Risk Materialized, the risks-discharged population (§8) | [D-93] [call C24] [D-231] |
| Successor / Predecessor | ADO | dependency | predecessor: Work, Spike, Issue, Decision, Risk | successor: Work, Spike, Issue[Question], Decision | many | claimability, active Impediment | [D-106] [call C27] [D-227] |
| Duplicate / Duplicate Of | ADO | tree | Bug, Production Bug, Feedback | the same type | one original | Closed as Duplicate | [call C27] |
| Tests / Tested By | ADO | dependency | Test Case | Task, Bug, Production Bug, User Story, Constraint, Decision, Risk, Issue[Question], Spike, Acceptance Criterion | a Task: 1 or more. A case: many | rule T, criterion Met evidence (§7.3) | [D-85] [D-86] [D-186] [D-227] |
| Tests / Tested By | ADO | dependency | Acceptance Criterion | one User Story[Requirement, Non-functional], Constraint or Feature | a criterion: exactly 1 subject | acs-met, G-TRACE, story Closed | [D-61] [call C15] |
| Test Case / Shared Steps | ADO | dependency | Test Case | Shared Steps | many | none | [D-84] |
| References / Referenced By | ADO | dependency | Test Case | Shared Parameters | many | none | [D-84] |
| Derives From / Derived Into | TAF | directed | see the list below | see the list below | many | D-80 split, outcome Split, D-92, D-95, Lesson Promoted, Deferred Work | [D-80] [D-92] [D-95] [D-227] |
| Mitigates / Mitigated By | TAF | directed | Work, Spike[Experiment, PoC], Decision, Test Case, Acceptance Criterion, Constraint, Issue[Question], Lesson[Convention] | Risk | many | Risk Mitigated, the risks-discharged population (§8) | [D-61] [call C27] [D-227] [D-231] |
| Implements / Implemented By | TAF | directed | Work | Decision, Constraint, User Story[Requirement, Non-functional], Issue[Question], Acceptance Criterion | many | G-TRACE decision leg, Decision Implemented | [D-92] [call C27] [D-227] |
| Discharges / Discharged By | TAF | directed | Test Case, Acceptance Criterion | Risk, Issue[Question]. Never Issue[Impediment] | many | risks-discharged, Risk Closed | [D-61] [call C27] [D-227] |
| Supersedes / Superseded By | TAF | dependency | any | the same type and the same kind (Tier, Story Kind, Constraint Kind, Lesson Kind, Spike Kind, Issue Kind, Gate Kind) | one successor | immutability, Closed as Superseded | [D-61] |
| Adds, Modifies, Removes / Added By, Modified By, Removed By | TAF | directed | Change Request | Work, Spike, Constraint, Acceptance Criterion, Test Case, Risk, Issue, Deferred Work, Execution Gate. Modifies also targets a Decision[Decision tier]. An ADR-tier target is refused | 1 or more targets in total | Merged, Cut, rel-crs-merged, Decision change rule | [D-61] [D-114] [call C27] [D-227] |
| Waives / Waived By | TAF | directed | Waiver | any item in the rule's population | 0 or more. None = the whole rule | every waivable check | [D-96] [call C35] |
| Decided By / Decides | TAF | directed | any | Decision | many | Won't fix, Change Request, G-TRACE, Issue answer that changes scope | [D-92] [D-94] |
| Found In / Revealed | TAF | directed | Bug, Production Bug | Bug: Acceptance Criterion, Test Case, Task, User Story (each story of an integration gap). Production Bug: User Story | Production Bug: 1 or more, 0 only for cause Environment | Triaged, defects-closed | [D-112] [D-64] |
| Learned From / Taught | TAF | directed | Lesson[Lesson] | Bug, Production Bug, Decision, Risk, Feature, User Story, Task, Spike | 1 or more, or a Source Event | Lesson create | [D-97] [call C27] [D-227] |
| Carries / Carried By | TAF | directed | Work | Deferred Work | one carrier | Deferred Work create | [D-63] [D-227] |
| Gates / Gated By | TAF | directed | Execution Gate | any live item | many | gate check | [D-63] [D-144] |

Derives From endpoints, kind-aware. [D-61] [call C27]
- User Story[Requirement, Non-functional] to: Decision, the first split story, Constraint, Issue[Question], Spike, Bug or Production Bug (requirement gap), Feedback[Inbound]. [D-80] [D-95] [call C27] [D-227]
- Constraint to: Decision, Constraint, Issue[Question], Spike. Acceptance Criterion to: Decision, Constraint. [call C27] [D-227]
- Decision to: Decision (an ADR from a Decision-tier item), Spike, Issue[Question]. Issue to: Decision, Issue[Question]. [call C27] [D-227]
- Risk to: Issue[Question] (an invalidated assumption). [call C24] [D-227]
- Lesson[Skill] to: Lesson[Lesson, Convention]. Any work item to: Deferred Work (activation), Feedback[Inbound] (intake). The rest of a Split outcome to: the original item, of the same type (§6.3). [D-63] [call C39] [D-227]

Other link rules.
- Artifact links (not work links): commit, pull request, branch, tag, build, document page, hyperlink. [call C27]
- The Branch artifact link binds an item to its one branch. It is set at the first claim and kept on takeover. [D-101] [call C50]
- Dropped Agile link types: Affects (CMMI only) and the cross-organization links. One project lives on one home server. [D-05] [call C27]
- A kind-aware endpoint is checked at write and swept by G-REL. A supersede across kinds is refused. [D-61]
- An item-reference field is checked like a link by G-IDS. [call C20]
- A link is never removed. It ends with an end revision, actor and reason. The actor that may edit the source item, or the operator, ends it. A link that an immutable record holds changes only by a successor. [D-121 R1]
- The actor that may edit the source item adds its links. Ending a link that a move the item already passed would now fail needs AP-FORCE. A link type change ends the old link and adds the new one in one write. The Branch link is never ended by hand. [call C64]

### 5.1 Measuring link use

- No census of link use in field data exists. This document therefore names no zero-use link from data. [call C26]
- Each preview import counts links per type in its fidelity report. No live count runs. [D-40] [call C26] [D-227]
- A link type with zero use across the field imports, and no v1 rule that reads it, is proposed for removal as a process change. [D-83] [call C26]
- The importer maps tamheed `satisfies` to Implements. A source that Implements does not allow, such as a PoC Spike, loses that link. [call C25] [D-227]
- The new links (Carries, Gates, Shared Steps, References) have no field data by construction. That alone is no reason to drop them. [call C26] [D-227]
