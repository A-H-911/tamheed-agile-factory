# Boards, releases, teams and metrics

Status: PROPOSAL

It extends `06-work-item-model.md` and `07-backlog-iterations.md` and changes neither file. Nothing here is decided until the operator confirms it.
Inputs: `decisions-log.md` (F- and D- rows are binding), 06, 07, and Microsoft Learn pages read on 2026-12-02 (keys in "Sources").
Azure DevOps (ADO) is a model only (D-21). Where Tamheed Agile Factory goes further, the text says so.

## Summary

1. Boards are views over the 06 states. A column maps to states, and a move on a board is the same server transition as an MCP tool call.
2. One board per backlog level (Phases, Features, Requirements) plus a sprint taskboard. In v1 each column is exactly one state set, so no column exists without a 06 rule behind it.
3. The Resolved column is named "Claimed" and the Closed column "Verified". The claimer can never drag a card from Claimed to Verified.
4. Column WIP limits are advisory, as in ADO. The server enforces one limit: active claims per agent session.
5. Swimlanes come from ordered rules (Expedite for Severity 1 and urgent items, then one lane per repo). Lanes are derived, never stored.
6. Column exit criteria are the 06 transition rules, shown on each card. They are not called "Definition of Done" because 07 already uses that name.
7. A Release is a separate record per repo, not a work item type and not an iteration. ADO also has no Release work item type.
8. Release records follow git flow (F-16): a release or hotfix branch opens one, a tag on main ships it, and the version is semver.
9. The release scope is computed from commits between two tags. A Shipped In table, not a work link, ties each item to the version that shipped it.
10. Shipping needs blocking readiness checks with populations (D-22) and an operator Go approval before the tag. Release notes come in English and Arabic (D-19).
11. Members are the operator, consumer agents (one actor per connector, sessions below it) and the Tamheed Agile Factory sub-agents. No team concept in v1 (D-02).
12. Only the Verifier sub-agent or the operator may set a verified state. CI writes test verdicts only. A consumer agent writes no acceptance verdict and never verifies, so two sessions of one connector cannot verify each other.
13. Agent capacity in v1 is three numbers: parallel claim slots, a cost budget, and the operator calendar. Velocity in verified points guides the commitment. No hours.
14. Metrics are derived from revisions, membership events, verdicts and cost events. Velocity counts verified points only. Claim-to-verify time and verification failure rate are new agent metrics.
15. Twelve operator questions close the file. The first three decide the release model, the consumer branching model and who may verify.

## 1. Boards and Kanban

### 1.1 What ADO does

- "Each product and portfolio backlog corresponds to a board." [K1]
- Columns: "The default columns map to the workflow states of the work item types that appear on the board." [K1] "Map each workflow state to a column. Unmapped states don't appear on the board." [K3] Completed "Can only map to the last board column." [K3]
- WIP: "WIP limits set soft constraints on the number of items allowed in each board column. You can exceed these limits, but the board highlights the column count so your team can take action." [K2] A starting rule is "two to three items per team member in a stage" [K2].
- Split columns "divide each column into Doing and Done" and help "implement a pull mechanism" [K3]. How split halves count toward WIP is not stated in the pages read.
- Swimlanes: "You can use up to 50 swimlanes" [K4]. Swimlane rules route items by field criteria, "Up to five rules per lane", "A maximum of 25 rules in total per board", "Only AND conditions are supported" [K4]. The default lane cannot take rules [K4].
- Column Definition of Done is plain text that users read in a tooltip [K3]. Nothing in K3 says it is checked.
- Cards: fields, style rules ("Rules apply in the order listed"), tag colors, annotations [K5]. A limit on style rules or columns is not stated in the pages read.
- Taskboards "are sprint-scoped and track the tasks defined for a specific iteration" [K1]. Group by stories or people [K6]. A task moved to Done gets Remaining Work set to 0 [K6].
- Board configuration is per team: "You can't define a single board configuration for use by multiple teams." [K1] Board Column, Board Column Done and Board Lane are stored fields that "can change when another team updates the same item from its board" [K4].

### 1.2 Board per level, and the column matrix

Table columns = board columns, left to right (mirrored right to left in the Arabic UI, D-19). Cells = states from 06 §3.10. Removed is off every board.

| Board | New | Parked | Ready | Active | Claimed | Verified |
|---|---|---|---|---|---|---|
| Phases (Epic) | New | (none) | Approved | Active | Resolved | Closed |
| Features (Feature) | New | (none) | Approved | Active | Resolved | Closed |
| Requirements: User Story | New | Deferred | Approved | Active | Resolved | Closed |
| Requirements: Spike | New | (none) | (none) | Active | Resolved | Closed |
| Requirements: Bug | New | Deferred | (none) | Active | Resolved | Closed |
| Sprint taskboard: Task | To Do | (none) | (none) | In Progress | (none) | Closed |

- Every board state has exactly one column. Parked is collapsed by default.
- Task state names are unread in ADO (06 §3.6). The taskboard uses the three states 06 says a Task needs. On the taskboard the last column is labeled "Done", not "Verified": Task Closed is a claimed state, and only its parent is verified (06 §3.6).
- Taskboard rows are the sprint members (User Story, Spike, Bug). Their Tasks are the cards. Group by actor is a second view [K6].
- Off-backlog types (Decision, Risk, Issue, Constraint, Change Request, Lesson, Test Case) have no board in v1. An Impediment shows as a blocker badge on the cards it blocks (07 §3).
- **Recommendation:** in v1 a column cannot be added, split or mapped to a subset of a state. Labels are editable (English and Arabic). Reason: a custom column or split half has no 06 transition behind it, so it would need a stored Board Column field with its own revisions and rules. ADO shows that such fields drift between boards [K4].
- Split columns are not needed: Claimed already is the "Done, waiting to be pulled" half of Active, and the Verifier pulls from it.

### 1.3 WIP limits

| Limit | Default | Enforced by |
|---|---|---|
| Column limit (count of cards) | Off. Operator sets it per column. | Advisory: red count on the board, one line in the session brief (D-30). |
| Claimed column limit (verification queue) | Off | Advisory. When over, the main agent answers "what next" with "verify first" (D-06). |
| Active claims per agent session | 1 | Server. A claim that breaks it is refused. Configurable 1 to 3. |
| Parallel claim slots per project | Off | Server, when the operator sets it (section 3.4). |

- Reason: ADO limits are soft [K2]. The claim limit is the only one that maps to a rule an agent can break by mistake. It also keeps the D-30 brief honest: one session, one current item.
- The Expedite lane counts toward column limits, but a column limit never refuses an Expedite card.

### 1.4 Swimlanes

- Ordered rules, first match wins, as in ADO [K4]. Default rules: (1) **Expedite**: Bug with Severity 1, or a sprint member flagged "unplanned urgent" (07 §5). (2) One lane per Area Path (repo), when the project has two or more repos. (3) Default lane.
- Lanes are derived at read time, never stored. A card changes lane only when its fields change. A drag across lanes is refused with "change the field".
- Reason: a stored lane field would be a second, unrevisioned truth. The rule set is short, so ADO's rule limits do not matter.

### 1.5 Column exit criteria

- Each column shows the server rules of the transitions out of its state (06 §3.6, §3.8), as a checklist with pass, fail or indeterminate per card and the population of each check (D-22).
- An optional text note per column (English and Arabic) is advisory, as in ADO [K3].
- Name: "exit criteria", not "Definition of Done". 07 §2 already defines DoD as "Closed, verified by an actor other than the claimer".

### 1.6 Moves: one transition, two channels

- A drag in the web UI calls the same server operation as the MCP tool: transition(item, to_state, read_revision). Same rules, same optimistic check (D-31), same journal event with actor and channel.
- A refused move snaps back and shows the reason. A move into a state that needs an Approval (06 §3.8) opens the approval dialog for the operator in the web UI (D-12). An agent gets "approval pending" and the card shows a pending marker in its old column.
- A reorder in a column changes Stack Rank. That is a normal field revision (D-31).
- Board configuration (labels, limits, lane rules, exit notes) changes only from the web UI by the operator, journaled. Agents read it but cannot change it.
- Claimed vs verified on a card: Claimed shows the claimer, the claim age and the verdict status of its acceptance Test Cases. Verified shows the verifier and the verdict time. A Verified card that gets a later Not-met verdict moves back to Active (06 §3.6) and shows a "reopened" badge.

### 1.7 Flow mode vs Sprint mode (07)

| Topic | Flow | Sprint |
|---|---|---|
| Requirement board scope | All live items of the Area Paths | Default filter: members of the Active and Review sprints. A toggle shows the whole backlog. |
| Taskboard | None. Tasks show as a checklist on the parent card | One per sprint |
| Drag into Active | Item must be Approved (or Spike or Bug New) | Item must be a member. A non-member is offered "add as unplanned" under the seal level (07 §5) |
| Main chart | Cumulative flow | Burndown |

## 2. Releases and versions

### 2.1 What ADO does

- ADO has no Release work item type in the pages read (06 X5 lists the types). Releases link to work items through link types.
- "Integrated in release environment" links "a release to a work item. The system creates this type when a user enables Report deployment status to Work for a release definition." [V2] "Integrated in build" and "Found in build" link a work item to a build [V2].
- The work item field index lists Integrated in Build [V3]. No "Integrated in Release" field appears in it.
- The Deployment control "only shows the work items that are linked to a Git commit or pull request for this pipeline" and "requires configuration of a Classic release pipeline. It doesn't support linking to release stages defined for a YAML pipeline." [V1]
- Release notes: the only page found is a code sample, "a function app containing a HTTP triggered function that creates a Markdown file whenever a new release is created" [V4]. A built-in release notes feature was not found. Unread: any Marketplace extension.
- Iteration paths can nest "to support releases, subreleases, and sprints" [T2].

### 2.2 Recommendation: a Release record per repo

| Option | For | Against |
|---|---|---|
| **Release record (recommended)** | Its life follows git, not work states. One per repo, which fits D-09 (several repos per project). Keeps the backlog clean. | New table and API |
| Release WIT | Reuses states, links, boards | A version is not work. It would sit on no backlog level and need custom link endpoints in 06 §3.7. |
| Iteration kind Release (07 §2) | Already sketched | An iteration is a project time box. A version is per repo and bound to a commit. Two repos ship different versions in one window. |

- 07's optional Release iteration kind can stay as a project **time window** (a release train) later. It does not hold versions. See conflict C1.

### 2.3 Git flow mapping (F-16)

| Git event (reported by the connector) | Release record |
|---|---|
| `release/X.Y.Z` branch created from develop | New record, kind Release, state Stabilizing, version X.Y.Z |
| `hotfix/X.Y.Z` branch created from main | New record, kind Hotfix, state Stabilizing. Patch bump only |
| Readiness checks pass | Ready |
| Operator Go approval | Go. The connector hook allows the finish merge and the tag (D-10 level 2 hosts) |
| Tag `vX.Y.Z` on main | Shipped. Scope and notes freeze |
| Branch deleted without a tag, or operator cancel | Abandoned |
| Repo without git flow (question Q2) | Tag-only mode: a semver tag creates a Shipped record, with checks run after the fact |

- States: Planned (optional, created by hand), Stabilizing, Ready, Go, Shipped, Abandoned. A Shipped record is read-only. A version number is never reused.
- On a release branch only Bugs and their Tasks may get new commits. Other work on it needs an operator approval.
- A hotfix must be merged back to develop (and to an open release branch). After Shipped, an advisory stays open until the connector reports that merge.
- The server sees consumer git only through connector reports (hooks or an explicit sync tool). How much the hosts expose is open (O-05).

### 2.4 Scope and "Shipped In"

- Scope = backlog items (User Story, Bug, Spike) whose own commit or PR artifact links (06 §3.7), or those of their Tasks, are in `git log previous_tag..new_ref` of that repo. A Task commit rolls up to its parent, because Task Closed is only a claim (06 §3.6). The connector sends the range, the server maps commits to items.
- Squash merges: the PR link counts when the commit link is lost.
- The operator can add or exclude an item by hand, with a reason, journaled.
- At Shipped the server writes one Shipped In row per item (item, item revision, release). This is a table, not a work link, so G-REL and G-IDS (06 §3.8) do not change.
- An item can ship in several versions (a release and a hotfix, or two repos). "First shipped in" is the earliest row.
- New fields: **Found In Version** on Bug (string, a version of the Area Path's repo), **Breaking Change** (bool) and **Release Note** (html, English and Arabic) on User Story and Bug.

### 2.5 Readiness (blocking, each with its population)

| Check | Population | Fails when |
|---|---|---|
| rel-scope-verified | items in scope | any is not Closed. Resolved counts as open |
| rel-defects-closed | Bugs with Severity 1 or 2 Found In this version, or Found In an item in scope | any is not Closed, unless an Approved Waiver Waives it |
| rel-crs-merged | Change Requests that Add, Modify or Remove an item in scope | any is not Closed as Merged |
| rel-acs-met | live acceptance Test Cases that Test an item in scope | a latest verdict is not Met |
| rel-notes-approved | release notes in each required language | a language is missing or not approved |
| rel-ci-green (opt-in) | pipeline runs reported for the release ref | the latest run failed. Whether consumer CI results reach the server is unknown |

- An empty scope reads indeterminate and blocks Go. The operator can then cancel the record or add items.

### 2.6 Version and release notes

- The server proposes the bump: any Breaking Change = major, any User Story[Requirement] = minor, otherwise (Bugs, Enabler stories, Spikes) = patch. Hotfix = patch always. The operator confirms or overrides at Go.
- The Curator drafts the notes from scope items grouped as Breaking, New, Fixed, and under each parent Feature. It uses each item's Release Note field and falls back to the title. Arabic is drafted by a model (D-28 tier) and then approved by the operator. The notes are a stored snapshot, like a standup report (06 RPT).

## 3. Teams, agents and capacity

### 3.1 What ADO does

- "Each new project is configured with a default team named after the project." [T1] Teams select area paths, a backlog iteration, a default iteration and active sprints [T1, T2].
- "Teams can set a default iteration separate from the backlog iteration." [T2] "Iteration paths are shared among all teams that select them." [T2]
- A user can belong to several teams and sets capacity per team [T1, T3].
- Capacity "correlates to actual task time" and "Capacity takes into consideration the variation in work hours by team members, as well as holidays, vacation days, and nonworking days." [T3] It is set per sprint [T3]. "Capacity bars track the remaining work against the capacity for each team member and the entire team." [T3]
- Activity values are not listed in the pages read. T3 shows "Deployment and Development" as examples.

### 3.2 Members

| Actor kind | Identity | Count | May claim | May write a verdict | May verify (move to Closed) |
|---|---|---|---|---|---|
| Operator | The control plane login | One (D-02) | Yes | Yes | Yes, if not the claimer |
| Consumer agent | One actor per connector (D-15 token, one project). Each host session is an agent_session row below it. | One per host install per project | Yes | No. It attaches evidence (commits, test output) | No (recommended, Q3) |
| Main agent and sub-agents (Analyst, Planner, Verifier, Curator, Screener) | Built-in actors of the server | Fixed | Analyst and Curator claim their own items (Issue[Question], Lesson). Not code work. | Verifier only | Verifier only |
| CI | The pipeline (D-17 for Tamheed Agile Factory. Consumer CI is unknown) | 0 or more | No | Yes, method auto-test (06 §3.6 actor class ci) | No |

- Reason for "actor = connector": the token is the only identity the server can trust (D-15, D-26). A session id is only a label from the host. With "actor = session", a new session could verify the claim of an old one.
- Every event still records the session, the host, the machine label and the model, so per-session and per-model metrics work.

### 3.3 Teams, areas and assignment

- **Recommendation: no team concept in v1.** One operator and one fleet (D-02) form one implicit team per project, like the ADO default team [T1]. Area Path = repo (07 §2) already gives ownership: the 07 §5 hard block ties an item's Area Path to the session's repo.
- Later, a team = a named group of actors with selected Area Paths, for a larger fleet or a published product.
- **Claim:** sits on a backlog item (User Story, Bug, Spike) and covers its Tasks. It sets Assigned To = the actor, and opens a lease on the session. Allowed when the item passes the mode rule (1.7), the session repo matches the Area Path, and the session has a free claim slot.
- **Lease:** ends at Resolved, on release, or when the session heartbeat stops for a set time. A lapsed lease keeps the item Active but unclaimed, flagged "stale" on the board and in the brief.
- **Release and reassign:** when a lease lapses, the server releases the claim by rule and assigns nobody. Only the operator reassigns, in the web UI. Journaled.
- **Verify:** never the claiming actor (06 §3.1). Only the Verifier sub-agent or the operator moves an item to Closed (Q3). It reads the verdicts that it, the operator or CI wrote. A verdict from a consumer agent does not exist (3.2).

### 3.4 Capacity for AI agents

| Unit | v1 | Reason |
|---|---|---|
| Parallel claim slots per project | Yes, optional | Concurrent agents are the real throughput lever. It also caps the verification queue. |
| Cost budget per sprint (Flow: per week), in USD | Yes | D-18 tracks cost. D-28 routes by tier, so cost is the scarce input. Warn at 80 percent. At 100 percent new claims are refused until the operator raises it (Q10). |
| Operator calendar (days off) | Yes | Approvals and Review wait for the operator. Days off flatten the burndown ideal line and pause review reminders. |
| Hours per member per day, activities | No | Agent hours do not limit work. Original Estimate and Remaining Work (06 Task) stay optional fields. |
| Tokens | Reported, not budgeted | Tokens differ per model. Cost already folds them in. |

- The Planner proposes members up to the average verified velocity of the last three sprints (07 §9), within the cost budget. With no history it proposes up to the operator's number.
- **Cost attribution:** each LLM call of a sub-agent writes a cost event with the item from the active claim or task, the model and the tier (D-18, D-28). Consumer host cost is added only when the connector can read it (Q11). Reports mark cost "server only" otherwise.

## 4. Metrics and reports

### 4.1 What ADO does

- Velocity: "Velocity is always counted in the sprint when work is completed, regardless of which sprint the work item was originally planned for or its current iteration path assignment." [M1] "Items in the Proposed or Resolved states are excluded from the Completed, Completed Late, and Incomplete calculations." [M1] The chart shows 6 sprints by default and up to 15 [M1].
- Sprint burndown: sum of Story Points, Remaining Work or a count [M2]. "Total Scope Increase: The change in work from the original scope since the burndown started." [M2] The ideal trend uses "days in the sprint, and working days" [M2].
- Burnup: "Burndown charts focus on remaining work. Burnup charts focus on completed work." [M3] The widget shows a projected completion [M3].
- CFD: "The CFD shows the count of items in each board column for a selected time period." [M4] "You can select a rolling period of anywhere between 14 and 180 days." [M4]
- Cycle time: "The elapsed time from when a work item first enters an In Progress state until it reaches a Completed state." [M5] Reactivated items count from the first In Progress entry to the final Completed entry [M5].
- Lead time conflict: K1 says from "first entering a Proposed category state", M5 says "from when a work item is created". Tamheed Agile Factory uses creation time. Natively created backlog items are born in a Proposed state, so both agree for them. Imported items (F-12) use their source creation time.
- Delivery plans: "A delivery plan shows selected teams' scheduled work items by sprint or iteration path in a calendar view." [PL1] Up to 20 team backlogs [PL1].

### 4.2 The metric set

Sources: revisions (06 journal), membership events and baselines (07 §10), verdict records (06 §3.6), cost events (3.4), daily check snapshots. D = control plane dashboard (D-09 web, D-18). B = session brief (D-30). R = standup and sprint reports (06 RPT). O = OTel export (D-18).

| Metric | Definition | v1 | Where |
|---|---|---|---|
| Velocity | Story Points of members with outcome Done (Closed while a member, 07 §6). Late verification in Review counts for that sprint, marked late (07 §8 #6). Unestimated members show as a "not estimated" count, as in M3 | v1 | D, R |
| Claim debt | Points in Resolved (claimed, not verified) at sprint end | v1 | D, B, R |
| Sprint burndown | Remaining verified points against the 07 baseline. Scope line from membership events. Ideal line uses the operator calendar. A burnup toggle shows the same data as verified points against the scope line | v1 | D, B (one line), R |
| Scope drift and unplanned work | Added, removed, re-estimated after seal, from membership events with planned = false and scope revisions (07 §5) | v1 | D, R |
| Carry-over rate | Carried outcomes / members, per sprint. Advisory at 3 or more carries (07 §8 #9) | v1 | D, R |
| Cumulative flow | Daily count per board column, from revisions | v1 | D |
| Cycle time, lead time | As in 4.1, from revisions | v1 | D, R, O |
| Claim-to-verify time | First entry into Resolved to final Closed | v1 | D, R, O |
| Verification failure rate | Resolved to Active moves / entries into Resolved, per actor, model and tier | v1 | D, R, O |
| First-pass yield | Items closed with no Resolved to Active move | later | D |
| Cost per item, per sprint, per verified point | Sum of cost events, with the source share (server or host) | v1 | D, B (budget percent), R, O |
| Gate and readiness trend | Daily snapshot of each check: result and population (06 §3.8, 2.5) | v1 | D, R |
| Approval wait | Request to answer time for operator approvals (D-12) | v1 | D, R |
| Throughput | Verified items per week (Flow mode) | v1 | D, R |
| Burnup for Epic, Feature or release scope with projection | Verified points vs scope over time | later | D |
| Cross-project plan | Phases, sprints and releases of all projects on one calendar | later | D (server catalog) |

- Brief budget (D-30): at most three metric lines. Sprint day and verified vs committed points. Own claims waiting for verification. Budget used and WIP warnings.
- OTel: counters and histograms with project, item id, actor kind, model and tier as attributes. No titles or text, because the export may leave the machine.
- Every metric shows its population. A sprint with no members shows "no data", never 0 velocity (D-22).

## 5. Store sketch (on D-25, one file per project)

```text
board(id, project_id, level, labels_en, labels_ar, settings_json)        -- level: phases, features, requirements, taskboard
board_column(board_id, ord, wit_states_json, label_en, label_ar, wip_limit, exit_note_en, exit_note_ar)
board_lane(board_id, ord, label_en, label_ar, rule_json)                  -- ordered, first match wins
actor(id, project_id, kind, name, connector_id, active)                   -- kind: operator, consumer_agent, sub_agent, ci
agent_session(id, actor_id, host, machine_label, repo_area, model, tier, started_at, heartbeat_at, ended_at)
claim(seq, item_id, actor_id, session_id, at, lease_until, ended_at, end_reason)
capacity(project_id, iteration_id, window_start, window_end, slots, cost_budget_usd, set_by, at)   -- Flow mode: iteration_id is null
calendar_day(project_id, day, kind, note)                                 -- kind: operator_off, project_off
cost_event(seq, project_id, item_id, iteration_id, actor_id, session_id, model, tier, tokens_in, tokens_out, usd, source, at)
release(id, project_id, area_path, kind, version, branch, base_tag, tag, tag_commit, state, readiness_digest, go_approval_ref, shipped_at)
release_scope_event(seq, release_id, item_id, event, source, commit_sha, reason, actor, at)   -- event: included, excluded
shipped_in(release_id, item_id, item_revision)                            -- written once at Shipped
release_notes(release_id, lang, body, revision, generated_by, approval_ref)
metric_snapshot(project_id, day, metric, scope_kind, scope_id, value, population)
```

- Lines with `--` are notes, not SQL. All tables are append-only except board config, actor, capacity and the current release state.
- Current claims and current release scope are views over the event rows, as 07 derives membership.
- New fields (as `field_def` rows): Found In Version (Bug), Breaking Change and Release Note en and ar (User Story, Bug), Story Points (Bug, Spike).
- A cross-project plan reads each project file in turn. D-25 has no cross-file join.

## 6. Links and approvals

**Links.** No new work link types. The 06 §3.7 count (5 ADO + 14 TAF) stays. Shipped In and release scope are tables, because a release is not a work item. New artifact link kind: **Tag**. An item's versions are read from `shipped_in`, never stored on the item, so there is one truth. ADO's "Integrated in release environment" [V2] is the model.

**New operator approval points** (06 §3.8 lists 12. These make 16):

| # | Transition | Channels |
|---|---|---|
| 13 | Release Go (Ready to Go), with the version bump | Web UI and chat (D-12, D-16 high-risk gate) |
| 14 | Release notes snapshot to Approved, per language | Web UI and chat |
| 15 | Non-bug work on a release or hotfix branch | Web UI and chat |
| 16 | Cost budget raised after a 100 percent stop | Web UI and chat |

- Board configuration and manual claim reassignment are operator actions in the web UI. They are journaled, and need no separate proof, because no agent can do them. A lapsed lease is released by rule, not by an agent choice.

## 7. Edge cases

1. [Boards] The claimer drags its own card from Claimed to Verified: refused, the card snaps back with the reason.
2. [Boards] Two sessions claim one card at the same moment: the first write wins (D-31). The second gets "changed, re-read".
3. [Boards] A card moves into a state that needs an Approval: it stays in its column with a pending marker until the approval lands.
4. [Boards] An Expedite bug arrives when Active is at its WIP limit: it enters. The limit is advisory and never refuses Expedite.
5. [Boards] A new custom state is added to a WIT (process change): the change is refused until the state has a column on every board that shows the WIT.
6. [Boards] Sprint mode, drag of a non-member into Active: the server offers "add as unplanned" under the seal level (07 §5), or refuses.
7. [Releases] A commit of an item lands in both `release/1.3.0` and `hotfix/1.2.1`: two Shipped In rows. First shipped in = 1.2.1.
8. [Releases] An item is reopened after it shipped (a Not-met verdict): its Shipped In rows stay. The fix ships in a later version, and a Bug gets Found In Version.
9. [Releases] A tag is moved or deleted after Shipped: the record keeps its tag commit and raises an advisory. The version is not reused.
10. [Releases] Squash merge loses the commit ids: the PR link maps the item. With no PR link the item needs a manual include.
11. [Releases] A Resolved item is in scope at Go: rel-scope-verified fails. Options: verify it, revert its commits, or exclude it with a reason.
12. [Releases] A story spans two repos: each repo ships its own version. The story is "fully shipped" when every repo with its commits has a Shipped In row.
13. [Releases] A tag is made outside any agent session: the server sees it only at the next connector sync. The record then ships with checks run after the fact, flagged.
14. [Teams] One connector token used on two machines at once: one actor, two sessions. Each session has its own claim slot. Neither can verify the other.
15. [Teams] A session crashes during a claim: the lease lapses, the item stays Active and is flagged stale. Work in the repo is not lost.
16. [Teams] The operator claims an item and later moves it to Closed: refused, the operator is the claimer. The Verifier must verify it.
17. [Capacity] The cost budget hits 100 percent mid-sprint: new claims are refused. Running claims continue, so no work is left half-written.
18. [Capacity] The model tier changes during an item (D-28): cost events keep their own tier. Cost per item sums across tiers.
19. [Metrics] A project switches from Flow to Sprint mode: CFD and cycle time continue. Velocity starts at the first sealed sprint.
20. [Metrics] Machines in different time zones: the server clock and the project time zone (07 §8 #19) set every timestamp.
21. [Metrics] Host cost is missing for some sessions: cost per item shows "partial" with the count of sessions without cost.

## 8. Operator questions (most important first)

### Q1. How is a release recorded?
- A. **(Recommended)** A Release record per repo, outside the work items. 07's Release iteration kind stays deferred (07 Q5) and can later become a time window that groups versions.
- B. A Release work item type with its own states and link types.
- C. An Iteration of kind Release (07 §2) that holds the version, one per project.

### Q2. What branching model do your consumer repos use?
- A. **(Recommended)** Git flow first, plus a tag-only mode for repos without it.
- B. Git flow only. Repos without it get no release records.
- C. Tag-only for every repo. Branches are ignored.
- D. No release tracking in v1.

### Q3. Who may set a verified state (Closed)?
- A. **(Recommended)** Only the Verifier sub-agent or the operator, and never the claiming actor. CI writes test verdicts. A consumer agent supplies evidence only.
- B. Any actor other than the claimer, including another consumer agent (06 as written).
- C. Any other session, even of the same connector.

### Q4. What is a consumer agent's identity?
- A. **(Recommended)** One actor per connector token. Sessions are recorded below it.
- B. One actor per host session.
- C. One actor per machine.

### Q5. How strict are WIP limits?
- A. **(Recommended)** Column limits advisory. One active claim per session enforced by the server.
- B. All limits enforced by the server (a full column refuses moves).
- C. All advisory, including claims per session.

### Q6. Do you need teams in v1?
- A. **(Recommended)** No. One implicit team per project. Area Path = repo gives ownership.
- B. Yes, as named groups of actors with Area Paths.
- C. Yes, one team per repo, created automatically.

### Q7. What is capacity for agents in v1?
- A. **(Recommended)** Parallel claim slots, a cost budget per sprint, and your calendar. Velocity in verified points guides the commitment.
- B. Hours per member per day, as in ADO.
- C. No capacity. Velocity only.

### Q8. Which release notes languages are required to ship?
- A. **(Recommended)** English and Arabic, both approved by you (D-19).
- B. English required, Arabic optional.
- C. English only in v1.

### Q9. Who sets the version number?
- A. **(Recommended)** The server proposes semver from the scope (Breaking Change, types). You confirm or override at Go.
- B. You set it by hand every time.
- C. It comes from the branch name only.

### Q10. What happens when the cost budget runs out?
- A. **(Recommended)** Warning at 80 percent. At 100 percent new claims are refused until you raise the budget.
- B. Warnings only.
- C. All LLM calls of the project stop.

### Q11. Should cost include the consumer host's own model spend?
- A. **(Recommended)** Yes when the connector can read it. Reports mark the rest "server only".
- B. No. Server-side sub-agent cost only.
- C. Yes, and a session without cost data is refused.

### Q12. Can board columns differ from states?
- A. **(Recommended)** No in v1. Columns are states with editable labels in English and Arabic.
- B. Yes, custom columns with a stored Board Column field, as in ADO.
- C. Yes, plus split columns (Doing and Done).

## 9. Conflicts with 06, 07 and the decisions log

- C1. 07 §2 has an optional Release iteration kind, and 07 Q5 recommends "no, later". This file keeps that and adds a separate Release record. If the operator picks Q1 C, 07 Q5 must change to "yes".
- C2. 06 §3.8 counts 12 approval transitions. Section 6 adds 4, so the count becomes 16.
- C3. 06 §3.7 Bug Found In targets work items only. A version needs the new Found In Version field.
- C4. 07 §2 defines DoD. ADO uses "Definition of Done" per column [K3]. This file calls the column rules "exit criteria".
- C5. 07 §9 says the Planner plans "against capacity" but never defines capacity. 07 Q6 recommends points only, and ADO capacity is hours against Remaining Work [T3]. Section 3.4 defines capacity without hours.
- C6. 07 §8 #6 credits late verification during Review to the old sprint. ADO credits velocity to the sprint of completion [M1]. This file follows 07 and marks the item late.
- C7. 06 §3.1 says the verifier is "an actor other than the claimer". Q3 A is stricter. It needs the operator's choice. 06 §3.6 also does not say who may write a verdict. Section 3.2 proposes a rule.
- C8. 06 §3.6 gives Story Points to User Story only. 07 §3 makes Bug and Spike sprint members, and the 07 DoR needs an estimate. This file proposes Story Points on Bug and Spike too, and every points metric shows a "not estimated" count.

## Sources

Microsoft Learn, read 2026-12-02:
- K1 https://learn.microsoft.com/en-us/azure/devops/boards/boards/kanban-overview
- K2 https://learn.microsoft.com/en-us/azure/devops/boards/boards/wip-limits
- K3 https://learn.microsoft.com/en-us/azure/devops/boards/boards/add-columns (the split-columns URL returns this page)
- K4 https://learn.microsoft.com/en-us/azure/devops/boards/boards/expedite-work
- K5 https://learn.microsoft.com/en-us/azure/devops/boards/boards/customize-cards
- K6 https://learn.microsoft.com/en-us/azure/devops/boards/sprints/task-board
- T1 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/about-teams-and-settings
- T2 https://learn.microsoft.com/en-us/azure/devops/organizations/settings/set-iteration-paths-sprints
- T3 https://learn.microsoft.com/en-us/azure/devops/boards/sprints/set-capacity
- M1 https://learn.microsoft.com/en-us/azure/devops/report/dashboards/team-velocity
- M2 https://learn.microsoft.com/en-us/azure/devops/report/dashboards/configure-sprint-burndown
- M3 https://learn.microsoft.com/en-us/azure/devops/report/dashboards/configure-burndown-burnup-widgets
- M4 https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cumulative-flow
- M5 https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cycle-time-and-lead-time
- PL1 https://learn.microsoft.com/en-us/azure/devops/boards/plans/review-team-plans
- V1 https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/add-link (the work-item-deployments-control URL returns this page)
- V2 https://learn.microsoft.com/en-us/azure/devops/boards/queries/link-type-reference
- V3 https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/work-item-field (field names only)
- V4 https://learn.microsoft.com/en-us/samples/azure-samples/azure-devops-release-notes/azure-devops-release-notes-generator/

Unread or not stated in the pages read: a limit on columns or card style rules, how split halves count toward WIP, the Activity values, Agile Task states, the cumulative flow guidance page, the Delivery Plans dependency page, any Marketplace release notes extension, and the "Working with bugs" page.
