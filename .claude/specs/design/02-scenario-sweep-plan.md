# Scenario sweep: plan

Status: PLAN. The operator asked (2026-12-03): "think bigger and check for such cases", after finding that moving
stories between sprints was only partly specified. Goal: find every operational scenario that the process model
(`01-process-model.md`) and the decisions log do not fully handle, before the product-level design.

## Method

1. Enumerate scenarios by category (below). Each scenario = actor + object + operation + state or time + failure.
2. Check each one against `01-process-model.md` and `decisions-log.md`. Classify: handled (cite the section),
   partly handled (what is missing), not handled.
3. For each gap: a proposed resolution, tagged as a builder call or as an operator question (2-4 options,
   one recommendation). Ask the operator only where a real trade-off exists.
4. Write the catalog to `03-scenario-catalog.md`. Ask the operator the decision questions in batches.

## Categories and seed scenarios

**A. Everyday item operations.** Re-parent between Features or Epics. Move between repos (Area Paths) and between
projects. Change type (story to bug, issue to story). Split, merge, duplicate, clone. Re-rank and bulk edit.
Reassign and take over. Remove and restore. Reopen a Closed item. Scope change on an item in progress.

**B. Time: iterations and releases.** Sprint length change, days off and holidays, zero capacity, sprint overrun,
first and empty sprints. Release date slip, items moved between releases, abandoned release, partial deploy per repo,
**rollback of a deployed release**, hotfix during stabilization, hotfix merge-back.

**C. Concurrency and agents.** Offline-queue replay that conflicts with newer revisions. New commits on a PR after the
Verifier passed it. Merge conflicts, long-lived branch drift. Main agent and consumer agent editing one item.
Two hosts (Claude Code and OpenCode) in one repo at once.

**D. Project and server lifecycle.** Link, unlink, rename or move a repo. Rename, archive, delete, split or merge a
project. Move a repo to another project. **Home server (M2) replaced or its disk lost**: backup, restore,
point-in-time restore, moving a project to another server. Server upgrade whose migration fails. Process template
upgrade when items sit in a removed state. Custom field added, removed or renamed with data.

**E. Git events.** Branch deleted or renamed by hand. Force-push to the integration branch. **A merge of a verified
item is reverted on the integration branch.** Tag deleted or moved. Repo history rewrite. Mirror fetch failure,
expired deploy key. Commits with no item (hooks bypassed, a human coding directly): "untracked work".
Monorepo with several products. Cherry-picked hotfix.

**F. Agents and models.** Model outage or rate limit. **Budget exhausted while the Verifier is needed** (D-43 stops
paid models). A sub-agent misbehaves: kill switch. Prompt injection from repo content or issues.

**G. Operator availability and governance.** Operator away: approvals pile up under S1. Approval expiry, escalation,
delegation to a deputy. Revoking an approval after the fact. **A secret or personal data pasted into an item**:
purge versus append-only history and git snapshots in a public context. Audit questions ("who changed this, when,
through which channel"). Retention and archive.

**H. Consumer side.** Connector and server version skew. A host upgrade breaks hooks (D-74). The operator disables
hooks by hand. Work done outside Tamheed Agile Factory, then reconciled.

**I. Reporting.** As-of queries (the state on a past date). Reports after a cause is reclassified or an item changes type.

**J. Migration from tamheed.** A repo keeps using tamheed after a preview import (delta re-import). Import conflicts
with items created meanwhile.

**K. Release and deployment.** Several environments (staging, production). Deploy failure. Feature flags.
Several deploy targets per repo.

## Field input from the tamheed agent (2026-12-03)

Workarounds the field needed, most costly first: silent overwrite of an existing id (no create-only write), resume after pauses or compaction (no handoff record), local tools built around gaps (list values, exports, interview pages), a crash mid-flush leaving partial files, a stale lock with a dead holder, no way to remove a wrong link, no way to withdraw a wrong report, a stale dependency rewritten by hand before a move to done, status text restated in prompts going stale, stale tool descriptions until a new client process, feedback that went silent after it was reported.
Manual recoveries: unlocking a dead holder on the operator's word, forced transitions, rebuilding derived exports, refreshing diverged stock files, an upgrade way back through git restore and clean (which deletes uncommitted files), staged migration with backups, resolving leftover files after a failed flush, removing wrong install records.
NOT measured in the field (treat as open, not as handled): moving work between slices, restructuring phases, a wrong approval, parallel sessions.
