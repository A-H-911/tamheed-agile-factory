# Tamheed analysis 02: data store, MCP server, gates and technology stack

Source: tamheed@24e3ed1

All paths are relative to the tamheed repository root. Line numbers are from commit 24e3ed1.
"Inference" marks a judgment of the analyst. Everything else was read in the code or the docs.
Short names: `tamheed_server.py` = `plugins/tamheed/server/tamheed_server.py`, `store.py`, `schema.sql`, `CANONICAL.md` = files in `plugins/tamheed/db/`, `server/README.md` = `plugins/tamheed/server/README.md`. A bare `:N` means a line of `tamheed_server.py`.

## Summary

- Tamheed is a Python 3.10+ stdio MCP server (one 8,002-line module) over a per-package store. The only external dependency is `mcp>=1.2,<2`.
- The canonical data is one JSONL file per table under `<package>/data/`, committed to git. SQLite is only an in-memory runtime, rebuilt from JSONL on every open.
- Every write runs in SQLite (FKs, CHECKs, triggers), then re-serializes the changed tables to JSONL atomically per file.
- One writer per package, through an `O_CREAT|O_EXCL` lock file with holder identity (pid, host, start time, boot id).
- The schema has 45 tables: 40 entity families with typed ID prefixes, plus `packages`, `entity_types`, `omissions`, `entity_index` and `trace_edges`. There are 12 views and 88 triggers.
- Relations are 16 typed edge kinds in one `trace_edges` table. Endpoint-type rules live in Python (`RELATION_RULES`) and are enforced at write time and by the blocking G-REL gate.
- `gate_run` checks 8 mechanical gates (G-IDS, G-DEC-STATUS, G-REQ-SRC, G-TRACE, G-SET, G-PROGRESS, G-COMPLETE, G-REL) and one advisory.
- `readiness_check` runs 36 named rules at package, phase or slice scope. 7 are blocking, 29 are advisory. Waivers (WVR-) can satisfy a rule.
- The MCP surface is 22 tools. Mutations are batch-first and all-or-nothing. There is no raw SQL tool.
- Safety rests on operator words (`operator_confirm: true`), `force`, a typed append-only journal with `system:` actors, G-INJECT regex screens and `package_verify` digests.
- Extension is migration-based: an append-only `NNN_*.sql` file plus two Python registry entries. Projects can add `custom_attributes` fields and project registers (REG-/ENT-) without code.
- There is no multi-package or multi-tenant support. One server process holds at most one open package (a module global). Isolation is one directory per package.
- Main weak points (inference): a monolithic server, global mutable state, whole-store reload per open, MAX+1 IDs that collide across git branches, and many guards that exist only in prompt text.

## 1. Technology stack

| Item | Value | Evidence |
|---|---|---|
| Language | Python, version floor 3.10 | PEP 723 header at `plugins/tamheed/server/tamheed_server.py:1-4`, `server/README.md:37` |
| External dependency | `mcp>=1.2,<2` (FastMCP). Pinned below 2.0 because SDK 2.0 removed `mcp.server.fastmcp` | `tamheed_server.py:3-8`, `:7900` |
| Everything else | Standard library only (sqlite3, json, hashlib, ctypes for process probes) | `plugins/tamheed/db/store.py:1-16` |
| Packaging | Claude Code plugin. `.mcp.json` runs `uv run ${CLAUDE_PLUGIN_ROOT}/server/tamheed_server.py --package-dir ${CLAUDE_PROJECT_DIR}` | `plugins/tamheed/.mcp.json` |
| Fallback launch | `pip install "mcp<2"` then `python tamheed_server.py --package-dir <root>` | `server/README.md:46` |
| Transport | stdio only (`app.run()`) | `tamheed_server.py:7952-7972` |
| Hook | One SessionStart hook, `uv run --no-project server/resume_hook.py`, stdlib, 10 s timeout | `plugins/tamheed/hooks/hooks.json` |
| Self-test | `--selftest` registers every tool with FastMCP and checks each description against the 2,048-char client cap | `tamheed_server.py:7911` |
| Plugin version | 6.9.0 | `plugins/tamheed/.claude-plugin/plugin.json` |

Sizes of the main modules (`wc -l`, `wc -c`):

| File | LOC | Bytes | Role |
|---|---|---|---|
| `plugins/tamheed/server/tamheed_server.py` | 8,002 | 471,311 | All 22 tools, guards, gates, readiness, handoff, migrate |
| `plugins/tamheed/server/export_html.py` | 1,101 | 60,929 | Static review page and CSVs |
| `plugins/tamheed/db/schema.sql` (= `migrations/001_init.sql`) | 920 | 51,125 | Baseline DDL |
| `plugins/tamheed/db/migrations/002..012` | 610 total | n/a | Append-only migrations |
| `plugins/tamheed/db/store.py` | 692 | 33,536 | JSONL to SQLite loader, writer, lock |
| `plugins/tamheed/server/standup_*.py`, `standup.py` | 2,268 total | n/a | Standup report engine and page |
| `plugins/tamheed/server/slate*.py` | 1,755 total | n/a | Operator interview page |
| `plugins/tamheed/server/ste_lint.py` | 572 | 24,209 | Plain-English (ASD-STE100) linter |
| `plugins/tamheed/server/migrate_v3to4.py`, `adopt.py`, `record.py` | 785 total | n/a | Migration and brownfield adoption |
| `plugins/tamheed/server/resume_hook.py` | 271 | n/a | SessionStart hook |
| `tests/*.py` | 15,749 total | n/a | `test_mcp_contract.py` alone is 8,516 |

Largest functions in `tamheed_server.py` (AST): `entity_upsert` 864 lines, `_readiness_report` 671, `handoff_emit` 471, `package_migrate` 373, `entity_query` 194, `gate_run` 166.

## 2. Store design

**Runtime versus canonical.** The canonical form is text. `data/<table>.jsonl` holds one JSON object per line, one file per non-empty table (`plugins/tamheed/db/CANONICAL.md`). SQLite is never stored on disk. `store.connect()` opens `:memory:`, runs `schema.sql`, then applies migrations 002+ (`store.py:441-453`).

**Round-trip.**
1. `load()` creates a fresh in-memory DB, turns FK checks off, inserts every JSONL row in table order, then runs `PRAGMA foreign_key_check` (`store.py:475-522`). Unknown keys, bad JSON, CHECK and FK failures fail loud with `file:line`.
2. A tool mutates the connection inside one transaction (savepoint `batch` in `entity_upsert`).
3. `PackageStore.commit()` first re-hashes every `data/*.jsonl` file. If any hash differs from the hash taken at open or at the last flush, it raises `StoreStaleError` and the batch is rolled back (`store.py:660-678`).
4. `_flush()` re-serializes each table, compares sha256 with the stored fingerprint, and writes only changed files. Each file goes to `<table>.jsonl.writing`, then `os.replace`, with 5 attempts for Windows scanner locks (`store.py:550-610`). An empty table has its file removed.
5. A flush that stops halfway raises `StoreFlushError`. SQLite stays committed and the next commit writes the rest. `package_close` keeps unflushable bytes as `<table>.jsonl.unflushed`.

**Determinism rules** (`CANONICAL.md`): UTF-8, LF, key order = `PRAGMA table_info` order, every column present (NULL as `null`), rows sorted by primary key, compact separators, `ensure_ascii=False`. An idle open and close yields zero git diff.

**Package directory layout** (`plugins/tamheed/references/generated-structure.md`):

| Path | Content | Owner |
|---|---|---|
| `data/*.jsonl` | Canonical store, one file per non-empty table | store only |
| `data/.lock` | Single-writer lock (transient, never committed) | store |
| `data-v3-backup/`, `prompts-v5-backup/` | Copies kept by `package_migrate` | migrate |
| `README.md` | Stock operator guide | `handoff_emit` |
| `CLAUDE.md` | Planning note, later the operating note (marker span) | `package_create`, `handoff_emit` |
| `review.html`, `csv/` | Derived static review page and per-table CSVs | `export_html` |
| `exports/*.json` | Digest-stamped results of read tools | `entity_export` |
| `slates/<name>.*` | Interview page, record, hand-outs, answers files | `slate_export`, operator |
| `reports/RPT-NNN.html`, `draft.html` | Standup pages | `standup_report` |
| project root `CLAUDE.md`, `.mcp.json` | Pointer to the package note, MCP config | `_wire_project`, `handoff_emit` |

**Single-writer lock** (`store.py:639-658`, `CANONICAL.md` "Single-writer rule"). `data/.lock` is created with `O_CREAT|O_EXCL`. It holds JSON `{pid, host, taken_at, started, identity, pidns, boot}`. A second opener gets `StoreLockedError` at once. It never waits and never steals. `observe_lock()` (`store.py:294`) classifies the holder as `alive`, `not-running`, `reused` (pid recycled, decided by process start identity) or `unobservable`. Only `package_unlock(confirm=true)` removes a lock, and only for `not-running` or `reused`. Readers (the hook, `package_verify`, the migrate preview) take no lock.

**Versioning.**
- `PRAGMA user_version` is stamped from Python after each migration (`store.py:416-432`). It lives only on the in-memory connection. `server_info` reports the head (12).
- Migrations are append-only. `schema.sql` must stay byte-identical to `001_init.sql` (`check.py` enforces it). Never edit a shipped file.
- Migrations 002, 003, 004, 006 and 007 change a CHECK by `DROP TABLE` and re-`CREATE TABLE`. This is safe only because the DB is empty when migrations run (before the JSONL load).
- The disk form is versioned by other signals. `packages.package_version` is stamped `4.0.0` at create (`tamheed_server.py:1424`). `package_open` refuses any value not starting with `4.` (`:1906-1912`). `_columns_behind` refuses a file that lacks a column of this engine (`:1657`). The loader refuses unknown keys, so an older server refuses a newer file.
- New families reach an old package only through `package_migrate`'s staged "registry-sync" (adds `entity_types` rows, rewrites files whose tables gained columns).

## 3. Entity families

Side: P = planning-side (born in the 22-stage planning half). E = execution-side (born or mostly written during execution). P/E = born in planning, moved through its lifecycle during execution.
"Std" = Draft, Proposed, Approved, Rejected, Deferred, Implemented, Superseded, Obsolete. "Std+Review" adds `Review` (done-claimed). Generation class (Always, Conditional, Continuous, On-request) is from `BASELINE_ENTITY_TYPES` (`tamheed_server.py:249`).

| Family | Prefix | Side | Class | Purpose | Key columns | Lifecycle |
|---|---|---|---|---|---|---|
| requirement | FR-, NFR- | P | Always | Functional and non-functional need | kind, statement, rationale, verification_method, mvp, source_kind+source_span (NOT NULL), introduced_in, retired_in | Std |
| constraint | CON- | P | Always | Hard limit on the solution | statement | Std |
| invariant | INV- | P | Conditional | Rule that must always hold | statement, enforcement | Std |
| assumption | ASM- | P | Always | Inference made without an answer | risk_if_wrong, validation_date | Std |
| dependency | DEP- | P | Conditional | External dependency | owner | Std |
| open-question | OQ- | P | Always | Unresolved question | question, owner, due_by, resolution, resolved_by | Std |
| decision | DEC- | P | Always | Any project decision | decision, rationale, promoted_to (ADR) | Proposed, Approved, Rejected, Superseded, Deferred, Implemented (no Draft) |
| adr | ADR-NNNN | P | Conditional | One-way-door decision record | context, decision, consequences, confirmation, superseded_by | Std, immutable after Approved |
| risk | RISK- | P/E | Always | Risk register entry | probability, impact, owner, response_strategy, mitigation, risk_state, discharged_by | Std plus risk_state: open, mitigated, materialized, retired, accepted |
| hypothesis | HYP- | P | Conditional | Falsifiable claim | statement, metric, threshold | Std |
| experiment | EXP- | P/E | Conditional | Test of a hypothesis | method, timebox, verdict, results | Std plus verdict: Validated, Invalidated, Inconclusive, Pending |
| poc | POC- | P/E | Conditional | Proof of concept | same as experiment | same as experiment |
| test | TEST- | P/E | Conditional | Test or validation item | kind, verdict | Std plus verdict: Pass, Fail, Pending |
| kpi | KPI- | P | Conditional | Success metric | measure, target | Std |
| stakeholder | STK- | P | Conditional | Stakeholder | role, interest | Std |
| phase | PH- | P/E | Always | Plan phase | objective, exit_criteria, sort_order | Std, Implemented guarded by readiness |
| milestone | MS- | P | Conditional | Roadmap label only, never gates | phase_id, due | none |
| slice | SL- | P/E | Conditional | Vertical increment inside a phase | phase_id, objective | Std+Review, Implemented guarded |
| wbs-item | WBS- | P/E | Conditional | Work item (tree via parent_id) | parent_id, phase_id, slice_id, effort | Std+Review |
| acceptance-criterion | AC- | P | Always | Verifiable criterion | statement, requirement_id, slice_id, superseded_by | Std, immutable after Approved |
| audit-verdict | AV- | E | Continuous | AC verdict with evidence (append-only) | ac_id, verdict, evidence, verified_by, verification_method, against_commit | verdict: Met, Partial, Not-met, Pending |
| progress-entry | PE- | E | Continuous | Typed journal event (append-only) | event_type, entry, subject_id, actor, corrects | none (12 event types) |
| defect | DEF- | E | Conditional | Defect found in execution | severity, found_in, fixed_by | Open, In-progress, Fixed, Won't-fix, Duplicate |
| deferred-work | DW- | P/E | Conditional | Work deferred with a trigger | severity, activation_trigger, invariant_at_stake | Open, Activated, Scheduled, Done, Won't-do |
| execution-gate | GATE- | P/E | Conditional | DoR, DoD, checkpoint or approval gate | gate_kind, definition, applies_to, outcome | outcome: Go, Hold, Redirect, Kill |
| execution-plan | EP- | P | Conditional | Per-slice plan text | slice_id, plan | Std |
| convention | CONV- | P | Conditional | Durable convention | statement, rationale | none |
| scope-change | SC- | E | Continuous | Approved drift from the plan | decision_ref, description, iteration | Proposed, Approved, Merged |
| waiver | WVR- | E | Conditional | Operator waiver of a readiness rule | rule, applies_to, justification, approver, expires | none (expiry by date) |
| narrative-document | DOC- | P | Always | Charter-class prose container | doc_kind, title | Std |
| document-section | SEC- | P | Always | Section of a document | document_id, heading, body, sort_order | NULL (live), Superseded, Obsolete |
| diagram | DIA- | P | Conditional | Diagram source (mermaid) | kind, body | none |
| glossary-term | GT- | P | On-request | Glossary entry | term, definition | none |
| prompt | PRT- | P | Always | Kickoff, phase or situational prompt | kind, body, phase_id, plugin_skill | Std |
| lesson | LL- | E | Continuous | Lesson learned in execution | statement, kind (improve, sustain), confirmed_by, pinned, promoted_to, superseded_by | Proposed, Approved, Promoted, Rejected, Superseded, Obsolete |
| skill | SKL- | E | On-request | Metadata of a SKILL.md distilled from lessons | name, level, target_path, upstreamed_to | Approved, Superseded, Obsolete |
| feedback | FB- | E | Continuous | Upstream feedback or local tool | kind, detail, workaround, tool_path, resolved_in | Proposed, Confirmed, Reported, Resolved, Rejected |
| register | REG- | P | On-request | Project-defined record type, declares fields | purpose, custom_attributes.fields | Std |
| register-entry | ENT- | P/E | On-request | One record of a register | register_id, body, custom_attributes (values) | Std (default Proposed) |
| standup-report | RPT- | E | On-request | Stored standup report (tool-written only) | kind, seq, base_report, supersedes, pe_to, av_to, state_digest, state_delta, facts, narrative | Draft, Approved, Superseded |

Store furniture (not families): `packages` (one header row), `entity_types` (registry), `omissions` (G-SET recorded omission with reason), `entity_index` (derived, trigger-maintained, never serialized), `trace_edges`.
Almost every family carries `custom_attributes` (JSON text) and `last_referenced` (stamped by `work_bind`). Most carry `disposition` plus `disposition_reason_ref`, and `source_kind` plus `source_span`.

## 4. Relations

Two link mechanisms exist. Column FKs carry containment (`slice_id`, `phase_id`, `ac_id`, `found_in`, `applies_to`, `promoted_to`). `trace_edges(from_id, to_id, relation)` carries semantic claims. Both endpoints FK into `entity_index`, so a dangling edge is impossible. The effective relation CHECK is in `migrations/006_carries.sql`.

`RELATION_RULES` (`tamheed_server.py:156-191`). REQ = requirement, constraint, invariant, assumption. DEC = decision, adr. WORK = phase, slice, wbs-item, execution-plan, defect, deferred-work. VERIF = test, acceptance-criterion, experiment, poc. PLAN = REQ + WORK + acceptance-criterion, risk, kpi, open-question.

| Relation | Allowed from | Allowed to |
|---|---|---|
| derives_from | REQ, acceptance-criterion, open-question, hypothesis | DEC, REQ, stakeholder |
| mitigates | DEC, WORK, VERIF, REQ, convention | risk |
| verifies | VERIF, invariant, kpi | REQ, acceptance-criterion, hypothesis, risk |
| supersedes | any | same type as from |
| blocked_by | WORK, open-question, decision, requirement | WORK, open-question, dependency, decision, risk, assumption, execution-gate |
| implements | WORK | REQ, DEC, acceptance-criterion |
| satisfies | WORK, poc | REQ, acceptance-criterion, kpi |
| tests | test | REQ, DEC, acceptance-criterion, risk, wbs-item, slice, defect |
| discharges | acceptance-criterion, test | risk, assumption, open-question, hypothesis |
| scope_adds, scope_modifies, scope_removes | scope-change | PLAN |
| learned_from | lesson | defect, decision, risk, slice, wbs-item, progress-entry |
| amends | scope-change | DEC |
| carries | wbs-item | deferred-work |
| relates_to | any | any (untyped escape hatch, no rule) |

**Enforcement.**
- Vocabulary: SQL CHECK on `trace_edges.relation`.
- Endpoint types: `_relation_rule_error` refuses a bad edge on `entity_upsert` (`tamheed_server.py:217`).
- G-REL: `_edge_rule_violations` sweeps all stored edges at `gate_run` and is blocking (`:194`, `:3844-3850`). `package_adopt` runs the same sweep because adopt inserts by raw SQL.
- Edge retire: `{type: trace-edge, from_id, to_id, relation, retire: true}` removes one triple, skips the rule check, and journals a `correction` row as `system:edge-retire` (`:2677-2711`).
- Doc drift: the comment at `tamheed_server.py:127-131` still says stored violations are an advisory list. The code at `:3846` makes G-REL blocking.

## 5. Gates, readiness rules and advisories

### 5a. Mechanical gates (`gate_run`, `tamheed_server.py:3725`, roster `GATE_NAMES` at `:297`)

| Gate | Checks | Severity | Enforced in |
|---|---|---|---|
| G-IDS | `PRAGMA foreign_key_check` plus entity_index consistency in both directions | blocking | SQL FKs at write, Python re-check at gate |
| G-DEC-STATUS | Decision status in the 6-value set | blocking | SQL CHECK, Python re-check |
| G-REQ-SRC | Requirement has source_kind and a non-blank source_span | blocking | SQL NOT NULL/CHECK, Python catches whitespace-only |
| G-TRACE | Each live MVP requirement links to a decision/ADR, a slice/WBS and a test | blocking | SQL view `g_trace_failures` (`schema.sql:851`), warning on 0 MVP rows |
| G-SET | Each Always-class family has rows or a recorded omission | blocking | SQL view `g_set_failures` (`schema.sql:861`) |
| G-PROGRESS | Once any verdict exists, each live AC has one | blocking | SQL view `g_progress_failures` (`schema.sql:867`), warning on 0 verdicts |
| G-COMPLETE | No placeholder (TODO, TBD, FIXME, `{{...}}`) in live text columns, and NEEDS-CLARIFICATION markers cite a live OQ | blocking | Python regex scan (`_graded_text`, `_scan_markers`) |
| G-REL | Every stored edge satisfies RELATION_RULES | blocking | Python sweep |
| audit_evidence | Split of latest verdicts into evidenced, narrated (no evidence), ungraded (Pending) | report only | Python |
| requirements_unwired | Live requirements that miss a required leg (waivable) | advisory | Python (`_requirement_legs`, `:3705`) |

`ready` is true only when every `G-*` key passes.
Doc-only gates: `references/quality-gates.md` also lists G-CONFLICT, G-EXEC, G-HANDOFF, G-OQ (Critical, judgment) and G-ASM-VISIBLE, G-CLAIM, G-RISK, G-COUPLING, G-BLOAT, G-CMD-THIN (Warn). No code evaluates them. G-INJECT is a regex screen at emission (section 8).

### 5b. Readiness rules (`_readiness_report`, `tamheed_server.py:3895-4566`)

A rule reads `pass`, `fail`, `waived` or `indeterminate`. A rule over an empty family reads `indeterminate` unless the family's omission is recorded. `ready` is false on any blocking `fail` or blocking `indeterminate`. The same blocking rules guard a phase or slice move to `Implemented` in `entity_upsert` (`:2775-2818`). That guard trips on `fail` only. All rules are Python with SQL queries over tables and views.

| Rule | Scope | Severity | Checks |
|---|---|---|---|
| decisions-approved | package | blocking | No decision left Proposed |
| adrs-approved | package | blocking | No ADR left Draft or Proposed |
| acs-met | package, phase, slice | blocking | Each live AC's latest verdict is Met (`v_latest_verdicts`) |
| defects-closed | package, phase, slice | blocking | No open critical or high defect (by found_in at phase/slice) |
| risks-discharged | package | blocking | No open or materialized risk with NULL discharged_by |
| slices-closed | phase | blocking | All slices of the phase closed (Review counts as open) |
| wbs-done | phase, slice | blocking | No open work item (Review counts as open) |
| defects-minor | package, phase, slice | advisory | Open medium or low defects |
| deferred-work-reviewed | package | advisory | Deferred rows Open or Scheduled need a human judgment |
| deferred-work-carried | package | advisory | Activated deferred rows with no open `carries` wbs-item |
| open-questions-resolved | package | advisory | OQs with no resolution and no resolver |
| open-questions-overdue | package | advisory | OQs past due_by |
| execution-plans-approved | package | advisory | Execution plans never approved |
| execution-plan-approved | slice | advisory | This slice's plan not approved |
| requirements-wired | package | advisory | Requirements missing a leg (one leg, or all three when Implemented) |
| decisions-look-architectural | package | advisory | Approved DECs that work implements or that touch invariants or constraints, never promoted to ADR |
| scope-changes-merged | package | advisory | Approved scope changes not yet Merged |
| risk-liveness | package | advisory | Open high risks with no owner or response strategy |
| assumptions-current | package | advisory | Assumptions past validation_date |
| hypotheses-measurable | package | advisory | Hypotheses past Draft without metric and threshold |
| acs-slice-bound | package | advisory | Live ACs with no slice_id |
| clarifications-open | package | advisory | Valid NEEDS-CLARIFICATION markers still in prose |
| prose-ids-resolve | package | advisory | IDs written in prose that name no entity |
| prompt-ids-resolve | package | advisory | Same, over prompt rows |
| prose-plain-english | package | advisory | ASD-STE100 structural findings (`ste_lint.py`) |
| lessons-confirmed | package | advisory | Proposed lessons awaiting the operator |
| lessons-superseded-binding | package | advisory | Approved lesson still binding beside an approved successor |
| lessons-note-budget | package | advisory | Lessons rendering past the 20-line note ceiling |
| lessons-stranded | package, if skills exist | advisory | Promoted lessons whose retired skill has no pointer |
| waivers-open-ended | package, if waivers exist | advisory | Whole-rule waivers with no expiry |
| feedback-unanswered | package, if feedback exists | advisory | Reported feedback with no resolved_in |
| register-entries-conform | package, if a register exists | advisory | Live entries the current declaration does not admit |
| declared-attributes | package, if a family declares fields | advisory | Live rows breaking a family declaration (required keys) |
| blocks-lifted | package, if a `blocked_by` edge exists | advisory | Open rows whose every blocker is settled |
| handoff-current | package | advisory | Work entries newer than the latest `handoff` entry |
| handoff-repeated | package, from 3 handoffs | advisory | Lines repeated word for word through 3 handoffs |

`human_required` lists every `execution_gates` row in scope with its latest outcome. Gate prose is never machine-evaluated.

## 6. MCP tools

22 tools, registered from the `TOOLS` dict (`tamheed_server.py:7844`). Signatures are from an AST parse. "Writes" names files written beyond the JSONL flush of a mutation.

| Tool | Parameters | What it does | Writes |
|---|---|---|---|
| server_info | detail=False | Version, package root, open package header, migration head, resume block. `detail` adds entity types and relation rules | none |
| package_create | name, title, profile, mode='full' | Creates `<root>/<name>/data`, seeds `entity_types` and the header, takes the lock | data/, README.md, package CLAUDE.md, root CLAUDE.md pointer |
| package_open | name | Loads the store, takes the lock, returns the resume block. Refuses non-4.x or behind-column stores | root CLAUDE.md pointer once, removes stale `.writing` |
| package_unlock | name, confirm=False | Reports the lock holder. `confirm=true` removes a dead holder's lock | data/.lock removed, 1 `forced-override` journal row |
| package_close | (none) | Flushes and releases the lock | `*.jsonl.unflushed` on a failed flush |
| entity_upsert | entities | Batch upsert of any family, edge, omission, header (`package`) or declaration (`entity-type`). Supports `create`, `force`, `operator_confirm`, `retire`, `expect_unchanged`, `substitute`, `merge_attributes`, `sha256` | data/*.jsonl, server-written journal rows |
| entity_query | type, id, status, columns, limit=100, after_id, ids, search, context, plugin_skill, register_id | Rows of one family with total, keyset paging and substring search | none |
| trace_query | entity_id, direction='both', relation, type, limit | Stored edges plus FK column links | none |
| gate_run | (none) | Section 5a | none |
| readiness_check | scope='package', id | Section 5b | none |
| progress_update | entries | Appends typed PE- rows. Refuses server-only types and `system:` actors | data/progress_entries.jsonl |
| audit_record | verdicts | Appends AV- rows. Trigger may advance a requirement to Implemented | data/audit_verdicts.jsonl, requirements.jsonl |
| work_bind | ref, entity_ids, note | Stamps `last_referenced` and journals the commit binding | data/*.jsonl |
| handoff_emit | target_dir, subdir='handoff', force=False, refresh_stock=False | Writes the operating note and stock README. Needs an Approved kickoff prompt. Runs G-INJECT and stale scans | target CLAUDE.md, package CLAUDE.md, README.md, `.mcp.json` (standalone only) |
| package_migrate | name, confirm=False | Preview, then convert v2/v3 to v4, or registry-sync a v4 store | data/, data-v3-backup/, prompts-v5-backup/ |
| package_adopt | source_dir, name, confirm=False | Scans a brownfield repo, then records Proposed rows | new package, root pointer |
| export_html | output | Renders the review page with a digest meta tag | review.html, csv/*.csv |
| slate_export | slate, name, replace=False | Interview page quoting store rows | slates/<name>.html, .slate.json, two hand-outs |
| slate_read | name, round | Reads and checks the operator's answers files | none |
| standup_report | action='draft', narrative, start, utc_offset, supersede, confirm, report | Draft, attach narrative, record (operator words), discard, withdraw, regenerate | standup_reports.jsonl, reports/*.html |
| package_verify | name, record=False, expect | Load-dump round-trip of the on-disk store, foreign files, digest | 1 `integrity-verified` row when `record` |
| entity_export | path, tool='entity_query', args | Runs a read tool and writes its whole result with a digest | exports/<path> |

## 7. Extension points

- **custom_attributes.** Every entity table has a JSON text column. Free keys are allowed. Since v6.9 a family can declare fields on its `entity_types` row with an `entity-type` upsert item, on the operator's word (`_write_entity_type`, `tamheed_server.py:955`). The grammar per field is `name`, `required`, `values`, `refs`. Values and refs are checked when a write sets the column. `required` is only reported by the `declared-attributes` advisory. `merge_attributes` patches keys by RFC 7386 (`:1180`). JSON nests 32 levels at most.
- **Registers (REG-/ENT-).** Migration 010. A `register` row declares fields under `custom_attributes.fields`. Each `register-entry` stores values in its own `custom_attributes`. `_register_write_error` (`:2429`) refuses undeclared keys, missing required fields, values outside the set and refs to no row. This lets a project add record types with no code change.
- **New entity family.** Add an append-only migration (table, ID CHECK, `custom_attributes`, `last_referenced`, the `entity_index` trigger pair). Add one `ENTITY_TABLES` entry and one `BASELINE_ENTITY_TYPES` entry. `check.py` lints that all three agree. Guards go in `entity_upsert` by hand (`references/extension.md`). Old packages learn the family through registry-sync.
- **New relation or journal event.** Recreate the table with a wider CHECK in a migration, then add to `RELATION_RULES` or `PE_EVENT_TYPES` (and `_SERVER_ONLY_EVENTS` if server-witnessed).
- **New gate.** A SQL view in a migration plus a `gate_run` entry, or a Python rule in `_readiness_report`.

## 8. Integrity and safety mechanisms

| Mechanism | What it does | Where |
|---|---|---|
| G-INJECT | One regex (ignore previous instructions, "you are now a", `<system>`, and similar) | `_INJECT_RE`, `tamheed_server.py:768` |
| G-INJECT sites | Approved prompt rows and note lessons at `handoff_emit` (`:5313`, `:5325`, `:5450`), legacy prompt conversion (`:1613`), standup facts, narrative and operator words (`:6954`, `:7147`, `:7202`), slate answers (`:7757`), adopt scan (`server/adopt.py:52`), the resume hook (`server/resume_hook.py:155`) | not on the `entity_upsert` write path |
| operator_confirm | JSON `true` only (`_operator_word`, `:819`). Required for lesson Approved/Promoted and any move off them, feedback Confirmed and edits while bound, `local-tool` feedback, header `go_no_go`, family declarations, standup record and withdraw | Python in `entity_upsert` and `standup_report` |
| force | Overrides the phase/slice Implemented readiness guard, including a row born Implemented. Journals a `forced-override` row (`system:transition-guard`) | `:2620`, `:2775-2818`. Note: `force = bool(...)`, so any truthy value counts |
| Waivers | WVR- row names a rule, optionally an entity, a justification, an approver and an expiry. Readiness reports it as `waived`. Expired waivers are listed and ignored | `_readiness_report`. Creation has no operator guard in code |
| Typed journal | 12 event types. 4 are server-only (forced-override, lesson-confirmed, lesson-promoted, integrity-verified). Caller actors may not start with `system:`. Corrections append a row with `corrects` | `_SERVER_ONLY_EVENTS` (`:309`), `_caller_journal_error` (`:401`) |
| Append-only journal | No ON CONFLICT path for progress_entries and audit_verdicts. A duplicate id fails | `entity_upsert` (`:3085`) |
| Immutability triggers | Approved/Implemented ADRs, Approved ACs, Approved/Promoted lessons, recorded standup reports reject content updates | `schema.sql:792`, `:799`, `migrations/003_skills.sql:71`, `migrations/011_standup_reports.sql:74` |
| Auto-advance | An AV Met makes an Approved requirement Implemented when every live AC's latest verdict is Met | `schema.sql:812` |
| Stale-tree guard | Commit refuses when any `data/*.jsonl` changed on disk since open | `store.py:660-673` |
| expect_unchanged | Caller names columns that must equal the stored row, or the item is refused | `entity_upsert` |
| package_verify | Load then dump into a scratch dir, per-file byte equality (`dirty`), foreign files, `memory_matches_disk`, sha256 digest over sorted (file, sha256) pairs. `record=true` journals the digest | `:2011`, `CANONICAL.md` |
| Digests elsewhere | `entity_export` envelope digest, `review.html` digest meta, standup `state_digest` chain | `:2161`, `export_html.py`, `standup.py` |
| Path safety | Package names match `^[a-z0-9][a-z0-9-]{0,63}$`. Exports refuse `data/` and `slates/`. File writes unlink then `O_EXCL` to avoid symlinks | `:62`, `:2161`, `store.py:537` |

Integrity is evidence, not tamper-proofing. `CANONICAL.md` states there is no hash chain, signature or external anchor. Git is the audit trail.

## 9. Multi-package and multi-repo support today

- There is none in the sense Tamheed Agile Factory needs. One server process serves one package root (`--package-dir`, else `CLAUDE_PROJECT_DIR`, else cwd, `tamheed_server.py:7975-7998`).
- One package is open at a time. `_CURRENT` and `_CURRENT_NAME` are module globals (`:59-60`). `package_open` and `package_create` refuse while another package is open.
- Several packages may live under one root as sibling directories. Each has its own `data/`, lock and registry. Nothing reads across packages. IDs are unique only inside a package.
- Isolation is the file system: `PACKAGE_ROOT / name` with a strict name regex, and one lock file per package.
- The package's data lives in the project's git working tree. Branching and merging are git operations. A merge conflict in JSONL is resolved by hand and checked on the next load.
- `_wire_project` writes one pointer per root `CLAUDE.md` (`:1487`). It appends a pointer for a second package only when the root has no Tamheed heading, so a second package in the same root is not wired (inference from the code path).
- There are no users, tenants, auth or remote transport. The operator is implied by the session.

## 10. Weak points (all inference)

1. **Monolith.** `tamheed_server.py` is 8,002 lines and 471 KB. `entity_upsert` is one 864-line function with family-specific guards inline. Adding a family means editing that function.
2. **Global mutable state.** One `_CURRENT` store per process. A multi-tenant server cannot keep this model.
3. **Whole-store reload.** Every open loads all JSONL into a new in-memory DB and re-checks every FK. Every commit hashes every file and re-serializes every table to compare bytes. The cost grows with total rows, not with the change.
4. **Not atomic across files.** Each file is replaced atomically, but a batch touching several tables can land half on disk. Lockless readers (hook, verify, migrate preview) can see a mixed state.
5. **ID allocation.** `_next_id` is MAX+1 per family (`:1388`). Two branches or two writers allocate the same ID. Git merges then collide, and the load fails.
6. **Schema evolution by table recreation.** DROP and re-CREATE works only on an empty in-memory DB. A persistent server-side DB would need real migrations.
7. **Rules split across layers.** Vocabularies are SQL CHECKs. Endpoint rules are Python. Lifecycle guards are Python. Many policies are prompt text only (waiver authorship, risk discharge "on the operator's word", decision and ADR approval, gate outcomes, Warn gates). Code enforces less than the docs imply.
8. **Weak operator proof.** `operator_confirm: true` is a boolean that any agent can send. Nothing proves a human said it. `force` accepts any truthy value.
9. **One-way auto-advance.** The trigger moves a requirement to Implemented on Met, but nothing moves it back on a later Not-met.
10. **Thin injection screen.** G-INJECT is one regex of five phrases, applied at emission and display, not at write.
11. **Rich lifecycle vocabulary.** 40 families, 8+ status vocabularies, a separate verdict axis, a disposition axis and `risk_state`. Agents must learn many words, and the error messages are long.
12. **Concurrency.** The lock fails fast and never waits. Two agents on one package cannot work at the same time. Liveness detection is platform-specific (ctypes on macOS and Windows, /proc on Linux).
13. **Date logic on the wall clock.** Overdue, expiry and validation rules compare text dates with `today`, so readiness can change with no data change.

## Capabilities

| ID | Capability | What it does | Where | Enforced by | Evidence |
|---|---|---|---|---|---|
| CAP-S-01 | Text-canonical store | One JSONL file per table, deterministic bytes | plugins/tamheed/db/store.py:525 | tool code | observed |
| CAP-S-02 | In-memory SQLite runtime | Rebuilds the DB from JSONL on open | plugins/tamheed/db/store.py:441 | tool code | observed |
| CAP-S-03 | Load-time integrity | FK, CHECK, unknown-key and JSON errors fail with file:line | plugins/tamheed/db/store.py:475 | schema | observed |
| CAP-S-04 | Atomic per-file flush | Changed tables only, temp file plus replace, 5 retries | plugins/tamheed/db/store.py:550 | tool code | observed |
| CAP-S-05 | Stale-tree guard | Refuses commit when disk changed since open | plugins/tamheed/db/store.py:660 | tool code | observed |
| CAP-S-06 | Single-writer lock | O_EXCL lock file with holder identity | plugins/tamheed/db/store.py:643 | tool code | observed |
| CAP-S-07 | Lock holder observation | alive, not-running, reused, unobservable | plugins/tamheed/db/store.py:294 | tool code | observed |
| CAP-S-08 | Append-only migrations | NNN_*.sql applied in order, user_version stamped | plugins/tamheed/db/store.py:416 | tool code | observed |
| CAP-S-09 | Disk-form version gate | Refuses non-4.x or behind-column stores | plugins/tamheed/server/tamheed_server.py:1890 | tool code | observed |
| CAP-S-10 | Entity registry | entity_types rows with prefix and generation class | plugins/tamheed/server/tamheed_server.py:249 | schema | observed |
| CAP-S-11 | Derived entity index | Trigger-maintained global ID index, FK target | plugins/tamheed/db/schema.sql:73 | schema | observed |
| CAP-S-12 | Typed ID formats | GLOB CHECK per family prefix | plugins/tamheed/db/schema.sql:106 | schema | observed |
| CAP-S-13 | Mandatory provenance | Requirements need source_kind and source_span | plugins/tamheed/db/schema.sql:94 | schema | observed |
| CAP-S-14 | Typed trace edges | 16 relations, PK (from, to, relation) | plugins/tamheed/db/migrations/006_carries.sql:19 | schema | observed |
| CAP-S-15 | Relation endpoint rules | Refuse mistyped edges at write | plugins/tamheed/server/tamheed_server.py:217 | tool code | observed |
| CAP-S-16 | G-REL sweep | Blocking gate over stored edges | plugins/tamheed/server/tamheed_server.py:194 | tool code | observed |
| CAP-S-17 | Edge retire | Removes one triple and journals a correction | plugins/tamheed/server/tamheed_server.py:2677 | tool code | observed |
| CAP-S-18 | Coverage gates as views | G-TRACE, G-SET, G-PROGRESS | plugins/tamheed/db/schema.sql:851 | schema | observed |
| CAP-S-19 | gate_run | 8 mechanical gates plus audit split | plugins/tamheed/server/tamheed_server.py:3725 | tool code | observed |
| CAP-S-20 | Placeholder and marker scan | G-COMPLETE over live text | plugins/tamheed/server/tamheed_server.py:3799 | tool code | observed |
| CAP-S-21 | Readiness engine | 36 rules at package, phase, slice scope | plugins/tamheed/server/tamheed_server.py:3895 | tool code | observed |
| CAP-S-22 | Indeterminate reading | Empty family never passes unless omission recorded | plugins/tamheed/server/tamheed_server.py:3936 | tool code | observed |
| CAP-S-23 | Waivers | Rule-scoped or entity-scoped, expiring | plugins/tamheed/server/tamheed_server.py:3911 | tool code | observed |
| CAP-S-24 | Waiver authorship by operator | Only the operator authors a waiver. No code guard on WVR- writes | plugins/tamheed/server/tamheed_server.py:3885 | skill/prompt text | observed |
| CAP-S-25 | Implemented transition guard | Phase or slice Implemented needs passing blocking rules or force | plugins/tamheed/server/tamheed_server.py:2775 | tool code | observed |
| CAP-S-26 | Requirement auto-advance | Latest-Met on all ACs advances Approved to Implemented | plugins/tamheed/db/schema.sql:812 | schema | observed |
| CAP-S-27 | Approval immutability | ADRs, ACs, lessons, standup reports frozen after approval | plugins/tamheed/db/schema.sql:792 | schema | observed |
| CAP-S-28 | Typed journal | 12 event types, corrects pointer | plugins/tamheed/db/migrations/007_handoff.sql:26 | schema | observed |
| CAP-S-29 | Server-only events and system actors | Callers cannot forge engine rows | plugins/tamheed/server/tamheed_server.py:401 | tool code | observed |
| CAP-S-30 | Append-only journal writes | No upsert path for PE- and AV- | plugins/tamheed/server/tamheed_server.py:3085 | tool code | observed |
| CAP-S-31 | Operator word | JSON true only, guards lessons, feedback, header, declarations | plugins/tamheed/server/tamheed_server.py:819 | tool code | observed |
| CAP-S-32 | Risk discharge on operator word | discharged_by set only on the operator's word | plugins/tamheed/references/traceability.md:38 | skill/prompt text | observed |
| CAP-S-33 | Batch all-or-nothing | Savepoint per batch, rollback on any refusal or exception | plugins/tamheed/server/tamheed_server.py:2490 | tool code | observed |
| CAP-S-34 | Create-only writes | `create: true` refuses an existing key | plugins/tamheed/server/tamheed_server.py:1298 | tool code | observed |
| CAP-S-35 | Substitute and merge writes | Change one token or JSON keys without resending the row | plugins/tamheed/server/tamheed_server.py:1065 | tool code | observed |
| CAP-S-36 | expect_unchanged | Refuses drift on named columns | plugins/tamheed/server/tamheed_server.py:2508 | tool code | observed |
| CAP-S-37 | Family field declarations | Declared custom_attributes fields checked at write | plugins/tamheed/server/tamheed_server.py:955 | tool code | observed |
| CAP-S-38 | Project registers | REG- declares fields, ENT- values checked | plugins/tamheed/server/tamheed_server.py:2429 | tool code | observed |
| CAP-S-39 | Keyset paging and search | total, after_id, ids, search, context census | plugins/tamheed/server/tamheed_server.py:3374 | tool code | observed |
| CAP-S-40 | Trace query | Edges plus FK column links | plugins/tamheed/server/tamheed_server.py:3614 | tool code | observed |
| CAP-S-41 | Work binding | Commit ref stamps last_referenced, journals system:work-bind | plugins/tamheed/server/tamheed_server.py:4734 | tool code | observed |
| CAP-S-42 | Resume block | Latest handoff, open items, lock holder at open and session start | plugins/tamheed/server/tamheed_server.py:1796 | tool code | observed |
| CAP-S-43 | SessionStart resume hook | Prints the resume block, lockless, screened | plugins/tamheed/server/resume_hook.py:155 | hook | observed |
| CAP-S-44 | G-INJECT screen | Regex refuses instruction-shaped text at emission | plugins/tamheed/server/tamheed_server.py:768 | tool code | observed |
| CAP-S-45 | Handoff wiring | Note span and stock README, needs Approved kickoff | plugins/tamheed/server/tamheed_server.py:5380 | tool code | observed |
| CAP-S-46 | package_verify | Round-trip, dirty and foreign files, digest, optional journal | plugins/tamheed/server/tamheed_server.py:2011 | tool code | observed |
| CAP-S-47 | Sanctioned export | Digest-stamped read results for scripts | plugins/tamheed/server/tamheed_server.py:2161 | tool code | observed |
| CAP-S-48 | Static review page | Deterministic HTML plus CSVs with digest | plugins/tamheed/server/tamheed_server.py:6649 | tool code | observed |
| CAP-S-49 | Staged migration | Preview then confirm, backups, registry-sync | plugins/tamheed/server/tamheed_server.py:6084 | tool code | observed |
| CAP-S-50 | Brownfield adoption | Scan then record Proposed rows | plugins/tamheed/server/tamheed_server.py:6598 | tool code | observed |
| CAP-S-51 | Standup reports | Windowed delta records with checkpoint replay | plugins/tamheed/db/migrations/011_standup_reports.sql:28 | schema | observed |
| CAP-S-52 | Interview slates | Operator page quoting rows, answers read back | plugins/tamheed/server/tamheed_server.py:7598 | tool code | observed |
| CAP-S-53 | Judgment and Warn gates | G-CONFLICT, G-EXEC, G-OQ and 6 Warn gates | plugins/tamheed/references/quality-gates.md:30 | doc only | observed |
| CAP-S-54 | Tool contract self-test | Registration and description cap check | plugins/tamheed/server/tamheed_server.py:7911 | tool code | observed |
| CAP-S-55 | Package name and path safety | Kebab-case names, symlink-safe writes | plugins/tamheed/server/tamheed_server.py:62 | tool code | observed |

## Open questions for the Tamheed Agile Factory team

1. Which store replaces JSONL in git? A server-side DB (SQLite per tenant, Postgres) changes the round-trip, the lock and the migration model. Do we keep a text export for review and diff?
2. If Azure DevOps work items are the source of truth, which Tamheed families map to work item types (requirement, slice, wbs-item, AC, defect, risk), and which stay local (journal, verdicts, lessons, registers)?
3. Do we keep `trace_edges` with Python endpoint rules, or map relations to ADO link types? ADO link types are fewer than 16.
4. Which of the 36 readiness rules and 8 gates are core for v1? Many advisories exist to fix single field reports.
5. How does a multi-tenant server prove an operator's word? A boolean from the agent is not enough. Do we need an authenticated approval channel?
6. How do we allocate IDs across concurrent writers and tenants? ADO assigns numeric IDs. Do the typed prefixes survive as a display layer?
7. Does Tamheed Agile Factory need the single-writer lock at all, or row-level optimistic concurrency (ADO revisions)?
8. Which guards now in prompt text should become code (waiver authorship, risk discharge, decision approval, gate outcomes)?
9. Do we keep G-INJECT as a regex, or screen at write time with a stronger classifier?
10. Do custom_attributes declarations and registers map to ADO custom fields and process templates, or stay in our own store?
11. Do we keep the immutability-by-supersession model for approved rows, given ADO allows edits with history?
