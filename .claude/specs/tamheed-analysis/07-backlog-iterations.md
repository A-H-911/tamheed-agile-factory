# Backlog and iteration model (proposal, rev 2)

Status: PROPOSAL. It extends `06-work-item-model.md`. Nothing here is decided until the operator confirms it.
The operator asked for: one backlog for the project or repo, iterations (sprints) as time boxes, and a sealed
sprint backlog per iteration that is a linked subset of the product backlog, with a lifecycle and edge-case coverage.
Rev 2 answers an advisor review: the seal now has enforcement levels, Review cannot stall work, sprint close and
phase/slice readiness are separated, and the outcome and membership model is consistent.

## 1. What Azure DevOps does, and where Tamheed Agile Factory goes further

- In Azure DevOps a sprint backlog is a live query: the items whose Iteration Path equals the sprint. Nothing is
  frozen. Moving an item out of a sprint leaves only a field revision.
- Azure DevOps uses Area Path for ownership (team, component) and Iteration Path for time (release, sprint).
- Tamheed Agile Factory keeps both paths and adds a **sealed baseline** taken when a sprint starts, plus a **membership
  event log** for every entry into and exit from a sprint. D-21 makes Azure DevOps a model only, so this is allowed.
- The tamheed column `iteration` counts plan revisions. It is renamed **Plan Revision** (06 §3.5).

## 2. Concepts

| Concept | Definition |
|---|---|
| Product backlog | One ranked list per project (tenant, D-09). Levels: Phases (Epic), Features, and the requirement backlog (User Story, Bug, Spike). |
| Area Path | One area per linked repo, plus optional components. A per-repo backlog is a filtered view, not a second list. |
| Iteration mode | Per project: **Flow** (no sprints, continuous, like the original tamheed) or **Sprint**. |
| Iteration | A time box with a path, start date, end date, goal and state. Kinds: Release (optional parent) and Sprint. |
| Sprint backlog | The current members of one sprint. A linked subset of the product backlog. Items are never copied. |
| Membership event | One row per change: added, removed, carried in, dispositioned. Current membership is derived from the events. |
| Baseline | Written once at seal, never changed: member ids and revisions, their estimates and ranks, and the ids and revisions of their acceptance Test Cases. |
| Seal level | Per project setting that decides what a change to a sealed sprint needs (section 5). |
| Definition of Ready (DoR) | Per-project rules an item must pass to be sealed in. Default: Source fields set, at least one Ready acceptance Test Case, an estimate. |
| Definition of Done (DoD) | Closed (verified by an actor other than the claimer). Resolved (claimed) is not done. |

## 3. Who may be a sprint member

- **Members:** User Story (all kinds), Bug, Spike. These are the requirement-backlog types in 06 §3.5.
- **Follow the parent:** Tasks (children) and acceptance Test Cases (Tests links) belong to their parent's sprint. A Task in another sprint than its parent is flagged.
- **Not members:** Epic, Feature (scheduled by phase and release, not by sprint), Decision, Risk, Constraint, Change Request, Lesson, Issue.
- **Impediments:** an Issue of kind Impediment is not a member. It links to the members it blocks (Predecessor) and shows on the sprint view as a blocker.

## 4. Iteration lifecycle

```text
Planned ─▶ Planning ─seal (operator gate)─▶ Active ─end date (server)─▶ Review ─close (operator gate)─▶ Closed
   │           │                              │                          │
   └───────────┴────────── cancel (operator gate) ───────────────────────┴─▶ Cancelled
Sprint N+1 may be Planning while N is Active, and may be sealed while N is in Review.
```

| State | Meaning | Allowed changes |
|---|---|---|
| Planned | Dates exist. No commitment. | Edit dates and goal. |
| Planning | The Planner proposes members against capacity and the DoR. | Add and remove members freely. No baseline. |
| Active (sealed) | Baseline frozen. Work runs. | Changes per the seal level (section 5). The baseline never changes. |
| Review | The end date passed. The Verifier checks every Resolved member. Each open member gets one disposition. | Verdicts, dispositions, and work on members (late work is marked late). No new members. |
| Closed | Read-only for ever. | Corrections only by compensating journal events. |
| Cancelled | Ended early. Open members get the outcome Cancelled and return to the backlog. The baseline stays. | None. |

**Who moves the states.**
- The server moves Active to Review at the end date (project time zone).
- If the server was down at that moment, it applies the move at start-up and journals both the due time and the applied time.
- Seal, close, cancel and a change of dates after seal are operator gates. The approval channels are D-12 and D-34.
- The server sends a reminder when a sprint stays in Review past a set number of days. It never closes a sprint by itself.

**No stall.** Review is not a blocking state.
- Agents keep working on the members of the sprint in Review, and that work is marked late.
- The operator can seal N+1 while N is in Review. Carried items then move into N+1, and work continues there.
- At most one sprint is Active per cadence. At most one sprint is in Review.

## 5. Seal levels: what a change to a sealed sprint needs

The operator chose strict defaults with configurable levels elsewhere (D-10, D-11, D-14). The same pattern applies here.

| Level | Add a member (unplanned) | Remove a member | Change a member's scope (its acceptance Test Cases, its estimate, its statement) |
|---|---|---|---|
| **S1 Strict (default)** | Operator approval | Operator approval | Operator approval |
| S2 Approved by reason | Agent reason, journaled, flagged unplanned. The operator sees it in the next brief. | Agent reason, journaled | Agent reason, journaled, reported as scope drift |
| S3 Change control | A Change Request (Scope Change, Adds) | A Change Request (Removes) | A Change Request (Modifies) |

- In every level, the change is a membership event or a revision with actor, time and channel, and the baseline stays as it was.
- An exception for urgent bugs: under S1, a Severity 1 Bug may join at once as "unplanned urgent". The operator approves or rejects it afterwards, and rejection returns it to the backlog.

**What the hard block (D-10 level 2) checks.**
- **Sprint mode:** an edit or commit in a consumer repo needs an active work item. That item must be a member of the Active sprint, or of the sprint in Review. The work item's Area Path must match the repo.
- **Flow mode:** the active work item must be Approved or Active on the product backlog.
- On level 1 hosts (D-29), the same check runs as a nudge, and the server refuses state changes that break it.

## 6. Membership outcomes

Each membership ends with exactly one outcome:

| Outcome | When | Needs |
|---|---|---|
| Done | The item is Closed (verified) while it is a member. | Nothing more. |
| Carried | At close, it moves into the next sprint (a new carried-in event there). The carry counter increments. | Disposition at close. |
| Returned | It goes back to the product backlog, unscheduled. This also covers a removal during Active. | The seal level rule for removal (section 5) when it happens in Active. |
| Split | The finished part closes as Done. The rest becomes a new item linked **Split From** the original. It goes to the next sprint or the backlog. | Disposition at close or during Active, under the scope-change rule of the seal level. |
| Cut | The item leaves scope for ever (state Removed). | A Change Request with a Removes link, in every seal level. Moving a member to Removed without one is refused. |
| Cancelled | The sprint was cancelled. The item returns to the backlog. | The cancel gate. |

## 7. Sprint close versus phase and slice readiness

- **Sprint close is time-based.** The close gate needs:
  - Every member has an outcome.
  - No member counts as Done unless it is Closed (verified).
  - The sprint report exists: baseline vs final, unplanned work, scope drift, carry counts.
- **Phase (Epic) and slice (Feature) readiness are scope-based** (D-22, 06 §3.8). They run when an Epic or Feature moves from Resolved to Closed, independently of sprints.
- A Feature can close in the middle of a sprint when its subtree passes. The sprint report lists the Features and Epics that became closable.
- Slice = Feature stays correct with sprints. A slice is a scope increment and may span several sprints. A sprint may touch several slices.
- **Imported tamheed projects** (F-12) start in Flow mode, because tamheed has no sprints. The operator can switch to Sprint mode later. The first sprint then starts in Planning over the current backlog.

## 8. Edge cases

1. **Urgent unplanned bug:** joins at once under S1 as "unplanned urgent", and the operator approves it afterwards (section 5).
2. **Removal during Active:** outcome Returned, under the seal level rule.
3. **Re-estimate during Active:** a scope change under the seal level. The baseline keeps the old estimate, and the report shows the drift.
4. **Acceptance Test Case added, superseded or removed after seal:** a scope change under the seal level. A Ready Test Case is read-only (06 §3.6), so a change is always a supersession and is visible.
5. **Claimed but not verified at the end date:** not done. The Verifier checks it in Review. Then it gets an outcome.
6. **Verified late, during Review:** counts as Done for that sprint. The report marks it late with its timestamp.
7. **Reopened after Done in an earlier sprint:** the earlier sprint keeps Done. The reopen joins the current sprint as unplanned work, or goes to the backlog.
8. **Removed and re-added in the same sprint:** two membership events. The event log keeps both.
9. **Carried many times:** an advisory at 3 or more carries.
10. **Task in another sprint than its parent:** flagged. Tasks follow the parent by default.
11. **Sprint cancelled:** outcome Cancelled for open members. The baseline and events stay.
12. **Dates changed after seal** (extension or early end): an operator gate. Journaled.
13. **Server down at the end date:** catch-up at start-up, with both times journaled (section 4).
14. **Item's DoR breaks after seal** (for example its acceptance Test Case is superseded): advisory, not removal.
15. **Concurrent changes:** optimistic per item and per sprint (D-31).
16. **Overlap:** one Active sprint per cadence. N+1 may be Planning during N, and sealed while N is in Review.
17. **Flow to Sprint switch, and back:** an operator gate. Switching back to Flow requires no Active sprint.
18. **A sprint across repos:** one sprint covers all repos of the project. Area Path filters per repo.
19. **Time zones:** all sprint dates use the project time zone.

## 9. Roles

- **Planner:** proposes the members in Planning, against capacity and the DoR.
- **Main agent:** seals, closes and cancels, only after the operator's approval (D-12, D-34).
- **Verifier:** runs the Review pass and proposes outcomes.
- **Curator:** turns the retrospective into Lesson items.

## 10. Store sketch (on D-25)

- `iteration(id, project_id, path, parent_id, kind, cadence_id, start_date, end_date, goal, state, sealed_at, sealed_by, baseline_digest, review_at, closed_at)`
- `iteration_member_event(seq, iteration_id, item_id, event, planned, urgent, reason, actor, channel, approval_ref, at)`: append-only. `event` is added, removed, carried_in or dispositioned (with the outcome).
- `iteration_member` (view): the current members, derived from the events.
- `iteration_baseline(iteration_id, item_id, item_revision, estimate, rank, acceptance_case_ids, acceptance_case_revisions)`: written once at seal.
- New link type in 06 §3.7: **Split From / Split Into** (Tamheed Agile Factory, directed, same WIT).

## 11. Open questions for the operator

1. Product backlog scope: one per project with Area Path per repo (recommended), or one per repo.
2. Iteration mode: Flow or Sprint, chosen per project (recommended), or Sprint mode always.
3. Seal level default: S1 strict (recommended, matches D-10, D-11, D-14), S2, or S3.
4. Cadence: one fixed-length cadence per project (recommended), free dates per sprint, or several cadences per area.
5. A Release level above sprints in v1: no, later (recommended), or yes.
6. Estimates for agent work: story points only (recommended), hours, or none in v1.
