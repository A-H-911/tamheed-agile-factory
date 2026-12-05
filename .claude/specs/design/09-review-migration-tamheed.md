# Migration review by the tamheed agent

Status: RAW REVIEW. Reviewer: the tamheed agent (the original tamheed repo's own Claude Code agent, on the fleet's Windows PC), read-only fleet contract, 2026-12-03. It received the migration package inline (target model summary, key migration decisions, roadmap H.3, the capability map, and the stale family-to-type mapping from `tamheed-analysis/06` §3.2) and checked the tamheed repo itself.
Integrity: the tamheed repo's HEAD and `git status` were identical before and after the review.
Spot checks by the main session (read-only, in the tamheed repo): M1-6 confirmed (no freeze, read-only or archived state in the server or store; the only matches are Python `frozenset` names). M1-9 confirmed (`package_open` calls `_wire_project`). Other [repo] and [memory] lines are the reviewer's own and are not independently verified.

## Reply

Contract: read-only query. No file changes, no state-changing git, no agents, panes or prompts to others, 120 lines max, every line tagged, no secrets, emails, absolute paths, consumer row ids or counts.

**M1. Field project A walked through H.3.1 (field repo 1, Windows PC)**
M1-1 [memory] Phase 0: WORKS, with one catch. The marketplace clone is shared per machine, so a tamheed release during the migration moves Field project A at its next update.
M1-2 [repo] plugins/tamheed/db/store.py: Phase 1 BREAKS as written. `connect()` applies pending migrations, so a newer tamheed build migrates a preview copy when it opens it. The importer must read the JSONL at a pinned schema.
M1-3 [memory] Phase 1 BREAKS at the source too. My 6.9.0 Field project A baseline had a LIVE lock, and a loop stop pass leaves package data uncommitted. Neither a working-tree copy nor `git archive HEAD` is a closed, complete state.
M1-4 [memory] Field project A has extra project records for scratch worktrees. The package is git-tracked, so each branch can hold its own package state. "The store" is one per branch until a census proves otherwise.
M1-5 [spec P5 §3.2] Phase 2: UNKNOWN. The fidelity report would be built on Part 5, which is stale (Review → Closed, AC → Test Case), so the operator would review a wrong report.
M1-6 [repo] plugins/tamheed/server/tamheed_server.py: Phase 3 BREAKS. tamheed has no freeze, read-only or archived state anywhere in the server or store. The only way to stop writes today is to disable the plugin, which is the Phase 4 switch.
M1-7 [spec P3 H.3.1] Phase 4: WORKS for the note span and the committed enable. Refusing claims until the switch passes is right.
M1-8 [memory] Phase 4 PARTLY BREAKS on leftovers. These are the committed marketplace declaration, per-machine install records, and a user-scope tamheed record, which has come back before and wins the load.
M1-9 [repo] plugins/tamheed/server/tamheed_server.py: Phase 4a BREAKS "read-only". package_open calls `_wire_project`, which rewrites the root CLAUDE.md import and the package note, so opening the archive through tamheed undoes the switch.
M1-10 [reasoning] Phase 5: WORKS mechanically. The cost is that every in-flight item is re-claimed, re-tested and re-verified at once (M7-10).
M1-11 [spec P3 H.3.3] Phase 6: WORKS. The cost is two systems on one machine, plus the tamheed release line, which must continue.

**M2. Mapping**
M2-1 [spec P5 §3.2 row 20] WBS `Review` → "Task Closed" is a false Closed. Review must import as Resolved (claimed), never Closed.
M2-2 [spec P5 §3.2] Rows 2, 21, 25, 26 and 30 contradict D-61/62/63. Row 25's `carries` → Parent-Child is now wrong, because carries is a link.
M2-3 [spec P5 row 35] PRT as an Epic field contradicts the Prompt document type and D.3.6. kind, phase_id, lifecycle and `entry_point` need targets. `plugin_skill` has none, so it must be reported as dropped.
M2-4 [repo] plugins/tamheed/db/schema.sql: every family carries `custom_attributes`, and Part 5 never maps it. 6.9.0 declared sets on entity-type rows need custom fields with allowed values and list values.
M2-5 [repo] plugins/tamheed/db/schema.sql: columns with no target:
- disposition + disposition_reason_ref, introduced_in/retired_in, superseded_by;
- ADR `confirmation`;
- requirement rationale, priority and verification_method (29148), and AV verification_method;
- risk_state + discharged_by, found_in/fixed_by;
- SC decision_ref + iteration, package iteration + go_no_go.
M2-6 [repo] plugins/tamheed/server/tamheed_server.py: RELATION_RULES endpoints are per family. After merges, every link type needs endpoint sets per KIND (example: discharges targets Assumption and Question, never Dependency).
M2-7 [repo] plugins/tamheed/server/tamheed_server.py: `amends` targets DEC and ADR. With one Decision type, amends on the ADR tier must refuse, because supersession is an ADR's only edit.
M2-8 [repo] plugins/tamheed/db/migrations/007_handoff.sql: twelve journal event types need targets: work-done, verdict-recorded, transition, forced-override, gate-decision, escalation, correction, note, lesson-confirmed, lesson-promoted, integrity-verified, handoff. `corrects` chains must survive.
M2-9 [reasoning] D-80 splits: after a split, one Source Alias names several items. Each inbound relation needs a stated rule: copy to every split, or only to the split in the linking row's slice.
M2-10 [repo] plugins/tamheed/server/tamheed_server.py: typed ids live in prose. Examples are `[NEEDS-CLARIFICATION: OQ-…]` markers, prose-ids-resolve, commit messages and code comments. Integer ids break all of them unless the alias stays the permanent display key.
M2-11 [repo] plugins/tamheed/db/schema.sql: omissions and generation_class are per family. After merges, an omission for one family must become an omission for one KIND, or G-SET misreads.
M2-12 [memory] Part 5 has no rows for non-row files:
- the package note and the root CLAUDE.md import;
- the README.md stock guide and its customized marks;
- review.html and the CSVs;
- slate pages and answer records, and standup pages;
- data-v3-backup and prompts-v5-backup;
- local-tool scripts.
M2-13 [repo] plugins/tamheed/db/schema.sql: DEF states (Open, In-progress, Fixed, Won't-fix, Duplicate) and DW states (Open, Activated, Scheduled, Done, Won't-do) need explicit maps. v4 defects have no cause, so import the cause as unknown and never guess it.
M2-14 [reasoning] D-45 needs a story parent, but v4 `found_in` is a slice, phase or AC. Rule: AC → its story; slice → Feature (cause unknown); phase → Epic; none → reported.
M2-15 [reasoning] A complete importer table needs, per family:
- target type + kind;
- every column → field, or "dropped, reason";
- every state → state, with Resolved vs Closed explicit;
- each relation × (from kind, to kind) → link type;
- each event type → event;
- the id rule (alias, splits, dotted ids);
- the approval-evidence class;
- whether the imported value may satisfy a gate;
- one test row proving it.
M2-16 [repo] lab/: the permanent lab fixture fires every mechanism, so it is the natural round-trip fixture for that table.

**M3. D.3 mitigations**
M3-1 [spec P4 D.3.3 S-52] Slates → web forms: the field will not accept a plain approval form. Field project B's page has participants, attendance, presenter view, rounds, points, closure, digests and hand-outs. Better: list the field page's features first (my 6.5.0 lesson), port them, and keep old slates readable.
M3-2 [spec P4 D.3.1 M-11] One CR per wording edit: this stalls STE rewrites, which run row by row in batches. Better: a batch wording CR with one diff list and one approval.
M3-3 [spec P4 D.3.2 S-21] Dropping the advisories: the fields relied on blocks-lifted, handoff-current, deferred-work-carried and feedback-unanswered. Better: read each repo's gate history and turn the advisories that fired on by default.
M3-4 [spec P4 D.3.2 S-32] Discharge needs trusted current evidence, and legacy evidence never counts, so every risk settled in tamheed will block risks-discharged. Better: a legacy-settled status that does not block and is never "verified".
M3-5 [spec P4 D.3.3 P-07] A path-keyed per-machine config finds no project in a new per-item worktree. Better: resolve by the git common dir or the remote URL.
M3-6 [spec P4 D.3.3 P-10] Fail-closed hooks over a tailnet stop all work when the home server is down. Better: fail closed only on claim, push and merge paths, and let edits continue with a notice.
M3-7 [spec P4 D.3.1 M-19] The mirror sees only pushed commits, and Field project A baselines came from local HEAD. Better: the connector sends local commit facts with the claim, marked unverified until pushed.
M3-8 [spec P4 D.3.4 S-12] Integer ids: keep typed display keys per type, and use integers internally only.
M3-9 [spec P4 D.3.2 Q-19] Re-filing feedback publicly risks leaking private field text. My rounds trim it before anything goes public. Better: the importer redacts, and the operator approves the redacted text.
M3-10 [memory] Q-21: server-side upgrades are fine, but connector updates stay on the host, and the stale tool listing after a reload is a host fact (an earlier tamheed release). Keep a short connector note with a restart step.
M3-11 [memory] S-35 partial updates must keep RFC 7386 merge on custom field maps. The 6.9.0 path (declare → census → fix in ONE batch) depends on it.
M3-12 [memory] P-12 (three skills, discipline in refusals) is supported by evidence: in the 5.1.0 measurement, none of the discipline skills fired in a crowded host.

**M4. In-flight work and state**
M4-1 [repo] plugins/tamheed/db/store.py: refuse to import while any of these exist: a held lock, a `.writing` temp, an `.unflushed` sidecar, or uncommitted package files. Require package_close, package_verify and a commit, then import from that sha with a sha256 per file.
M4-2 [reasoning] Pending approvals (Proposed lessons, feedback, DEC/ADR, unanswered slate questions): as attachments, open questions become dead files. Import them as approval requests.
M4-3 [repo] plugins/tamheed/db/schema.sql: unverified state covers Review items, a latest Pending/Partial/Not-met verdict, and Pending tests. Map these to Resolved or Active, with the verdict shown as legacy.
M4-4 [repo] plugins/tamheed/db/schema.sql: execution_plans are per slice and have a lifecycle, and approved ones import as agent-asserted. The loop's ITERATION journal lines have no target, so report them.
M4-5 [repo] plugins/tamheed/references/governance.md: the server never writes skill files; the agent wrote promoted skills into the repo. The connector must adopt those files, not write duplicates.
M4-6 [memory] Scripts: Field project A generators read exports, and Field project B batch scripts write. Each registered `local-tool` row needs a named replacement (read tool or write tool) in the fidelity report.
M4-7 [memory] review.html and the CSVs stay in the repo and look current to an agent. The switch should remove them or stamp them "archived".
M4-8 [reasoning] git history: row history lives in git commits of JSONL, not in PE. As-of reads before the import must point to the archive commit.
M4-9 [memory] Hooks: the tamheed SessionStart hook and the user-level TAMHEED_HOOK_LOG env stay unless removed. Never run both hook systems in one session.
M4-10 [memory] Settings: write an explicit project `"tamheed@tamheed": false`, remove the marketplace declaration, uninstall the record on EVERY machine, and check for a user-scope record first.
M4-11 [memory] Windows: the LF canon (the eol=lf rule came after hashes differed), read-only git objects on worktree removal, shell-mangled scripts, cp1252 consoles. Per-item worktrees multiply each of these.
M4-12 [reasoning] Docker on Windows with bind-mounted worktrees is slow and path-length sensitive. Spike S6 must measure worktree create/remove and hook latency.

**M5. Coexistence and rollback**
M5-1 [reasoning] Phase 0: guard that a repo never has tamheed enabled AND the connector at once (extend the M9 connector check).
M5-2 [repo] plugins/tamheed/server/tamheed_server.py: the freeze needs a tamheed release (a frozen header that the server refuses writes on). Without it, the freeze is only advice.
M5-3 [spec P3 H.3.2] Lifting the freeze on a failed switch is correct. The re-import must diff against the last final import, so rows written after the lift are never lost silently.
M5-4 [spec P4 D.3.5 P-03] Weeks later there is no way back: fix-forward only, and sprints, claims, Production Bugs and hours have no tamheed home. Either say "return = archive plus manual re-entry", or build a reverse export for the mapped subset.
M5-5 [memory] Keep the archive readable with a tamheed version pinned in an isolated config dir. A normal pin moves every repo through the shared clone.
M5-6 [memory] Non-migrating repos still need tamheed releases, and the parked plan carries migration 013. Freeze schema changes between a repo's first preview and its archive, or the importer must support each schema.
M5-7 [reasoning] Switch at a slice boundary (no WBS In-progress or Review). The freeze window then costs no work.

**M6. Acceptance anchor (D-181)**
M6-1 [reasoning] I recommend Field project B. It has a GitHub remote (mirror and PR checks work), live slice branches, heavy slates (the largest operator-effort risk) and declared custom fields. It also tests the cross-machine path.
M6-2 [reasoning] Use Field project A as the fidelity stress, not the anchor. It has the longest history, the widest family use and is on Windows. Its "report only a failure" posture would also hide operator effort.
M6-3 [memory] Counterpoint: Field project B keeps long slice branches, so a wait measured to the merge fails on branching style, not on the product. Measure from PR-ready to the Verifier's verdict.
M6-4 [repo] plugins/tamheed/db/schema.sql: the baseline CAN measure:
- Review-transition → Met-verdict lag (occurred_at, recorded_at);
- forced-override and gate-decision frequency;
- defects reopened;
- Met later followed by Not-met (a false-green proxy);
- slate round sizes.
M6-5 [memory] It can also replay gates with the current engine over the history, as my field replays did, to find past gate misreads like the one fixed in 6.2.1.
M6-6 [reasoning] It CANNOT measure operator minutes (never recorded), merge-based waits, sandbox runs or LLM cost. Log operator time by hand for two weeks before the switch.
M6-7 [reasoning] D-190's skeleton on the product's own repo proves no field fit. Run one imported Field project B story from claim to Closed before the full build.

**M7. Verdicts**
M7-1 [reasoning] Preview imports: WILL WORK from a closed, committed snapshot at a pinned schema. UNPROVEN while packages exist per branch.
M7-2 [reasoning] Fidelity report: WILL WORK as output. UNPROVEN that it fits the 30-minute bar.
M7-3 [reasoning] Final import: UNPROVEN, because it depends on the freeze.
M7-4 [repo] plugins/tamheed/server/tamheed_server.py: Freeze: WON'T WORK today.
M7-5 [memory] Connector switch: WILL WORK for repo files. UNPROVEN for per-machine and user-scope leftovers.
M7-6 [repo] plugins/tamheed/server/tamheed_server.py: Archive: WON'T WORK as "read-only through tamheed". It WILL WORK as a tagged commit plus a zip.
M7-7 [reasoning] Flow start: WILL WORK.
M7-8 [reasoning] Source Alias: WILL WORK for lookup. WON'T WORK for prose ids or split requirements without a display-key rule.
M7-9 [reasoning] "Agent-asserted, unverified" approvals: WILL WORK as a label. The re-approval cost is UNPROVEN.
M7-10 [reasoning] Legacy never satisfies gates: WILL WORK as a rule. WON'T WORK for the imported baseline's readiness without a legacy-settled status.
M7-11 [spec P5 row 20] Resume by type and state: UNPROVEN, and the Review → Closed row contradicts it.

**M8. Enhancements, ranked**
M8-1 [repo] plugins/tamheed/db/store.py: a tamheed freeze-and-export release. It refuses writes when frozen, then runs close, verify and commit, and writes a manifest with sha256 and the schema version.
M8-2 [reasoning] A census of package data across all branches and worktrees before every preview.
M8-3 [reasoning] The complete table from M2-15, tested on lab/ and on both field copies.
M8-4 [reasoning] A legacy-settled gate status, with release scope covering new work only.
M8-5 [reasoning] Typed display keys for every type.
M8-6 [reasoning] Batch re-approval over a content-hash set, with one diff view.
M8-7 [memory] A headless-agent rehearsal on each import copy (resume, claim, verify one item) before the switch, the way my briefs were rehearsed.
M8-8 [repo] plugins/tamheed/server/tamheed_server.py: run gate_run and readiness_check on the import copy, and put the before/after results in the fidelity report.
M8-9 [memory] A switch dry run on a scratch clone per machine, with a probe that the session lists no tamheed tools.

**Pros and cons**
[reasoning] Pro: repeatable previews and a fidelity report match how tamheed's own migrations worked (staged, backup, confirm).
[reasoning] Pro: archive-after-switch and freeze-lift-on-failure have the right order.
[reasoning] Pro: legacy evidence never counting removes the agent-Met false greens.
[reasoning] Con: the design assumes one store per repo, while tamheed keeps one per branch.
[reasoning] Con: the design assumes a freeze that tamheed lacks, and there is no return path.
[reasoning] Con: re-verification and re-approval load lands in the switch week and may break the 30-minute bar.

**Could not verify**
[reasoning] Live Field project A and Field project B data (in-flight items, unpushed commits, branch packages, CI), Docker on Windows, the hook shell on Windows, and where the home server runs.

FLEET-DONE m2-tamheedlight-202612031651-rpc8 ok

## Verification of the final round, all three reviewers (2026-12-03)

An independent read-only check tested every defect claim in this file, in the Codex final round 3 (`07-review-codex.md`) and in the OpenCode round 3 (`08-review-opencode.md`) against the specs. [repo] and [memory] lines about the original tamheed were not checked, except the two spot checks above. Owner: B = builder fix, O = operator decision.

| Claim | Verdict | Owner | Evidence, short |
|---|---|---|---|
| Codex A19-1: imported ordinary Task deadlocks with its parent | Real | B | PM §6.5 and PD H.3.2 demand a new claim, PR and merge for a Task; §4.4 gives only chore Tasks their own claim; §4.3 needs every child Task Closed before Resolved |
| OpenCode A19-2: imported item already merged has no route | Real | B | No "already merged" or ancestor route in PM or PD |
| tamheed M2-1, M7-11: old map row 20 imports Review as Task Closed | Real; proposed fix wrong | B | A Task has no Resolved state; target is In Progress under the parent |
| tamheed M1-5, M2-15: no complete family mapping exists | Real | B | Only the stale `tamheed-analysis/06` §3.2; rows 2, 21, 25, 26, 30, 35 are overridden by decisions |
| tamheed M2-14: Bugs without a story parent | Partly | O (D-45, D-64) | Gap real; proposed slice/phase parents break D-64 |
| tamheed M5-3: first imported copy after a failed switch | Partly | B | What happens to the old copy and writes on it is unspecified |
| tamheed M5-4: no return path after the archive | Real | O (D-40) | Nothing in H.3 or D.3 |
| tamheed M3-4: tamheed-settled risks may block gates | Partly | O (D-171) | Depends on the undefined risk-state map |
| tamheed M3-5: worktree to project resolution | Partly | B | C.2.9 keys config per machine; worktree lookup unspecified |
| tamheed M3-8, M2-10: legacy ids in prose | Partly | O (C23) | Alias resolution of `OQ-` markers unspecified |
| tamheed M3-1: slates need more than approval forms | Partly | O (S-52 call) | Field need is the reviewer's memory |
| Codex A22-1, OpenCode A22-1, A22-2: H.7 scoring | Real | O (D-181, D-194) | No rule for open waits in the median, no rule for which weeks must pass, audit minimum 5 fails small releases |
| Codex A6-1: "observed" deploy from a registry digest | Real | B (C100) | PM §6.5.1 accepts a registry read |
| OpenCode A6-1: unapproved tag | Partly | O (D-123, C31) | Hook refuses; nothing blocks deploy or next Go after one |
| OpenCode A6-3: revoked Change Set left partly applied | Partly | O (C102) | Deliberate; no rule restores a consistent plan |
| Codex A4-1, A4-2: catalog plus project writes | Real | B | No completion contract across stores |
| Codex A18-1: returning old M2, reused recovery code | Real | B | No fence on a returning server; recovery codes restore with the catalog |
| OpenCode A18-2: agent sessions not copied | Partly | B | Manifest names them, copy schedule does not |
| Codex A17-1, OpenCode A17-2: process-definition version | Partly | B | Claims, jobs and approvals record no definition version |
| OpenCode A13-1: Pass survives Shared Steps change | Real | B (C90) | Pins exist but "current" ignores them |
| Both A10: two passing PRs conflict after merge | Partly | O (throughput) | No false green (merge-commit pass needed); cost is rework |
| Codex A7-1: queue advice fires late | Partly | B | Target defaults to the 1-hour bar itself |
| Codex A20-1: lost-response charge | Partly | B | Settlement rule missing |
| OpenCode A11-2: rank changes uncapped | Partly | O (D-124, D-199) | Rank free by D-124 |
| Both A8: pilot cannot exercise all nine agents | Partly | O (D-197) | One story never calls RM, SM close, CU, SR |
| OpenCode A14-1: Gate A page has no builder | Partly | B | Planning artifact; a static page will do |
| Codex A21-1: step 5 proof code unnamed | Partly | B | Spike code or skeleton unspecified |
| Both: D-204 can agree on a wrong rule | Partly | B | No independent examples for gate and evidence meaning |
| OpenCode A16-2: package signing | Partly | B | No signing or notarization named |
| Codex A14-1: outage notice | Partly | B | ntfy runs on the same server |

Do not act on: tamheed M3-2 (D-137 editorial edits exist), M2-1's Resolved target, M2-14's parent rule, M3-6 (docs stay free; D-11 level 1 exists), M3-7 (D-56, D-107), M3-9 (Screener and D-68), M2-3 "no target" for kind, phase, lifecycle and skill; OpenCode A10-2's implied false green; OpenCode A6-1's "guarantee" framing.
