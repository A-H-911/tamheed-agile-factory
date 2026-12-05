# Tamheed Agile Factory capability map (draft)

Status: DRAFT, every fate is a proposal

Inputs: `decisions-log.md` (F- and D- rows are binding), tamheed analyses 01 to 05, and the Azure DevOps (ADO) Agile docs on Microsoft Learn (read 2026-12-02).
Short forms: "01 §8.5" = report 01, section 8, item 5. "04 rank N" = the top-10 list in 04 §2. "05 list #N" = the top-10 list in 05. CAP ids drop the `CAP-` prefix.

## Summary

1. This draft merges 144 tamheed capability rows (M 32, S 55, P 34, Q 23) into 25 capability areas.
2. Every fate is a proposal. The operator confirms or changes it through the section 6 questions.
3. Proposed fates: 7 KEEP-CORE, 11 REDESIGN, 3 SUB-AGENT, 1 MOVE-CONNECTOR, 1 DROP+MITIGATE, 2 DEFER.
4. KEEP-CORE covers provenance, decisions, risks, defects, typed relations, integrity and extension.
5. Most REDESIGN rows move a rule out of prompt text and into the server. Prompt-only discipline failed in the field (04 rank 3, D-01).
6. Operator approval moves from an agent-sent boolean to an authenticated approval in the web or the consumer chat (D-12).
7. The store becomes a server database with revision history. Git receives versioned snapshots only (D-03).
8. Judgment moves to sub-agents: an Analyst for intake, a Verifier for done-claims, a Curator for lessons (D-06).
9. The consumer connector keeps only hooks, a short pointer, a few skills and the MCP and A2A wiring (F-03).
10. The static review page is dropped. The web control plane and git snapshots replace it (F-09, D-03).
11. Brownfield adoption and the unattended loop are deferred. One consumer's record never mentions them (05, a proxy).
12. The work hierarchy maps to the Agile types Epic, Feature, User Story and Task. Defects map to Bug, blockers to Issue.
13. Six families need custom types. Eleven minor families are folded in or archived on import (sections 3.2 and 3.4).
14. ADO cloud allows no custom link types. Most tamheed relations need link types that Tamheed Agile Factory defines itself.
15. Section 6 has 11 questions. The first three decide approval proof, the role of ADO and the work hierarchy.

## 1. Capability areas and source CAP ids

Every CAP id appears in exactly one area. "No CAP row" means the area comes from an entity family in 02 §3.
Areas that F- rows require but tamheed never had (multi-tenancy F-02, observability F-06, control plane F-09, LLM abstraction F-10, A2A D-07) are outside this merge.

| Area | Name | Source CAP ids |
|---|---|---|
| CA-01 | Intake, modes and clarification | M-01, M-02, M-03, M-04, M-05, M-06, M-07 |
| CA-02 | Requirements with provenance | M-09, S-13 |
| CA-03 | Decisions and ADRs | M-10, M-11, S-27 |
| CA-04 | Risks, assumptions, dependencies, open questions | S-32 (rest: no CAP row, families in 02 §3) |
| CA-05 | Roadmap, slicing and "what next" | M-20, M-26, P-20, P-21 (phase, slice, wbs-item, milestone, execution-plan, prompt families) |
| CA-06 | Execution journal and recording obligations | M-18, M-19, M-24, S-28, S-29, S-30, S-41, P-18 |
| CA-07 | Evidence-backed verdicts (claimed vs verified) | M-12, S-26 (audit-verdict family) |
| CA-08 | Readiness, gates and waivers | M-08, M-13, M-14, M-15, M-32, S-18, S-19, S-20, S-21, S-22, S-23, S-25, S-53 |
| CA-09 | Scope change and deferred work | M-23 (scope-change, deferred-work families) |
| CA-10 | Defects and feedback | Q-19 (defect family: no CAP row) |
| CA-11 | Lessons and skill promotion | M-29, P-19, P-31 |
| CA-12 | Session handoff and resume | M-25, S-42, S-43, P-06, P-07, P-08, P-09, P-10, P-11 |
| CA-13 | Operator approvals, interviews and identity | M-16, M-17, M-31, S-24, S-31, S-52, P-26, P-27 |
| CA-14 | Static review page and file exports | S-47, S-48, P-29 |
| CA-15 | Reports and standup | M-30, S-51, P-30 |
| CA-16 | Store, write path and concurrency | M-22, S-01, S-02, S-03, S-04, S-05, S-06, S-07, S-08, S-09, S-11, S-12, S-33, S-34, S-35, S-36, S-39, S-55, P-25 |
| CA-17 | Integrity and verify | S-46 |
| CA-18 | Typed relations and traceability | S-14, S-15, S-16, S-17, S-40 |
| CA-19 | Injection screening | M-21, S-44, P-22 |
| CA-20 | Extension and customization | S-10, S-37, S-38 |
| CA-21 | Migration from tamheed and version upgrades | S-49, P-03, Q-18, Q-21 |
| CA-22 | Brownfield adoption | M-28, S-50 |
| CA-23 | Consumer connector (install, skills, note, cues) | P-01, P-02, P-04, P-12, P-13, P-14, P-15, P-16, P-17, P-23, P-24, P-32, P-33, P-34, S-45 |
| CA-24 | Unattended loop | M-27, P-28 |
| CA-25 | Quality gate and release engineering | P-05, S-54, Q-01, Q-02, Q-03, Q-04, Q-05, Q-06, Q-07, Q-08, Q-09, Q-10, Q-11, Q-12, Q-13, Q-14, Q-15, Q-16, Q-17, Q-20, Q-22, Q-23 |

Count check: M 32, S 55, P 34, Q 23. Total 144.
CA-25 is about how Tamheed Agile Factory itself is built, not about runtime behaviour. Only Q-19 of the Q rows is product behaviour (CA-10).

## 2. Proposed fate per area

| Area | Proposed fate | Proposal (and why the old mechanism fails) | Evidence | Ties | F-12 mitigation |
|---|---|---|---|---|---|
| CA-01 | SUB-AGENT | An Analyst sub-agent owns extraction, ambiguity, contradiction and clarification. The server stores stage and mode as project data and refuses out-of-order moves. Profiles become process templates. Old: stage order, modes and profiles are prompt text, and no server code reads them. | 01 §3, §4, §8.3, M-06 | D-06, F-04, F-10 | Import maps `mode` and `profile` to project fields. The stage is re-derived on import. |
| CA-02 | KEEP-CORE | A requirement without a source span is refused at write. Same intent, new type (section 3). | 01 §5.1 principle 1, 02 §5a G-REQ-SRC | F-04, D-06 | None needed. |
| CA-03 | KEEP-CORE | No Draft decision. An Approved ADR or criterion changes only by supersession. Revision history is added on top (Q6). | 02 §8 immutability triggers, ADR-0002 | F-04, F-05 | None needed. |
| CA-04 | KEEP-CORE | Risk register with state and discharge. Discharge needs an operator approval record. Old: "on the operator's word" was prompt text only. | 02 §3, S-32, 02 §10.7 | D-12, F-04 | None needed. |
| CA-05 | REDESIGN | Keep the phase, slice and work-item hierarchy. Replace prompt rows and the kickoff gate with the main agent answering "what next" over A2A. Old: prompts lived in a table, then files, then rows, and one kickoff prompt reached 3,594 lines. | 01 §6, 04 §1.5 theme G | D-06, D-07 | Import keeps PRT- rows as archived attachments. The Approved kickoff text seeds the first plan. |
| CA-06 | REDESIGN | The journal becomes item revisions plus a typed server event log with `system:` actors. Commit binding becomes a commit or pull request link. Recording obligations become server refusals and hooks (Q7). Old: agents skipped obligations, retyped rows and bypassed the tools. | 04 rank 3, findings_18, findings_22, findings_32, 05 list #5 | D-10, F-03 | Import PE- rows as historical events with original actor and time. |
| CA-07 | SUB-AGENT | A Verifier reviews each done-claim against its evidence and writes verdicts. The server keeps claimed apart from verified. The requirement auto-advance trigger becomes a journaled cascade in the verdict write. Old: the trigger re-advances a set-back requirement on load. | 05 list #3, 05 parked 6.10.0 plan, ADR-0002 | D-06 | Import AV- rows as-is. Requirement states are imported as stored, and the cascade does not re-run. |
| CA-08 | REDESIGN | One readiness engine. Every rule reports its population and reads indeterminate over an empty set. A core blocking set ships in v1, advisories are opt-in per process (Q5). The four judgment gates become Verifier advisories, named as advisory. Old: 36 rules, many for one field report, and "Critical" gates that only the agent checked. | 02 §5, 04 rank 1, Field project A FB-016, Field project A FB-031, 01 §8.4 | D-06, D-10, D-12 | Import WVR- rows as Waiver items. The import report lists each advisory that v1 does not run. |
| CA-09 | REDESIGN | Scope change is a typed item. The server enforces the order: approved change before mutations, Merged last. Old: the doc says "nothing mechanical checks" the Merged step. | 01 §7, M-23 | D-06, D-10 | Import SC- and DW- rows with state and delta edges. |
| CA-10 | KEEP-CORE | Register the defect first, then fix. Maps to Bug. Feedback rows map to Issue with a kind field. | 02 §3, 04 §1.1, Q-19 | F-04, F-12 | `local-tool` FB- rows are listed in the import report, not imported as items. |
| CA-11 | SUB-AGENT | A Curator drafts lessons and skill distillations. Only operator-approved lessons bind. The server serves approved lessons at session start under a line budget. The connector writes skill files after approval. | 05 Essential (bound lessons), 03 §4 note budget, P-31 | D-06, D-12, F-03 | Import LL- and SKL- rows with their states. |
| CA-12 | REDESIGN | The server builds the resume block per project. The connector fetches it by a project id in config. Hooks ask for a handoff at compaction and stop where the host allows it. Old: the hook parses an English sentence in CLAUDE.md, there is no PreCompact hook, and a reload skips SessionStart. | 03 §2, §6, P-07, P-33, 05 list #7 | F-03, D-11 | Import the latest `handoff` entry as the first resume record. |
| CA-13 | REDESIGN | Approvals become records bound to an item revision and an authenticated operator. Web and chat both work, and the first answer wins. STOP interviews (2-4 options, one recommendation) become control-plane forms and chat prompts. Force is an operator approval, never an agent flag. Old: `operator_confirm`, `force` and `confirm` are booleans that any agent can send. | 01 §8.5, 02 §8, §10.8, 03 summary 7, Field project B slates of 87+ cards, 04 §1.4 slate defects | D-12, F-05, F-09 | Import past confirmations as approvals marked "agent-asserted, unverified". Slate files become attachments. |
| CA-14 | DROP+MITIGATE | Drop `review.html`, CSVs and file exports inside the consumer repo. Old: one field `review.html` reached 14.7 MB in git, and static pages had repeat render defects. | 03 §8, 04 rank 10 | F-09, D-03 | Control-plane views. Git snapshot export (D-03). A read API with a digest envelope for scripts that used `entity_export` (79 mentions in one consumer, 05). The import report lists the field's registered scripts. |
| CA-15 | REDESIGN | A standup is a query over revision history, with a stored snapshot on demand. The Curator writes the narrative. Old: delta-and-replay was added because the store kept no history, and it broke the "never stored snapshots" doctrine. | 01 §8.7, ADR-0003, ADR-0004, ADR-0005 | F-05, F-06 | Import RPT- rows as archived report records. |
| CA-16 | REDESIGN | The server database is the truth. Server-assigned ids with typed prefixes for display. Explicit create versus update, patch writes by default, optimistic concurrency per item. No lock file in the consumer repo (Q6). Old: silent overwrite, MAX+1 ids that collide across branches, one open package per process, stale and copied locks. | 02 §10.1 to §10.5, 04 rank 5, 04 rank 7, 05 list #1, 05 list #8, Field project A FB-034 | D-03, D-05, F-02, F-05, O-01 | Import keeps each tamheed id as an alias field. |
| CA-17 | KEEP-CORE | Round-trip verify of the exported snapshot, a digest over its files, and a journaled verify event. | S-46, `package_verify` 159 mentions in one consumer (05) | D-03, F-05, F-17 | None needed. |
| CA-18 | KEEP-CORE | Typed relations with endpoint rules, checked at write and by a sweep. Mapped to ADO link types where one exists (section 3). | 02 §4, Field project A FB-031, Field project A FB-032 | F-04 | None needed. |
| CA-19 | REDESIGN | Screen every free-text field that can reach a consumer, at write and again at emission. Keep the regex as a floor. A Screener checks flagged text only. Old: one regex of five patterns, at emission only. | 02 §10.10, 03 §8 | D-01, F-11 | Screen all imported text during migration. |
| CA-20 | KEEP-CORE | Declared fields, project registers and the type registry map to custom fields and custom types of a process. | 02 §7, Field project B FB-004 to FB-006, Field project B FB-025 | F-04, F-05 | None needed. |
| CA-21 | REDESIGN | One migration utility imports a tamheed v4 store into a Tamheed Agile Factory project on the operator's command. Tamheed Agile Factory upgrades run server-side under one semver rule. Drop per-consumer briefs and paid rehearsals. Old: 23 briefs for 2 consumers. | 04 rank 4, 04 §1.5 theme E, 05 list #10 | F-12, F-17, D-04 | The importer writes one report line per non-migrated behaviour with its mitigation. |
| CA-22 | DEFER | Brownfield adoption is not in v1. No mention of `package_adopt` in one consumer's record (a proxy). | 05 capability use | D-04, F-08 | D-04 does not cover this, because a codebase new to tamheed is a new repo. Stopgap: the Analyst runs intake on the repo's docs and code, and every inferred item stays Proposed (01 §3 adopt rule). |
| CA-23 | MOVE-CONNECTOR | One connector per host: hooks, a pointer of 3 to 5 lines in CLAUDE.md or AGENTS.md, a few skills, MCP and A2A config. Discipline text shrinks to cues the server returns. Install once per machine. Old: 28 skills, discipline skills that never fired beside 33 plugins, per-repo installs, absolute paths in committed files. | 03 §1, §5, §8, 04 rank 8, 04 rank 9, findings_32, 05 list #4 | F-03, F-14, D-07, D-10 | On the operator's word, migration removes the tamheed note span and plugin enablement and writes the new pointer. |
| CA-24 | DEFER | The unattended loop is not in v1. It never ran end to end in the field, only on fixtures. | 05 capability use, M-27 | D-06, D-10 | D-04: a repo that needs the loop stays on tamheed. |
| CA-25 | REDESIGN | Keep the one-command gate, lint self-tests, suites through the real tools and the plain-English lint. Run them in Docker, not GitHub CI. Use git flow and one version source. Old: CI never ran for 2 months, and stamps were updated by hand. | 04 §4, §5, §7, 04 rank 6 | F-15, F-16, F-07 | None needed (build process only). |

Fate counts: KEEP-CORE 7, REDESIGN 11, SUB-AGENT 3, MOVE-CONNECTOR 1, DROP+MITIGATE 1, DEFER 2. Total 25.
05 records these as Essential: the pointer, the obligations table, bound lessons, claimed vs verified, evidence-chained verdicts, waivers, typed events, typed relations and the single writer.
The draft keeps the intent of each. Typed relations stay as they are (CA-18). Typed events (CA-06), verdicts (CA-07) and waivers (CA-08) keep their intent with a new mechanism.
Three change shape and go to the operator: the single writer (CA-16, Q6), the pointer and obligations table (CA-06, CA-23, Q7) and bound lessons (CA-11, Q7).

## 3. Mapping to the Azure DevOps Agile model

### 3.1 What was read and what was not

- Read: the Agile types (Epic, Feature, User Story, Task, Bug, Issue) and the test types (Test Case, Test Plan, Test Suite, Shared Step, Shared Parameter).
- Read: Issue tracks things that can block delivery and is on no backlog by default. Bugs can be tracked as requirements or as tasks per team.
- Read: User Story states New, Active, Resolved, Closed, Removed. Resolved means tasks done and unit tests pass. Closed means the product owner agrees the Acceptance Criteria are met.
- Read: common fields Title (the only required field), Assigned To (one person), State, Reason, Area, Iteration.
- Read: fields Description, Acceptance Criteria, Value Area, Story Points, Priority (1 to 3), Risk (1 High to 3 Low), Stack Rank, Original Estimate, Remaining Work, Completed Work, Activity, Integrated in Build.
- Read: tags, Discussion (comments go into History), History (records every change), Attachments (100 per item, 60 MB each).
- Read: an inherited process can add fields, change workflows, add custom rules and pages, and add custom work item types.
- Read: area-path permissions "view", "edit" and "edit comments" per node.
- Not read: the states of Epic, Feature, Task, Bug, Issue and Test Case (shown only as images). The Severity field. State categories. The custom-rule reference.

### 3.2 Area to work item type

Convention: a field named in 3.1 is an ADO field. Every other field below is a proposed custom field.
CA-14, CA-22, CA-23, CA-24 and CA-25 have no row: they are dropped, deferred, live in the connector, or are build process only.

| Area | Work item type | Key fields | States | Link types | Gap flag |
|---|---|---|---|---|---|
| CA-01 | No type. Project record plus the chosen process | Mode, Stage (custom project fields) | n/a | n/a | No project-level stage field in ADO. The brief becomes an attachment. |
| CA-02 | CUSTOM Requirement (kind FR, NFR, constraint, invariant, assumption) | Statement, Kind, Source Kind, Source Span (required), MVP, Verification Method | Proposed, Approved, Implemented, Superseded, Removed | Tested By (from Test Case), custom derives-from, implements | Agile has no requirement type apart from User Story. The kinds follow tamheed's REQ group (02 §4). |
| CA-03 | CUSTOM Decision (ADR is a flag) | Decision, Rationale, Is ADR, Context, Consequences | Proposed, Approved, Rejected, Deferred, Superseded, Implemented | custom supersedes, derives-from, Related | No decision type. Duplicate is not supersede. |
| CA-04 | CUSTOM Risk. Issue for dependency and open question | Risk: Probability, Impact, Response Strategy, Mitigation, Risk State. Issue: Issue Kind, Due Date | Risk: Open, Mitigated, Materialized, Accepted, Retired. Issue: default, not read | custom mitigates, discharges, Predecessor-Successor | ADO Risk is a 1-3 field on User Story, not a type. |
| CA-05 | Epic (phase), Feature (slice), User Story (work item), Task | Story Points, Priority, Stack Rank, Value Area, Original Estimate, Remaining Work, Completed Work, Iteration (milestone) | User Story as read. Epic, Feature, Task: default, not read | Parent-Child, Predecessor-Successor | Execution plan has no home. It becomes Description or an attachment on the Feature. |
| CA-06 | No type. Item History plus a server event log | Event Type, Actor, Corrects | n/a | Commit, Pull Request, Branch, GitHub Commit, GitHub Pull Request | Typed events (handoff, correction, forced-override) have no ADO home. |
| CA-07 | Test Case for each acceptance criterion. Verdict is a server record | Verdict, Evidence, Verified By, Method, Against Commit | Story Resolved = claimed, Closed = verified | Tested By-Tests | Acceptance Criteria is one text field per story. A verdict per criterion has no natural home (Q4). |
| CA-08 | CUSTOM Waiver. Gate outcome as a field on Epic and Feature | Rule, Applies To, Justification, Approver, Expires, Gate Outcome (Go, Hold, Redirect, Kill) | Waiver: Proposed, Approved, Expired | Related | Readiness is a cross-item query. No ADO rule was read that does this. |
| CA-09 | CUSTOM Scope Change. Deferred work is a User Story with a tag | Decision Ref, Iteration Number, Activation Trigger | Proposed, Approved, Merged | custom scope-adds, scope-modifies, scope-removes, amends | Affects-Affected by tracks change requests, but only in CMMI. |
| CA-10 | Bug. Issue for feedback | Priority, Found In, Issue Kind | Bug and Issue: default, not read | Duplicate, Commit, Found in build, Integrated in build | Severity was not read. Confirm before use. |
| CA-11 | CUSTOM Lesson. Skill text as an attachment | Statement, Kind (improve, sustain), Pinned, Confirmed By | Proposed, Approved, Promoted, Rejected, Superseded | custom learned-from | No lesson type. |
| CA-12 | No type. Server session record | Project Id, Last Handoff, Open Items | n/a | n/a | No ADO home. |
| CA-13 | No type. Approval record bound to item and revision | Approver, Channel (web, chat), Decision, Revision | n/a | n/a | No approval entity in Boards was read. ADO identity fields such as Closed By exist. |
| CA-15 | No type. Query over History plus a stored snapshot | Window, Facts, Narrative | Draft, Approved, Superseded | n/a | ADO charts and Analytics widgets cover counts, not narrative. |
| CA-16 | All types | ID (server-assigned), Alias (tamheed id), Revision | n/a | n/a | ADO assigns a unique ID on save. That matches the proposal. |
| CA-17 | No type | Snapshot Digest | n/a | n/a | No ADO home. |
| CA-18 | All types | n/a | n/a | See 3.3 | Custom link types: on-premises only. |
| CA-19 | No type | Screen Result on text fields | n/a | n/a | No ADO home. |
| CA-20 | Custom fields and custom types of an inherited process. REG- becomes a custom type | Declared fields | per type | per type | Fits ADO process customization. |
| CA-21 | All types (import) | Alias | per type | per type | n/a |

### 3.3 Tamheed relations to ADO link types

| Tamheed relation or column | Proposed ADO link | Note |
|---|---|---|
| `phase_id`, `slice_id`, `parent_id` | Parent-Child | Tree. One parent per item. |
| `blocked_by` | Predecessor-Successor | Dependency. Cycles are refused. |
| `tests`, `verifies` | Tested By-Tests | Dependency. |
| `relates_to` | Related | Network. No rules. |
| commit binding (`work_bind`) | Commit, Pull Request, Branch, GitHub Commit | External or GitHub link types. |
| `supersedes` | CUSTOM supersedes | Duplicate means a duplicate, not a newer version. |
| `derives_from`, `mitigates`, `implements`, `satisfies`, `discharges` | CUSTOM, one each | No Agile equivalent. |
| `scope_adds`, `scope_modifies`, `scope_removes`, `amends` | CUSTOM, one each | Affects-Affected by is CMMI only. |
| `learned_from`, `carries` | CUSTOM, one each | No equivalent. |

Flag: ADO cloud cannot add custom link types. Only on-premises servers can, through `witadmin`. This is fine while Tamheed Agile Factory only follows the model (Q2, option A). An export to a real ADO org would degrade the custom links to Related plus a tag.

### 3.4 Families with no row above

These 02 §3 families have no CAP row. Each gets a home inside an area, or an archive on import (F-12).

| Family | Area | Proposed handling |
|---|---|---|
| test (TEST-) | CA-07 | Test Case. Q4 shows the clash with acceptance criteria. |
| hypothesis, experiment, poc | CA-01 | User Story with a "spike" tag and Metric and Threshold fields. Verdict is a field. |
| kpi | CA-01 | Custom fields Measure and Target on the Epic. |
| stakeholder | CA-01 | Archived on import as a project document. |
| convention | CA-11 | Lesson with kind "convention". |
| narrative-document, document-section, diagram, glossary-term | CA-01 | Project documents (attachments or a wiki, linked by the Wiki link type). Section retire becomes a document revision. |

## 4. Sub-agent roster

The main agent is the coordinator, not a sub-agent (F-01). No agent holds approve, waive or force. Those belong to the operator (D-12).

Access levels (proposal for F-05). Area-path permissions in ADO (view, edit, edit comments) are a model for the first three.

| Level | Name | May do |
|---|---|---|
| L0 | Read | Read items, history and reports of its own project. |
| L1 | Append | L0, plus append events, comments and verdicts. Never edit or delete. |
| L2 | Propose | L1, plus create items in Proposed or New and edit its own Proposed items. |
| L3 | Transition | L2, plus state moves that pass the server rules. |
| L4 | Operator | Approve, waive, force, delete, restore. Humans only. |

| Agent | Owns areas | Level | Why it earns its place |
|---|---|---|---|
| Main agent (coordinator) | CA-05 "what next", all transitions, A2A conversation | L3 | D-06: active project manager and gatekeeper. |
| Analyst | CA-01, CA-02, CA-03 drafts, CA-04 | L2 | Intake judgment was prompt-only (01 §8.3). Never invent requirements (01 §5.1). |
| Planner | CA-05 slicing, CA-09 impact pass | L2 | D-06: plans and breaks work into items. Scope order failed silently (01 §7). |
| Verifier | CA-07, CA-08 judgment advisories | L1 | D-06: reviews done-claims against evidence. Append-only keeps it honest. |
| Curator | CA-11 lessons and skills, CA-15 narrative | L2 for Lesson only, L0 elsewhere | Bound lessons are Essential (05). Proposed lessons need a non-coding owner. |
| Screener | CA-19 flagged text | L0 | The regex is thin (02 §10.10). Smallest option: a deterministic filter with no agent. |

Each sub-agent may use its own model (D-08). Merge candidates if cost matters: Planner into the main agent, Screener into a plain filter.

## 5. Tamheed Agile Factory will NOT do (anti-goal candidates)

| # | Anti-goal | Reason |
|---|---|---|
| 1 | Write or edit code in the consumer repo | D-06: the consumer agent writes the code. |
| 2 | Replace ECC or other frameworks (TDD, review, commit skills) | F-13. |
| 3 | Sync one project between machines | D-05: one home server per project, no sync. |
| 4 | Keep the project record in the consumer repo or use git as the database | D-03. 04 rank 4 and rank 7 trace upgrade and lock cost to it. |
| 5 | Accept an approval, waiver or force that an agent asserts | D-12. 01 §8.5, 02 §10.8. |
| 6 | Enforce a blocking rule through prompt text only | D-01. 04 rank 3. findings_32. |
| 7 | Force 22 stages and 40 families on every project | 01 §8.1. FR and AC references in commits were near zero (01 §8.1). |
| 8 | Write static HTML reports or absolute paths into committed files | 03 §8, 04 rank 10. Public repos leak local paths. |
| 9 | Ship per-consumer upgrade briefs or paid rehearsals per release | 04 rank 4, 05 list #10, F-17. |
| 10 | Depend on GitHub CI | F-15. |
| 11 | Act as an Azure DevOps client in v1 | F-04 says the model follows ADO. Q2 confirms. |
| 12 | Ship a public multi-org service in v1 | D-02: the operator's own fleet first. |
| 13 | Run unattended loops in v1 | CA-24 DEFER. Never proven in the field (05). |

## 6. Questions for the operator (most important first)

Each question is self-contained. Each has one recommendation. Open rows O-01 to O-04 stay open and are only referenced.

### Q1. How does an approval given in the consumer chat prove that the human gave it?

D-12 allows approval in the web control plane and in the consumer chat. Today an approval is a boolean the agent sends, so nothing proves a human said it (01 §8.5, 02 §10.8).

- A. **(Recommended)** The control plane shows a one-time code bound to one item and revision. The operator types it in the chat. The agent relays it, and the server checks it. This works on every host.
- B. A connector hook captures the operator's typed prompt and sends the approval to the server directly. The agent's tool call never carries it. This needs a prompt hook on each host.
- C. Trust a chat approval that the agent relays, journal it, and show it in the web for audit. This is the cheapest option and the weakest.

### Q2. What is Azure DevOps to Tamheed Agile Factory?

F-04 says the data model follows ADO Agile. D-03 says the server store is the truth.

- A. **(Recommended)** A model only. Tamheed Agile Factory has its own store, types and link types. No ADO account is needed.
- B. A model plus a later one-way export to a real ADO org. Custom links degrade to Related plus a tag (section 3.3).

### Q3. How do tamheed phases, slices and work items map to Agile types?

Readiness runs at phase and slice scope, so both need states (02 §5b).

- A. **(Recommended)** Phase = Epic, slice = Feature, work item = User Story, sub-step = Task. Milestone = Iteration path. Epic and Feature states were not read, so a claimed state (like User Story Resolved) must be confirmed or added.
- B. Phase = Iteration path, slice = Feature, work item = User Story. Phase readiness then needs its own record, because an Iteration is a path field, not a work item.
- C. Phase = Epic, slice = User Story, work item = Task. Story points then sit on slices.

### Q4. How are requirements and acceptance criteria modeled?

Claimed vs verified and verdicts per criterion are Essential (05). Commits in three deployments almost never cited FR or AC ids (01 §8.1).

- A. Requirement and acceptance criterion are both mandatory items in every project.
- B. **(Recommended)** Each acceptance criterion is its own item (a Test Case linked by Tested By). The Requirement type is optional per process template. TEST- rows also become Test Cases, so a Kind field tells criterion from test.
- C. Acceptance criteria stay as text in the User Story field, with one verdict per story.

### Q5. Which readiness rules run in v1?

Tamheed has 8 gates and 36 rules (7 blocking, 29 advisory). Hollow passes were the top field cost (04 rank 1).

- A. Port all gates and rules.
- B. **(Recommended)** The 8 gates and 7 blocking rules, each with a population and an indeterminate reading. Advisories are opt-in per process template.
- C. Only the 7 blocking rules.

### Q6. What replaces the single-writer lock, which 05 records as Essential?

One server now serves many consumers (F-02). Copied and stale locks were a top field problem (05 list #8).

- A. **(Recommended)** Optimistic concurrency per item. A write names the revision it read and is refused if the item moved on.
- B. A single writer per project, held inside the server, not in a file.
- C. A short lease per item that an agent takes before it edits.

### Q7. What is always loaded in the consumer, given that 05 records the pointer, the obligations table and bound lessons as Essential?

Discipline skills did not fire beside 33 plugins (findings_32). The note grew to 57 lines at one point (04 §1.5 theme G).

- A. **(Recommended)** A pointer of 3 to 5 lines in CLAUDE.md or AGENTS.md. At session start the server serves the obligations and the approved lessons under a line budget. Hooks enforce what they can (D-10).
- B. Keep a full managed note span, rebuilt by the server as today.
- C. No file section at all. Only the MCP server instructions.

### Q8. Do approved items stay immutable now that every change is kept in history?

Tamheed freezes Approved ADRs, criteria, lessons and reports, and changes them only by supersession (02 §8).

- A. **(Recommended)** Keep immutability after approval, and add revision history.
- B. Allow edits after approval. History is the record.
- C. Make it a per-type setting in the process template.

### Q9. How is a session handoff triggered?

There is no PreCompact hook today. "Write the handoff before compaction" is prompt text (03 §6). Hosts differ in their hook support.

- A. **(Recommended)** Connector hooks ask for a handoff at compaction and at stop where the host allows it. The server derives a fallback summary from the event log.
- B. The server derives the handoff from the event log alone. Agents write none.
- C. Keep the agent-written handoff as prompt text.

### Q10. How does a repo move from tamheed to Tamheed Agile Factory?

D-04: both run, and each repo migrates when the operator chooses. D-03: one store is the truth.

- A. **(Recommended)** A one-shot import per repo on the operator's command. The tamheed store is then archived read-only. Requirement states are imported as stored, and the auto-advance cascade does not re-run (05 list #3).
- B. A preview import that the operator can repeat on fresh copies before the final import. Slower, safer for active repos.

### Q11. Do you confirm the DEFER and DROP set?

Proposed: defer brownfield adoption (CA-22) and the unattended loop (CA-24). Drop the static review page and file exports (CA-14). Evidence: one consumer's record never mentions adopt or the loop (05, a proxy). The review page reached 14.7 MB in git (03 §8).

- A. **(Recommended)** Confirm all three. D-04 lets a tamheed repo that needs the loop stay on tamheed. For a new repo with existing code, the Analyst intake is the stopgap for adopt.
- B. Confirm the two DEFERs, but keep an HTML export format for the review page.
- C. Bring the unattended loop into v1.
