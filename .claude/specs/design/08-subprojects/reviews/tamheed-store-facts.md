# Facts about the original tamheed store and its names, from the tamheed agent (query only)

Recorded 2026-12-04 for step 3. Read-only review output, kept as evidence. Machine paths are removed.

# Facts about the original tamheed store, from the tamheed agent (query only, 2026-12-04). Paths are in the tamheed repo.

## Answers 1-2 and start of 3
    only as missing columns (_columns_behind).
    2. Families (prefix · file · key fields). Sources: ENTITY_TABLES and BASELINE_ENTITY_TYPES in tamheed_server.py,
    db/schema.sql, db/migrations/. Most families also carry lifecycle_status, custom_attributes, disposition and
    source_kind/source_span.
  - FR-/NFR- · requirements · kind, statement, rationale, priority, verification_method, mvp, introduced_in, retired_in
  - CON- constraints · INV- invariants (enforcement) · ASM- assumptions (risk_if_wrong) · DEP- dependencies (owner)
  - OQ- · open_questions · question, owner, due_by, resolution, resolved_by
  - DEC- · decisions · decision, rationale, promoted_to | ADR- · adrs · context, decision, consequences, confirmation,
    superseded_by
  - RISK- · risks · probability, impact, response_strategy, mitigation, risk_state, discharged_by
  - HYP- hypotheses · EXP- experiments · POC- pocs (method, verdict, results) · TEST- tests (kind, verdict) · KPI- kpis ·
    STK- stakeholders
  - PH- · phases · objective, exit_criteria | MS- · milestones · phase_id, due | SL- · slices · phase_id, objective
  - WBS- · wbs_items · parent_id, phase_id, slice_id, effort
  - AC- · acceptance_criteria · statement, requirement_id, slice_id, superseded_by, introduced_in, retired_in
  - AV- · audit_verdicts · ac_id, verdict, evidence, verified_by, verification_method, against_commit, recorded_at
  - PE- · progress_entries · event_type, entry, subject_id, actor, corrects, phase_id, slice_id, occurred_at
  - DEF- · defects · severity, found_in, fixed_by | DW- · deferred_work · severity, activation_trigger, invariant_at_stake
  - GATE- · execution_gates · gate_kind, definition, applies_to, outcome | EP- · execution_plans · slice_id, plan
  - CONV- conventions · SC- scope_changes (decision_ref, iteration) · WVR- waivers (rule, applies_to, approver, expires)
  - DOC- narrative_documents · SEC- document_sections (document_id) · DIA- diagrams · GT- glossary_terms
  - LL- lessons (kind, confirmed_by, promoted_to, superseded_by) · SKL- skills (name, level, target_path, upstreamed_to)
  - FB- feedback (kind, plugin_version, resolved_in) · PRT- prompts (kind, phase_id, plugin_skill)
  - REG- registers · ENT- register_entries (register_id) · RPT- standup_reports (base_report, supersedes, colour)
  - Tables without a prefix: packages, entity_types, omissions, trace_edges. entity_index is derived and never written to
    disk.
    3. States, start (CHECKs in schema.sql and the migrations)
  - Shared lifecycle: Draft, Proposed, Approved, Rejected, Deferred, Implemented, Superseded, Obsolete. Review is on slices
    and wbs_items only and means claimed done, not verified.
  - Not settled: Draft, Proposed, Approved, Deferred, Review. There is no In-progress state, so Approved means planned or
    in progress. Settled: Implemented, Rejected, Superseded, Obsolete.
  Model: Opus 5.5 | Thinking: high | Ctx: 175.9k | Ctx Used: 18.0% | ↻ 1 | ⎇ round/6.9.0 | [PONYTAIL]

## Answers 3 (rest), 4, 5
  - decisions: no Draft; Proposed is not settled.
  - defects: Open and In-progress are not settled; Fixed, Won't-fix and Duplicate are settled.
  - deferred_work: Open, Activated and Scheduled are not settled; Done and Won't-do are settled.
  - risks.risk_state: open, mitigated, materialized, retired, accepted. open and materialized are not settled.
  - audit_verdicts: Met, Partial, Not-met, Pending. The latest verdict per AC counts. tests.verdict: Pass, Fail, Pending.
  - scope_changes: Proposed and Approved are not settled; Merged is settled.
  - lessons: Proposed is not settled; Approved, Promoted, Rejected, Superseded and Obsolete are settled. skills: Approved,
    Superseded, Obsolete.
  - feedback: Proposed, Confirmed and Reported are not settled; Resolved and Rejected are settled. standup_reports: Draft
    is not settled; Approved and Superseded are settled.
  - gates.outcome: Go, Hold, Redirect, Kill. NULL means undecided.
  - No lifecycle: waivers, milestones, conventions, diagrams and glossary_terms.
  4. Relations and events
  - Typed links: trace_edges(from_id, to_id, relation), 16 kinds:
    - derives_from, mitigates, verifies, supersedes, blocked_by, implements, satisfies, tests, discharges;
    - scope_adds, scope_modifies, scope_removes, relates_to;
    - learned_from (migration 002), amends (004), carries (006).
  - Endpoint rules: RELATION_RULES in tamheed_server.py sets the allowed families at each end; supersedes must join two
    rows of the same family.
  - Reference columns:
    - phase_id, slice_id, parent_id, requirement_id, ac_id, document_id, register_id;
    - subject_id, corrects, found_in, fixed_by, invariant_at_stake, applies_to, decision_ref;
    - promoted_to, superseded_by, discharged_by, resolved_by, base_report, supersedes, disposition_reason_ref.
  - Journal event types (PE_EVENT_TYPES; migrations/007_handoff.sql): work-done, verdict-recorded, transition,
    forced-override, gate-decision, escalation, correction, note, lesson-confirmed, lesson-promoted, integrity-verified,
    handoff.
  5. Defect release field: none. A defects row (schema.sql) has only severity, lifecycle_status, found_in (a slice, phase
  or AC id) and fixed_by, with no version, release or tag.
  Model: Opus 5.5 | Thinking: high | Ctx: 172.8k | Ctx Used: 17.0% | ↻ 1 | ⎇ round/6.9.0 | [PONYTAIL]

## Answers 6-8
  slice, phase or AC id) and fixed_by (schema.sql). Nothing names a release, a deployed version or a production tag.
  6. Does tamheed record releases? Not found for the consumer project's own releases. The nearest fields are:
  - packages.package_version: the store format version, not a product release;
  - packages.go_no_go: free text;
  - audit_verdicts.against_commit: a commit sha, not a tag;
  - feedback.plugin_version and feedback.resolved_in: tamheed's own release numbers (migrations/005_feedback.sql).
  7. Fixtures an importer could use
  - Best candidate: generated-samples/support-triage-agent-v2/data/*.jsonl. It is the curated demo store at package_version
    4.0.0 and the golden that check.py's canonical round-trip reads (CANONICAL.md).
  - Specialised fixtures:
    - tests/standup_golden/, tests/standup_legacy/ and tests/slate_compat_680/;
    - tests/test_migrate_v3to4.py, which builds v3 stores;
    - evals/sample-results/.
  - lab/ holds brief.md, scenario.md and seed/ code. I found no committed store in it; its package is produced by an agent
    run (lab/README.md).
  8. Branches and worktrees
  - Yes, the data can differ. <package>/data/*.jsonl is ordinary git-tracked text, so every branch and every worktree has
    its own copy.
  - tamheed does not handle it. The single-writer lock is per checkout (data/.lock, CANONICAL.md), so two worktrees can
    each open and write their own copy. Git merges these files row by row, as text.
  - Ids may collide (inferred, not tested): two branches can mint the same next id, because nothing reserves ids across
    branches.
  - The only defence is guidance for the agent: check git status before any branch operation and commit package writes on
    the branch that tracks the package (plugins/tamheed/skills/package-writes/SKILL.md §4).
  Model: Opus 5.5 | Thinking: high | Ctx: 166.0k | Ctx Used: 17.0% | ↻ 1 | ⎇ round/6.9.0 | [PONYTAIL]

## Names that tamheed registers (for collision checks)

- Plugin and marketplace: both are named tamheed (.claude-plugin/marketplace.json, plugins/tamheed/.claude-plugin/plugin.json). A
    consumer repo records them in .claude/settings.json as extraKnownMarketplaces.tamheed and enabledPlugins."tamheed@tamheed". Since
    6.3 the install is per repo (--scope project), so nothing is installed at user level.
  - MCP server: one server, named tamheed (plugins/tamheed/.mcp.json; FastMCP("tamheed") in
    plugins/tamheed/server/tamheed_server.py). Claude Code prefixes its tools with mcp__plugin_tamheed_tamheed__.
  - MCP tools: server_info, package_create, package_open, package_unlock, package_close, package_migrate, package_adopt,
    package_verify, entity_upsert, entity_query, entity_export, trace_query, gate_run, readiness_check, progress_update,
    audit_record, work_bind, handoff_emit, export_html, slate_export, slate_read, standup_report. Source: the TOOLS dict in
    tamheed_server.py.
  - Skills and slash commands: there is no commands/ folder. The skills are invoked as /tamheed:<skill>
    (plugins/tamheed/skills/*/SKILL.md):
    - tamheed, standup, ci-evidence, defect-triage, drift-register, generate-report, integrity-check
    - loop-guard, loop-iteration, measurement-evidence, operator-interview, orient-resume, package-onboarding, package-writes
    - phase-close, plain-english, progress-sync, reading-the-record, register-liveness, release-close-out, replan-deferred
    - session-handoff, skill-promote, slice-kickoff, slice-review, ste-rewrite, test-evidence, written-claims
  - Hooks: one SessionStart hook (matcher startup|resume|clear|compact|fork) that runs server/resume_hook.py. Its status message
    starts with tamheed:. Source: plugins/tamheed/hooks/hooks.json.
  - Environment variables: tamheed reads only TAMHEED_HOOK_LOG, an opt-in hook trace (server/resume_hook.py). It also reads Claude
    Code's own CLAUDE_PROJECT_DIR and CLAUDE_PLUGIN_ROOT. The prefix to avoid is TAMHEED_.
  - Package folder: <repo>/<package-name>/, where the operator picks a kebab-case name (_NAME_RE in tamheed_server.py). There is no
    fixed name, so a collision depends on the name chosen. Inside it:
    - data/*.jsonl, data/.lock, *.jsonl.writing, *.jsonl.unflushed
    - data-v3-backup/, exports/, csv/, review.html, README.md, CLAUDE.md
    - Source: plugins/tamheed/db/CANONICAL.md.
  - Files written at the repo root: the root CLAUDE.md gets a ## Tamheed progress tracking heading plus @<package>/CLAUDE.md; this
    happens in package_create, package_open and package_adopt (_NOTE_HEADING, about line 1459 of tamheed_server.py).
  - HTML markers: pages tamheed exports carry <meta name="tamheed-digest"> and <meta name="tamheed-version"> (tamheed_server.py).
  - CLI or binary: not found. Tamheed installs no CLI. Both the server and the hook run through uv run, so uv must be on the machine
    (plugins/tamheed/.mcp.json, hooks/hooks.json).
  - Names to avoid:
    - the tamheed plugin, marketplace and server names
    - the mcp__plugin_tamheed_ and /tamheed: prefixes
    - the TAMHEED_ environment prefix
    - the ## Tamheed progress tracking heading
    - any folder name you share with an existing package
      
## How tamheed finds its CLAUDE.md note (for coexistence)

- tamheed matches the exact substring "## Tamheed progress tracking" anywhere in the root CLAUDE.md (`plugins/tamheed/server/tamheed_server.py`, `_NOTE_HEADING`). It does not match a "## Tamheed" prefix.
- It edits only the first `<!-- tamheed:note vN --> … <!-- /tamheed:note -->` span (`_NOTE_BLOCK_RE`). The session hook finds the note by the same markers (`server/resume_hook.py`).
- A heading "## Tamheed Agile Factory" is safe: tamheed never takes it for its note. If tamheed finds no note, it appends its own section beside ours.
- Rule for the connector (SP3) and the importer (SP5): never write the text "## Tamheed progress tracking" and never write `tamheed:note` markers.
