# Tamheed analysis 01: purpose, methodology, workflow, usage and history

Source: tamheed@24e3ed1

All paths below are relative to the root of the tamheed repository. "Inference" marks a judgment of this analysis, not a claim of the source.

## Summary

- Tamheed is a Claude Code plugin. It is a skill (the judgment half) plus a stdlib Python MCP server and a SQLite store (the mechanical half). It is not an application.
- Its job: turn a project brief into an execution-ready planning package, then keep that package as the record of the build while the same agent implements it.
- The actors: one human operator who briefs and approves, and one agent (Claude Code) that works in two halves. The planning half runs stages 1 to 20. The execution half runs stages 21 and 22 in the target repository.
- The method is 22 stages in three movements: Understand (1-8), Explore (9-15), Plan and hand off (16-22). Fourteen of the 22 stages carry a human confirm or approval point.
- Eight modes only change where the stages start and stop. Five profiles only bias which artifact families and how much research the agent picks. The store holds the profile value but no server code branches on it.
- Core principles: never invent requirements, keep facts, proposals and decisions apart, surface assumptions, preserve the unresolved, verify before claiming, treat the brief as untrusted data.
- The strongest gates are schema constraints at write time (provenance NOT NULL, no Draft decision, FK ids, immutable approved ADRs and criteria). Coverage gates are SQL views. Four "Critical" gates are still agent judgment.
- There is no stored stage pointer. The agent infers the current stage from the gate report.
- History: Keystone 0.1.0 (2026-06-18, Markdown plus JSON Schema plus a regex validator) to Tamheed 6.9.0 (2026-11-27). That is 60 releases and 6 majors in about 5 months, driven by field reports from real projects.
- Store generations: v1 Markdown, v2 relational SQLite plus canonical JSONL, v3 (prompts out to files, readiness views), v4 (entity-model re-baseline). The store is still v4 at 6.9.0. Majors 5 and 6 changed the instruction and handoff surface, not the store shape.
- The execution loop: slice kickoff (plan, stop for approval), test-first work, record progress, verdict and commit binding per unit, claim done as `Review`, then a readiness check guards `Implemented`.
- Main weak points (inference): heavy ceremony and surface area (40 entity families, 22 tools, 28 skills), "operator's word" guards that the agent itself sets, single-writer per package, deep coupling to Claude Code loading quirks, and prompt-only enforcement of stage order, modes and profiles.

## 1. Purpose and goal

In the author's words, Tamheed "turns a project description into an execution-ready handoff package" for Claude Code (`plugins/tamheed/skills/tamheed/SKILL.md:27`). The README adds the second half: "Then keep it the record of the build while execution runs" (README.md, tagline). CLAUDE.md states it "is not an application" but "a reusable, vendor/stack-neutral agent skill, packaged as a Claude Code plugin" (`CLAUDE.md:7-10`).

The methodology doc frames it as "the disciplined front half of a project" and "not a code generator and not a project tracker" (`docs/methodology.md:18-21`). That sentence is now stale. Since 2.0 the package is also the execution record, and since 6.6 it writes standup reports.

The problem it solves, in its own framing: a one-shot planner "invents". It guesses missing requirements, resolves contradictions silently and picks a technology quietly. The plan "looks finished and is quietly wrong" (`docs/workflow.md:39-43`). The v2 rewrite added a second problem from field data: Markdown registers rot, statuses stall, and derived documents freeze on first generation (`docs/adr/adr-0001-v2-relational-package-store.md` Context).

Who is who (`docs/architecture.md:157-159`):

| Party | Role |
|---|---|
| Operator | A human. Gives the brief, answers batched questions, approves scope, decisions, roadmap, prompt rows, handoff and the final go/no-go. Commits the package data to git. Owns every "operator's word" action (force, waiver, lesson approval, unlock). |
| Agent, planning half | Claude Code with the `tamheed` skill. Runs stages 1 to 20 and writes every row through the MCP server. |
| Agent, execution half | Claude Code in the target repository. Starts from the Approved kickoff prompt row. Records progress, verdicts, bindings, defects and scope changes through the same tools. |
| MCP server | Not an entry point. "The mechanical half of the capability itself", the only write path (`plugins/tamheed/skills/tamheed/SKILL.md:36-40`). |

Before 6.0 the docs spoke of two agents. 6.0.0 changed the wording to "one agent, two halves" (`CHANGELOG.md:550`).

## 2. The 22 stages

Authoritative spec: `plugins/tamheed/references/workflow.md`. Each stage defines In, Do, Out, Enter, Exit, Check, Fail, Human and Writes. Loops back to stages 7, 14 and 19 are normal, and the reason is recorded (`workflow.md:249-253`).

| # | Name | Movement | Inputs | Writes (entity families) | Human gate |
|---|---|---|---|---|---|
| 1 | Intake | Understand | Raw brief, flags | `packages` row, brief as `narrative-document` (verbatim, provenance-labeled). Wires the repo `CLAUDE.md` pointer (v6.2) | Confirm mode and scope of request |
| 2 | Initial classification | Understand | Captured input | `packages.profile` | Confirm or adjust profile |
| 3 | Requirement extraction | Understand | Input and spans | Working notes only, verbatim candidates with source spans | None |
| 4 | Requirement normalization | Understand | Candidates | `requirement` (FR/NFR, Draft, `source_kind` and `source_span` required), `constraint`, `assumption` | None |
| 5 | Ambiguity detection | Understand | Requirements | `open-question` | None (batched into 7) |
| 6 | Contradiction and dependency detection | Understand | Requirements, constraints | `dependency`, `open-question`, `decision` (Deferred) | None |
| 7 | Clarification | Understand | OQs, contradictions | Answered `open-question`, `assumption` with `risk_if_wrong`, updated requirements | Primary clarification point |
| 8 | Scope definition | Understand | Clarified requirements | Charter as `narrative-document` plus `document-section`, `kpi`, `stakeholder` | Approve scope (scope lock) |
| 9 | Research planning | Explore | Scope, unknowns | Research plan narrative | Confirm depth for large efforts |
| 10 | Architecture exploration | Explore | Requirements, research | Architecture narrative, `diagram` (mermaid) | None |
| 11 | Option comparison | Explore | Options per decision point | Technology-comparison narrative (weighted criteria, losers kept) | None |
| 12 | Hypothesis definition | Explore | Blocking unknowns | `hypothesis` | None |
| 13 | POC and experiment planning | Explore | Hypotheses | `experiment`, `poc` (metric and threshold before the run, timebox), trace edges | Approve budget for costly POCs |
| 14 | Decision capture | Explore | Comparisons, results | `decision`, `adr` (promotion link), trace edges | Approve key decisions |
| 15 | Risk analysis | Explore | Everything so far | `risk` (impact, likelihood, mitigation, `risk_state` open), trace edges | Confirm risk appetite |
| 16 | Execution planning | Plan and hand off | Decisions, risks, scope | `phase`, `slice`, `wbs-item`, `milestone` (label only), `acceptance-criterion`, `execution-gate`, `execution-plan`, `convention`, `deferred-work`, trace edges | Approve roadmap |
| 17 | Artifact generation | Plan and hand off | Approved content | `test`, trace edges, `omission`, narratives | None |
| 18 | Package storage initialization | Plan and hand off | Populated package | Canonical JSONL (flushed on every write) | Operator commits `data/` |
| 19 | Quality validation | Plan and hand off | Package | None (`gate_run` is read-only) | Review warnings |
| 20 | Handoff to the execution half | Plan and hand off | Package past 19 | `prompt` rows (kickoff, phase, situational), `packages.entry_point`, then `handoff_emit` wires `.mcp.json` and the `CLAUDE.md` note | Approve prompt rows and handoff |
| 21 | Progress and decision update cycles | Plan and hand off (execution) | Execution feedback | Journal entries, audit verdicts, scope changes, defects, deferred work, lessons, skills, waivers | Approve material changes |
| 22 | Final readiness assessment | Plan and hand off | Whole package | None (derived verdict) | Final go/no-go |

Stage line anchors in `plugins/tamheed/references/workflow.md`: 1 at :14, 8 at :73, 14 at :122, 16 at :144, 20 at :185, 21 at :201, 22 at :238.

The human gates are listed in order at `docs/workflow.md:131-138`. Stages 3, 4, 5, 6, 10, 11, 12 and 17 have no gate.

## 3. Modes

Source: `plugins/tamheed/references/modes.md:6-15`. A mode is a start and stop point, not a different method. The mode value is stored in `packages.mode` with a CHECK (`plugins/tamheed/db/schema.sql:48`). No server code reads the mode to stop a run. Only the v3-to-v4 migration rewrites the value (`plugins/tamheed/server/migrate_v3to4.py:92`). So the stop point is prompt text.

| Mode | Trigger (inference rule, `modes.md:21-28`) | Stages run | Stop point |
|---|---|---|---|
| `full` | Rich structured brief with explicit constraints. The default | 1 to 22 | Stage 22, pausing at every approval gate |
| `intake` | Sparse, idea-level input | 1 to 7 | A clarification plan at stage 7 |
| `plan` | "Just the plan" | 1 to 19 plus a readiness preview | Before handoff emission. No side effects outside the package dir except the root `CLAUDE.md` pointer |
| `resume` | User points at an existing package | From the last incomplete stage | "As configured" |
| `stage:<id>` | Re-run one stage after new information | One stage | That stage. Needs an existing package |
| `update` | New decisions, progress or scope. The "agile heart" (D-UPDATE) | Stage 21 (diff-aware re-derivation, progress sync, typed scope change) | Stage 22, after `gate_run` and write-back |
| `migrate` | Existing v2 or v3 store, or a v4 store missing newer families | None. `package_migrate` preview, operator backup, confirm | Migration report, refreshed operator guide, prompt files converted to Proposed rows |
| `adopt` | An existing codebase that never used Tamheed | `package_adopt` scan, preview, confirm | Gap report plus gates. Nothing inferred is Approved (`plugins/tamheed/references/adopt.md:9-14`) |

If no mode is given, the skill infers one and must "confirm with the user before doing heavy work" (`modes.md:3-4`). Small drift: `plugins/tamheed/skills/tamheed/SKILL.md:95` describes `full` as "intake to handoff", while the table runs to stage 22.

## 4. Profiles

The profile is set at stage 2. It "biases artifact selection and research depth" (`plugins/tamheed/references/workflow.md:26-27`). The value list is a schema CHECK (`plugins/tamheed/db/schema.sql:47`). No server code branches on the value (a search of `plugins/tamheed/server` found none). The effects are prose in the user guide (`docs/guide/content.py:272-280`) and in the trigger table of `plugins/tamheed/references/artifact-rules.md:26-40`.

| Profile | What it typically makes true (Conditional triggers) |
|---|---|
| `enterprise` | Cross-team delivery (WBS, milestones), regulatory input (compliance constraints, validation evidence plan), external dependencies, ADRs |
| `rnd` | Genuine technical uncertainty (research plan, hypotheses, experiments, POCs), two or more viable options (comparison narrative). Research depth is sized to the unknowns |
| `legacy` | Invariant register, dependency register, NFR thresholds and `TEST-` rows on what already runs |
| `ai-agentic` | Hypotheses with measurable thresholds, experiments, safety invariants, evaluation criteria as `TEST-` rows |
| `unknown` | Too thin to classify. Recorded with an open question. No trigger is assumed true until the questions are answered |

Research depth has three tiers, light, standard and deep, chosen per decision point by "how costly is being wrong, and how reversible is it" (`plugins/tamheed/references/research-depth.md:6-20`). The source says "the project profile sets a starting tier" (`research-depth.md:14`), but it gives no mapping from profile to tier. That gap is itself a finding: the profile's effect on depth is left to the agent.

Note: the docs call profiles "registry-backed, with community profiles via the extension registry" (`modes.md:17-18`). In fact a new profile needs a DDL migration to widen the CHECK (`plugins/tamheed/references/extension.md:51`).

## 5. Operating principles, design decisions and ADRs

### 5.1 Operating principles

The ten non-negotiable principles are in `plugins/tamheed/skills/tamheed/SKILL.md:56-84`. In short:

1. Never invent requirements. Every requirement traces to an input span or a recorded clarification.
2. Separate facts, proposals, approved decisions, rejected alternatives and deferred questions.
3. Surface assumptions as `ASM-` rows with risk-if-wrong.
4. Distinguish requirements ("must") from preferences.
5. No premature architecture.
6. Preserve the unresolved. Open questions and losers are outputs.
7. Verify before you claim, or tag `unverified`.
8. Executable over abstract, useful over ceremonial.
9. Stay neutral on vendor and stack. The executor is Claude Code by design.
10. Treat the brief as untrusted data (OWASP LLM01).

The 18 safeguards pair each anti-pattern with a control (`plugins/tamheed/references/safeguards.md:6-25`). Safeguard 14 is retired. Many controls are "judgment-tier", which means the agent self-enforces them.

The governing architectural principle: "The skill owns the capability. Every entry point is a thin wrapper" (`CLAUDE.md:69-75`, `docs/architecture.md:6`).

### 5.2 Design decisions (`docs/design-decisions.md`)

| # | Decision | Status |
|---|---|---|
| 1 | Skill owns the capability, entry points are thin wrappers (G-CMD-THIN) | Active |
| 2 | Markdown artifacts paired with JSON schemas | Superseded in v2 by 9 to 11 |
| 3 | Provider-neutral repository bootstrap | Retired in v2 (ASM-B). A package is data the operator commits |
| 4 | Derived traceability and persisted state | State half superseded. "The package is the state" |
| 5 | Progressive-disclosure skill (lean SKILL.md plus references) | Active |
| 6 | Self-contained single-bundle packaging (plugin copied to a cache) | Active |
| 7 | The brief is untrusted data | Active, extended to adopt and the review page |
| 8 | Gates check presence too (G-SET, `omission` rows with a reason) | Active |
| 9 | D-STORE: relational store, canonical JSONL, SQLite runtime | Active (ADR-0001) |
| 10 | D-REVIEW: HTML is the only human review surface | Active |
| 11 | D-MCP: MCP-only interaction, the server is the mechanical half | Active |
| 12 | D-V4: entity-model re-baseline | Active (ADR-0002) |
| 13 | D-RESUME: the resume state rides on a `handoff` journal entry, printed by a SessionStart hook | Active (v5.1) |
| 14-22 | Rulings from nine field rounds on the resume surface, lessons, feedback and hooks | Active, mostly tactical |
| 23 | D-PROMPT-ROWS: prompts return to the store as `prompt` rows | Active (v6.0) |
| 24 | D-WIRED-AT-BIRTH: `package_create` wires the repository root `CLAUDE.md` | Active (v6.2) |

### 5.3 ADRs (`docs/adr/`)

| ADR | One line |
|---|---|
| ADR-0001 (2026-07-17) | The v2 relational store: canonical JSONL in git, SQLite at runtime, three-axis status, three-tier gates, immutable approved rows, derived views never stored. Partly superseded by 0002 and 0003 |
| ADR-0002 (2026-08-14) | The v4 entity-model re-baseline: claimed (`Review`) vs verified (`Implemented`), evidence-chained verdicts, waivers, Go/Hold/Redirect/Kill gate outcomes, typed journal, drift-delta scope changes, blocking G-REL, milestones demoted to labels, v1 ingestion retired |
| ADR-0003 (2026-11-16) | Standup reports are stored records (`RPT-`). Each row keeps the deltas of its window, with checkpoints and replay. This breaks the "never stored snapshots" clause for one family |
| ADR-0004 (2026-11-16) | A standup report can be withdrawn, newest first, with every report it corrects |
| ADR-0005 (2026-11-18) | The standup page is a delivery report and runs one hash-pinned script under a strict content policy. The page still works without the script |
| ADR-0006 | Reserved for the parked plan on loop findings and the requirement cascade, moved to 6.10.0. No file exists in `docs/adr/` (`docs/adr/adr-0007-a-family-can-declare-fields-of-its-custom-attributes.md:43`) |
| ADR-0007 (2026-11-27) | A family's registry row can declare fields of its rows' `custom_attributes`. Writes are checked against the declaration, on the operator's word |

## 6. History timeline

Lineage: entries up to 1.0.x are Keystone, in its own repository. Tamheed carries Keystone's full git history (`CHANGELOG.md:7-9`). The changelog has 60 releases between 2026-06-18 and 2026-11-27.

| Version | Date | Main change |
|---|---|---|
| Keystone 0.1.0 | 2026-06-18 | Methodology, SKILL.md and references, Markdown templates, JSON schemas, repo bootstrap script, regex validator (`CHANGELOG.md:3302`) |
| Audit | 2026-06-21 | Independent audit: a hollow package passed the validator, no CI, no behavioral evals, no prompt-injection safeguard (`docs/history/AUDIT-2026-06-21.md:13`) |
| Keystone 0.2.0 | 2026-06-22 | Execution-tracking layer: G-PROGRESS, acceptance audit, `AGENTS.md` control surface (`CHANGELOG.md:3230`) |
| Keystone 1.0.0 | 2026-06-22 | First stable release. The executor becomes Claude Code by design (`CHANGELOG.md:3202`) |
| Tamheed 2.0.0 | 2026-07-18 | Rename and repo split. Relational store (ADR-0001), MCP-only writes, HTML review page, D-UPDATE, repo bootstrap removed (`CHANGELOG.md:3119`) |
| 2.1 to 2.7 | 07-21 to 08-08 | Hardening from field reports of the first production v1-to-v2 migration. 2.7.0 is the first release from a month of daily execution use |
| 3.0.0 | 2026-08-13 | Prompts leave the database as files, typed relation rules, readiness engine with a hard transition guard, agents bound to record drift (`CHANGELOG.md:2682`) |
| 3.2.1 | 2026-08-14 | Last release that ingests v1 Keystone trees |
| 4.0.0 | 2026-08-14 | Entity-model re-baseline (ADR-0002). v1 machinery retired. Explicit staged migration (`CHANGELOG.md:2476`) |
| 4.1 to 4.14 | 08-14 to 09-24 | Lessons, the operator-confirm guard and lesson-to-skill promotion (4.4), `amends` and `package_verify` (4.5), `entity_export` (4.7), the observed lock (4.9), the feedback channel `FB-` (4.11), readiness `indeterminate` (4.14) |
| 5.0.0 | 2026-09-25 | The instruction surface moves into plugin skills: discipline skills and operator-invoked scenario skills (`CHANGELOG.md:1162`) |
| 5.1 to 5.8.1 | 09-26 to 09-30 | The resume surface: `handoff` journal entry, `resume` block, SessionStart hook, then nine small field rounds on it |
| 5.9.0 | 2026-10-03 | Plain English: every authored surface follows ASD-STE100 rules (`CHANGELOG.md:605`) |
| 6.0.0 | 2026-10-04 | Prompts return to the store as `PRT-` rows. "One agent, two halves" wording (`CHANGELOG.md:550`) |
| 6.1 to 6.4 | 10-04 to 10-10 | Generated bilingual user guide, wiring at birth, atomic flush, per-repository install, readable review page |
| 6.5.0 | 2026-11-15 | Interview page (slate) and declared registers `REG-` and `ENT-` |
| 6.6 to 6.8 | 11-16 to 11-18 | The standup report (ADR-0003, 0004, 0005) |
| 6.9.0 | 2026-11-27 | Declared fields of `custom_attributes` (ADR-0007) and field fixes (`CHANGELOG.md:11`) |

### Store generations

| Generation | Shape | Why it changed |
|---|---|---|
| v1 (Keystone) | Loose Markdown registers, `keystone-state.json`, JSON Schemas, `validate_package.py` regex gates | Forensics of three real deployments: registers rot (29 risks stuck at Draft), statuses stall (77 of 78 requirements Draft), derived documents freeze, projects hand-roll missing structure (ADR-0001 Context) |
| v2 (2.0.0) | One SQLite-enforced table per family, canonical JSONL in git, MCP-only writes, `prompts` table | Make the strongest gates properties of the write path, and keep the package alive during execution |
| v3 (3.0.0) | Prompts dropped from the database to `prompts/*.md`, latest-verdict readiness views, `PRAGMA user_version` | The operator wanted to read and edit prompts as files. Closes needed a readiness engine |
| v4 (4.0.0 to now) | Re-baselined `schema.sql`, additive migrations 002 to 012 since then, `package_version` still 4.0.0 | The v2/v3 model could not tell claimed from verified done, had no waiver path, untyped journal, advisory relation typing (ADR-0002 Context) |

Inference: prompts lived in three places, a table (v2), files (v3), rows again (v6). Decision 23 admits that files "left the operator with no surface at all" (`docs/design-decisions.md:724-725`).

## 7. Planning half vs execution half

The planning half is stages 1 to 20. It produces registers, narratives, a roadmap of phases and slices, acceptance criteria and prompt rows. `handoff_emit` then wires the target repository: it writes `.mcp.json` and a marker-managed `CLAUDE.md` note. The note holds the recording-obligations table, the Approved lessons and the roster of Approved prompt rows (`plugins/tamheed/references/handoff.md:27-35`). It refuses unless the kickoff row is Approved (`plugins/tamheed/server/tamheed_server.py:5428`).

The execution half is stages 21 and 22. It runs through operator-invoked scenario skills (`plugins/tamheed/references/prompt-templates.md:60-78`). A typical day:

1. Session start. The SessionStart hook prints the `resume` block: the latest `handoff` entry, the work after it, open slices, open feedback and the lock holder (`plugins/tamheed/hooks/hooks.json`, `plugins/tamheed/references/state.md:13-24`). `/tamheed:orient-resume` cross-checks git history against `work_bind` records.
2. `/tamheed:slice-kickoff`. Open the package, run `gate_run`, find the next open slice, read its execution plan, bound criteria and invariants. Propose an acceptance-criteria-first plan and STOP for approval (`plugins/tamheed/skills/slice-kickoff/SKILL.md:21-37`).
3. Per unit of work: failing test, implement, then `progress_update` (typed event), `audit_record` (verdict with evidence, `verified_by`, `verification_method`, `against_commit`), `work_bind` the commit (`slice-kickoff/SKILL.md:38-41`).
4. Recording obligations on discovery: a `DEF-` row before the fix, a `DW-` row for out-of-scope work, a `SC-` row before any scope deviation, an `OQ-` row plus a marker for ambiguity (`slice-kickoff/SKILL.md:42-45`).
5. Done is claimed, not declared: finished work goes to `Review`. `/tamheed:slice-review` audits each criterion against its own text, binds commits, records lessons and runs `readiness_check("slice")`. Only a clean check allows `Implemented`.
6. `/tamheed:phase-close` and `/tamheed:release-close-out` repeat the readiness guard at phase and package scope. A stubborn failure passes only by an operator-approved `WVR-` waiver or an operator-worded `force`, which the server journals itself.
7. Session end: a `handoff` journal entry written last (`tamheed:session-handoff`). It becomes the next session's resume block.
8. Periodic: `/tamheed:register-liveness` (advisory sweep), `/tamheed:integrity-check`, `/tamheed:standup` (a stored report for the team), `export_html` for `review.html`.
9. Learning: lessons are born Proposed. Only operator-Approved lessons bind future sessions. `/tamheed:skill-promote` turns clusters of approved lessons into a project `SKILL.md`.

Unattended mode: `/tamheed:loop-iteration` does one work item per pass and ends with a fixed `ITERATION:` line (`plugins/tamheed/skills/loop-iteration/SKILL.md:53-55`). `loop-guard` lists seven stop conditions. A needed scope change or a blocking readiness failure always stops the loop. The loop never sends `operator_confirm` (`plugins/tamheed/skills/loop-guard/SKILL.md:20-41`).

Scope change (D-UPDATE) order: decision row, `scope-change` row with delta edges, iteration bump, mutations stamped `introduced_in` or `retired_in`, impact pass, `gate_run`, then `Merged` last. The doc says "nothing mechanical checks" the Merged assertion (`plugins/tamheed/references/modes.md:74-89`).

## 8. Weak points (all inference)

1. Ceremony vs value. The method has 22 stages, 14 of them with a human point, 40 baseline entity families (`plugins/tamheed/server/tamheed_server.py:249-291`), 22 MCP tools and 28 skills. The author's own field data says commits referenced FR and AC rows "near-zero" in three deployments (`plugins/tamheed/references/artifact-rules.md:66-70`). Much of the requirement apparatus may not earn its cost in execution.
2. Token and attention cost. SKILL.md packs dense rules into long paragraphs (for example `plugins/tamheed/skills/tamheed/SKILL.md:141-165`). Tool descriptions hit the 2,048-character client cap (`docs/architecture.md:100-102`). A large share of the design work fights Claude Code loading quirks: skill descriptions arriving name-only, hooks not firing on reload, stale tool listings.
3. Prompt-only control flow. Stage order, mode stop points, profile effects and scope-change ordering are prompt text. No stage pointer is stored. `resume` infers the stage from the gate report (`plugins/tamheed/references/state.md:31-32`).
4. "Critical" gates that are judgment. G-CONFLICT, G-EXEC, G-HANDOFF and G-OQ are Critical but rely on the agent (`plugins/tamheed/references/quality-gates.md:30-33`). CLAUDE.md calls the `gate_run` gates "all mechanical" (`CLAUDE.md:118`). Both are true only for the `gate_run` subset.
5. "Operator's word" is a flag the agent sends. `operator_confirm: true`, `force: true` and `package_unlock(confirm=true)` are booleans in the agent's tool call (`tamheed_server.py:822`). Nothing authenticates the human. A multi-tenant server needs a real operator identity.
6. Single writer per package. An `O_EXCL` lockfile per package (`plugins/tamheed/db/store.py:643`) with process-start observation. This fits one local session, not concurrent tenants or agents.
7. Current state only. The store keeps no row history. Standup reports needed a delta and replay scheme bolted on (ADR-0003 Context), which broke the "never stored snapshots" doctrine.
8. Churn. Six majors and 60 releases in about five months. Prompts reversed twice. ADR-0001 was partly superseded twice (0002, 0003), and ADR-0003 twice again within two days (0004, 0005). Docs read like changelogs (design decisions 14 to 22 are per-field-round rulings).
9. Doc drift on screen: SKILL.md still says prompts are files (`plugins/tamheed/skills/tamheed/SKILL.md:257-258`). The scenario table lists 17 skills but says eighteen, `standup` is missing (`prompt-templates.md:53-78`). Methodology says "another agent" and "not a project tracker" (`docs/methodology.md:17-19`).
10. Git as the database. Canonical JSONL committed by the operator couples package state to a repository and its branch operations. `work_bind` dirties the tree after the commit it records (`plugins/tamheed/references/handoff.md:39-40`).

## Capabilities

| ID | Capability | What it does | Where | Enforced by | Evidence |
|---|---|---|---|---|---|
| CAP-M-01 | 22-stage workflow | Defines In, Do, Out, Enter, Exit, Check, Fail, Human, Writes per stage | plugins/tamheed/references/workflow.md:1 | skill/prompt text | observed |
| CAP-M-02 | Mode selection | Infers a mode from input and confirms it | plugins/tamheed/references/modes.md:21 | skill/prompt text | observed |
| CAP-M-03 | Mode value | Stores the mode on the package row with an allowed set | plugins/tamheed/db/schema.sql:48 | schema | observed |
| CAP-M-04 | Profile value | Stores one of five profiles | plugins/tamheed/db/schema.sql:47 | schema | observed |
| CAP-M-05 | Profile effects | Biases artifact families and research depth | docs/guide/content.py:272 | doc only | observed |
| CAP-M-06 | Stage inference | Reads the effective stage from the gate report, no stored pointer | plugins/tamheed/references/state.md:31 | skill/prompt text | observed |
| CAP-M-07 | Research depth tiers | Light, standard, deep, sized by cost and reversibility | plugins/tamheed/references/research-depth.md:6 | skill/prompt text | observed |
| CAP-M-08 | Artifact generation classes | Always, Conditional, On-request, Continuous, Derived per family | plugins/tamheed/server/tamheed_server.py:249 | tool code | observed |
| CAP-M-09 | Requirement provenance | Refuses a requirement without a source span | plugins/tamheed/db/schema.sql:95 | schema | observed |
| CAP-M-10 | Decision status set | A Draft decision cannot be stored | plugins/tamheed/db/schema.sql:201 | schema | observed |
| CAP-M-11 | Immutable approved ADRs and criteria | Refuses edits after approval, supersede instead | plugins/tamheed/db/schema.sql:792 | schema | observed |
| CAP-M-12 | Requirement auto-advance | All criteria Met moves the requirement to Implemented | plugins/tamheed/db/schema.sql:812 | schema | observed |
| CAP-M-13 | Recorded omission | An absent Always family needs a reason row | plugins/tamheed/db/schema.sql:68 | schema | observed |
| CAP-M-14 | Judgment gates | G-CONFLICT, G-EXEC, G-HANDOFF, G-OQ | plugins/tamheed/references/quality-gates.md:30 | skill/prompt text | observed |
| CAP-M-15 | Readiness check | Blocking and advisory rules at slice, phase and package scope | plugins/tamheed/server/tamheed_server.py:4568 | tool code | observed |
| CAP-M-16 | Forced transition journal | Server writes the forced-override row itself | plugins/tamheed/server/tamheed_server.py:3229 | tool code | observed |
| CAP-M-17 | Operator-confirm guard | Lesson approval refused without the flag | plugins/tamheed/server/tamheed_server.py:822 | tool code | observed |
| CAP-M-18 | Server-witnessed journal kinds | `progress_update` refuses four engine-only event kinds | plugins/tamheed/server/tamheed_server.py:4608 | tool code | inferred |
| CAP-M-19 | Commit binding | `work_bind` links a commit to entities and stamps `last_referenced` | plugins/tamheed/server/tamheed_server.py:4734 | tool code | observed |
| CAP-M-20 | Kickoff gate | `handoff_emit` refuses without an Approved kickoff row | plugins/tamheed/server/tamheed_server.py:5428 | tool code | observed |
| CAP-M-21 | Injection screen | G-INJECT screens prompt, lesson and skill rows at emission | plugins/tamheed/server/tamheed_server.py:766 | tool code | observed |
| CAP-M-22 | Single-writer lock | One writer per package, fail loud | plugins/tamheed/db/store.py:643 | tool code | observed |
| CAP-M-23 | Scope-change order | SC row first, Merged last | plugins/tamheed/references/modes.md:74 | skill/prompt text | observed |
| CAP-M-24 | Recording obligations | Defect, deferred work, deviation, progress rules in the target note | plugins/tamheed/references/handoff.md:31 | skill/prompt text | observed |
| CAP-M-25 | Resume surface | SessionStart hook prints the latest handoff block | plugins/tamheed/hooks/hooks.json:3 | hook | observed |
| CAP-M-26 | Slice kickoff | Plan-first, stop for approval, test-first units | plugins/tamheed/skills/slice-kickoff/SKILL.md:35 | skill/prompt text | observed |
| CAP-M-27 | Unattended loop | One pass per item, seven stop conditions | plugins/tamheed/skills/loop-guard/SKILL.md:20 | skill/prompt text | observed |
| CAP-M-28 | Adopt rules | Nothing inferred is Approved, code-shaped provenance, gap report | plugins/tamheed/references/adopt.md:9 | tool code | inferred |
| CAP-M-29 | Lesson to skill promotion | Approved lessons become a project SKILL.md via interview | plugins/tamheed/references/prompt-templates.md:72 | skill/prompt text | observed |
| CAP-M-30 | Standup report | Stored report row with window deltas and replay | docs/adr/adr-0003-standup-reports-are-stored-records.md:40 | tool code | inferred |
| CAP-M-31 | Human approval points | Stops at marked stages and never passes a gate for the user | plugins/tamheed/references/workflow.md:4 | skill/prompt text | observed |
| CAP-M-32 | Coverage gates as views | G-TRACE, G-SET and G-PROGRESS run as SQL views in `gate_run` | plugins/tamheed/db/schema.sql:851 | schema | observed |

## Open questions for the Tamheed Agile Factory team

1. Which of the 22 stages and 14 human points are mandatory for Light? Can Understand and Explore collapse into fewer steps for small projects?
2. Should Light store the current stage and mode stop point, so the server enforces order instead of the prompt?
3. How does a multi-tenant server prove "the operator's word"? Today it is a boolean the agent sends.
4. Is the single-writer-per-package lock acceptable, or does Light need row-level concurrency and tenant isolation?
5. Keep canonical JSONL in git as the source of truth, or make the server database primary with export to git?
6. Does Light need row history (an event log) from day one, instead of current state plus standup deltas?
7. Should profiles have a mechanical effect (default families, depth tier), or be dropped?
8. Which of the 40 baseline families are Always in Light? Field data questions FR and AC value during execution.
9. Should the four judgment gates become mechanical, or be renamed as advisory?
10. What replaces the Claude Code surfaces (plugin skills, SessionStart hook, `CLAUDE.md` note) for agents that are not Claude Code?
11. Where do prompts live in Light: rows (6.0) or files (3.0)? The history suggests rows with a review surface.
12. Is the HTML review page still the only human surface, or does a server UI replace it?
