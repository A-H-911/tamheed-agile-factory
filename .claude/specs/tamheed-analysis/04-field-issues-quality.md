# Tamheed analysis 04: field feedback, known issues, quality infrastructure and release process

Source: tamheed@24e3ed1

All paths are relative to the root of the tamheed repository. Line numbers were read at that commit.
Statements marked "(inference)" are this analyst's judgement. Every other statement has a cited source.

## Summary

- Two consumer projects drove almost all change: Field project A (from 2026-07-21) and Field project B (from 2026-10-09).
- Field project A sent 39 numbered field reports (findings_1 to findings_39) and then 38 feedback rows (Field project A FB-001 to FB-038).
- Field project B sent at least 44 feedback rows (Field project B FB-001 to FB-044). The two fields number their rows independently. The ids overlap.
- The largest problem class is not crashes. It is surfaces that told the agent or the operator something false: hollow passes, silent drops, wrong remedies and wrong docs.
- The second class is agent drift. Rules lived in prompts, notes and skills. Agents retyped rows, skipped skills and carried stale lines.
- The third class is upgrade cost. From 5.2.0, each release needed a measured, rehearsed brief per consumer. There are 23 briefs (4,338 lines) for 2 consumers.
- GitHub was not the feedback channel. The repo has 0 issues and 1 pull request (a closed CI probe). Feedback moved as exported store rows.
- The quality gate is strong and local: one stdlib command (`check.py`) with 15 suites, 15 lints, a canonical round trip and an eval sample. It runs on 13 CI jobs.
- But CI did not run at all for the first 2 months. Nobody noticed until an audit on 2026-09-10.
- 60 CHANGELOG releases in 162 days (0.1.0 to 6.9.0). 6 of them are MAJOR. The median gap is 1 day.
- Plans and evidence hold about 70,000 lines. That is about 4.3 times the server code (about 16,100 lines). Plan prose alone (`plans/*.md`) is 28,375 lines.
- One third of small fix commits (16 of 48) repaired a place that an earlier change had missed.
- (inference) Most of the cost comes from the architecture: a store inside each consumer repo, discipline enforced by prompts, and a plugin per repo. Real code bugs are a smaller part.

## 1. Field reports

### 1.1 The two channels

- **Before v4.11.0** the field wrote numbered reports. The maintainer archived them verbatim as evidence (C-series). See `plans/evidence/field-a-field-report-*.md` and `plans/README.md:35`.
- **From v4.11.0** a `feedback` family (`FB-` ids, migration 005) carries feedback inside the store. The operator confirms each row. The field exports the rows and hands them upstream. See `plans/README.md:174` and `plugins/tamheed/references/governance.md:183`.
- The `kind` of a row is `missing-capability`, `defect`, `doc-error`, `question` or `local-tool`. A `local-tool` row only registers a script that the project keeps. It never resolves.
- The ids are per field. Plan 256 says: "The ids of the two fields overlap, so every mention names the field" (`plans/256-field-round-6.9.0.md:26`).
- The lab fixture and the tests also hold `FB-` ids (for example `FB-050` at `tests/test_mcp_contract.py:5204`). Those are test data, not field rows.

### 1.2 Pre-FB era: Field project A numbered reports (findings_1 to findings_39)

| Report | Problem | Fix release |
|---|---|---|
| findings (2026-07-21) | v1 to v2 migration hit three blockers. The first was a Windows MCP deadlock (C11). ADRs, build slices and deferred work were lost in silence | 2.1.0 |
| findings_2 | Status values silently coerced to `Draft`. The preview did not say so | 2.2.0 |
| findings_4 | The report retracted its own "clean" verdict. A column diff found 12 degradation classes that row checks had passed | 2.4.0 |
| findings_10 | First report from real execution use. Four defects: an id allocator ceiling, untruthful surfaces, a stale-tree guard | 2.7.0 |
| findings_12 (incident) | The `mcp` dependency was unpinned. SDK 2.0.0 removed a module, so no version could start | 2.7.1 |
| findings_13 to 16 | v3 acceptance. A stale lock refused the first open. The drift verdict stayed open | 3.0.0 to 3.2.1 |
| findings_17, 18 | v4 migration. The agent corrupted a row by retyping a payload that a script had built correctly | 4.2.0, 4.2.1 |
| findings_19 | `handoff_emit` called a heading a "v1 note" and advised a destructive deletion | 4.4.0 |
| findings_20 | The release note said "only the registry changes". The migration also shipped DDL | 4.4.1 |
| findings_21 | A content gate scanned an append-only journal. One slip failed the gate forever | 4.4.2 |
| findings_22 | `entity_query` had no paging. Agents read the files directly instead | 4.5.0 |
| findings_23 | No way to delete a trace edge, while the gate advised "delete and re-add" | 4.6.0 |
| findings_24 | The rule "all reads through MCP" left committed scripts with no legal read | 4.7.0 |
| findings_25 to 30 | Lock observation, honest reads, rule populations, `ready` vs doctrine | 4.9.0 to 4.14.0 |
| findings_31, 32 | The instruction surface moved into skills. Then none of the 7 discipline skills fired in a host with 33 plugins | 5.0.0, 5.1.0 |
| findings_33 to 39 | The resume surface, handoff scans, a read that dropped rows in silence | 5.2.0 to 5.7.0 |

Evidence: `plans/README.md:35-73`, `plans/README.md:128-178`, `plans/README.md:454-640`, `CHANGELOG.md:3107`, `CHANGELOG.md:1118`, `plans/evidence/field-a-field-report-12-2026-08-08.md:3`, `plans/evidence/field-a-field-report-18-2026-08-15.md:61`, `plans/evidence/field-a-field-report-22-2026-09-06.md:76`.

### 1.3 Field project A feedback rows

| Ids | Problem | Fix release (plans) |
|---|---|---|
| Field project A FB-001 | The package header could not be written | 4.12.0 (094) |
| Field project A FB-002 | Phantom ids in project prompt files went unseen | 4.12.0 (093) |
| Field project A FB-003 | No census of where a search term occurs | 4.12.0 (092) |
| Field project A FB-004 | Changing one token needed the whole row retyped by the agent | 4.12.0 (095, `substitute`) |
| Field project A FB-005 to FB-012 | `local-tool` registrations. The first disposition table called them resolvable by mistake | none (registers) |
| Field project A FB-013 | The local-tool rule assumed every tool reads the store | 4.12.0 (091, docs) |
| Field project A FB-014 | A reported row had no liveness surface upstream | 4.13.0 (100) |
| Field project A FB-015 | The header read was not a superset of the write | 4.13.0 (101) |
| Field project A FB-016 | `readiness_check` called an empty slice ready. The docs said the opposite | 4.14.0 (106) |
| Field project A FB-017 | A skill step stated a false note-budget mechanism | 5.0.0 (112, docs) |
| Field project A FB-018 | No relation let a work item carry a deferred row | 5.0.0 (113, migration 006) |
| Field project A FB-019 | A `stock-merged` marker that was never true was echoed for months | 5.1.0 (124, 125) |
| Field project A FB-020, FB-021 | How to correct or retire a distilled skill that contradicts its lesson | 5.1.0 (121, 124) |
| Field project A FB-022 | Install docs wrong: `enabledPlugins` merges key by key, so project-only enablement failed | 5.1.0 (123, 126, docs) |
| Field project A FB-023 | The `stock_merged` check passed the exact case it was built to catch | 5.2.0 (129) |
| Field project A FB-024 | A warning block was written into a file the tool does not own | 5.2.0 (130) |
| Field project A FB-025 | Sixteen field rules were missing from the discipline skills | 5.2.0 (132) |
| Field project A FB-026 | A resumed session kept the old tool descriptions (question) | 5.8.0 (167, docs) |
| Field project A FB-027 | A handoff line was carried word for word for eight handoffs | 5.8.0 (165, advisory) |
| Field project A FB-028 | The 5.8.0 docs were wrong about what a reload restarts | 5.8.1 (170, docs) |
| Field project A FB-029 | A flush failed mid-write on an OS error. The row applied, one file was written, the error was bare | 6.3.0 (217) |
| Field project A FB-030 | No bulk read of trace edges | 6.5.0 (221) |
| Field project A FB-031 | The `requirements-wired` rule counted any edge, so it was fooled | 6.5.0 (222) |
| Field project A FB-032 | `requirement_id` links were invisible to `trace_query` | 6.5.0 (221) |
| Field project A FB-033 | The journal row of a migration had no time | 6.5.1 (230) |
| Field project A FB-034 | A new row under an existing id silently updated that row | 6.9.0 (258, `create: true`) |
| Field project A FB-035 | The query refusal named no columns | 6.9.0 (258) |
| Field project A FB-036 | The upgrade brief failed when the operator updated first | 6.9.0 (263, briefs) |
| Field project A FB-037 | The hash step of a skill had no tool route | 6.9.0 (259, `sha256: true`) |
| Field project A FB-038 | `local-tool` row, context only | none |

Evidence: `CHANGELOG.md:1321-1345`, `CHANGELOG.md:1266-1296`, `CHANGELOG.md:1114-1160`, `CHANGELOG.md:1051-1070`, `plans/091-099-batch-findings-28.md:29`, `plans/091-099-batch-findings-28.md:43`, `plans/README.md:295-300`, `plans/evidence/field-patch-2026-11-record.md:1`, `plans/256-field-round-6.9.0.md:17-20`.

### 1.4 Field project B feedback rows

| Ids | Problem | Fix release (plans) |
|---|---|---|
| Field project B FB-001 (6.2.0 package) | The G-COMPLETE marker scan read the append-only journal. A quoted marker failed the gate with no repair | 6.2.1 (214) |
| Field project B FB-001 (6.5.0 record) | The lock refused after a host rename. On macOS a running pid read "unobservable" | 6.5.0 (224) |
| Field project B FB-002 | A refused enum value did not name the allowed set | 6.5.0 (223) |
| Field project B FB-003 | The four gate words were named but not defined | 6.5.0 (223) |
| Field project B FB-004 to FB-006 | No typed project registers | 6.5.0 (226, migration 010) |
| Field project B FB-007 | No interview surface (the review page forbids script) | 6.5.0 (227, slate page) |
| Field project B FB-008, 010, 012, 014, 016 | `local-tool` registrations. FB-010 imports the plugin's `ste_lint.py` by cache path | none |
| Field project B FB-009 | The read tools did not echo their arguments | 6.5.0 (221) |
| Field project B FB-011 | A document section could not be retired | 6.5.0 (225, migration 009) |
| Field project B FB-013 | Rejected by the Field project B operator | none |
| Field project B FB-015 | Three texts named an edge that the engine refuses | 6.7.0 (245, docs) |
| Field project B FB-017 | `slate_read` could not be exported | 6.7.0 (243) |
| Field project B FB-018 | The browser check refused a one-round page after it had cleared it | 6.7.0 (244) |
| Field project B FB-019 | A closed set could not hold booleans | 6.7.0 (240) |
| Field project B FB-020 | The standup blocked list ignored the state of the blocker | 6.7.0 (241) |
| Field project B FB-021 | The restated-content scan flagged phase entry and exit conditions | 6.7.0 (242) |
| Field project B FB-023 | Given rulings were read back as open requests | 6.8.0 (250) |
| Field project B FB-024 | A trace-edge write did not name its keys | 6.8.0 (250) |
| Field project B FB-025 | No one-key write of `custom_attributes`, no closed set on built-in families | 6.9.0 (260, 261, ADR-0007) |
| Field project B FB-029 | Edge or column for a risk discharge? (question) | 6.9.0 (262) |
| Field project B FB-031, 040, 042 | Field project B scripts that work around slate gaps (local tools) | brief offer in 6.9.0 |
| Field project B FB-032, FB-034 | Slate intros lost line breaks. A long word overflowed a card at phone width | 6.9.0 (257) |
| Field project B FB-033 | Recommendations hidden when the slate opens | 6.9.0 (257) |
| Field project B FB-043 | A slate text cap of 8,000 characters was too small | 6.9.0 (257) |
| Field project B FB-044 | No resume rule for a slice that had already started | 6.9.0 (262) |
| Field project B FB-022, 026 to 028, 030, 035 to 039, 041 | Not described in the repo. Plan 256 says 19 Field project B rows are `local-tool` context | none |

Evidence: `plans/README.md:310-316`, `plans/evidence/field-round-2026-11-record.md:92-102`, `plans/evidence/field-round-6.7.0-record.md:13-24`, `plans/256-field-round-6.9.0.md:21-25`, `plans/briefs/field-b-6.9.0.md:168`.

The two meanings of Field project B FB-001 are not reconciled in the repo. Plan 214 and the 6.2.0 report say "marker scan". The 6.5.0 record and `plans/briefs/field-b-6.5.0.md:208` say "lock after rename". See the open questions.

### 1.5 Themes

| Theme | Rows and reports | Strength of evidence |
|---|---|---|
| A. Surfaces that told something false (hollow pass, silent drop, wrong remedy) | findings_2, 4, 19, 21, 23, 39, Field project A FB-016, 019, 023, 031, 034, Field project B FB-001 (scan), plans 046, 049, 051, 077 | strong, recurring |
| B. Docs and teaching that state the wrong mechanism | Field project A FB-013, 017, 022, 026, 028, Field project B FB-015, FB-018, plans 048, 061, findings_25 ("cost a field repo three weeks", `CHANGELOG.md:1619`) | strong, recurring |
| C. Agent drift from obligations | findings_18 (retyped row), findings_22 (agents onto files), findings_32 (skills never fired), Field project A FB-019, FB-027, Field project B FB-023, FB-044, loop rehearsal F8 | strong |
| D. Write ergonomics (the agent must send whole rows) | Field project A FB-001, 004, 034, 037, Field project B FB-025, `expect_unchanged` (plan 041) | strong |
| E. Migration and upgrade pain | 12 schema migrations, 6 MAJORs, Field project A FB-033, FB-036, findings_20, plan 045, 23 briefs | strong |
| F. Lock and store integrity | findings_13 stale lock, plans 043, 063, 064, Field project B FB-001 (lock), Field project A FB-029, the migrate staging guard | medium, recurring |
| G. Context cost | 3,594-line kickoff prompt (`plans/120-128-batch-findings-32.md:19`), 57 note lines (plan 039), 4 MB patch text per review export (`CHANGELOG.md:764`), oversized-prompt scan, standup word budget | medium |
| H. Install, update and host coupling | findings_12 (SDK), Field project A FB-022, FB-026, FB-028, plans 211, 216 | medium |
| I. Rendered-page defects | Field project B FB-018, 032, 033, 034, 043, plan 219 (review page unreadable), standup page v1 rejected | medium, recent |
| J. Windows | C11 deadlock, PowerShell `>` changes bytes (`plans/briefs/field-a-6.9.0.md:6`), cp1252 risk (plan 042) | thin |
| K. Performance | payload sizes (plan 221), 4 MB patch text, load times under 150 ms (plan 120-128 M3) | thin. No field report was about speed |

## 2. The 10 most expensive recurring problems

Ranking criterion: the number of release rounds the problem touched, then the plans and the field cost it caused. The "Source" column is inference.

| Rank | Problem | Evidence | Source (inference) |
|---|---|---|---|
| 1 | Surfaces that report a false or hollow truth | at least 15 rounds (theme A). The "honesty" word is in plan titles 023, 037, 107 | Mixed. Many derived surfaces restate the engine. Each one can lie on its own |
| 2 | Docs, skills and briefs that drift from the code | theme B. Plans 048, 061, 072, 082, 088, 097, 103, 109, 117, 126, 133, 138, 143, 148, 153 are sweeps | Architecture. Prose is the enforcement layer, so prose is code |
| 3 | Agent drift from obligations | theme C. The v5 premise failed in the field (`CHANGELOG.md:1118`) | Architecture. Discipline is enforced by prompts and skills, not by the engine |
| 4 | Upgrade ceremony per consumer | 23 briefs, rehearsals with paid agent runs, route A and route B "way back", the PRE file (Field project A FB-036) | Architecture. The store lives in each consumer repo, and the plugin is per repo |
| 5 | Write ergonomics through LLM output | findings_18 corruption, then `expect_unchanged`, `substitute`, `merge_attributes`, `create`, `sha256` over 6 releases | Architecture. Writes go through MCP as whole rows that the model types |
| 6 | Missed places in a change | 16 of 48 small fixes finished an earlier change (`plans/evidence/missed-places-2026-11.md:10`). About 85 server line cites in the guide rot on edits (`plans/evidence/field-round-2026-11-record.md:75`) | Architecture of the repo. Many byte-twins, stamps and pins |
| 7 | Lock and store-file integrity | findings_13, plans 043, 045, 063, 064, 217, 224 | Architecture. A file store in git plus a single-writer lockfile |
| 8 | Install, loading and host coupling | findings_12, Field project A FB-022, FB-026, FB-028, plans 211, 216 | Architecture. A per-repo plugin that depends on host load rules |
| 9 | Context cost of the always-loaded surface | theme G. Budgets and caps added in plans 039, 125, 132 | Architecture. The note and skills load into every session |
| 10 | Rendered-page defects | theme I. Two browser CI jobs were added (plans 251, 257) | Bugs and scope. Pages grew (review, slate, standup) |

(inference) Ranks 2 to 9 come mostly from the architecture. Rank 1 is mixed. Rank 10 is mostly ordinary bugs.

## 3. GitHub issues and pull requests

- Issues: 0 open and 0 closed (`gh issue list --state all` returned an empty list on 2026-12-02).
- Pull requests: 1, closed and not merged: "ci: throwaway pull_request delivery probe (do not merge)" (branch `ci-pr-probe`, 2026-09-12).
- GitHub Releases: 26, from v2.0.0 to v4.7.0. None after v4.7.0, while git holds 59 tags up to v6.9.0.
- Actions: 206 workflow runs in total.
- Repo: public, 0 stars, 0 forks, created 2026-07-17.
- Main theme: GitHub was not used for feedback or review. Feedback came as exported store rows, carried by the maintainer. Review was done by agents (`ecc:code-reviewer`, `ecc:security-reviewer`, devil's-advocate rounds), not by pull requests.

## 4. Quality infrastructure

### 4.1 `check.py`

- One stdlib command, 656 lines. Four gates in order: `suites`, `lint`, `canonical`, `evals` (`check.py:1-21`).
- `SUITES` is the one registry of suites (`check.py:36`).
- The lint gate holds 15 numbered lints (`check.py:177-581`):

| Lint | What it checks | Line |
|---|---|---|
| 1 | every tracked JSON parses | `check.py:177` |
| 2 | registry, table map and DDL agree | `check.py:192` |
| 3 | the Always class matches the artifact catalog | `check.py:216` |
| 4 | `plugin.json` version equals the newest CHANGELOG heading | `check.py:229` |
| 5 | CHANGELOG headings are newest first | `check.py:246` |
| 6 | the MCP SDK pin (guards the findings_12 incident) | `check.py:256` |
| 7 | every shipped migration is announced | `check.py:268` |
| 8 | README freshness, the version stamps | `check.py:279` |
| 9 | the teaching surface names only real tools and gates | `check.py:292` |
| 10 | no dead relative links or paths | `check.py:385` |
| 11 | template copies stay in sync | `check.py:415` |
| 12 | skills lint (names, frontmatter) | `check.py:438` |
| 13 | the binding vocabulary (two words) | `check.py:497` |
| 14 | plain English (ASD-STE100) on a roster of prose files | `check.py:532` |
| 15 | slate caps in `references/slate.md` equal the code | `check.py:581` |

- `canonical`: load and dump of the demo package must be byte-identical.
- `evals`: the deterministic eval runner passes on the shipped sample.

### 4.2 Test suites

Counts are `def test_` lines found by grep. The suites were not run for this report.

| Suite | Tests | Lines | Covers |
|---|---|---|---|
| `tests/test_mcp_contract.py` | 329 | 8,516 | the whole tool surface, in process |
| `tests/test_standup.py` | 58 | 1,045 | standup engine |
| `tests/test_export_html.py` | 50 | 974 | review page, escaping, determinism |
| `tests/test_db_roundtrip.py` | 26 | 621 | JSONL to SQLite byte identity, FK, CHECK, triggers, lockfile |
| `tests/test_slate.py` | 26 | 781 | interview page |
| `tests/test_resume_hook.py` | 22 | 490 | session-start hook |
| `tests/test_ste_lint.py` | 22 | 241 | plain-English linter |
| `tests/test_check_lints.py` | 20 | 314 | each lint must fail on a mutated repo copy |
| `tests/test_migrate_v3to4.py` | 18 | 456 | v3 to v4 migration, byte determinism |
| `tests/test_slate_rounds.py` | 16 | 583 | slate rounds |
| `tests/test_user_guide.py` | 16 | 334 | `index.html` equals a fresh build, EN and AR prose |
| `tests/test_store_migrations.py` | 12 | 268 | migration chain mechanics |
| `tests/test_scratch_diff.py` | 11 | 165 | the scratch-diff tool |
| `tests/test_adopt_sample.py` | 9 | 196 | adopt mode |
| `tests/test_eval_runner.py` | 9 | 118 | eval runner exit codes |
| **Total** | **644** | **about 15,100** | |

- Two browser checks run outside `check.py`: `tests/slate_browser_check.js` and `tests/standup_browser_check.js` (Node 22 and Chrome).
- Doctrine: no fixtures directory. Each suite builds its packages through the real tools (`tests/README.md:44`).
- Coverage is not tracked. The docs suggest the stdlib `trace` module (`tests/README.md:57`). Plan 256 says no 80% figure is claimed.
- Docs disagree with the code: `tests/README.md:17` says "about 150" contract tests (329 found). `evals/README.md:3` says "twelve suites" (15 in `SUITES`). `CONTRIBUTING.md:21` omits the macOS legs.

### 4.3 Evals

- `evals/evals.json`: 9 cases, 175 deterministic assertions, 3 of them retired. The `lab-tracker` case alone holds 136.
- Recorded samples exist for 3 cases only: `execution-loop`, `lab-tracker`, `minimal-brief` (`evals/sample-results/`).
- The behavioural comparison (with the skill vs without it) is manual. An operator runs fresh sessions (`evals/README.md`).
- `.github/workflows/eval.yaml` runs weekly (`eval.yaml:10`). It only checks that the eval spec is well formed. It runs no model.

### 4.4 The lab

- `lab/` is a mock CLI tracker with seeded flaws: an ambiguous requirement, an open storage fork, an off-by-one bug, a flaky test, a scope surprise, a typo, an early slice close (`lab/README.md:9-17`).
- Each release adds a "continuation beat": a real agent session against the recorded package. Beats run from 10 to at least 35.
- The output is the `lab-tracker` eval fixture. It is checked by gates and readiness, not byte compared.
- Headless agent runs cost money: 6.8.0 briefs 4.37 USD, the loop rehearsal 4.41 USD, the 6.9.0 round 8.86 of a 10 USD budget (`plans/README.md:233`, `plans/README.md:219`, `plans/README.md:252`).

### 4.5 The plain-English (STE) lint

- `plugins/tamheed/server/ste_lint.py` (572 lines) is a port of `danyuchn/asd-ste100-skill` (MIT).
- Lint 14 applies it to a roster of prose files, "strict" or "flavored", English and Arabic (`check.py:54-99`).
- An advisory readiness rule `prose-plain-english` lints consumer statements, prompts and the latest handoff.
- Two skills: `plain-english` and `ste-rewrite`.
- The 5.9.0 rewrite took 4,792 hard findings to zero in four waves (`plans/README.md:385-412`).
- The upgrade briefs are rostered too. A brief must pass the lint before it ships.

### 4.6 CI workflows

| Job | What | Line |
|---|---|---|
| `check` | `python check.py` on Python 3.10 to 3.13 on Ubuntu and Windows, plus macOS on 3.10 and 3.13 (10 legs) | `.github/workflows/ci.yaml:29-37` |
| `standup-browser` | builds a standup page and checks it in Chrome | `.github/workflows/ci.yaml:50` |
| `slate-browser` | builds two slate pages, checks behaviour and the 390 px layout | `.github/workflows/ci.yaml:71` |
| `server-smoke` | `uv run ... --selftest` registers every tool with the SDK | `.github/workflows/ci.yaml:95` |
| `eval-spec-lint` | weekly structure check of `evals.json` | `.github/workflows/eval.yaml:10` |

- Triggers: push to `main`, pull requests, manual dispatch.
- Known failure: CI had zero runs from creation until a manual dispatch on 2026-09-11. Push triggers were repaired on 2026-09-12. The `.yml` workflow objects were stale on GitHub's side. A rename to `.yaml` fixed it (`plans/042-ci-has-never-run.md:28`, `CONTRIBUTING.md:29`). Until then, "green" meant a local Windows run only.

## 5. Release process

### 5.1 Version scheme and governance

- Semver. MINOR is additive. MAJOR is a breaking change to the store shape, the identifiers or the handoff contract, and ships with an explicit migration (`plugins/tamheed/references/governance.md:329`).
- `package_open` refuses older stores. `package_migrate` is staged: preview, operator backup, confirm (`CLAUDE.md:110`).
- Approved ADRs and acceptance criteria are immutable. Triggers enforce it.
- The release contract is lint-enforced: lints 4, 5, 8 and 9. One release touches `plugin.json`, the CHANGELOG, five stamped files, `stock-history.json`, and `index.html` (`plans/058-release-v4-8-0.md`).

### 5.2 Branch model

- `main` is the release line. Releases fast-forward `main`, then "main's own run" is read, then an annotated tag `vX.Y.Z` is pushed (`plans/256-field-round-6.9.0.md`, ruling R160).
- `round/x.y.z` holds one field round (remote: `round/6.5.0`, `round/6.7.0`, `round/6.9.0`).
- `fix/` and `feat/` branches hold single fixes or features (`fix/6.5.1`, `feat/standup-report`, `fix/enforce-dec-row-statuses`).
- Earlier, agent worktree branches were merged by an "integration-only executor" (`plans/README.md:87`).
- Pull requests are not used. One operator word approves each commit and push.

### 5.3 How a round and a release are cut

1. Field rows arrive. Each claim is re-checked against the source and a scratch copy of the consumer store.
2. A round record plan holds the rulings (R1 to R170, plus U, V, D, SR, G and P series) from operator interviews and devil's-advocate reviews.
3. Each beat: red test first, build, code and security review agents, guide line pins re-aimed, lint 14 on new text, `check.py` on 3.13 and 3.10, one operator question per commit, CI dispatched.
4. The stamp: version on every surface, the stock guide's history key, the lab fixture refreshed, eval samples regenerated.
5. Release: fast-forward `main`, read the CI run, tag.
6. Briefs: one per consumer, measured on `git archive` copies of that consumer's commit, rehearsed by headless agents on several paths, pinned by commit and sha256.

### 5.4 Plans

- Numbered 005 to 263 in one sequence. Batch records use ranges (`063-074-batch-findings-25.md`).
- 257 plan files, 23 briefs, 115 evidence entries.
- `plans/README.md` (957 lines) is the ledger. Each row has a status and commit. Plan files are frozen close-out records after DONE.
- Two executor modes are named: "reviewer-executed" and "maintainer-executed".
- One parked plan has moved twice (6.8.0 to 6.9.0, then to 6.10.0) and was never approved (`plans/PARKED-2026-11-17-loop-findings-and-requirement-cascade.md:1-30`).

## 6. Cost signals

| Area | Files | Lines |
|---|---|---|
| `plugins/tamheed/server/` (Python and JS) | 25 | 15,403 (code), `tamheed_server.py` alone 8,002 |
| `plugins/tamheed/db/store.py` | 1 | 692 |
| `plugins/tamheed/skills/` | 28 | 3,220 |
| `plugins/tamheed/references/` | 19 | 2,295 |
| `plugins/tamheed/templates/` | 15 | 1,109 |
| `tests/` | 28 | 17,998 |
| `evals/` | 135 | 5,565 |
| `docs/` (incl. the generated guide sources, 4,935 lines of Python) | 775 | 10,061 (text files) |
| `plans/` | 833 | 69,992 |
| `CHANGELOG.md` | 1 | 3,307 |

- Releases: 60 CHANGELOG headings (0.1.0 to 6.9.0, no `[4.3.0]` heading), 59 git tags, 26 GitHub Releases. The cadence below uses the CHANGELOG.
- Span: 162 days. Mean gap 2.75 days. Median gap 1 day. 26 releases shipped the same day as the one before.
- 6 MAJOR releases (1.0.0 to 6.0.0), 12 PATCH releases, 12 schema migrations.
- 429 commits. 191 of them in September 2026.
- 22 MCP tools. 28 skills.
- 23 consumer briefs (4,338 lines) for 2 consumers.

What it says (inference):
- The process artifacts (plans, evidence, briefs, CHANGELOG) are about 4.3 times the shipped code. Most effort went into proving and explaining changes, not making them.
- One maintainer released almost every day for two months. A field round took one to three days, from row to tag to brief.
- The cost grows with each consumer. Each new field adds a brief, a replay and a rehearsal to every release.
- The single 8,000-line server file and the 8,500-line contract suite concentrate change. Every edit also moves the guide's line pins.

## 7. Lessons for Tamheed Agile Factory (inference)

### Keep

- One stdlib gate command that CI runs unchanged.
- Lints that fail a release which skips a stamp or a CHANGELOG entry.
- `test_check_lints.py`: test the gate itself on mutated copies.
- Suites that build packages through the real tools, with no fixture directory.
- Red test first, then a fix, then an acceptance script that fails on the old tree.
- A typed feedback row with a kind, confirmed by the operator. It gave clean, reproducible reports.
- Byte-canonical store output, so an idle open and close gives no git diff.
- The plain-English lint for agent-facing text. It is cheap and objective.

### Drop

- Per-consumer upgrade briefs with paid rehearsals for every MINOR release.
- Byte-twin generated documents that pin server line numbers.
- Five or more version stamps by hand. Use one source and generate the rest.
- Duplicated teaching of one rule in notes, skills, templates, references and the guide.
- Same-day release chains. Batch fixes into fewer releases.

### Redesign

- Enforce obligations in the engine, not in prompts. Every "the agent must" rule that the field broke (retyping, skipping skills, carrying stale lines) should be a refusal or a computed default.
- Make writes partial by default (patch semantics, insert vs update explicit). Do not make the model retype whole rows.
- Report a population and an "indeterminate" state on every check from day one. Never pass over an empty set.
- Keep the store out of the consumer repo, or keep it small and append-only, to cut lock, flush and migration cost.
- Install once, at one scope, with a version check at session start. Avoid per-repo plugin records.
- Budget the always-loaded context with a hard cap and a test.
- Split the server into modules. Keep each file under about 800 lines.
- Use GitHub issues or a single intake for feedback. Make the field rows visible outside one maintainer's machine.
- Add a "missed places" check to review: search the old text of each changed line.

## Capabilities

| ID | Capability | What it does | Where | Enforced by | Evidence |
|---|---|---|---|---|---|
| CAP-Q-01 | One-command gate | runs suites, lints, canonical form and evals in order, stops at the first failure | `check.py:1` | CI | observed |
| CAP-Q-02 | Suite registry | the only list of test suites | `check.py:36` | script | observed |
| CAP-Q-03 | Release-contract lints | version equals CHANGELOG, headings ordered, stamps current, stock history current | `check.py:229` | CI | observed |
| CAP-Q-04 | SDK pin lint | refuses an unbounded `mcp` dependency | `check.py:256` | CI | observed |
| CAP-Q-05 | Migration announcement lint | each shipped migration is named in the CHANGELOG | `check.py:268` | CI | observed |
| CAP-Q-06 | Teaching-surface lint | prompts and templates name only real tools and gates | `check.py:292` | CI | observed |
| CAP-Q-07 | Dead-reference lint | relative links and paths resolve | `check.py:385` | CI | observed |
| CAP-Q-08 | Plain-English lint (lint 14) | STE rules on a roster of prose files | `check.py:532` | CI | observed |
| CAP-Q-09 | Lint self-test | each lint must fail on a mutated repo copy | `tests/test_check_lints.py:1` | CI | observed |
| CAP-Q-10 | Canonical round trip | the demo package loads and dumps byte-identical | `check.py:606` | CI | observed |
| CAP-Q-11 | Tool contract suite | 329 in-process tests of the MCP tool surface | `tests/test_mcp_contract.py:1` | CI | observed |
| CAP-Q-12 | Cross-OS matrix | Python 3.10 to 3.13 on Ubuntu, Windows and macOS | `.github/workflows/ci.yaml:29` | CI | observed |
| CAP-Q-13 | Browser checks | standup and slate pages checked in Chrome | `.github/workflows/ci.yaml:50` | CI | observed |
| CAP-Q-14 | Server smoke | `--selftest` registers every tool through `uv` | `.github/workflows/ci.yaml:95` | CI | observed |
| CAP-Q-15 | Eval spec lint | weekly structure check of the eval cases | `.github/workflows/eval.yaml:10` | CI | observed |
| CAP-Q-16 | Behavioural evals | with-skill vs without-skill runs | `evals/README.md:1` | doc only | observed |
| CAP-Q-17 | Lab continuation beats | a real agent drives new mechanisms on a seeded project | `lab/README.md:1` | doc only | observed |
| CAP-Q-18 | Semver and migration rule | MAJOR needs an explicit migration | `plugins/tamheed/references/governance.md:329` | doc only | observed |
| CAP-Q-19 | Feedback channel | `FB-` rows confirmed by the operator and exported upstream | `plugins/tamheed/references/governance.md:183` | script | observed |
| CAP-Q-20 | Missed-places rule | search the old text of each changed line before a commit | `CLAUDE.md:146` | doc only | observed |
| CAP-Q-21 | Consumer briefs | per-field upgrade steps, measured and rehearsed, pinned by sha256 | `plans/briefs/field-a-6.9.0.md:1` | script | observed |
| CAP-Q-22 | Plan ledger | one row per plan with status and commit | `plans/README.md:1` | doc only | observed |
| CAP-Q-23 | Coverage measure | not tracked. Only an optional `trace` recipe | `tests/README.md:57` | doc only | observed |

## Open questions

1. Which meaning of Field project B FB-001 is right: the marker scan (6.2.1) or the lock after a rename (6.5.0)? Was the Field project B store re-created between 6.2.0 and 6.4.0?
2. What were Field project B FB-022, FB-026 to FB-028, FB-030, FB-035 to FB-039 and FB-041? The repo does not describe them.
3. Will Tamheed Agile Factory have more than two consumers? The brief-per-consumer model does not scale past two.
4. Should feedback go to GitHub issues, so it is public and searchable?
5. Which obligations must the engine enforce, and which can stay advice? The field broke most advice-only rules at least once.
6. Is the plain-English lint worth its roster upkeep, or should it apply only to agent-facing strings?
7. Is a behavioural eval with a model in the loop needed in CI, or is the lab enough?
8. Must Tamheed Agile Factory stay stdlib-only? That choice ruled out coverage tools and pytest.
9. What release cadence does the team want? Daily releases forced 59 tags and 60 CHANGELOG entries in 162 days.
