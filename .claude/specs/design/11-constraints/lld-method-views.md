# Views on the LLD method (D-244)

Recorded 2026-12-05. Read-only answers, kept as evidence. Codex and OpenCode answered blind, with no draft. The tamheed agent answered from the field records of the original tamheed. Nothing here is a decision.

## Codex

1. Minimum LLD artifacts
One module map names each module’s files, owner, entry points, dependencies, pinned framework and runtime, and how to start it on one machine.
One SQL migration set defines every table, column, type, default, constraint and index. Name the writer, transaction boundary and recovery rule for each write operation.
One interface catalog lists every endpoint, tool, hook and event with typed inputs, outputs, errors, caller permissions, timeouts, retry and duplicate handling. Producers and consumers reference the same shape.
One behavior contract per module references the existing process definition and specifies ordered effects, failure and restart outcomes, plus independent acceptance examples.
One screen-and-settings inventory maps each user action and every setting to its control, default, validation, Keycloak permission, backing operation and visible failure state.
2. Check before product code exists
Mechanically match every ruled requirement and registered flow to an owner, interface and acceptance case. Validate SQL against an empty database and an upgrade fixture, and validate example messages against their schemas.
Blind-test the intended cheap model with only the packet a builder will receive. Have it trace writes, calls and visible results for success, denial, duplicate delivery and restart. Score against independently written, withheld answers. Any question, invented rule or wrong outcome reopens
the packet. This tests sufficiency on paper. The skeleton later tests execution.
3. Spike-dependent choices
S1/S2 — Draft approval and handoff contracts now. Wait on ADK resume and session storage. Fallbacks are journal reconstruction for S1 and a D-25 store for S2.
S3/S4 — Draft per-host capability handling. Wait on pinned-host results before promising hard blocking or chat approval. Fall back independently to soft enforcement or web-only approval.
S5/S6 — Draft field-based issue detection and canonical LF exports. S5 decides whether labels also help. S6 settles Windows path and line-ending handling. Keep the integrated Windows round-trip check for M3.
S7/S8 — Wait on A2A SDK conformance. Failure needs an operator ruling on an own A2A layer or a changed requirement. Draft both MCP revisions on one endpoint, adding a thin adapter only if S8 requires it.
S9 — Wait before fixing trusted-run topology. Use the VM fallback only under D-227’s condition and only if it passes the same isolation tests. Otherwise record trusted runs as unavailable.
S10/S11 — Wait on clean installs before fixing brew/choco runtime packaging. Docker-only needs a ruling. Draft SQLite contracts now, pin a private SQLite build if S11 fails, and refer any store change to the operator.
S12/S13 — Draft evidence shapes now. S12 selects trusted image build or operator-attested pipeline build. S13 selects disposable-VM placement or the product-repo-only sandbox fallback with Docker stages marked pipeline evidence. A second machine cannot be required.
S14 — Draft both claim signatures. Select per host after probing headers. Fallback uses the brief’s session ID and rejects it unless it belongs to an open session for that token.
4. Order across the six sub-projects
Resolve D-242 conflicts first. Draft SP1’s store, process and interfaces with SP6’s runtime and recovery envelope. Start M0 probes alongside this work so their results can change both designs.
Draft SP2 agents, SP3 connectors and SP4 control plane against those contracts in parallel. Close SP5 migration and feedback with SP1 and SP3, then finish SP6 packaging and release receipts across all six. Resolve every provisional choice before the D-243 review page.
5. Exclude from the LLD
Omit speculative services, adapters for unselected alternatives, duplicated hand-written schemas, and line-by-line pseudocode where observable behavior is already determined. Keep one source for each rule and render the review page from it.
6. Three likeliest failures
A stale pre-D-242 rule survives in one packet, so a module silently requires a second machine or grants permissions outside Keycloak.
Two modules agree on message fields but disagree on who commits first, so a lost acknowledgment repeats a paid call or a release action.
Examples generated from the same erroneous rule all pass, so the cheap model faithfully implements a false approval or gate pass.

## OpenCode

1.1) Minimum LLD artifacts: system.yaml: pinned toolchain, frameworks and dependencies; exact module tree, ownership, allowed imports, build/test commands, config defaults and secret references.
1.2) schema.sql plus migrations: executable catalog/project DDL: every table, column, type, null/default/check/FK, index, view, trigger and seed; schema versions; journal-event JSON Schemas.
1.3) api/: OpenAPI plus MCP/A2A/hook/CLI schemas: every operation, role/tenant scope, request/response/error, status, idempotency, concurrency, pagination and version; generated permission matrix.
1.4) modules/<id>.yaml: exact files, exported types/function signatures, calls, state machines, canonical rule links, transaction/lock/retry/side-effect boundaries; pseudocode only for non-trivial logic; no “builder decides”.
1.5) ui.yaml: routes, components/forms, validation, role visibility, API bindings, EN/AR, RTL/dark-mode/accessibility and loading/empty/error states; every setting has a UI.
1.6) vectors/ plus generated trace.yaml: independent initial-state/input → expected DB/journal/messages/error; link decisions/FL/H5/T/spikes to modules/APIs/tests; emit minimal per-module packets.
2.1) Pre-code checks: execute DDL on every target SQLite; validate/lint all schemas and references; regenerate PM/E.4/F.2 matrices; fail on drift, orphans, missing coverage or non-provisional TBDs.
2.2) Give fresh cheap-model sessions only one module packet; require exact file/function/scenario answers. Any clarifying question, new identifier or invented rule is an LLD defect.
2.3) In a disposable harness, have the cheap model build representative hard modules; run separately authored golden, negative, crash and restore vectors; compare contracted state and side effects, not its own tests.
2.4) Mutation-test the check: seeded omissions and contradictions must fail validation or vectors. Include claims/gates, approvals, purge/restore and migration, not only CRUD.
3.1) Spike-dependent LLD: S1/S2: SP2 ADK wait/resume and session-store adapter/DDL stay provisional; approval/domain schema stays final; fallback journal rebuild/own D-25 store; adapter freeze waits.
3.2) S3/S4/S14: SP3 OpenCode blocking, chat-capture and MCP-header adapters stay provisional; fallback soft enforcement, web-only approval, brief-supplied session id; host-neutral core need not wait.
3.3) S5/S6: SP5 label matcher and SP3 Windows path/worktree adapter stay provisional; fallback form-field matching and connector path/EOL rules plus Windows runner.
3.4) S7/S8: S7 A2A SDK/binding choice waits; bridge-only fallback needs the operator because of D-37. S8 MCP revision adapter is provisional with thin-adapter fallback.
3.5) S9/S12/S13: SP6 sandbox/Compose, image-builder and runner-VM contracts stay provisional, with both H.4 branches and selection rule fully written; outcomes precede final trusted-run/provenance/placement freeze.
3.6) S10/S11: S10 bundled-Python package layout waits; Docker-only fallback changes D-154 and needs the operator. S11 runtime/backup adapter is provisional with pinned own SQLite; logical DDL can finish.
4.1) Order: design shared conventions plus SP1 logical schema/process/API first; run H.4 probes before dependent freezes; start SP6 runtime/isolation constraints against the SP1 draft.
4.2) Then SP2 ∥ SP3, then SP4 ∥ SP5, then finish SP6 packaging/release; validate one cross-project contract set before D-243. This does not alter D-99/H.6 build order.
5.1) Exclude: method bodies, generated CRUD/UI boilerplate, private-helper trivia and pixel-perfect markup; leave local choices only where observable contracts and vectors fully constrain them.
5.2) Exclude copied PM/PD/decision prose, duplicate matrices and second sources of truth; cite/generate from canonical definitions; no speculative endpoints, states, roles or settings.
5.3) Exclude new services, DBs, brokers, Kubernetes, plugin frameworks, generic engines, multi-backend layers or configurability without a ruling; modular monolith and fixed constants stay default.
6.1) Likely failures: contract sprawl/drift: artifacts exceed cheap-model context or disagree, retrieval misses a rule and the model hallucinates; single-source generation and packet budgets are the guard.
6.2) Exhaustive syntax but missing semantics: schemas/endpoints exist while tenancy, transactions, idempotency, retries and failure oracles stay ambiguous; cold scenarios and independent failure vectors must block this.
6.3) Spike churn/premature freeze: ADK, host, runtime or sandbox results rewrite dependent contracts; keep ports/fallbacks, probe early, version changes and re-run trace/vectors.

## The tamheed agent

Read only, nothing changed. One caveat first: every builder run on record used Opus 5.5
(plans/evidence/loop-rehearsal-2026-11-17.md §1). There is no evidence on cheaper builder models.
(1) Detail builders needed to get it right the first time
- Seed code that already matched the package, with green tests, so the agent started from a true baseline (rehearsal §1,
  setup_248.py).
- Acceptance criteria that each name a verification method, with a skill mapped to that method (tamheed_server.py:4673).
  The agent then wrote its own test and a Met verdict (F8).
- An explicit scope boundary: a split needs a scope change. With it the agent refused half-builds and filed defects for
  crashes outside its item (F7).
- For a started slice, the resume point at its latest handoff. Without it the agent did not know where to resume (Field project B
  FB-044, plans/256-field-round-6.9.0.md:47).
  (2) Most frequent failures from a missing or ambiguous detail
- An ambiguous pick rule: "the first open wbs-item" did not say whether Review counts as open (F1).
- Rules left as free text: stop reasons were invented, two of the three not named by the skill, and no step said what to
  do with a blocked item (F2).
- A missing step:
  - the commit at a stop was left out, so three of three stop passes left uncommitted writes (F3);
  - "a new criterion starts with a Pending verdict" was left out, so the gate failed (F4).
- Guessed tool parameter names before loading the schemas, and partial rows sent to the store (F6).
- New rows under an existing id overwrote the old row silently (Field project A FB-034). Refusals did not name the allowed columns
  (Field project A FB-035). Both are at plans/256-field-round-6.9.0.md:18-20.
- An agent set its own defect severity, and an open-ended waiver then hid those defects (F5).
  (3) Shapes that worked best
- No evidence for cheaper models.
- For Opus: closed vocabularies enforced by the schema (CHECK sets, RELATION_RULES), refusals that name the fix, and
  acceptance criteria with a verification method. The F2 and F1 fixes proposed in the rehearsal file are the same
  pattern: closed lists.
  (4) Detail that was too much or went stale
- Handoff lines carried word for word through eight handoffs after they were answered (Field project A FB-027,
  plans/165-169-batch-fb026-fb027.md:23). This is now the handoff-repeated advisory (tamheed_server.py:4419).
- A resumed session kept the old tool descriptions, so text the agent reads at start goes stale (Field project A FB-026, same file,
  :20).
- The review page's version history made up nearly all of the field's secret-scan time, and the field now skips it
  (DEF-224 / ADR-0052, cited at :26).
