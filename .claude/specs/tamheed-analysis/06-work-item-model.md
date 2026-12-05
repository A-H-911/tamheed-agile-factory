# Tamheed Agile Factory work item model: "Tamheed Agile Factory process"

Status: PROPOSAL

Inputs: `decisions-log.md` (F- and D- rows are binding), the tamheed source (`plugins/tamheed/db/schema.sql`, `migrations/002` to `012`, `docs/entities.md`, `RELATION_RULES` and `BASELINE_ENTITY_TYPES` in `tamheed_server.py`), analyses 00 to 05, `research/data-store.md`, and Microsoft Learn pages read on 2026-12-02.
This file replaces sections 3.2 to 3.4 of `00-capability-map-draft.md` (D-23 reopened them).

## Summary

1. The tamheed store has 40 entity families and 5 furniture tables. FR- and NFR- share one table but map apart, so step 1 lists 46 rows.
2. "Tamheed Agile Factory process" inherits from Agile. It keeps Epic, Feature, User Story, Task, Bug, Issue and Test Case in use.
3. It adds 6 custom work item types (WITs): Decision, Risk, Constraint, Spike, Change Request and Lesson.
4. A functional requirement (FR) becomes a User Story with Story Kind = Requirement and required source fields. This follows the operator's note.
5. NFR, constraint, invariant and KPI merge into one Constraint type. They are cross-cutting rules that are never "done", so they stay off the backlog.
6. Acceptance criteria and tests merge into Test Case. Verdicts become append-only verdict records, not a field and not a WIT.
7. DEC and ADR merge into Decision with a Tier field. ASM, DEP and OQ merge into Issue with an Issue Kind field. Risk keeps its own type.
8. HYP, EXP and POC merge into Spike on the requirement backlog. Scope change and waiver merge into Change Request.
9. Lesson, convention and skill merge into Lesson with a Lesson Kind field. Only the operator makes a lesson bind.
10. Phase = Epic (backlog renamed "Phases"), slice = Feature, wbs-item = Task (or an Enabler story). Phase and slice readiness run over subtrees.
11. A deferred-work row becomes a User Story or Bug in a custom "Deferred" state. The `carries` edge disappears into Parent-Child.
12. Mapping counts over 46 rows: 6 default WITs, 2 new custom, 19 merged, 3 fields, 1 link table, 3 journal, 11 metadata, 1 dropped.
13. ADO allows one Completed state per WIT and no custom Reasons. Every WIT therefore closes in one Closed state plus a Disposition field.
14. Tamheed's separate axes stay separate fields: lifecycle = State, verdict = Outcome or verdict records, disposition = Disposition, `risk_state` = Risk State.
15. Links: 5 ADO system link types kept, plus 14 Tamheed Agile Factory link types with endpoint rules (the G-REL idea). ADO cloud cannot add link types. D-21 lets Tamheed Agile Factory define them.
16. Each work WIT names a claimed state and a verified state (3.6). Verified is set only by an actor other than the claimer, after the server rules pass.
17. Operator proof (D-16) guards 12 named transitions. A tamheed DEC approval was prompt text only. Here it needs proof.
18. The 8 gates and 7 blocking rules re-express as queries over WIT, kind, state category and link type. Each reports its population (D-22).
19. Tamheed `iteration` is a plan revision counter, not a sprint. It becomes the project field Plan Revision. Iteration Path stays for optional timeboxes and milestones.
20. Section 4 has 10 operator questions. The first three decide the closing policy, the requirement cluster and requirements that span slices.

## 1. Step 1: inventory of every tamheed family

Side: P = born in planning, E = born in execution, P/E = born in planning and moved in execution (02 §3).
Class = generation class from `BASELINE_ENTITY_TYPES`. Use = field signal. 05 holds tool-mention counts only, so "no count" means no family-level number exists.
"Std" = Draft, Proposed, Approved, Rejected, Deferred, Implemented, Superseded, Obsolete. Std rows also carry `disposition` (superseded, accepted-with-deviation, void) with a required `disposition_reason_ref`, and most carry `source_kind` + `source_span`.

| # | Prefix | Family | Purpose | Key columns | Lifecycle | Relations (edges and FK columns) | Side | Class and use |
|---|---|---|---|---|---|---|---|---|
| 1 | FR- | requirement (functional) | What the system must do | kind, statement, rationale, priority, verification_method, mvp, source_kind + source_span NOT NULL, introduced_in, retired_in | Std. Auto-advance to Implemented when all live ACs are Met (trigger) | from: derives_from, blocked_by. to: derives_from, implements, satisfies, tests, verifies, scope_*. FK in: `acceptance_criteria.requirement_id` | P | Always. FR refs in commits near zero (01 §8.1). Re-advance bug (05 list #3) |
| 2 | NFR- | requirement (non-functional) | How well the system must work | same table, kind = non-functional | Std, same trigger | same as FR | P | Always. No count |
| 3 | CON- | constraint | Hard limit on the solution | statement | Std | REQ-like: derives_from both ends, mitigates from, verifies/implements/satisfies/tests to, scope_* to | P | Always. No count |
| 4 | INV- | invariant | Property that must never break | statement, enforcement | Std | REQ-like, plus verifies from. FK in: `deferred_work.invariant_at_stake` | P | Conditional. No count |
| 5 | ASM- | assumption | Inference made without an answer | risk_if_wrong, validation_date | Std | REQ-like, plus blocked_by to and discharges to | P | Always. Advisory assumptions-current |
| 6 | DEP- | dependency | External dependency | owner | Std | blocked_by to | P | Conditional. No count |
| 7 | OQ- | open-question | Unresolved question | question, owner, due_by, resolution, resolved_by FK | Std | derives_from from, blocked_by both ends, discharges to, scope_* to | P | Always. Two advisories |
| 8 | DEC- | decision | Any project decision | decision, rationale, promoted_to FK to ADR | Proposed, Approved, Rejected, Deferred, Implemented, Superseded (no Draft) | derives_from to, mitigates from, blocked_by both, implements to, tests to, amends to, learned_from to. Target of every `disposition_reason_ref` and `scope_changes.decision_ref` | P | Always. Blocking rule decisions-approved |
| 9 | ADR- | adr | One-way-door decision | context, decision, consequences, confirmation, superseded_by FK | Std. Content immutable after Approved (trigger) | as DEC, plus supersedes | P | Conditional. Blocking rule adrs-approved |
| 10 | RISK- | risk | Risk register entry | probability, impact, owner, response_strategy, mitigation, risk_state, discharged_by FK | Std plus risk_state: open, mitigated, materialized, retired, accepted | mitigates to, verifies to, blocked_by to, tests to, discharges to, learned_from to, scope_* to | P/E | Always. 29 risks stuck at Draft in v1 forensics (01 §6) |
| 11 | HYP- | hypothesis | Falsifiable claim | statement, metric, threshold | Std | derives_from from, verifies to, discharges to | P | Conditional. No count |
| 12 | EXP- | experiment | Test of a hypothesis | method, timebox, verdict (Validated, Invalidated, Inconclusive, Pending), results | Std plus verdict | verifies from, mitigates from | P/E | Conditional. No count |
| 13 | POC- | poc | Proof of concept | same as experiment | Std plus verdict | as EXP, plus satisfies from | P/E | Conditional. No count |
| 14 | TEST- | test | Test or validation item | kind, verdict (Pass, Fail, Pending), mutable | Std plus verdict | tests from (to REQ, DEC, AC, risk, wbs, slice, defect), discharges from, mitigates from | P/E | Conditional. Leg of G-TRACE |
| 15 | KPI- | kpi | Success metric | measure, target | Std | verifies from, satisfies to, scope_* to | P | Conditional. No count |
| 16 | STK- | stakeholder | Person or group with interest | title, role, interest | Std | derives_from to | P | Conditional. No count |
| 17 | PH- | phase | Ordered roadmap chapter with exit criteria | objective, exit_criteria, sort_order, introduced_in | Std. Implemented guarded by blocking readiness (force = operator word) | FK in: slices, milestones, wbs, PE, prompts. All WORK edges | P/E | Always. Readiness at phase scope |
| 18 | MS- | milestone | Roadmap label, never gates | phase_id FK, due | none (v4 decision 8) | phase_id. Edges retyped to relates_to in v4 | P | Conditional. No count |
| 19 | SL- | slice | Vertical increment in a phase | phase_id FK NOT NULL, objective, sort_order | Std + Review (claimed). Implemented guarded | FK in: AC, wbs, EP, PE. All WORK edges | P/E | Conditional. slice-kickoff 17, slice-review 12 mentions (05) |
| 20 | WBS- | wbs-item | Work item, a tree | parent_id, phase_id, slice_id, effort | Std + Review | implements, satisfies, mitigates, blocked_by, carries from, tests to, learned_from to | P/E | Conditional. Blocking rule wbs-done |
| 21 | AC- | acceptance-criterion | Verifiable criterion | statement, requirement_id FK, slice_id FK, superseded_by | Std. Immutable after Approved (trigger) | verifies, discharges, derives_from from. tests, implements, satisfies to. FK in: `audit_verdicts.ac_id` | P | Always. Blocking rule acs-met. AC refs near zero in commits (01 §8.1) |
| 22 | AV- | audit-verdict | Verdict on an AC, with evidence, append-only | ac_id, verdict (Met, Partial, Not-met, Pending), evidence, verified_by, verification_method, against_commit | verdict only | ac_id FK | E | Continuous. Gate G-PROGRESS |
| 23 | PE- | progress-entry | Typed journal event, append-only | event_type (12 kinds incl. handoff), entry, subject_id, actor, corrects | none | subject_id, corrects, phase_id, slice_id FKs. learned_from to | E | Continuous. work_bind 69 mentions (05) |
| 24 | DEF- | defect | Defect found in execution | severity, found_in FK, fixed_by FK | Open, In-progress, Fixed, Won't-fix, Duplicate | tests to, learned_from to, WORK edges | E | Conditional. Blocking rule defects-closed. defect-triage never mentioned (05) |
| 25 | DW- | deferred-work | Work deferred with a trigger | severity, activation_trigger, invariant_at_stake FK | Open, Activated, Scheduled, Done, Won't-do | carries to, WORK edges | P/E | Conditional. "Strongest signal" (schema, field-evidence C2) |
| 26 | GATE- | execution-gate | DoR, DoD, checkpoint or approval gate | gate_kind, definition, applies_to FK, outcome (Go, Hold, Redirect, Kill) | outcome only. Each decision is a PE gate-decision | blocked_by to, applies_to | P/E | Conditional. Prose never machine-checked |
| 27 | EP- | execution-plan | Per-slice plan text | slice_id FK, plan | Std | WORK edges | P | Conditional. Field-evidence C8 |
| 28 | CONV- | convention | Durable rule the agent must honor | statement, rationale | none | mitigates from | P | Conditional. Field-evidence C8 |
| 29 | SC- | scope-change | Approved drift from the plan | decision_ref FK NOT NULL, description, iteration | Proposed, Approved, Merged | scope_adds, scope_modifies, scope_removes, amends from | E | Continuous. One SC- row lost 3 columns to a silent overwrite (05 list #1) |
| 30 | WVR- | waiver | Operator waiver of a readiness rule | rule, applies_to FK, justification, approver, expires | none (expiry by date). Created only on the operator's word | applies_to | E | Conditional. Advisory waivers-open-ended |
| 31 | DOC- | narrative-document | Charter-class prose container | doc_kind (12 kinds), title | Std | relates_to only | P | Always. No count |
| 32 | SEC- | document-section | Section of a document | document_id FK, heading, body, sort_order | NULL, Superseded, Obsolete | relates_to only | P | Always. No count |
| 33 | DIA- | diagram | Diagram source | kind (5), body | none | relates_to only | P | Conditional. No count |
| 34 | GT- | glossary-term | Glossary entry | term, definition | none | relates_to only | P | On-request. No count |
| 35 | PRT- | prompt | Kickoff, phase or situational prompt | kind, body, phase_id FK, plugin_skill | Std. Approved kickoff gates `handoff_emit` | phase_id | P | Always. One kickoff reached 3,594 lines (00 CA-05) |
| 36 | LL- | lesson | Lesson learned (improve or sustain) | statement, context, recommendation, kind, category, pinned, confirmed_by, promoted_to FK, superseded_by | Proposed, Approved, Promoted, Rejected, Superseded, Obsolete. In and out of Approved/Promoted on the operator's word | learned_from from, promoted_to | E | Continuous. 58 engine-written lesson-confirmed rows, 5 forged (server comment) |
| 37 | SKL- | skill | Metadata of a SKILL.md distilled from lessons | name, description, level, target_path, upstreamed_to, superseded_by | Approved, Superseded, Obsolete (born Approved) | FK in: `lessons.promoted_to` | E | On-request. skill-promote 9 mentions (05) |
| 38 | FB- | feedback | Feedback to the tamheed maintainers, or a local tool over the store | kind (5), detail, workaround, tool_path, plugin_version, upstream_ref, resolved_in | Proposed, Confirmed, Reported, Resolved, Rejected. Bound states on the operator's word | none | E | Continuous. Both consumers keep FB- rows (05) |
| 39 | REG- | register | Project-defined record type that declares its fields | purpose, custom_attributes.fields | Std | FK in: entries | P | On-request. register-liveness never mentioned (05) |
| 40 | ENT- | register-entry | One record of a register | register_id FK, body, custom_attributes (values) | Std, default Proposed | register_id | P/E | On-request. No count |
| 41 | RPT- | standup-report | Stored standup report with window deltas | kind, seq, base_report, supersedes, pe_to, av_to, state_digest, state_delta, facts, narrative, colour, operator_words | Draft, Approved, Superseded. Immutable once recorded | base_report, supersedes (self FKs) | E | On-request. No count |
| 42 | (none) | packages | The project header row | profile, mode, iteration, mvp_definition, entry_point, go_no_go (operator word) | none | none | P | Furniture |
| 43 | (none) | entity_types | Family registry and field declarations | type_id, id_prefix, generation_class, custom_attributes | none | FK in: omissions, entity_index | P | Furniture |
| 44 | (none) | omissions | Legal absence of an Always family | entity_type, reason | none | entity_type FK | P | Furniture. Gate G-SET |
| 45 | (none) | entity_index | Derived id-to-type index | id, entity_type | none | target of every cross-type FK | n/a | Furniture, never serialized |
| 46 | (none) | trace_edges | Typed relations | from_id, to_id, relation (16 kinds) | none | all edges | P/E | Furniture. Gate G-REL |

Named in the task but not a tamheed family:

| Name | Where it lives in tamheed |
|---|---|
| options | Option comparison is prose: DOC- `technology-comparison` and the DEC/ADR text. No table. |
| research findings | EXP-/POC- `results` and DOC- `research-plan`. No table. |
| clarifications | `source_kind = clarification`, stage 7, and `[NEEDS-CLARIFICATION: OQ-NNN]` markers checked by G-COMPLETE. No table. |
| handoffs | PE- event_type `handoff`, plus `packages.entry_point` and `go_no_go`. No table. |
| commit binding | `work_bind` writes a PE- row with the commit in custom_attributes and stamps `last_referenced`. No table. |

## 2. Step 2: Azure DevOps Agile process facts

URL keys are listed in "Sources". "Unread" = no text page states it. Each fact below cites its key.

### 2.1 Work item types and states

| WIT | Default states (category) | Key |
|---|---|---|
| Epic | New (Proposed), Active (In Progress), Closed (Completed), Removed (Removed). No Resolved state is listed | P3 |
| Feature | Same as Epic | P3 |
| User Story | New, Active, Resolved, Closed, Removed. Resolved = tasks done and unit tests pass. Closed = product owner agrees the Acceptance Criteria are met | P2. The P3 table lists Resolved for Bug only, so the User Story Resolved category is unread |
| Task | Unread (image only) | P2, X5 |
| Bug | New (Proposed), Active (In Progress), Resolved (Resolved), Closed (Completed). Removed is not listed | P3 |
| Issue | Unread. Agile Issue has no diagram in P2 | P2, P3 |
| Test Plan | Active (In Progress), Inactive (Completed) | P3 |
| Test Suite | In Planning (In Progress), In Progress (In Progress), Completed (Completed) | P3 |
| Test Case | Design (Proposed), Ready (In Progress), Closed (Completed) | P3 |
| Shared Steps, Shared Parameter | States unread. Listed as Microsoft Test Manager types | X5 |
| Feedback Request and Response, Code Review Request and Response | States unread. In the Hidden Types category. You cannot create them by hand | X5 |

- Hierarchy: portfolio = Epic, Feature. Requirement = User Story, Bug optional. Task level = Task, Bug optional. Issue is the issue and risk type [X5].
- Default workflows allow any-state-to-any-state transitions [X5, X1].
- The only default Reason given in text is "New user story" [P2]. Custom states get "Moved to state X" and "Moved out of state X" [P7].

### 2.2 State categories [P3 unless noted]

- Proposed: new items, on the backlog, first board column. The first Proposed state is the default for new items [P7].
- In Progress: active work, on the backlog. Resolved: implemented but not verified, behaves like In Progress in many tools.
- Completed: off the backlog, last board column. "Each work item type can have only one state mapped to this category." [P3]. "The Completed state category is not configurable, and is associated with one and only one State" (Closed for Agile) [X1].
- Removed: hides items from backlogs and boards.
- Activated By/Date and Resolved By/Date are set on entry to In Progress and Resolved, also for custom states [P3, P7].
- Conflict: P7 lists four categories for new states (no Removed) and calls Removed a Completed state. P3 treats Removed as a fifth category. Not resolved here.

### 2.3 Fields

- Title is the only required field, 255 characters [P2, P4]. Required system fields: Area ID, Changed Date, Created Date, Created By, State, Reason [X1].
- Severity: 1 - Critical, 2 - High, 3 - Medium, 4 - Low, on Bug [X4]. Risk: 1 - High, 2 - Medium, 3 - Low, on Epic, Feature, User Story [X4].
- Value Area: Architectural or Business (default) [X4]. Stack Rank and Time Criticality are doubles [X4].
- Priority conflict: 1 to 3 [P2] versus 1 to 4 [X4]. Not resolved here.
- Story Points, Original Estimate, Remaining Work, Completed Work, Activity, Acceptance Criteria, Integrated in Build, Repro Steps exist [P2, P4]. Their data types are unread.
- Custom field types offered: Integer, Picklist, Identity, Rich-text HTML, Checkbox [P8]. Others unread.
- "Custom Reasons are not allowed" [P6]. A field's name and data type cannot change after creation [P6].

### 2.4 Backlog levels [P10 unless noted]

- Agile has two portfolio backlogs (Epics, Features), the requirement backlog (User Story) and the iteration backlog (Task).
- Up to five portfolio backlogs in total [P6, P10, X3]. New levels go only on top. Levels cannot be inserted or reordered.
- Inherited portfolio levels cannot be removed but can be renamed [P6, P10]. The requirement backlog can be renamed and take more WITs.
- Each WIT belongs to one backlog level only [P6, P10]. Custom WITs can join portfolio, requirement or iteration levels [P8, P10].
- Bug belongs to no level by default. Each team chooses where bugs show [P6, P10]. The "Working with bugs" page is unread.
- Conflict: P6 says inherited WITs cannot be added to a backlog. P10 shows how to add Issue to one. Not resolved here.

### 2.5 Link types [P5 unless noted]

| Forward / Reverse | Topology | Rule in text |
|---|---|---|
| Child / Parent | Tree | One parent per item. No cycles |
| Duplicate / Duplicate Of | Tree | One Duplicate per item |
| Related | Network | Nondirectional, few restrictions |
| Successor / Predecessor | Dependency | Error on circular relationships |
| Tested By / Tests | Dependency | Test cases to bugs, stories and requirements |
| Test Case / Shared Steps, Referenced By / References | Dependency | Test types only |
| Affects / Affected By | Dependency | CMMI only |
| Produces For / Consumes From, Remote Related | Dependency, Network | Across organizations |

- Topology text [L1]: Network links are the same at both ends. Directed Network links show direction and have different names at each end. Tree links have direction, restrict cycles and allow one parent. The Dependency definition was not quoted on L1. P5 says it errors on cycles.
- External links: Branch, Build, Commit, Pull Request, Found in build, Integrated in build, Wiki, Versioned item, Test Result and others. GitHub Commit, Issue and Pull Request need a connected repo. Hyperlink covers any URL.
- "You can only add and edit custom link types for on-premises deployments using witadmin" [P5]. A cloud inherited process cannot add link types.

### 2.6 Inheritance and custom rules

- Inherited WITs: add fields, rules, groups, pages. Enable or disable [P6]. Custom WITs: add, edit or remove states, fields, rules. Enable, disable or delete. A custom WIT cannot be renamed [P6].
- Inherited states: cannot change name, color or category, but can be hidden. Custom states cannot be renamed [P6, P7].
- "Only one state can exist in the Completed state category. Adding a custom state to this category removes or hides any other state" [P6, P7].
- A workflow has 2 to 32 states and at least one Proposed or In Progress state [P6, P7]. P7 also says keep one state per category when hiding. Conflict, not resolved.
- Limits: 64 WITs per process, 32 states per WIT, 1024 rules per WIT, 10 actions per rule [X3]. P6 says 64 fields per WIT and 512 per process. X3 says 1024 for both. Conflict.
- Rule conditions: field equals, not equals, changed, not changed. Work item created. State changes to X, from X to Y, moves from X. Current user is or is not a group member [X1, X2, P9].
- Rule actions: copy, clear, set, set current time, set current user, make read-only, make required, hide (group condition only), restrict the transition to a state [X1].
- "For most rules, you can specify a maximum of two conditions and 10 actions per rule" [X1]. X1 also says one condition for state-transition rules. Conflict.
- A "bypass rules" permission exists [X1]. System rules win over custom rules. No formulas [X1, P9].

### 2.7 What this means for the design

- One Closed state per WIT and no custom Reasons. So every WIT closes in Closed, and a Disposition picklist says why.
- Epic and Feature have no Resolved state. A claimed state needs a custom state in the Resolved category.
- Cross-item rules (readiness, link endpoints, approval proof) have no ADO rule form. They are Tamheed Agile Factory server rules (D-06, D-21).

## 3. Step 3: the "Tamheed Agile Factory process" design

### 3.1 Principles

- Inherit Agile. Keep default names and states where they fit. Add custom states only inside the four categories. Hide, never delete.
- One axis per field. State = lifecycle. Outcome or verdict records = verdict. Disposition = why it closed. Risk State = risk execution.
- Merge families only when their lifecycles fit one state set. Kind fields select kind-specific required fields and rules.
- Claimed and verified are different states, set by different actors. The server refuses a verified state that its own claimer sets.
- Every rule that ADO cannot express runs in the server and is journaled (D-06, D-10). No agent flag ever proves an approval (D-16).
- Field names below are display names. Custom fields get a `TAF.` reference prefix.

### 3.2 Family to target

Categories: WIT = default Agile WIT, as-is or extended. NEW = new custom WIT. MERGE = merged with other families into one WIT with a kind field. FIELD, LINK, JOURNAL, META (project, process or server metadata), DROP.

| # | Family | Category | Target | Reason |
|---|---|---|---|---|
| 1 | FR- | WIT | User Story, Story Kind = Requirement | Operator note. A requirement is the unit the product owner accepts. Its ACs decide Closed, as in P2 |
| 2 | NFR- | MERGE | Constraint, Kind = Non-functional | Cross-cutting. Never "done" as backlog work. It constrains many stories |
| 3 | CON- | MERGE | Constraint, Kind = Constraint | Same lifecycle and links as NFR |
| 4 | INV- | MERGE | Constraint, Kind = Invariant | Same lifecycle. Adds Enforcement |
| 5 | ASM- | MERGE | Issue, Issue Kind = Assumption | RAID item with an owner and a date. Closes as validated or invalidated |
| 6 | DEP- | MERGE | Issue, Issue Kind = Dependency | Blocks delivery, which is what Issue tracks (X5) |
| 7 | OQ- | MERGE | Issue, Issue Kind = Question | Owner, due date, resolution. Same open-to-answered life |
| 8 | DEC- | MERGE | Decision, Tier = Decision | Same states as ADR minus Draft. Tier rules keep the two-tier doctrine (v4 decision 4) |
| 9 | ADR- | MERGE | Decision, Tier = ADR | Immutable after approval through a tier rule |
| 10 | RISK- | NEW | Risk | Own register fields and a second axis (Risk State). Its life conflicts with Issue |
| 11 | HYP- | MERGE | Spike (hypothesis fields) | Low use. A hypothesis is the question a spike answers |
| 12 | EXP- | MERGE | Spike, Spike Kind = Experiment | Timeboxed research work, so it belongs on a backlog |
| 13 | POC- | MERGE | Spike, Spike Kind = PoC | Same columns as EXP |
| 14 | TEST- | MERGE | Test Case, Case Kind = Test | ADO's test type. Verdicts become append-only records |
| 15 | KPI- | MERGE | Constraint, Kind = Success Metric | Measure plus target, verified, never "done". Same life as NFR |
| 16 | STK- | META | Project stakeholder roster. Stories get a Requested By field | No lifecycle need. The only edge was derives_from |
| 17 | PH- | WIT | Epic (backlog level renamed "Phases") | Readiness needs a stateful item at phase scope. An Iteration Path has no state |
| 18 | MS- | META | Iteration Path node with a finish date | v4 already demoted it to a label |
| 19 | SL- | WIT | Feature | Readiness at slice scope over the Feature subtree |
| 20 | WBS- | WIT | Task. Pick rule: one FR target in its own slice = Task under that story. 0 or 2+ FR targets, or a WBS parent = User Story[Enabler] under the slice Feature, its children = Tasks. No slice = Enabler under a generated "unsliced work" Feature of the Epic | With FR = story, most WBS rows are the story's tasks. Review (claimed) imports as Task Closed with the parent story in Resolved |
| 21 | AC- | MERGE | Test Case, Case Kind = Acceptance Criterion | Per-criterion verdicts are Essential (05). A checklist field cannot hold them |
| 22 | AV- | JOURNAL | Verdict records (append-only) | ADO keeps test results outside work items too |
| 23 | PE- | JOURNAL | Revision history plus the typed event journal | Revisions now exist (D-03), so most PE rows are derived |
| 24 | DEF- | WIT | Bug | Direct fit. Severity matches |
| 25 | DW- | WIT | User Story (or Bug for a deferred fix) in state "Deferred", with Activation Trigger and Severity | The deferred row IS the future work. Activated = New or Approved. Done = Closed. Won't-do = Removed. `carries` becomes Parent-Child |
| 26 | GATE- | FIELD | Gate Criteria and Gate Outcome on Epic and Feature, plus server transition rules | A gate is the guarded transition of the item it gates |
| 27 | EP- | FIELD | Execution Plan on Feature | One plan per slice. Its approval is an approval record |
| 28 | CONV- | MERGE | Lesson, Lesson Kind = Convention | A sustained rule that binds sessions, like an approved lesson |
| 29 | SC- | MERGE | Change Request, Change Kind = Scope Change | Proposed, Approved, then closed. Operator-approved change control |
| 30 | WVR- | MERGE | Change Request, Change Kind = Waiver | Same approval and closing pattern as a scope change |
| 31 | DOC- | META | Project document store (wiki-like), Wiki link | Prose, not work. ADO keeps it in Wiki |
| 32 | SEC- | META | Document pages. Retire = page revision | Part of the document |
| 33 | DIA- | META | Document pages with Mermaid source | Part of the documents |
| 34 | GT- | META | Project glossary | Reference data |
| 35 | PRT- | FIELD | Plan field on Epic (phase prompt). Kickoff text seeds the first Epic | The main agent answers "what next" (D-06). Situational prompts become server agent text |
| 36 | LL- | MERGE | Lesson, Lesson Kind = Improve or Sustain | Base of the knowledge type |
| 37 | SKL- | MERGE | Lesson, Lesson Kind = Skill | Its states are a subset of lesson states. The server holds the text, the connector writes the file (F-03) |
| 38 | FB- | META | Server-level feedback log, outside tenants | It is about the tool itself (`plugin_version`, `upstream_ref`, `tool_path`), not project work. ADO Feedback types are stakeholder feedback, so they do not fit |
| 39 | REG- | META | A custom WIT definition in the project's process | A register declaring fields is a custom type |
| 40 | ENT- | NEW | Work items of that project-defined custom WIT | One entry = one item of the declared type |
| 41 | RPT- | JOURNAL | Stored report snapshot over revision history | A query plus an operator-approved narrative |
| 42 | packages | META | Project record: Profile, Mode, Plan Revision, MVP Definition, Entry Point, Go/No-Go | One per tenant (D-09) |
| 43 | entity_types | META | Process definition: WITs, fields, states, link types | Rows, not DDL (data-store sketch) |
| 44 | omissions | META | Process setting: required kinds and recorded omissions | Keeps G-SET honest |
| 45 | entity_index | DROP | Server ids and the link table replace it | Derived only |
| 46 | trace_edges | LINK | Link table with 5 system and 14 custom link types | Section 3.7 |

Count: WIT 6, NEW 2, MERGE 19, FIELD 3, LINK 1, JOURNAL 3, META 11, DROP 1. Total 46.
The 5 named concepts: options = FIELD (Options Considered on Decision). Research findings = FIELD (Findings on Spike). Clarifications = FIELD (Source Kind value, plus the Resolution of an Issue of kind Question). Handoffs = JOURNAL (handoff event). Commit binding = LINK (commit, PR, branch artifact links).

### 3.3 The requirement cluster: three designs compared

| Topic | R1: Story + Constraint + Test Case (recommended) | R2: everything is a User Story | R3: custom Requirement spec + Story as work |
|---|---|---|---|
| FR | User Story, Story Kind = Requirement | User Story, Requirement Kind = Functional | Requirement WIT, off the backlog |
| NFR, CON, INV, KPI | Constraint WIT, off the backlog | User Story with a kind | Requirement WIT with a kind |
| AC | Test Case, Case Kind = Acceptance Criterion, Tests the story | Lines in the Acceptance Criteria field | Test Case |
| Verdict per AC | Yes, verdict records | No. One verdict per story | Yes |
| Backlog noise | Low. Only plannable work is on it | High. Rules that never close sit on it | Low, but each FR exists twice |
| Fit to operator note | Yes | Yes | No (rejected as shallow) |
| Field evidence | Matches near-zero FR refs in commits: work refs the story it is under | Loses G-PROGRESS and acs-met | Doubles the cost the field did not use (01 §8.1) |

R1 rules: a Requirement story needs Source Kind and Source Span (G-REQ-SRC). So does a Non-functional constraint. The story closes only when every live acceptance Test Case that Tests it has a latest verdict of Met.
R1 cost: a FR that spans slices must be split (Q3). The tamheed `implements` edge from many WBS rows to one FR becomes Parent-Child where the WBS sits under that story.

### 3.4 Merge decisions

| Candidate | Decision | Lifecycle check and reason |
|---|---|---|
| DEC + ADR (+ options) | Merge into Decision | States fit (ADR adds Draft). Kind rules: Tier = Decision cannot be Draft. Tier = ADR content is read-only once Approved. A Decision-tier item changes after approval only through an Approved Change Request that Amends it. An ADR-tier item changes only by a successor that Supersedes it. Promotion = a new ADR-tier item that Derives From the DEC |
| RISK + ASM + DEP + OQ (RAID) | Risk stays alone. ASM, DEP, OQ merge into Issue | Risk has a second axis and outcomes (mitigated, materialized, accepted) that the others do not have. ASM, DEP and OQ all run open, answered, closed. ASM keeps its REQ-like link rights through the qualifier Issue[Assumption] |
| Issue as a new blocker kind | Issue Kind = Impediment | ADO's own use of Issue. No tamheed family, but recording obligations name blockers |
| SC + WVR | Merge into Change Request | Both: proposed, operator-approved, then closed (Merged, Expired or Revoked). Kind rules pick the fields |
| SC + DW | Do not merge | DW is the deferred work itself, so it lives as a state on that work |
| LL + CONV + SKL | Merge into Lesson | Skill states are a subset. A convention binds like an approved lesson. All bind only on the operator's word |
| HYP + EXP + POC (+ findings) | Merge into Spike | A hypothesis with several experiments becomes several Spikes. The first carries the hypothesis, the others Derive From it. This flattening is the known loss |
| OQ + clarification | Clarification = Resolution of an Issue[Question] plus Source Kind = Clarification on what it changed | No table existed |
| DEF into Bug | Yes | Fixed, Won't-fix, Duplicate become Closed + Disposition |
| TEST + AC + AV | TEST and AC merge into Test Case. AV becomes verdict records | AC content is immutable once Ready. A TEST verdict was a mutable column. It becomes append-only, which keeps history and loses nothing |
| GATE + MS | Do not merge | v4 split them on purpose (decision 8). Gate = fields and rules on Epic and Feature. MS = an Iteration node |
| KPI into Epic fields | Rejected | An Epic can have several KPIs, and KPIs need verify links |

### 3.5 Hierarchy and planning

```text
Epic (phase) > Feature (slice) > User Story (Requirement or Enabler) | Spike | Bug > Task
Off-backlog types: Decision, Risk, Issue, Constraint, Change Request, Lesson, Test Case
Iteration Path: optional timeboxes. Milestones are dated Iteration nodes
Project record: Plan Revision (tamheed iteration), Mode, Profile, Go/No-Go
```

- Phase = Epic is kept, after a re-check. The phase rules (acs-met, defects-closed, slices-closed, wbs-done) need a stateful item with a subtree. An Iteration Path has no state, so option "phase = iteration" fails. The Epics backlog is renamed "Phases" (P6, P10 allow it).
- Slice = Feature is kept. Feature-scope readiness (acs-met, defects-closed, wbs-done) reads the Feature subtree. A Feature needs a parent Epic (tamheed `slices.phase_id` is NOT NULL).
- A custom portfolio level above Epic is possible (P10, top only). It is rejected for v1 because it adds a level the field never used (Q4).
- Requirement backlog: User Story (default), Spike, Bug (team setting on). Iteration backlog: Task.
- Tamheed `iteration` (`packages.iteration`, `introduced_in`, `retired_in`) counts plan revisions, not sprints. It becomes Plan Revision on the project, incremented when a Change Request closes as Merged. Introduced and retired revisions come from revision history.
- Ordering: tamheed `sort_order` on phases and slices becomes Stack Rank.

### 3.6 Work item types

Notation: state (category). "Approval" = an operator approval record bound to the item and revision (D-12, D-16).
Field types use the store's `field_def` set (`research/data-store.md`): string, int, real, datetime, bool, identity, html, picklist (string with allowed values).
Every WIT also has the system fields (Title, Description, State, Area, Iteration, Assigned To, Tags), Source Alias (string, the tamheed id on import) and, where listed, Disposition (picklist).
Claimed = the state the working agent sets when it says "done". Verified = the state another actor sets after the server rules pass. "None" = the type is not work.

**Epic (phase).** Portfolio level 1. Claimed: Resolved. Verified: Closed.
- States: New (P), Approved (custom, P), Active (IP), Resolved (custom, R), Closed (C), Removed (Removed).
- Fields: Objective (html), Exit Criteria (html), Gate Criteria (html), Gate Outcome (picklist: Go, Hold, Redirect, Kill), Plan (html, the phase prompt), Target Date (datetime), Stack Rank (real), Disposition.
- Rules: no item is created in Resolved or Closed. Resolved to Closed needs the Epic-scope blocking rules to pass and an Approval with Gate Outcome = Go. A forced Closed needs an Approval and writes a forced-override event.

**Feature (slice).** Portfolio level 2. Claimed: Resolved. Verified: Closed.
- States: as Epic.
- Fields: Objective (html), Execution Plan (html), Gate Criteria (html), Gate Outcome (picklist), Stack Rank (real), Disposition.
- Rules: parent Epic required. Leaving Approved for Active needs an approved Execution Plan when the process turns on execution-plan-approved. Resolved to Closed needs the Feature-scope blocking rules to pass.

**User Story (requirement or enabler).** Requirement backlog. Claimed: Resolved. Verified: Closed.
- States: New (P), Approved (custom, P), Deferred (custom, P), Active (IP), Resolved (R), Closed (C), Removed (Removed).
- Fields: Story Kind (picklist: Requirement, Enabler), Value Area (picklist), Source Kind (picklist: Brief, Clarification, Code, Inferred), Source Span (string), Rationale (html), Verification Method (picklist: Test, Demonstration, Inspection, Analysis), MVP (bool), Requested By (string), Story Points (real), Priority (int), Risk (picklist), Acceptance Criteria (html, summary only), Activation Trigger (html), Severity (picklist), Disposition (Superseded, Accepted with deviation, Void, Rejected, Obsolete).
- Required per state: Story Kind = Requirement needs Source Kind and a non-blank Source Span at every state. Deferred needs Activation Trigger. Active needs a parent Feature. Removed needs Disposition. Disposition = Superseded needs a Supersedes link from the successor.
- Rules: a Requirement story enters Approved only with an Approval. Closed needs every live acceptance Test Case that Tests it to have a latest verdict of Met. A Requirement story with no live acceptance Test Case reads indeterminate and cannot close without an Approval. An Enabler story closes on an evidence link (commit, PR or verdict). There is no trigger. A later Not-met verdict moves a Closed story back to Active, journaled (fixes 05 list #3).

**Task (wbs-item).** Iteration backlog. Claimed: Closed. Verified: none (the parent story is verified).
- States: inherited states unread (P2 image). Needed: one Proposed, one In Progress, Closed, Removed.
- Fields: Activity (picklist), Original Estimate (real, tamheed `effort`), Remaining Work (real), Completed Work (real).
- Rules: parent User Story, Spike or Bug required. Nested WBS rows flatten to Tasks under one parent.

**Bug (defect).** Requirement backlog (team setting). Claimed: Resolved (fix claimed). Verified: Closed.
- States: New (P), Deferred (custom, P), Active (IP), Resolved (R), Closed (C).
- Fields: Severity (picklist 1 to 4, required), Repro Steps (html), Activation Trigger (html), Disposition (Fixed, Won't fix, Duplicate).
- Rules: a Found In link is required. Won't fix needs a Decided By link. Duplicate needs a Duplicate Of link. Closed as Fixed needs a commit or PR artifact link and an actor other than the fixer.

**Spike (hypothesis, experiment, poc).** Custom. Requirement backlog. Claimed: Resolved (findings recorded). Verified: Closed (outcome accepted).
- States: New (P), Active (IP), Resolved (custom, R), Closed (C).
- Fields: Spike Kind (picklist: Experiment, PoC, Research), Hypothesis (html), Metric (string), Threshold (string), Method (html), Target Date (datetime, the timebox), Outcome (picklist: Validated, Invalidated, Inconclusive, Pending), Findings (html), Disposition (Completed, Abandoned, Superseded).
- Rules: Experiment and PoC need Metric and Threshold before Active. Threshold is read-only once Active. Resolved needs Outcome not Pending and non-empty Findings. Findings text is append-only.

**Test Case (acceptance criterion, test).** Default type, off the backlog. Claimed and verified: none. Verdicts live in records.
- States: Design (P), Ready (IP) = an approved, live criterion, Closed (C) = retired.
- Fields: Case Kind (picklist: Acceptance Criterion, Test), Statement (html, Given, When, Then), Steps (html), Test Type (picklist: unit, integration, e2e, manual), Source Kind (picklist), Source Span (string), Disposition (Superseded, Void, Retired).
- Rules: an Acceptance Criterion needs a Tests link to a User Story, Constraint or Feature. Once Ready its Statement and Tests links are read-only (supersede, never edit). It enters Ready in the same Approval as its story.
- Verdict record (journal, not a WIT): test case, revision, verdict (Met, Partial, Not-met, Pending for criteria. Pass, Fail for tests), evidence links, verified by (identity plus actor class: human, agent, ci), method (auto-test, manual, inspection), against commit, time. Append-only. Latest wins. A TEST verdict was a mutable column, so this adds history.

**Issue (assumption, dependency, open question, impediment).** Default type, off the backlog. Claimed: Resolved (answered or validated). Verified: Closed.
- States: inherited states unread. Needed: New (P), Active (IP), Resolved (custom, R), Closed (C).
- Fields: Issue Kind (picklist: Question, Assumption, Dependency, Impediment), Due Date (datetime, due_by or validation_date), Resolution (html), Risk If Wrong (html), Source Kind (picklist), Source Span (string), Disposition (Answered, Validated, Invalidated, Delivered, Broken, Withdrawn, Superseded).
- Rules: a Question needs Assigned To and Due Date before Active. Resolved needs Resolution or a Decided By link. An Assumption closed as Invalidated needs a link to a new Risk or Issue.

**Decision (decision, adr).** Custom, off the backlog. Claimed and verified: none. Approved and Implemented bind execution.
- States: Draft (custom, P), Proposed (P), Deferred (P), Approved (IP), Implemented (R), Closed (C).
- Fields: Tier (picklist: Decision, ADR), Decision (html), Rationale (html), Context (html), Consequences (html), Confirmation (html, how compliance is checked), Options Considered (html), Source Kind (picklist), Source Span (string), Disposition (Superseded, Rejected, Obsolete).
- Rules: Tier = Decision cannot be in Draft. Approved needs an Approval. Tier = ADR needs Context, Consequences and Confirmation before Proposed, and its content is read-only in Approved and Implemented. Disposition = Superseded needs a Supersedes link from a same-tier successor.

**Risk.** Custom, off the backlog. Claimed and verified: none. Discharge is a link.
- States: New (P), Active (IP) = an approved register entry, Closed (C).
- Fields: Risk State (picklist: Open, Mitigated, Materialized, Accepted, Retired), Probability (picklist: High, Medium, Low), Impact (picklist: High, Medium, Low), Response Strategy (picklist: Avoid, Mitigate, Transfer, Accept), Mitigation (html), Source Kind (picklist), Source Span (string), Disposition (Rejected, Superseded, Obsolete).
- Rules: Risk State = Accepted needs an Approval. Closed needs Risk State Mitigated, Accepted or Retired, or a Disposition. Materialized needs a link to a Bug or Issue.

**Constraint (nfr, constraint, invariant, kpi).** Custom, off the backlog. Claimed and verified: none. Verdicts come from Test Cases.
- States: New (P), Approved (IP) = in force, Closed (C).
- Fields: Constraint Kind (picklist: Non-functional, Constraint, Invariant, Success Metric), Statement (html), Rationale (html), Enforcement (html), Measure (string), Target (string), Verification Method (picklist), MVP (bool), Source Kind (picklist), Source Span (string), Disposition (Superseded, Obsolete, Rejected, Void).
- Rules: Non-functional needs Source Kind and Source Span (G-REQ-SRC). Success Metric and Non-functional need Measure and Target before Approved. Approved needs an Approval.

**Change Request (scope change, waiver).** Custom, off the backlog. Claimed: none. Closed as Merged is checked by the server.
- States: Proposed (P), Approved (IP), Closed (C).
- Fields: Change Kind (picklist: Scope Change, Waiver), Plan Revision (int), Rule (picklist of readiness rule names), Justification (html), Expires (datetime), Disposition (Merged, Expired, Revoked, Rejected).
- Rules: Approved needs an Approval for both kinds. A Scope Change needs a Decided By link. A target of Adds, Modifies, Removes or Amends changes only while its Change Request is Approved. Closed as Merged needs every target revised after the approval. A Waiver needs Rule and Justification. No Waives link means the whole rule. The server closes a Waiver as Expired at Expires, journaled.

**Lesson (lesson, convention, skill).** Custom, off the backlog. Claimed and verified: none. Approved and Promoted bind sessions.
- States: Proposed (P), Approved (IP), Promoted (custom, R) = absorbed in a skill, Closed (C).
- Fields: Lesson Kind (picklist: Improve, Sustain, Convention, Skill), Statement (html), Context (html), Recommendation (html), Rationale (html), Category (string), Impact If Followed (html), Impact If Ignored (html), Pinned (bool), Source Event (int, a journal event id), Skill Name (string), Skill Trigger (string), Skill Body (html), Skill Level (picklist: Project, User), Upstreamed To (string), Disposition (Superseded, Obsolete, Rejected).
- Rules: entering or leaving Approved or Promoted needs an Approval. Content is read-only in Approved and Promoted. Promoted needs a Skill-kind Lesson that Derives From it. A Skill is born Approved by the promotion Approval. Tamheed `target_path` is dropped: the connector picks the path (no absolute paths in public repos).

**Kept but disabled in v1:** Test Plan, Test Suite, Shared Steps, Shared Parameter. Hidden by ADO: Feedback Request and Response, Code Review Request and Response (X5).
**Project-defined types:** a register declaration becomes a custom WIT in the project's process, created only with an Approval. Its entries are its work items.

### 3.7 Link types

Topology: tree = one parent, no cycles. dependency = directed, no cycles. network = no direction. directed = direction, cycles allowed (L1).
ADO rows use the P5 order (forward / reverse). "Source" holds the forward link. Qualifiers in brackets name a kind. "Work" = Epic, Feature, User Story, Task, Bug, Spike.

| Link (forward / reverse) | Origin | Topology | Source | Target | Replaces |
|---|---|---|---|---|---|
| Child / Parent | ADO | tree | the parent | the child. Pairs: Epic to Feature. Feature to User Story, Spike, Bug. User Story, Spike, Bug to Task | phase_id, slice_id, parent_id, carries, implements to the parent story |
| Related | ADO | network | any | any | relates_to, fixed_by, milestone edges, unhomed pairs below |
| Successor / Predecessor | ADO | dependency | the blocker: Work, Issue, Decision, Risk | the blocked: Work, Issue[Question], Decision, User Story[Requirement] | blocked_by (gate targets become the gated Epic or Feature) |
| Duplicate / Duplicate Of | ADO | tree | Bug | Bug | defect Duplicate |
| Tested By / Tests | ADO | dependency | the tested item: User Story, Feature, Task, Bug, Constraint, Decision, Risk, Issue[Assumption], Spike, Test Case[Acceptance Criterion] | Test Case | tests, verifies, `acceptance_criteria.requirement_id` and `slice_id` |
| Derives From / Derived Into | TAF | directed | User Story[Requirement], Constraint, Issue[Assumption or Question], Test Case, Spike, Decision[ADR], Lesson[Skill] | Decision, User Story[Requirement], Constraint, Issue[Assumption], Spike, Lesson | derives_from, DEC promoted_to ADR, LL promoted_to SKL |
| Mitigates / Mitigated By | TAF | directed | Work, Decision, Test Case, Constraint, Issue[Assumption], Lesson[Convention] | Risk | mitigates |
| Implements / Implemented By | TAF | directed | Work | Decision, Constraint, User Story[Requirement], Issue[Assumption], Test Case[Acceptance Criterion] | implements (non-parent cases) |
| Satisfies / Satisfied By | TAF | directed | Work | User Story[Requirement], Constraint, Issue[Assumption], Test Case[Acceptance Criterion] | satisfies, experiment and poc `verifies` to a requirement, invariant_at_stake |
| Discharges / Discharged By | TAF | directed | Test Case | Risk, Issue[Assumption or Question], Spike | discharges, `risks.discharged_by` |
| Supersedes / Superseded By | TAF | dependency, one successor | any | same WIT and same kind | supersedes, every superseded_by column |
| Adds / Added By | TAF | directed | Change Request[Scope Change] | Work, Constraint, Test Case, Risk, Issue | scope_adds |
| Modifies / Modified By | TAF | directed | Change Request[Scope Change] | as Adds | scope_modifies |
| Removes / Removed By | TAF | directed | Change Request[Scope Change] | as Adds | scope_removes |
| Amends / Amended By | TAF | directed | Change Request[Scope Change] | Decision | amends |
| Waives / Waived By | TAF | directed | Change Request[Waiver] | any | `waivers.applies_to` |
| Decided By / Decides | TAF | directed | any | Decision | disposition_reason_ref, `scope_changes.decision_ref`, `open_questions.resolved_by` |
| Found In / Revealed | TAF | directed | Bug | Epic, Feature, User Story, Task, Test Case | `defects.found_in` |
| Learned From / Taught | TAF | directed | Lesson | Bug, Decision, Risk, Feature, User Story, Task | learned_from. A progress-entry target becomes the Lesson's Source Event field |

Pair walk of `RELATION_RULES`: every allowed from/to pair has a row above, with three exceptions.
- invariant or kpi `verifies` a requirement or AC: both ends are now Constraint or story. Imported as Related plus a tag.
- experiment `verifies` hypothesis: both are Spikes now. Imported as Derives From.
- test `tests` AC: Test Case[Test] to Test Case[Acceptance Criterion], covered by Tested By / Tests.
Artifact links (not work links): commit, pull request, branch, build, document page, hyperlink. They replace work_bind and `last_referenced`. `progress_entries.corrects` and `subject_id`, `audit_verdicts.ac_id` and the standup self-links stay as journal columns.
Dropped ADO link types: Test Case / Shared Steps, Referenced By / References (their types are disabled), Affects (CMMI), remote links (one server, D-05).
Export note: a later export to a real ADO org would degrade the 14 TAF links to Related plus a tag (P5).

### 3.8 Gates and readiness rules over the new model (D-22)

Each check returns pass, fail, waived or indeterminate, plus its population (the count it ran over). An empty population reads indeterminate unless the process records an omission.

| Check | Scope | Population | Fails when |
|---|---|---|---|
| G-IDS | project | all links and verdict records | an endpoint is missing or deleted. Mostly enforced at write. Kept for import and restore |
| G-DEC-STATUS | project | Decisions | a state is outside the type's state set, or Tier = Decision sits in Draft |
| G-REQ-SRC | project | User Story[Requirement] + Constraint[Non-functional] | Source Kind is empty or Source Span is blank |
| G-TRACE | project | live MVP User Story[Requirement] + live MVP Constraint[Non-functional] | no work leg (a story without a parent Feature, a constraint with no Implemented By or Satisfied By from work), or no Tested By from a Test Case[Test], or no link to a Decision (Derives From, Implemented By or Decided By). The story work leg is now a parent check |
| G-SET | project | each required WIT and kind of the process | a required kind (for example Constraint[Constraint] or Issue[Question]) has no item and no recorded omission. Checked per kind, since merges hide kinds |
| G-PROGRESS | project | live Test Case[Acceptance Criterion], once any verdict exists | a live criterion has no verdict |
| G-COMPLETE | project | text fields of live items | a placeholder remains, or a NEEDS-CLARIFICATION marker cites no live Issue[Question] |
| G-REL | project | all links | a link breaks its allowed source and target pair in 3.7 |
| decisions-approved | project | Decision[Decision] | any item in Proposed |
| adrs-approved | project | Decision[ADR] | any item in Draft or Proposed |
| acs-met | project, Epic, Feature | live Test Case[Acceptance Criterion] that Tests an item in scope | a latest verdict is not Met |
| defects-closed | project, Epic, Feature | Bugs with Severity 1 or 2 Found In the scope | any is not Closed. A Waives link from an Approved Waiver turns a fail into waived |
| risks-discharged | project | Risks not Closed (New or Active) with Risk State Open or Materialized | one has no Discharged By link |
| slices-closed | Epic | child Features | any is not Closed or Removed. Resolved counts as open |
| wbs-done | Epic, Feature | descendant User Stories and Tasks, excluding Deferred | any is not Closed or Removed. Resolved counts as open |

Blocking rules run at query time and on the Resolved to Closed move of an Epic or Feature. The 29 advisories become opt-in per process template (D-22). The judgment gates (G-CONFLICT, G-EXEC, G-HANDOFF, G-OQ) become Verifier advisories, named as advisory.
Transitions that need an Approval (D-16), 12 in all: Requirement story to Approved, Test Case to Ready (batched with its story), Decision to Approved, Constraint to Approved, Change Request to Approved, Risk State to Accepted, Lesson into or out of Approved or Promoted, Epic to Closed (go/no-go), any forced transition, project Go/No-Go, any process change (fields, types, register declarations), and a standup report snapshot to Approved.

### 3.9 Diagram of WITs and link types

```mermaid
flowchart TB
    EP["Epic (phase)"] -->|Parent of| FE["Feature (slice)"]
    FE -->|Parent of| US["User Story (Requirement or Enabler)"]
    FE -->|Parent of| SP["Spike"]
    FE -->|Parent of| BG["Bug"]
    US -->|Parent of| TK["Task"]
    TC["Test Case (AC or Test)"] -->|Tests| US
    TC -->|Tests| CN["Constraint (NFR, CON, INV, KPI)"]
    TC -->|Discharges| RK["Risk"]
    TC -->|Discharges| IS["Issue (Question, Assumption, Dependency, Impediment)"]
    US -->|Derives From| DC["Decision (Decision or ADR)"]
    US -->|Satisfies| CN
    US -->|Implements| DC
    DC -->|Mitigates| RK
    BG -->|Found In| FE
    IS -->|Predecessor of| US
    CR["Change Request (Scope Change or Waiver)"] -->|Adds, Modifies, Removes| US
    CR -->|Amends| DC
    CR -->|Waives| BG
    CR -->|Decided By| DC
    LS["Lesson (Improve, Sustain, Convention, Skill)"] -->|Learned From| BG
    DC -->|Supersedes| DC
    TC -.->|verdict records| VR[("Journal: verdicts, events, reports")]
```

### 3.10 States per WIT

| WIT | Proposed | In Progress | Resolved | Completed | Removed | Closing field |
|---|---|---|---|---|---|---|
| Epic | New, Approved* | Active | Resolved* | Closed | Removed | Disposition, Gate Outcome |
| Feature | New, Approved* | Active | Resolved* | Closed | Removed | Disposition, Gate Outcome |
| User Story | New, Approved*, Deferred* | Active | Resolved | Closed | Removed | Disposition |
| Task | unread | unread | none | Closed | unread | none |
| Bug | New, Deferred* | Active | Resolved | Closed | none | Disposition |
| Spike* | New | Active | Resolved | Closed | none | Outcome, Disposition |
| Test Case | Design | Ready | none | Closed | none | Disposition, verdict records |
| Issue | New (unread) | Active (unread) | Resolved* | Closed (unread) | none | Disposition |
| Decision* | Draft, Proposed, Deferred | Approved | Implemented | Closed | none | Disposition |
| Risk* | New | Active | none | Closed | none | Risk State, Disposition |
| Constraint* | New | Approved | none | Closed | none | Disposition |
| Change Request* | Proposed | Approved | none | Closed | none | Disposition |
| Lesson* | Proposed | Approved | Promoted | Closed | none | Disposition |

`*` = custom WIT or custom state. "unread" = the inherited default is in an image only (P2). Tamheed Agile Factory then sets the states it needs.

## 4. Step 4: operator questions (most important first)

### Q1. How does a WIT end, given one Completed state and no custom Reasons?

Decision, Risk, Lesson, Bug and Change Request each have several endings in tamheed. ADO allows one Completed state and no custom Reasons (P6, X1). D-21 makes ADO a model only, so a deviation is possible.

- A. **(Recommended)** One Closed state per WIT plus a Disposition picklist. Queries on "closed" stay simple, and tamheed's disposition axis returns as a field.
- B. Deviate under D-21: several Completed states (for example Superseded, Rejected, Merged).
- C. Use Removed for every negative ending (rejected, void) and Closed plus Disposition for the rest.

### Q2. Which design do you take for requirements, NFRs, constraints and acceptance criteria?

Your note says a requirement is closer to a User Story. Per-criterion verdicts are Essential (05).

- A. **(Recommended)** R1: FR = User Story, NFR + constraint + invariant + KPI = Constraint type, AC = Test Case.
- B. R2: every kind is a User Story, AC lines sit in the Acceptance Criteria field, one verdict per story.
- C. R3: a custom Requirement spec type plus User Stories as work.

### Q3. A tamheed FR can span slices (its ACs and WBS rows bind to several slices). A story has one parent. What happens?

The AC doc says "create per requirement per slice", so spanning is designed in. The deciding unknown is how often it happens in field packages. No field package was read.
The only measure is the repo's sample packages (synthetic, not field data): lab-tracker has 1 of 4 requirements with ACs in 2 slices. Across the samples, 0 of 15 requirements have WBS work in 2 slices. Of 22 WBS rows, 12 implement one FR, 8 none and 2 two (one sample is a byte copy of another and is counted once).
If spanning is common in the field, option A multiplies stories, and B gets better.

- A. **(Recommended)** Split: one Requirement story per slice. Each split story copies the source fields and Derives From the first. Import does this. The Analyst splits new ones at intake.
- B. Keep one story. Tasks and Test Cases in other slices Test or Implement it across Features. Feature-scope readiness then reads links as well as the subtree.
- C. A FR that spans slices becomes a Feature, and its slice parts become stories.

### Q4. Do phases and slices map to Epic and Feature?

- A. **(Recommended)** Phase = Epic (Epics backlog renamed "Phases"), slice = Feature, wbs-item = Task.
- B. Add a custom top portfolio level "Phase" above Epic. Epic becomes an optional theme.
- C. Phase = Iteration Path. Phase readiness then needs a separate record, because a path has no state.

### Q5. Which transitions need your approval proof (D-16)?

Tamheed guarded only lessons, feedback, forced transitions, go/no-go and standup reports. Decision approval was prompt text.

- A. **(Recommended)** The 12 transitions listed in 3.8.
- B. A minimum: Decision Approved, Change Request Approved, forced transitions and go/no-go. Requirement approval becomes advisory.
- C. Every move into an Approved state of any type.

### Q6. How is the RAID log modeled?

- A. **(Recommended)** Risk is its own type. Assumption, dependency, open question and impediment merge into Issue with an Issue Kind field.
- B. One RAID type with a kind field for all five, so Risk State applies to risks only.
- C. Four or five separate custom types.

### Q7. Do decisions and ADRs merge?

- A. **(Recommended)** One Decision type with Tier = Decision or ADR, tier rules for Draft, immutability and amendment, promotion as a new ADR item.
- B. Two custom types, Decision and ADR, as in tamheed.

### Q8. Do scope changes and waivers merge into Change Request?

- A. **(Recommended)** One Change Request type with Change Kind.
- B. Two types, Scope Change and Waiver.
- C. Waivers become approval records only, with no work item.

### Q9. Where do lessons, conventions and skills live?

- A. **(Recommended)** One Lesson type with Lesson Kind = Improve, Sustain, Convention or Skill. The server holds skill text, and the connector writes the file.
- B. Lesson + Convention in one type, Skill as a separate type.
- C. Skills leave the store. The connector keeps skill files only, and a lesson links to the file by name.

### Q10. What happens to the default test types?

- A. **(Recommended)** Keep Test Case. Disable Test Plan, Test Suite, Shared Steps and Shared Parameter in v1. Enable them later for regression suites.
- B. Enable all of them now. A Test Plan per Epic and a Test Suite per Feature.
- C. Hide Test Case as well and use a custom Acceptance Criterion type.

## Sources

Tamheed source (read-only clone, paths relative to its root):
- `plugins/tamheed/db/schema.sql` (byte-identical to `migrations/001_init.sql`), `plugins/tamheed/db/migrations/002_lessons.sql` to `012_standup_withdraw.sql`.
- `docs/entities.md` (sections 1 to 4, per-entity guard rules, store furniture).
- `plugins/tamheed/server/tamheed_server.py`: `ENTITY_TABLES`, `RELATION_RULES`, `BASELINE_ENTITY_TYPES`, `GATE_NAMES`, `PE_EVENT_TYPES`, the phase and slice readiness guard, and the lesson and feedback operator-word guards.
- This repo: `.claude/specs/decisions-log.md`, `tamheed-analysis/00` to `05`, `research/data-store.md`.

Microsoft Learn, read 2026-12-02:
- P1 https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/agile-process
- P2 https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/agile-process-workflow
- P3 https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories
- P4 https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/work-item-field
- P5 https://learn.microsoft.com/en-us/azure/devops/boards/queries/link-type-reference
- P6 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/inheritance-process-model
- P7 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/customize-process-workflow
- P8 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/add-custom-wit
- P9 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/custom-rules
- P10 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/customize-process-backlogs-boards
- X1 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/rule-reference
- X2 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/apply-rules-to-workflow-states
- X3 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/object-limits
- X4 https://learn.microsoft.com/en-us/azure/devops/boards/queries/planning-ranking-priorities
- X5 https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/choose-process
- L1 https://learn.microsoft.com/en-us/previous-versions/azure/devops/reference/xml/link-type-element-reference (archived, TFS 2017)

Unread: the "Working with bugs" page, Test Plans state pages, the feedback and code review field reference, and the Agile Task and Issue state diagrams (images).
