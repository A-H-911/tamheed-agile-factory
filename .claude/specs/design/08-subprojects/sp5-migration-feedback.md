# SP5 tamheed migration and feedback channel: design

Status: DRAFT for the operator, revision 4 (revision 2 applies D-245 and D-246, revision 3 applies D-248, revision 4 applies D-250 [D-250]). Step 3 of PD H.6.
Template: `00-template.md`. Flows: `00-flow-register.md`. Coverage lists: `00-completeness.md`. SP1 contracts: `sp1-server-core.md`, ruled by D-237.
This design cites rules. It restates none. `[new Un]` marks a sentence that no source supports. Section 8 holds row Un of this design. `(D-240, Un)`, `(D-240, Qn)` and `(D-241, Rn)` cite the ruling that settles a sentence. `(D-245, Xn)` cites row Xn of the second ruling batch (`../11-constraints/batch.md`, section "Rulings"). That batch rules the consequences of D-242, the four product-wide constraints. `(D-246)` cites the feedback server rulings (the N6 lines of that batch). `(D-248, Xn)` cites row Xn of the third ruling batch (`../11-constraints/batch3.md`, section "Rulings"). Its row ids are never rows of this design. `(D-250, Xn)` cites row Xn of the fourth ruling batch (`../11-constraints/batch4.md`, Parts A to D and section "Rulings"). Its row ids B4-n, SP7 Un, Hn and Nn are never rows of this design [D-250].
An SP1 ruling is written "D-237 (SP1 Uk)". Its number belongs to the SP1 design, never to section 8 of this design.
SP5 is sub-project 5 of D-99. The decision log wins over this design (PD 00).
Facts about the original tamheed come from the tamheed agent through the coordinator. They are cited as "tamheed agent answer, 2026-12-04, <tamheed path>". They describe the source. They are never PD or PM rules.
Revision 2. The tamheed importer becomes a separate tool outside the product. The SP5 migration design is reworked around it (D-245, S8). The product keeps a generic import of a snapshot into a new project, and the `connect` switch step. The separate tool reads tamheed, builds the snapshot and the fidelity report, and handles previews and the archive (D-245, S8 follow-up). A new sub-project SP7 designs and builds the feedback server. SP5 keeps the separate tamheed import tool. The product side (the generic import API, the connect switch, pulling accepted reports) stays with the sub-projects that own those parts (D-246). A part, row or test that this removes from SP5 reads "Replaced by D-246", "Leaves SP5 (D-246)" or "Separate tool (D-245, S8)". "Replaced by D-246" marks a GitHub duty that D-246 abolishes: the operator forge token, filing on the forge, label polling, the issue author and the private-reporting link. It moves to no sub-project. "Leaves SP5 (D-246)" marks a feedback part that stays in the product but leaves SP5. PD F.1 gives the feedback server to SP7, and the installation side (reports, security reports on a separate route, daily status checks, the pull of accepted reports) to SP1 [D-246]. D-248 (F2) rules it: SP1 owns the sender and the pull, transport and state. The import mapping rulings stay, because the tool uses them.
Revision 3. SP6 packages the separate import tool beside the CLI (D-248, G9). The tool loads each preview into a read-only preview project through the import API, with the D-240 Q17 isolation and purge rules and D-241 R12. The tool owns the phase 2 review report. The final import is AP-OPS through the API (D-248, G10).
Input files: `tamheed-analysis/02` (store and relations) and `06` §1 (the family inventory) give the source rows only. Targets never come from `06` §3, because D-61 to D-63, D-84 and D-227 override it (decision log, "Precedence and supersessions").

## 1. Scope

### 1.1 What SP5 builds

| Part | What SP5 does | Where the rule lives | Decisions |
|---|---|---|---|
| Source read | Separate tool (D-245, S8). Read each package's committed tamheed JSONL at a pinned schema version. Never open a copy through tamheed | PD H.3.4, F.9 `import_preview` | D-218, D-40 |
| Package-data census | Separate tool (D-245, S8). Before each preview, list the package data across all branches and worktrees of the repo. Each branch and each worktree holds its own copy of `<package>/data/*.jsonl`, and two branches can mint the same id (tamheed agent answer, 2026-12-04, `CANONICAL.md`, `plugins/tamheed/skills/package-writes/SKILL.md`) | PD H.3.1 phase 1, H.3.4 | D-218 |
| Importer mapping table | Separate tool (D-245, S8). One row per tamheed type and kind. Every column, each state with Resolved and Closed explicit, each relation by kind pair, each journal event, the id and alias rule, the approval-evidence class, the gate eligibility. One test row per row. Section 1.3 holds its skeleton | PD H.3.4 | D-218, F-12 |
| Fixture test | Separate tool (D-245, S8). Test the table on the tamheed lab fixture before the first preview of a field repo. `lab/` holds no committed store. The curated sample store `generated-samples/support-triage-agent-v2/data/*.jsonl` at package version 4.0.0 is the candidate (tamheed agent answer, 2026-12-04, `lab/README.md`, `CANONICAL.md`). Which store serves is open [new U26] | PD H.3.4 | D-218, D-60 |
| Preview import | Separate tool (D-245, S8). The separate tool handles previews (D-245, S8 follow-up). Revision 1 text: repeatable import into a throwaway project through the import API. A preview project is an explicit exception: reads only, no claims, writes, approvals, snapshot push or off-home copy. It is a purge holder while it exists, and a named purge reaches it. Replacement deletes it with a journal entry (D-240, Q17). The old preview stays until its replacement and that replacement's fidelity report are both ready (D-241, R12). The tool loads each preview into a read-only preview project through the import API, with the D-240 Q17 isolation and purge rules and D-241 R12 (D-248, G10) | PD H.3.1 phase 1, F.9 | D-40, D-218, D-237 (SP1 U8), D-248 |
| Fidelity report | Separate tool (D-245, S8). The tool builds it (D-245, S8 follow-up). What mapped, what was split, what needs a mitigation. One line per D.3 row that applies. Link counts per type. Each tamheed rule that v1 does not run. The tool owns the phase 2 review report (D-248, G10) | F.9, PD D.3, PM §5 ([call C26]), D.3.2 S-21 | D-40, F-12, D-227, D-248 |
| Final import | One final import on the operator's command, at a slice boundary, into a new project. The product keeps a generic import of a snapshot into a new project (D-245, S8 follow-up). The final import is AP-OPS through the API (D-248, G10) | PD H.3.1 phase 3, F.9 `import_final` | D-40, D-203, D-208, D-248 |
| Re-import comparison | Each re-import compares against the previous final import and lists each difference | PD H.3.2, F.9 Re-import | D-208 |
| Import rules | Source Alias, legacy id markers, split per slice, legacy-settled, in-flight resume states, past approvals, stored states, baseline Release, Flow mode, the template choice | PD H.3.2, PM §6.5, §3.1, §9, PD D.3 | D-80, D-215, D-171, D-192, D-203, D-218, D-73 |
| Import API contract | The contract of FL-24, in the form that D-237 rules: the API takes an F.7 snapshot. SP1 implements the load. The generic import API stays with the sub-project that owns it (D-246) | `sp1-server-core.md` §8.1 U8 and U17 | D-237, [call K10] |
| Migration order | Final import, then the connector switch, then the archive, per repo. The product keeps the `connect` switch step (D-245, S8 follow-up) | PD H.3.1 phases 3 to 4a, PM §6.5 | D-203, D-208, [call C111] |
| Archive | Separate tool (D-245, S8). The tool handles the archive (D-245, S8 follow-up). A tagged commit plus a zip of the tamheed store, after the repo's switch passes. No way back through a tool | PD H.3.1 phase 4a, H.3.2 | D-40, D-208, D-216 |
| Feedback bundle step | Leaves SP5 (D-246). The SP2 Screener builds and redacts the bundle on the reporting installation, before the report leaves (PM §10). SP5 runs no part of it | PM §10, F.2.8 `bundle_build` | D-67, [call C18], D-246 |
| Feedback filing | Replaced by D-246. SP5 files nothing, and no operator forge token exists. The installation sends the approved exact text to the feedback server with its own client identity and a request id (PM §10, FL-65). That sender leaves SP5 | F.9 Report, PM §10 | D-246, D-121 R15 |
| Signal polling | Replaced by D-246. No forge labels, no forge polling and no maintainer list on the forge. The feedback server holds the status and reads "released" from the repo's tags. The installation checks the status of its reports daily (PM §10, FL-66) | F.9 Released, Quota guard, PM §10 | D-246 |
| Security report handoff | Replaced by D-246. D-246 reverses D-69: the installation encrypts a security report to a maintainer public key that ships in the product repo, and sends it on a separate route (PM §10, FL-68). Refined by D-250 (SP7 U10): age, to every key of a versioned key file of two or more security public keys, pinned per release. SP1 owns the sender [D-250]. No private-reporting link and no filing by hand. No public fallback. The item has Feedback Kind Security and an Advisory Id field. It never takes the public filing move. PM §3.23 is amended (D-240, U21) | F.9 Security report, PD G.3 | D-69, D-192, D-246 |
| Docs and tests | Docs and guides in English and Arabic. The G.4 migration layer and security tests | PD G.4, G.10 | F-07, D-19, D-24, D-32 |

- D-04: both systems run, and each repo migrates when the operator chooses (PD H.3.1 phases 0 and 6).
- D-41: brownfield adopt is deferred. A repo with no tamheed store starts with a normal Analyst intake (PD D.3.5 M-28). The importer imports no static review page or CSV (PD D.3.3 S-48).
- D-60: the tamheed agent is the knowledge source for the original tamheed. Its answers of 2026-12-04 give the store layout, families, states, relations, events and fixtures that sections 1.3 to 1.5 use.
- Leaves SP5 (D-246). D-63: feedback is a governed channel (PM §10). D-65 is replaced by D-227 (M-13a): routine accepted feedback ships in the next scheduled release. The Release Manager is SP2 (PM §10).
- Leaves SP5 (D-246). D-66: a released fix that nobody can re-run stays Released until the operator or a Verifier checks it again (PM §10, §4.23).
- PD H.3.3 per repo: the tamheed repo migrates last or stays on tamheed, and its agent stays the knowledge source (D-60). A Windows field repo depends on S6, and its scripts on tamheed exports move to read tools (D-140). A field repo with interview slates keeps them as attachments (D-136). The operator sets the order, and the proposal is the repo with the least work in flight first (D-04).
- Capability rows (PD D.2): CA-10 (feedback, leaves SP5 by D-246), CA-21 (importer). PD D.2.1: public feedback channel (moved to SP7 by D-246).

### 1.2 What SP5 does not build

| Part | Owner | Flow or source |
|---|---|---|
| The F.7 load, the store, Legacy Settled enforcement, gate populations, Outbound Feedback items in the catalog, `feedback_propose` | SP1 | FL-24, FL-07, PM §3.1, §8, §10 |
| The F.8 surface, the application sessions, the Feedback area (bundle review and AP-FILE) | SP1 surface, SP4 UI. Keycloak holds sign-in (D-245, K2) | F.8, D-237 (SP1 U5) |
| The switch result: SP1 marks it passed from drift and contract reports | SP1 | FL-52, D-237 (SP1 U9) |
| Claim refusal on the repo's items until the switch passes | SP1 | PD H.3.1 phase 4 |
| Screener, AP-FILE request, the main agent in a "switch failed" recovery, Verifier runs on resumed items, Release Manager | SP2 | FL-25, FL-29, PD H.3.2, PM §6.5, §10 |
| `connect`, the pointer, connector drift and contract reports | SP3 | FL-28, FL-13, D-59, D-132 |
| The CLI and its packages | SP6 | FL-43, F.10 |
| Product-side intake of Inbound Feedback. Changed by D-246: the maintainers' installation pulls accepted reports (outbound only) and creates Inbound Feedback items in the product's project | SP1, in v1. The pull of accepted reports is in v1. Each accepted report is imported once by its stable report id, also after a crash (D-248, C10). SP1 owns the pull: transport and state (D-248, F2). The server keeps an accepted report until the installation confirms a durable import (D-250, SP7 U3) [D-250] | PM §10 ([call C39]), D-248 |
| The feedback server, its triage, its public status page | SP7 (D-246) | FL-65 to FL-70 |

### 1.3 Mapping table skeleton

The table of PD H.3.4 is an SP5 deliverable. This section lists the type-level rows. Each row cites the source of its target, or marks it open. Columns follow the pinned column set (D-240, U23). State values follow section 1.4 (D-240, U24). Relation pairs and journal events follow section 1.5 (D-240, U25).

| Source family (`06` §1) | Target | Source of the target |
|---|---|---|
| FR- | User Story, Story Kind Requirement. A row that spans slices splits into one story per slice, each Derives From the first | PM §3.4, D-62, D-80 |
| NFR- | User Story, Story Kind Non-functional | PM §3.4, D-62 |
| CON-, INV-, KPI- | Constraint, kinds Constraint, Invariant, Success Metric | PM §3.17, D-62 |
| ASM-, OQ- | Issue, Issue Kind Question | PM §3.9, D-61, D-227 |
| DEP- | Issue, Issue Kind Impediment | PM §3.9, D-227 |
| DEC-, ADR- | Decision, kinds Decision and ADR | PM §3.15, D-61 |
| RISK- | Risk, with Risk State | PM §3.16 |
| EXP-, POC- | Spike, kinds Experiment and PoC. A linked HYP- fills the Hypothesis field (D-240, U35) | PM §3.8, D-61, D-227 (M-18a) |
| HYP- with no EXP- or POC- | A fidelity line | D-240 (U10) |
| TEST- | Test Case (D-240, U35) | PM §3.12, D-61, D-84 |
| AC- | Acceptance Criterion | PM §3.14, D-61 |
| AV- | Verdict records (D-240, U35). Imported verdicts never satisfy a gate | PM §3.14, D-171 |
| PE- | Journal events. Handoff rows become handoff events (D-240, U35) | PM §9, D.3.6 CA-06. Event kinds per section 1.5 (D-240, U25) |
| PH- | Epic (phase) | PM §3.2 |
| SL- | Feature (slice). EP- fills its Execution Plan field (D-240, U35) | PM §3.3, §3.1 |
| WBS- | A Task under the story it implements, when it implements one requirement in its own slice. Else a User Story of kind Enabler under the slice Feature | D-240 (U8) |
| DEF- | Bug. The D-45 Production Bug path never applies on import | D-240 (U9) |
| DW- | Deferred Work | PM §3.21, D-63 |
| GATE- | Execution Gate | PM §3.22, D-63 |
| SC- | Change Request | PM §3.18, D-61 |
| WVR- | Waiver | PM §3.19, D-61 |
| LL-, CONV-, SKL- | Lesson, kinds Lesson, Convention, Skill | PM §3.20, D-61, D-227 |
| PRT- | Document, kind Prompt | PM §3.25, D-111 |
| REG-, ENT- | Project-defined register type, and its entries | PM §3.24 |
| STK- | Stakeholder records named by Requested By | PM §3.4, D-63 |
| FB- | Not imported as items. The fidelity report lists them. The operator re-files chosen ones | PD D.3.2 Q-19 |
| RPT- | Archived by the importer as project attachments (D-240, U10) | PD D.3.3 S-51 |
| MS-, DOC-, SEC-, DIA-, GT-, omissions | Documents, diagrams, glossary and reports become project attachments. MS- becomes an Iteration Path node with its date. Omissions become fidelity lines | D-240 (U10) |
| packages | Project metadata: mode and profile. The project starts in Flow. The operator picks a template | PD D.3.1 M-03, M-04, D-73 |
| entity_types | Type rows of the process template | PD D.3.4 S-10 |
| entity_index | Not imported. Server ids and links replace it | PD D.3.4 S-12 |
| trace_edges and FK containment | §5 link types. `satisfies` maps to Implements, and a source that Implements refuses loses the link | PD D.3.4 S-14, PM §5 ([call C25]), D-227 |
| `work_bind` commit refs | Kept as links | PD D.3.1 M-19 |
| Slate files | Attachments | PD D.3.3 S-52, D-136 |
| `operator_confirm` and past confirmations | Approvals marked "agent-asserted, unverified" | PD D.3.3 M-17, H.3.2 |
| tamheed claims and locks | Not imported. An agent claims again under Tamheed Agile Factory | PD H.3.2 |

| Column of each row (D-218) | Rule |
|---|---|
| Columns | Each family's columns at package version 4.0.0 (tamheed agent answer, 2026-12-04, `db/schema.sql`, `db/migrations/`). `introduced_in` and `retired_in` fill Introduced In and Retired In (PM §3.1). Each column that has a PM §3 field maps to it. Every other column becomes a fidelity line, and its value stays in the archive zip (D-240, U23) |
| Id and alias | Source Alias keeps the tamheed id. Legacy id markers resolve through it (PM §9, [call C23], D-218). Source Alias is the package name plus the tamheed id (D-240, U5). Each story of a split row carries the alias plus a slice qualifier. A legacy marker resolves to the first story, which the others Derive From (D-240, U6) |
| State | Stored requirement states import as stored, with no cascade (PD H.3.2). In-flight items of other families resume by type and state (PM §6.5). A settled item carries Legacy Settled (D-215). A settled item maps to Closed with the matching Disposition and carries Legacy Settled (D-240, U7). Section 1.4 lists the settled states (D-240, U24) |
| Approval-evidence class | One class is traced: "agent-asserted, unverified" (PD H.3.2). The class set holds two classes: "agent-asserted, unverified" for every tamheed approval or confirmation, and "none" (D-240, U22) |
| Gate eligibility | Never, for every row. Imported legacy states and verdicts satisfy no gate (D-171 M8, PD H.3.2) |
| Test row | One per row, run on the lab fixture (PD H.3.4) |

### 1.4 State split (D-240, U24)

Source of the states: tamheed agent answer, 2026-12-04, `db/schema.sql` and `db/migrations/` (CHECK constraints). The split is ruled (D-240, U24).
tamheed's shared lifecycle has no In-progress state. Approved therefore covers both planned work and work in progress. Review exists on slices and wbs_items only, and means claimed done, never verified.

| tamheed family or field | Not settled: imports as live work | Settled: imports as legacy-settled (U7) |
|---|---|---|
| Shared lifecycle: FR-, NFR-, CON-, INV-, ASM-, DEP-, OQ-, ADR-, HYP-, EXP-, POC-, TEST-, KPI-, PH-, SL-, WBS-, AC-, EP-, PRT-, REG-, ENT-, DOC- | Draft, Proposed, Approved, Deferred. Review on SL- and WBS- | Implemented, Rejected, Superseded, Obsolete |
| DEC- (no Draft) | Proposed, Approved, Deferred | Implemented, Rejected, Superseded, Obsolete |
| DEF- | Open, In-progress | Fixed, Won't-fix, Duplicate |
| DW- | Open, Activated, Scheduled | Done, Won't-do |
| RISK- `risk_state` | open, materialized | mitigated, retired, accepted |
| SC- | Proposed, Approved | Merged |
| LL- | Proposed | Approved, Promoted, Rejected, Superseded, Obsolete |
| SKL- | none | Approved, Superseded, Obsolete |
| GATE- `outcome` | NULL (undecided), Hold, Redirect | Go, Kill. The answer gives the values only. D-240 (U24) rules this split |
| WVR-, CONV- (no lifecycle) | All rows import as Proposed: an imported approval counts for nothing (D-171), and a non-code item asks its owner again ([call C110]) | none |
| MS-, DIA-, GT- (no lifecycle), FB-, RPT- | Not items (section 1.3, U10) | none |

| Live tamheed state | Target state |
|---|---|
| Draft, Proposed | The first state of the target type |
| Approved | Approved where the target type has it, else the first state. Work in progress restarts with a new claim, because claims do not migrate (PD H.3.2) |
| Deferred | Deferred where the target type has it, else the first state |
| Review | A code item whose commit is merged follows the already-merged rule (PM §6.5). Any other Review row imports as Approved |
| DEF- Open, In-progress | Bug New |
| DW- Open | Deferred Work Open |
| DW- Activated, Scheduled | Deferred Work Activated |
| RISK- open, materialized | Risk Active, with that Risk State |

### 1.5 Link map (D-240, U25)

Source of the kinds: tamheed agent answer, 2026-12-04, `tamheed_server.py` (RELATION_RULES, PE_EVENT_TYPES), `db/migrations/002`, `004`, `006` and `007_handoff.sql`. Targets are PM §5 link types. The map is ruled (D-240, U25). The census counts each pair per preview (PM §5.1).

| tamheed relation kind | Target link | Data lost |
|---|---|---|
| derives_from | Derives From. A target STK- becomes a Requested By value (PM §3.4) | Pairs outside the PM §5 Derives From endpoint list |
| mitigates | Mitigates | Pairs whose source Mitigates refuses |
| verifies | Tests, when the source is TEST- or AC- and Tests allows the target | Every pair from INV-, KPI-, EXP- or POC-, and every pair to HYP-. A linked HYP- fills the Spike Hypothesis field instead |
| supersedes | Supersedes | None: both ends share one family |
| blocked_by | Successor / Predecessor, with the blocker as predecessor. A GATE- blocker becomes Gates | Pairs outside the PM §5 endpoint lists |
| implements | Implements. A WBS- row that becomes a Task under its story keeps Child / Parent instead (U8) | Pairs outside the PM §5 endpoint list |
| satisfies | Implements ([call C25], D-227) | A PoC Spike source loses the link (PM §5.1) |
| tests | Tests | A target SL-: Tests from a Test Case refuses a Feature |
| discharges | Discharges | A target HYP-: it is no item |
| scope_adds, scope_modifies, scope_removes | Adds, Modifies, Removes | Modifies to an ADR-tier Decision is refused |
| amends | Modifies (D-227 M-26 replaces Amends) | A target ADR- is refused |
| learned_from | Learned From. A PE- target becomes the Lesson's Source Event (PM §3.20) | None expected |
| carries | Carries | None expected |
| relates_to | Related | None |

| tamheed reference column | Target | Data lost |
|---|---|---|
| phase_id, slice_id, parent_id | Child / Parent | A WBS- with no slice follows U8 |
| requirement_id (AC-) | The criterion Tests its story | None |
| ac_id (AV-) | The criterion of the verdict record | None |
| document_id, register_id | The document (U10), or the register type | None |
| subject_id, corrects (PE-) | Journal subject and correction | None |
| found_in (DEF-) | Found In, when it names an AC- | Lost when it names a slice or a phase: Found In refuses a Feature or an Epic |
| fixed_by (DEF-) | none | Lost: no PM §5 link names a fixer |
| invariant_at_stake (DW-) | Invariant At Stake field (PM §3.21) | None |
| applies_to (GATE-, WVR-) | Gates, Waives | None |
| decision_ref (SC-), disposition_reason_ref, resolved_by (OQ-) | Decided By | None |
| promoted_to (DEC- to ADR-, LL- to SKL-) | Derives From, with the ADR or Skill as source | None |
| superseded_by | Supersedes | None |
| discharged_by (RISK-) | Discharges, from the discharging item | None |
| base_report, supersedes (RPT-) | none: reports are archived (U10) | The report chain |

- PE event kinds: work-done, verdict-recorded, transition, forced-override, gate-decision, escalation, correction, note, lesson-confirmed, lesson-promoted, integrity-verified, handoff (tamheed agent answer, 2026-12-04, `db/migrations/007_handoff.sql`). Each PE row imports as a journal event marked legacy, with its kind, actor, subject and time. No legacy event drives a rule (D-240, U25).
- A dropped pair stays in the archive zip, and the fidelity report lists it (D-240, U25).

## 2. Dependencies

### 2.1 Sub-projects

| Sub-project | SP5 needs | SP5 gives | Flows |
|---|---|---|---|
| SP1 | The F.7 load behind the import API, the published F.7 row shape, Legacy Settled and Source Alias fields, the G-IDS sweep over imports (PM §8), the write scan, Outbound Feedback items, AP-FILE records, the F.8 surface, the switch result, the repo link | F.7 snapshots and the import contract, Feedback signal observations through one narrow authenticated call (D-240, Q14): replaced by D-246, which reverses the GitHub parts of Q14 and of D-247 (R19) | FL-07, FL-18, FL-20, FL-24, FL-52, FL-53, FL-56, FL-64 |
| SP2 | `screen_text`, the main agent in a "switch failed" recovery, Verifier runs on resumed items, the next scheduled release. `bundle_build` and the AP-FILE request leave SP5 (D-246) | Imported text for screening | FL-25, FL-29 |
| SP3 | `connect` and its pointer, drift and contract reports after the switch | The migration order per repo | FL-13, FL-28, FL-52 |
| SP4 | The migration area of U3, in English and Arabic. The Feedback area leaves SP5 (D-246). SP4 builds the feedback screens of the installation (PD F.1) | Report codes and parameters (F.8 rule) | FL-20 |
| SP6 | The CLI that carries the importer (D-240, U1). Changed by D-245 (S8): the importer is a separate tool outside the product. SP6 packages the separate import tool beside the CLI (D-248, G9) | The importer code | FL-43 |

- SP1 reads the switch result from the connector's drift and contract reports (D-237 (SP1 U9), D-132). The order is: final import, then the repo link with AP-PROC and `connect`, then the switch, then the archive (D-240, U34).
- Separate tool (D-245, S8). Revision 1 text: the importer is an import command of the `tamheed-agile-factory` CLI on the consumer machine (D-240, U1). The final import joins AP-OPS: web only, fresh sign-in (D-240, U2). SP6 packages the separate import tool beside the CLI (D-248, G9). The final import is AP-OPS through the API (D-248, G10).
- SP5 never writes the heading text "## Tamheed progress tracking" or the note span markers of tamheed. Only the switch step of Q10 removes the span. One test asserts it (D-240, Q25).

### 2.2 Spikes

| Spike | What it settles in SP5 | Gates |
|---|---|---|
| S5 GitHub issue label retention | Removed by D-246. No signal detection on the forge | none |
| S6 Windows worktrees and line endings | The census and the source read on a Windows consumer repo [new U32] | M0, M3 |

## 3. Data owned

### 3.1 Owned: SP5 defines, writes and versions

| Data | Holds | Source |
|---|---|---|
| Importer mapping table | Section 1.3 rows, versioned with the pinned tamheed schema | PD H.3.4, D-218 |
| Fidelity reports | One per preview and per final import | F.9, D-40 |
| Import records | Census result and source commit | PD H.3.2, D-208. The baseline and the comparison results are the product's: see 3.2 (D-250, B4-18) [D-250] |
| Archive record | Separate tool (D-245, S8). Tag commit and zip of the tamheed store per repo | PD H.3.1 phase 4a. The importer tags locally under a reserved prefix, and the operator pushes the tag. The zip becomes a project attachment. The write scan runs on it and it is a purge holder (D-240, Q18) |
| F.7 snapshots built for import | Tables in the F.7 format and the published row shape | F.7, D-237 (SP1 U17). The build is open [new U28] |
| Filing and poll state | Replaced by D-246. SP5 holds no filing or poll state | D-246 |

### 3.2 Read only or held for others

| Data | Owner | What SP5 does with it |
|---|---|---|
| Committed tamheed JSONL in a consumer repo | External | Reads it at a pinned schema. Never through tamheed (D-218) |
| Outbound Feedback items | SP1 catalog (PM §10) | Leaves SP5 (D-246). SP5 reads no item and sends no signal. D-246 replaces the forge parts of D-240 (Q14) and of D-247 (R19) |
| AP-FILE approval records | SP1 (PM §9.1) | Leaves SP5 (D-246). SP5 files nothing |
| Operator forge token | None (D-246) | Replaced by D-246. No operator forge token exists. D-246 reverses the GitHub parts of Q30 and R7 |
| Switch state of each repo | SP1 (D-237 (SP1 U9)) | Waits for "passed" before the archive |
| Final-import baseline and comparison results | The product, as records of the project in the migration area (D-250, B4-18) | The product keeps the final-import baseline (source commit, snapshot digest, fidelity report) and each comparison result. The project's purge reaches them, and the backup carries them. They are generic import evidence keyed by an import id, not a tamheed-specific API. The tool reads them only with an explicit read permission (D-250, B4-18) [D-250] |

## 4. Flows

| Flow | SP5 role | Note |
|---|---|---|
| FL-07 | None (D-246) | Leaves SP5 (D-246). A Proposed Outbound Feedback item starts the Screener's bundle step (PM §10) |
| FL-18 | Producer | SP5 builds F.7 snapshots for the import API. The register names SP5 as producer for an import snapshot (Conflicts, X3) |
| FL-20 | Area behind the SP1 surface | Feedback area (F.8): leaves SP5 (D-246). SP4 builds the feedback screens of the installation (PD F.1). One PD F.8 amendment adds a migration area: previews, fidelity reports, the phase 2 review, the final import, the switch state, the archive. SP4 builds the views (D-240, Q16) |
| FL-24 | Owner, producer | Import API: preview, final import, re-import. SP1 loads. The separate tool builds the snapshot. The product keeps a generic import of a snapshot into a new project (D-245, S8 follow-up) |
| FL-25 | Producer | Imported text. Feedback bundles leave SP5 (D-246) |
| FL-26 | Replaced by D-246 | No sub-project files on the forge or holds the operator forge token. FL-65 and FL-66 replace it. The register reads "Reversed by D-246" |
| FL-29 | None (D-246) | Leaves SP5 (D-246). The AP-FILE record stays with SP1, and the SP2 approval service requests it |
| FL-52 | Producer of the order | SP1 marks the result (D-237 (SP1 U9)). The register reads owner SP1 (PD C.2.9, D-237) |
| FL-53 | Not owner (D-246) | Replaced by D-246 in its filing part. After AP-FILE, the installation sends the report (FL-65). A security report takes FL-68, not a manual handoff. The register reads owner SP1 surface (F.8 rule, D-237) |
| FL-56 | Replaced by D-246 | SP5 sends no signal. D-246 replaces the GitHub parts of D-240 (Q14), D-241 (R6) and D-247 (R19). FL-66 replaces the observation. The register reads "Reversed by D-246" |
| FL-64 | Owner, producer | Separate tool (D-245, S8). Migration archive: a tagged commit plus a zip, after the repo's switch passes (PD H.3.1 phase 4a). SP1's mirror classifies the reserved tag prefix as "archive, not a release". The zip is a project attachment (D-240, Q18). Only a tag whose repo, name and target commit match a recorded archive is exempt from the unapproved-tag rule (D-241, R8) |

- The register names no SP5 role in FL-07, FL-20 and FL-29. The roles above come from PM §10, F.8 Feedback and PM §9.1.
- The archive step is FL-64. The register gives its owner as SP5 (F.1, F.9 `import_final`) (Conflicts, X6).

## 5. Failure behaviour per boundary

| Boundary | Failure | Rule |
|---|---|---|
| Any SP5 boundary | Refuse with the rule, the boundary and a next step | D-121 R8 |
| Source read | A schema version other than the pinned one | Refused. The form of the refusal is open [new U27] |
| Source read | A copy opened through tamheed | Never done | D-218 |
| Census | Package data on another branch or in a worktree differs from the source commit | Listed as a fidelity line for the phase 2 review. The import never merges rows from two branches (D-240, U4) |
| Census | The same id holds different rows on two branches. The tamheed agent infers this can happen (tamheed agent answer, 2026-12-04, `CANONICAL.md`) | Each such id is listed as a fidelity line for the phase 2 review (D-240, U4) |
| Mapping | A row or value with no mapping rule | A fidelity line "needs a mitigation" (F.9) |
| Imported text | A write-scan hit | A preview masks the hit and lists it. The final import refuses an unpassed hit (D-240, U14) |
| Imported text | Not yet cleared by the Screener | Stored and marked "not screened", out of briefs, prompts and consumer reads (PD H.3.2, D-237 (SP1 U19)) |
| Import API | Interrupted load | Complete set only, temp files quarantined (D-121 R10). One operation id resumes catalog and store writes (D-218) |
| Import API | A load needs more ids than the reserved range holds | The load is refused whole before any write, with "id reservation needs the backup destination" (D-248, C1). A retry gives the same ids to the same rows (D-240, Q9). An import reserves its whole id allocation in one atomic step against a durable import id, and a retry uses it again (D-241, R11) |
| Final import | Work item in progress or in review | Refused: not a slice boundary (D-208, PD H.3.1 phase 3) |
| Final import | Fails its checks | No switch. The tamheed store stays the truth. Nothing is archived (D-121 R13, D-208) |
| Connector switch | Not passed yet | Claims on the repo's items refused (PD H.3.1 phase 4) |
| Connector switch | Failed | "switch failed". The operator enables the plugin again. A new final import runs before the next switch and compares against the previous one (PD H.3.2, [call C111]). It loads into a new project. The previous project is retired, kept and not purged, after the operator confirms (D-240, U11) |
| Switch commit | Lands on a shared branch with no claim | The operator accepts the switch commit as a chore with a reason, through the D-146 path (D-240, U16) |
| Archive | Requested before the switch passes | Refused (D-203, [call C111]) |
| Archive | Done | No way back through a tool (D-216) |
| Archive | A scan hit in the archive zip | The archive step waits until the hit is fixed in tamheed or the operator passes it (D-241, R9) |
| Re-import | A tamheed write between two final imports | Listed as a difference (D-208) |
| Bundle (leaves SP5, D-246) | Write-scan hit | The approval screen marks it (PM §10, [call C78]) |
| AP-FILE (leaves SP5, D-246) | Chat answer | Refused. Web only (D-68) |
| AP-FILE (leaves SP5, D-246) | Text changed after approval | A new approval (PM §9.1) |
| AP-FILE (leaves SP5, D-246) | No sign-in in the last 5 minutes | Refused (PD G.2.1) |
| Sending (leaves SP5, D-246) | Failure or lost response | Filing Pending (PM §4.23) [D-250]. A retry uses the same request id, and the write is idempotent (D-121 R15). A report refused near a quota limit stays on the installation and is sent again after the date the server gives (D-250, SP7 U15) [D-250]. A refused 51st report of a day is retried with the same request id at the reset time that the server gives (D-251, J3) [D-251]. A report refused for a revoked key is encrypted again under a new request id (D-250, SP7 U10; D-251, J2) [D-251]. The full sender contract is SP1's (SP1 section 5) [D-250] |
| Sending (leaves SP5, D-246) | Duplicate event or crash after the external effect | No second report (H5-13, SP2's row, PD F.6) |
| Forge (replaced by D-246) | Unreachable, expired token, API error | No forge filing and no forge token (D-246) |
| Polling (replaced by D-246) | Comment or label from a non-maintainer | No forge polling (D-246) |
| Polling (replaced by D-246) | "Verified" or reopen from anyone but the issue author | No forge issue and no issue author (D-246) |
| Status check (leaves SP5, D-246) | No maintainer signal for the set period | The operator is told once (PM §4.23). The period is 14 days (D-240, U18) |
| Security report (replaced by D-246) | Private reporting not available | No private reporting. The installation encrypts the report and sends it on a separate route (F.9 Security report, D-246) |
| Sent report (leaves SP5, D-246) | Holds a secret | No forge edit. After sending, the installation cannot recall the report. The brief tells the operator to rotate the secret (PM §10, D-246) |
| Released fix (leaves SP5, D-246) | Nobody can re-run it | Stays Released (D-66) |

## 6. Security boundary

### 6.1 Walls, tokens and identities

| Wall or token | SP5 enforces | Source |
|---|---|---|
| Operator forge token | Replaced by D-246. No operator forge token exists. D-246 reverses the GitHub parts of Q30 and R7 | D-246 |
| AP-FILE | Leaves SP5 (D-246). Web only, fresh sign-in, bound to the hash of the exact text | D-68, PD G.2.1, PM §9.1 |
| Feedback wall | Leaves SP5 (D-246). Work item content never leaves in a bundle. The Screener redacts tenant data, paths, tokens and personal data | PD G.1, D-67, [call C18] |
| Upgrade path | Leaves SP5 (D-246). A status names a version only. Upgrades come through the release channels, never from a link in a report | PD C.8 step 18, [call C18] |
| Security reports | Replaced by D-246. No public form and no manual handoff. The installation encrypts the report and sends it on a separate route | F.9 Security report, D-69, D-246 |
| Imported text | Untrusted. Write scan and Screener before any consumer sees it | D-121 R14, [call C78], D-237 (SP1 U19) |
| Legacy Settled | Set only by the importer. Engine writes cannot set it | PM §3.1, D-215, [call C124] |
| tamheed code | Never runs: the importer never opens a copy through tamheed | D-218 |
| Importer identity | The importer gets its import token through the one-time code enrolment (D-240, Q8). SP1 issues, verifies and revokes the import token (D-240, Q7). Changed by D-245 (K1): every identity is a Keycloak identity. SP1 checks tokens offline and keeps its own deny list | PD G.2 |
| Maintainer list | Replaced by D-246. No maintainer list on the forge. Maintainers sign in to the triage UI through the feedback server's Keycloak | F.9 Registration, D-246 |

### 6.2 G.3 threat rows

| Row | SP5 control | Source |
|---|---|---|
| T-21 Spoofed feedback status | Leaves SP5 for SP7 (D-246). The forge signals and the issue author are replaced by D-246. PD G.3 holds the new control: the feedback server reads "released" from the repo's release tags, and only maintainers sign in to the triage UI | PD G.3, D-246 |

## 7. Acceptance tests

| Test | Expected outcome | Source |
|---|---|---|
| H5-03 Import map that is package-qualified and one-to-many | As PD H.5 row H5-03: Source Alias is qualified by package, and one source row maps to several stories | D-178, D-80 |
| M5 exit | As PD H.2 row M5: a preview import of each tamheed repo with a full fidelity report | D-99, D-40 |
| Mapping fixture test | Each mapping row's test row passes on the lab fixture before the first field preview | PD H.3.4, D-218 |
| Migration layer | Preview imports on fixtures pass in the Docker pipeline | PD G.4, D-32 |
| Source read [new U33] | A different schema version is refused. No tamheed code runs | D-218 |
| Census [new U33] | Package data on a second branch and in a worktree shows in the census | D-218 |
| Repeatable preview [new U33] | Two previews of the same source commit give the same F.7 snapshot | F.7 ([call C37]), D-40 |
| Fidelity report [new U33] | One line per applicable D.3 row, link counts per type, each rule v1 does not run | F.9, PM §5, PD D.3.2 S-21 |
| Legacy-settled [new U33] | An imported Closed item stays Closed and legacy-settled, never blocks a gate, never counts as verified. A coverage check emptied only by the exclusion reads "not applicable" | D-215, [call C124], D-232 |
| In-flight resume [new U33] | An ordinary Task waits In Progress under its parent's claim. An already-merged code item waits in Resolved and closes on the Verifier's pass. A non-code item asks its normal owner again | PM §6.5, D-203, D-218, [call C110] |
| Past approvals [new U33] | Imported confirmations read "agent-asserted, unverified" and satisfy no gate | PD H.3.2, D-171 |
| Links [new U33] | `satisfies` becomes Implements. A PoC source loses the link | [call C25], D-227 |
| Legacy markers [new U33] | A legacy id marker in imported text resolves to its item | D-218, [call C23] |
| Baseline and mode [new U33] | Each repo gets one baseline Release in Deployed. The project starts in Flow | PM §6.5 ([call C28]), D-73 |
| Slice boundary [new U33] | A final import with a work item in progress or in review is refused | D-208 |
| Failed final import [new U33] | No switch runs and nothing is archived | D-121 R13, D-208 |
| Switch failed [new U33] | Claims on the repo's items are refused. The next final import lists a tamheed write made between the two imports | D-203, D-208, [call C111] |
| Archive order [new U33] | An archive before the switch passes is refused | D-203 |
| Archive tag [new U33] | The archive tag never reads as a release tag or "unapproved tag" | D-209, D-240 (Q18), D-241 (R8) |
| AP-FILE [new U33] | Leaves SP5 (D-246). A chat approval files nothing. A changed text needs a new approval. A stale sign-in is refused | D-68, PM §9.1, PD G.2.1 |
| Filing retry [new U33] | Leaves SP5 (D-246). A lost response gives one report, not two | D-121 R15 |
| Spoofed status [new U33] | Replaced by D-246. No forge signals. SP7 §7 holds the spoofed-status test | D-246 |
| Bundle content [new U33] | Leaves SP5 (D-246). The bundle carries no work item content. Write-scan hits show on the approval screen | D-67, [call C78] |
| Security handoff [new U33] | Replaced by D-246. No public form and no private reporting. SP7 §7 holds the security route test | D-69, D-246 |
| Silence notice [new U33] | Leaves SP5 (D-246). After the set period with no signal, the operator is told once | PM §4.23 |
| Languages [new U33] | Fidelity reports and the Feedback area render in English and Arabic. The Feedback area leaves SP5 (D-246) | D-19, F.8 |
| Label retention | Replaced by D-246. Spike S5 is removed | D-246 |

- Case specs for these tests are step 5 [new U33].

## 8. Unresolved decisions

### 8.1 Operator's

Ruled by D-240 (2026-12-04) and D-241 (2026-12-05). The Ruling column holds the accepted option of each row. The options and recommendations stay as the record of what was asked. A row id Qn, Bn or Rn names a row of `reviews/consolidated-batch.md`. An option letter after Qn is the letter of that batch row, not of the row in this table. "Replaced by D-246", "Leaves SP5 (D-246)", "Separate tool (D-245, S8)" and "Changed by D-245 (row)" mark the rows that the second ruling batch (2026-12-05) changes.

| Id | Item | Options | Recommendation | Ruling |
|---|---|---|---|---|
| U1 | Where the importer runs, and the identity of the import API caller. The census covers worktrees, which the mirror cannot see. Previews run before any repo link. PD G.2 names no importer identity | (a) An import command of the `tamheed-agile-factory` CLI on the consumer machine. It runs the census, reads the JSONL, builds the F.7 snapshot and report, and sends them with a one-use import token that the operator issues in the web UI. At the switch it also removes the old note span (PD D.3.5 P-16). (b) A server-side importer that clones the repo with a deploy key, plus a client script that sends the worktree listing and removes the old note span | (a): worktrees exist only on the consumer machine, and a preview comes before the repo link | (a), D-240. Token by Q8 (a), switch edits by Q10 (b). Separate tool (D-245, S8): the importer is a tool outside the product. Changed by D-248 (G9): SP6 packages it beside the CLI |
| U2 | Approval of the final import. "On the operator's command" has no code. AP-OPS lists upgrade, rollback, restore, project move and purge only | (a) Add final import to AP-OPS: web only, fresh sign-in. (b) A journaled operator act in the web UI with no approval code. (c) AP-PROC | (a): D-121 R13 already governs its failure (PD H.3.2), and AP-OPS brings the fresh sign-in | (a), D-240. Changed by D-245 (S8 follow-up): the product keeps a generic import of a snapshot into a new project. Changed by D-248 (G10): the final import is AP-OPS through the API |
| U3 | Where the operator sees previews, fidelity reports, the D.3 review, the final import command, the switch state and the archive. F.8 has no such area | (a) A migration area in the one F.8 surface, behind SP1 as the SP2 areas are, with the UI in SP4. Reports are stored rows that the UI renders in English and Arabic. (b) CLI only, with report files | (a): "switch failed" and the review of phase 2 need one place, and D-19 needs both languages | Q16 (a), D-240. Changed by D-245 (S8 follow-up): the separate tool builds the fidelity report and handles previews and the archive. Changed by D-248 (G10): the tool owns the phase 2 review report |
| U4 | Source of an import, census differences, id collisions, and the baseline Release tag. tamheed records no consumer release, version or production tag (tamheed agent answer, 2026-12-04, `db/schema.sql`, `db/migrations/005_feedback.sql`). The baseline Release needs "the current production tag or 'unversioned'" (PM §6.5) | (a) The operator names the source commit on the integration branch. The operator also names the production tag from the repo's git tags, or none, which gives "unversioned". The census lists each other branch or worktree with different package data, and each id that holds different rows on two branches, as fidelity lines for the phase 2 review. The import never merges rows from two branches. (b) The operator picks a branch per preview. The importer takes the newest git tag that reads as a version | (a): the source is exact, a tag is an operator fact that tamheed never held, and every difference reaches the operator | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U5 | Package to project. tamheed ids are unique only inside a package (`02` §9). H5-03 asks for a package-qualified alias | (a) One project per repo. Every package imports into it, each under its own Area Path. Source Alias is the package name plus the tamheed id. (b) One project per package, with the same alias form | (a): a project links repos (D-09), and package qualification matters only when packages share a project | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U6 | Alias of the stories of a split row. Source Alias is a unique key (PM §9), and one row maps to several stories (D-80) | (a) Each story carries the alias plus a slice qualifier. A legacy marker resolves to the first story, which the others Derive From. (b) Only the first story carries the alias. The others carry none | (a): each story stays traceable to its source row, and a marker has one target | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U7 | What a settled item becomes ([call C124] gives the settled states to this table, U24 lists them) | (a) It maps to Closed with the matching Disposition and carries Legacy Settled. (b) It keeps a mapped non-Closed state and carries Legacy Settled | (a): PM §6.5 makes an imported Closed item legacy-settled, and a settled tamheed state takes no further move | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U8 | Target of WBS- rows | (a) A Task under the story it implements, when it implements one requirement in its own slice. Else a User Story of kind Enabler under the slice Feature. (b) Always a User Story of kind Enabler, with its children as Tasks | (a): the imported ordinary Task rule (D-218) expects Tasks under a parent | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U9 | Target of DEF- rows. A Production Bug needs a deployed release (D-45). A defects row has only severity, lifecycle_status, found_in (a slice, phase or AC id) and fixed_by. Nothing names a release, a version or a tag (tamheed agent answer, 2026-12-04, `db/schema.sql`) | (a) Always Bug. The D-45 Production Bug path never applies on import. (b) Bug, and the operator marks chosen defects as Production Bugs in the phase 2 review | (a): no imported data names a deployed version, and a manual mark adds a judgment that no record backs | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U10 | Families with no traced target: MS-, DOC-, SEC-, DIA-, GT-, omissions, a HYP- with no EXP- or POC-, and the place of archived RPT- reports | (a) Documents, diagrams, glossary and reports become project attachments. MS- becomes an Iteration Path node with its date. Omissions and a lone HYP- become fidelity lines. (b) All become fidelity lines plus files in the archive zip. Nothing else imports | (a): the content stays readable in the project with no new type | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U11 | Target of the new final import after a failed switch | (a) A new project. The comparison lists each tamheed change and each write in the previous project. The previous project is retired after the operator confirms. (b) Apply the differences to the existing project and keep its ids | (a): the import API of D-237 (SP1 U8) loads a whole snapshot and applies no differences | (a), D-240. The previous project is retired, kept and not purged, after the operator confirms. Changed by D-245 (S8 follow-up): a generic import into a new project |
| U12 | Life of a preview project | (a) Marked preview: reads only, no claims, writes, approvals, snapshot push or off-site copy. The next preview of the repo, or the final import, replaces it. (b) A normal project that the operator removes by purge | (a): a throwaway copy never leaves the server, so no purge is needed | Q17 (a), D-240. R12, D-241. Changed by D-245 (S8 follow-up): the separate tool handles previews. Changed by D-248 (G10): the tool loads each preview into a read-only preview project through the import API, with the Q17 isolation and purge rules and R12 |
| U13 | Import ids and id reservations (D-234, D-236) | (a) The import API reserves ranges for every id in the snapshot before the load, and refuses the load while the second machine is unreachable. (b) Import ids are exempt until the project is in use | (a): D-234 writes every reservation before effect | Q9 (a), D-240. R11, D-241. The generic import of the product still reserves ids (D-245, S8 follow-up). Changed by D-248 (C1): ids come from ranges reserved ahead, and a new range waits for the backup destination's acknowledgment when a destination is set |
| U14 | A write-scan hit in imported text. The write scan refuses ([call C78]). The text is the operator's own record | (a) A preview masks the hit and lists it. The final import refuses while a hit is neither fixed in tamheed nor passed by the operator. (b) Preview and final import both refuse on any hit | (a): the preview stays useful, and the final record holds no unpassed hit | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U15 | Archive tag form and zip place. The mirror reads release tags (PM §6.7). The server holds no forge write token | (a) The importer tags locally under a reserved prefix that the server never reads as a release tag, and the operator pushes it. The zip becomes an attachment of the project and travels in its backups. (b) The same tag. The zip is committed at the tagged commit | (a): no extra commit lands on a shared branch, and restores carry the zip | Q18 (a), D-240. R8 and R9, D-241. Separate tool (D-245, S8): the tool handles the archive |
| U16 | The switch commit lands on a shared branch while claims on the repo's items are refused. An untracked commit blocks Go (D-146) | (a) The operator accepts the switch commit as a chore with a reason, through the D-146 path. (b) The import creates a chore Task on the repo's Chore enabler that records it, exempt from the claim refusal | (a): it reuses an existing path and adds no exemption | (a), D-240. The product keeps the `connect` switch step (D-245, S8 follow-up) |
| U17 | Vocabulary of maintainer-only signals | (a) Labels for received, accepted and declined on the issue form, and a published release that names the issue for Released. (b) A maintainer comment with a fixed keyword | (a): S5 tests labels and form fields, and labels need no text parsing | (a), D-240. Replaced by D-246 |
| U18 | Silence period before the one notice (PM §4.23 "a set number of days") | (a) 14 days. (b) 30 days | (a): it is two of the H.7 weeks | (a), D-240. Leaves SP5 (D-246) |
| U19 | Maintainer list check (F.9) with an issues-scope token (PD G.2). This design asserts nothing about forge scopes | (a) The operator sets the maintainer list in server settings. Each poll checks signals against it, and also against the forge when the token can read it. (b) Widen the token to read collaborators. That changes G.2 | (a): it keeps the G.2 scope | (a), D-240. Replaced by D-246 |
| U20 | Write path of filing and poll results. Feedback items live in the SP1 catalog and move by SV (PM §4.23). F.6 sends `feedback.signal` from SP1 to SP5, and events never change state (F.6) | (a) The SP5 component runs in the server process and writes moves and the issue number through engine calls as SV. SP1 emits `feedback.signal` after each move for SP4 and the brief. (b) SP5 sends each signal to SP1 through a new internal call, and SP1 makes the move | (a): one writer, the engine, with the actor of PM §4.23 | Q14 (b), D-240. The event name and R6, D-241. R7 on Q30, D-241. Replaced by D-246, with the GitHub parts of D-247 (R19) |
| U21 | The security kind. F.9 names "a feedback item of kind security". PM §3.23 has no such kind and no advisory id field | (a) Add Feedback Kind Security and an Advisory Id field. The item never takes the public filing move. (b) A separate catalog record holds the redacted text and the advisory id | (a): one type, and PM §3.23 already keeps security reports off public items | (a), D-240. PM §3.23 is amended. Leaves SP5 (D-246) |
| U22 | The approval-evidence classes of the mapping table | (a) Two classes: "agent-asserted, unverified" for every tamheed approval or confirmation, and "none". (b) One class per tamheed approval source | (a): no imported approval counts for a gate (D-171), so finer classes add no rule | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U23 | Pinned schema and column fate. Data is `<package>/data/*.jsonl`. `packages.package_version` is 4.0.0. tamheed opens only 4.x and finds an older store only by missing columns (tamheed agent answer, 2026-12-04, `CANONICAL.md`, `tamheed_server.py` `_columns_behind`) | (a) Pin package version 4.0.0 and its exact column set. Refuse any other version, and any file with a missing or unknown column. Map each column that has a PM §3 field. Every other column becomes a fidelity line, and its value stays in the archive zip. (b) As (a), but each unmapped column goes into a read-only legacy data field on the item. (c) Accept any 4.x, and read missing columns as null | (a): D-218 asks for a pinned read, a missing column read as null loses data silently, and (b) adds a field that PM §3 lacks | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U24 | Which tamheed states are settled, and the live target state of the others. The split decides whether an item imports as legacy-settled or as live work (PM §6.5, D-215). Approved covers both planned and in-progress work, because tamheed has no In-progress state. Review means claimed done, not verified (tamheed agent answer, 2026-12-04, `db/schema.sql`) | (a) The split and the live-state map of section 1.4: settled per the tamheed agent's answer, Approved as Approved, Review as not settled. (b) As (a), but an Approved row with a work-done event or a bound commit imports as in progress: Active for a story, In Progress for a Task. (c) As (a), but Approved and Review rows import as legacy-settled | (a): claims do not migrate (PD H.3.2), so in-progress work restarts with a new claim in any case, and (c) would hide live work from every gate | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U25 | Relation kinds, reference columns and PE event kinds. 16 kinds, 21 reference columns, 12 event kinds (tamheed agent answer, 2026-12-04, `tamheed_server.py`, `db/migrations/`) | (a) The link map of section 1.5. A pair that its target link refuses is dropped, kept in the archive zip and listed in the report. Each PE row imports as a journal event marked legacy, with its kind, actor, subject and time. No legacy event drives a rule. (b) As (a), but a refused pair becomes Related. (c) As (a), but only handoff PE rows import, and the rest stay in the zip | (a): Related joins the risks-discharged population (PM §5), so (b) could change a gate, and (a) keeps the history queryable | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |
| U34 | Order of the repo link and the connector switch. SP1 marks the switch from connector reports (D-237 (SP1 U9)), and a report needs `connect` | (a) Final import, then the repo link with AP-PROC and `connect`, then the switch, then the archive. (b) The switch first, then the repo link, with SP1 reading the switch from the mirror only | (a): the drift and contract reports exist only after `connect` | (a), D-240. The product keeps the `connect` switch step (D-245, S8 follow-up) |
| U35 | Targets that rest on the purpose of a PM §3 type only: TEST- to Test Case, AV- to verdict records, PE- to journal events, EP- to the Feature Execution Plan field, a linked HYP- to the Spike Hypothesis field | (a) Take these targets as section 1.3 lists them. (b) Each becomes a fidelity line and an archived file only | (a): each target's purpose in PM §3 matches the family, and no history is lost | (a), D-240. Separate tool (D-245, S8). The tool still uses this ruling |

### 8.2 Builder's

| Id | Item | Settled by |
|---|---|---|
| U26 | Which store serves as the H.3.4 lab fixture. The candidate is `generated-samples/support-triage-agent-v2/data/*.jsonl` at 4.0.0, the golden of tamheed's canonical round trip. Narrower fixtures exist under `tests/` (tamheed agent answer, 2026-12-04, `CANONICAL.md`, `lab/README.md`) | Facts of the tamheed agent (D-60). Finding X8 under Conflicts |
| U27 | The refusal on an unknown schema version, the census output and the worktree read | Internal for the form of the refusal and of the census output. Settled by D-250 (B4-17), from D-240 (SP5 U23 a, U4 a), D-245 (S8) and D-248 (G10): the separate import tool owns the pinned schema and the census [D-250] |
| U28 | The mapping engine and the F.7 snapshot build | Internal |
| U29 | Storage of import records: previews, the final baseline, comparisons | Settled by D-250 (B4-18 a): the product keeps the baseline and the comparisons in the project, as generic import evidence keyed by an import id. The tool reads it only with an explicit read permission. Previews follow D-248 (G10) [D-250] |
| U30 | Poll interval, request id form, storage of the poll position | Internal. Replaced by D-246. Settled by D-250 (B4-12 with SP7 U3): the row leaves SP5. SP1 owns the sender and the pull. The server contract is one versioned contract in the D-245 (L6) interface catalog. The server keeps an accepted report until the installation confirms a durable import [D-250] |
| U31 | Signal detection by label or by form fields | S5. Removed by D-246 |
| U32 | Line endings and paths of the census and the source read on Windows | S6. D-240 (B13) |
| U33 | The new tests of section 7 join the step-5 case list | Internal. D-240 (B12) |

## Conflicts with SP1 or the register

| Id | Conflict | Evidence |
|---|---|---|
| X1 | Reversed by D-246: FL-26 is reversed, and FL-53 leaves SP5. Resolved by register revision 3 (FL-26, FL-53). FL-26 now reads producer SP5 and owner SP5 (F.1, D-237). FL-53 now reads owner SP5 (F.1, D-237). D-237 (SP1 U6) gives filing and polling with the operator forge token to SP5 | D-237, `sp1-server-core.md` §8.1 U6 |
| X2 | Resolved by register revision 3 (FL-52). The owner cell now reads SP1 (PD C.2.9, D-237). D-237 (SP1 U9) settles the mechanism: SP1 marks the switch passed from drift and contract reports (FL-13). SP5 gives only the order | D-237, PD H.3.1 |
| X3 | Resolved by D-240 (E5). Finding before the ruling: The FL-18 part is resolved by register revision 3 (FL-18). The register now names SP5 as producer for an import snapshot (F.9 Import API, D-237). The F.7 heading still reads "SP1 to ... SP5". With D-237 (SP1 U8) the import API takes an F.7 snapshot that SP5 builds, so SP5 produces F.7 for the import | F.7 heading, D-237, `sp1-server-core.md` §8.1 U8 |
| X4 | Reversed by D-246 in its GitHub parts. Resolved by D-240 (Q14, E2). Finding before the ruling: F.6 sends `feedback.signal` from SP1 to SP5. SP5 now polls the forge (D-237 (SP1 U6)), so the signal starts in SP5. Register revision 3 holds it as FL-56, with producer SP5 and owner SP5. The F.6 row and the F.1 diagram are stale (register F13). U20 holds the options | D-237, F.6, PM §4.23 |
| X5 | Reversed by D-246 in its GitHub parts. Resolved by D-240 (E4, Q30). Finding before the ruling: PD C.2.4 still lists "Files feedback issues with the operator's token. Reads maintainer-only signals" under the SP1 mirror and forge adapter, with no D-237 tag. The SP1 design §6.1 lists the operator forge token under "SP1 enforces". D-237 (SP1 U6) gives both to SP5 | PD C.2.4, D-237, `sp1-server-core.md` §6.1 and §8.1 U6 |
| X6 | Resolved by register revision 3 (FL-64). The archive (tag plus zip) is FL-64, with owner SP5. It crosses the consumer repo, the mirror's tag reading (PM §6.7) and SP1 storage | PD H.3.1 phase 4a |
| X7 | Resolved by D-240 (Q10). Finding before the ruling: PD D.3.5 P-16 says the importer removes the old span and writes the pointer. PD D.3.4 S-55 says the server writes no files in consumer repos, and D-59 gives the pointer to `connect`. This design gives the pointer to SP3 and follows the ruling: the `connect` switch mode makes every edit (D-240, Q10) | PD D.3.4, D.3.5, D-59 |
| X8 | PD H.3.4 names a "tamheed lab fixture". The tamheed agent found no committed store under `lab/`. Its package comes from an agent run. The curated sample store is the candidate (U26) | PD H.3.4, tamheed agent answer, 2026-12-04, `lab/README.md` |
