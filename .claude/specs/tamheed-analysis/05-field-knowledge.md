# Field knowledge that git does not hold

Source: the I9 agent on the Windows PC, under a read-only query contract (3 queries, 2026-12-02). Verified and corrected by the tamheed agent (the agent that owns the tamheed project memory), see the last section.
I9 read the tamheed operator memory notes, the local install records and the field feedback files.
Tags: [repo] = I9 read it in a file. [memory] = operator history or I9's notes.
This file is sanitized for a public repo: no paths, no ticket numbers, no private report text.

## Consumers (2026-12-02)

| Consumer | tamheed version | Status |
|---|---|---|
| Field project A | 6.9.0 | Active. Migrated from Keystone v3 to tamheed v4. |
| Field project B | 6.9.0 | Active. Its working clone lives on another machine. |
| tamheed (itself) | install record 6.4.0, behind its own source | Active |

No other repo on the Windows PC enables the plugin. The fields number their FB- rows independently, so the ids overlap. Always prefix the project.

## The 10 most severe problems (I9's ranking)

1. **Silent overwrite.** `entity_upsert` updated an existing id when the agent meant to create a row. One SC- row lost three columns and was restored from CSV. 6.9.0 added an opt-in `create` flag. An agent that omits the flag can still overwrite.
2. **Data loss in the migrate file swap** (6.4.0 and older). Field assurance found it on copies. Fixed in 6.5.0.
3. **Requirements re-advance after a set-back.** A trigger re-advances them on load. Still open, parked for 6.10.0.
4. **Wrong plugin version loads.** A user-scope record wins over the repo record. The repo record lags until someone runs an update.
5. **Agents bypass the tools** with ad-hoc scripts that read the package. One operator forbids this. Agents did it twice. The other field runs about 19 registered scripts around `entity_export` and `slate_export`.
6. **Interview-page (slate) limits blocked work**: an 8000-character cap, lost line breaks, phone-width overflow. Fixed in 6.9.0.
7. **Stale session state.** After a reload, resume or compaction, the session keeps the old tool descriptions. This is host behaviour.
8. **Lock trouble**: stale locks and copied locks. 6.5.0 tied the lock to machine-id.
9. **Skill text steers agents wrong**: a kickoff offered for a slice that already started, ambiguous columns, a false sentence in a brief.
10. **Release overhead and platform friction.** Every release needs a field brief per consumer, pinned by sha256, a headless rehearsal (about 5-10 USD), and an upgrade the operator runs. On Windows, heredocs mangle `\n` and CRLF breaks hashes.

## Capability use (a count of mentions in one consumer's record, a proxy, not call counts)

- **Tools:** readiness_check 274, gate_run 265, entity_query 217, package_verify 159, entity_upsert 114, entity_export 79, trace_query 71, work_bind 69, export_html 58.
- **Skills:** slice-kickoff 17, integrity-check 14, slice-review 12, orient-resume 10, package-writes 9, skill-promote 9.
- **The second consumer** uses slate_export heavily (slates of 87+ cards) and entity_export feeding scripts.
- **No mentions:** loop-iteration, loop-guard, drift-register, phase-close, release-close-out, progress-sync, register-liveness, generate-report, defect-triage, package-onboarding, package_adopt.
- **The unattended loop** was never proven end to end in the field. It ran only on fixtures.

## Lessons (rulings from the operator memory)

**Data integrity**
- Flush only changed files, each through a temp file and an atomic replace. Report a partial flush.
- Check existing file suffixes before adding one. A `.tmp` cleanup would have deleted a crashed migration's only copy.
- Test migrations on copies of field data before release. The git commit is the only rollback.
- A copied lock names the live holder, and a crash can leave a lock behind. Close in `finally`. Treat a copied lock as a stray.
- Callers must not be able to forge `system:` rows. A hand retirement of a lesson needs the operator's word.

**Agent behaviour**
- A client reads the registered tool description, not the docstring. A resumed session keeps old descriptions. Put each contract in the registered text.
- Ask what text taught a misuse before you blame the agent. Verify an agent's claim before you record it.
- A rule must be satisfiable. One observation is not a mechanism. Measure a dependency before you build on it.
- Discipline skills did not fire in a crowded host (33 plugins enabled). Prompt-only discipline is unreliable.

**Operator control**
- Rulings locked in an interview are executed, not reopened.
- When blocked, interview with 2-4 options and a marked recommendation. Never end on "waiting on you".
- The operator rejects a first plan that has no devil's-advocate review. Run that review before the first approval request.
- One operator word per beat, naming commit and push. Release and briefs each need a separate word.
- Show screenshots before building on a visual design.
- Report every rehearsal or review surprise before the release question.
- Paid runs state a USD cap up front.
- Plain controlled English: 25 words or fewer per sentence, no semicolons, a fixed vocabulary, lint-enforced.

**Install and upgrade**
- Install per repo, never at user scope. Measure host CLI behaviour on the current build.
- Pin each field brief to a commit and a sha256. Rehearse it headless on a scratch clone.

**Release process**
- No release until every plan in the batch is done, then an acceptance pass on the merged state.
- Read main's own CI run after every push. Sweep all READMEs every release.

**Windows and macOS**
- Write scripts as files on Windows. Normalize to LF before hashing. Git objects are read-only, so a recursive delete needs an error handler.
- The macOS lock path needs its own CI legs. Browsers share one storage origin for all `file://` pages.

## Essential, reversed, dropped (operator record)

- **Essential:** the always-loaded pointer, the obligations table and the bound lessons. The v4 entity model (claimed vs verified, evidence-chained verdicts, waivers, typed events, typed relations, single writer). Operator-approved lessons that bind.
- **Reversed:** the user-scope install (removed twice). In 5.0.0 the 16 stock prompt files became `/tamheed:<name>` slash skills, and the always-loaded note was KEPT (corrected by the tamheed agent). In 6.0.0 prompts moved back into the store as PRT- rows.
- **Dropped:** Graphify (studied, not adopted). A noisy missed-places script.

## The parked 6.10.0 plan

- **Problems:** the trigger that re-advances a set-back requirement. Ambiguous loop texts: free-text stop reasons, uncommitted package data after a stop, an open waiver that absorbs new crash defects.
- **Changes:**
  - Drop the trigger, and move the cascade into the audit write, journaled.
  - The loop picks only Approved items in order. Nine fixed stop words. A package-only commit at the end.
  - Pending placeholders.
  - Fix 17 doc contradictions, then run a 150 USD rehearsal of all 28 skills.
- **Status:** never approved. One question waits for a field replay: does an agent's "Met" advance a requirement?
- **Design fact for Tamheed Agile Factory:** today there is no shared server. Each repo starts its own stdio server. The record is JSONL in git under a machine-tied lock. Multi-tenancy changes all three.

## Verification by the tamheed agent (2026-12-02)

The operator named the tamheed agent as the knowledge source (D-60). It checked the claims above under the same read-only contract.

**Corrections and precision**
- Silent overwrite was Field project A FB-034. 6.9.0 added the opt-in `create: true` plus a write marker (inserted, updated, unchanged).
- The migrate swap data loss was found by the maintainer's own assurance on copies, not reported by a field.
- The requirement re-advance (F9) came from loop rehearsal 248 on the lab fixture, not from a field. Its fix plan is parked and unapproved.
- User scope winning was measured on 2026-10-09. The per-repo project-scope install is the posture since plan 216. A user record came back and was removed again on 2026-11-15.
- "Agents bypass the tools" is too loose. The fields build local tools on purpose, and tamheed governs them as operator-confirmed local-tool feedback rows.
- Stale descriptions, precisely: a resumed or compacted session keeps the tool listing its process recorded. Reloading plugins restarts the server, not the listing.
- Locks: Field project A hit a stale lock with a dead holder (findings_25, 4.9.0). The "copied lock is a stray" lesson came from the maintainer's scratch copies.
- Release overhead is a maintainer cost, not a field problem. The CRLF fix is a `.gitattributes` `eol=lf` rule.
- Prompt-only discipline, with figures: with 33 plugins on, 389 of 490 skill descriptions arrived name-only, and none of the seven discipline skills fired in an Field project A round (5.1.0). The response: those skills were hidden from the menu, and the note and tool results now name the skill to load.
- Graphify: co-edit recall@10 was 0.072 against 0.472 for git co-change, so it was removed. The missed-places script was dropped, but its CLAUDE.md rule stays.
- The unattended loop evidence is one headless rehearsal on the lab fixture (5 passes, 4.41 USD). No field ran it.
- Usage of `package_adopt` and of the scenario skills: the tamheed agent cannot confirm either way. No usage census exists.

**Missing knowledge it added**
- Claimed versus verified: Review never counts as done, and a proposed decision is never shown as approved.
- ADRs and approved acceptance criteria are superseded, never edited (trigger-enforced).
- Waivers are reported as waived, never silent. `force` needs the operator's words and audits itself.
- Byte-canonical JSONL: an idle open and close gives zero git diff. Since 6.3.0 the flush writes only changed files, atomically.
- Migration is explicit and staged (preview, operator backup, confirm). Opening an old store is refused.
- Field project A hand-built a 3,594-line resume file. That led to the handoff journal kind and the resume block (5.1.0).
- **List-valued fields are needed.** Field project B joined 121 list values with `+` to fit a declared set of 15 (6.9.0, ADR-0007). An Azure DevOps style model must plan list-valued fields from the start.
- Measure, do not quote: a vendor doc sentence was wrong for a neighbouring case. Clients read the registered tool description, not docstrings.
