# Tamheed Agile Factory process v1: index

Status: CONFIRMED by the operator 2026-12-03 (D-150). Gate A ruled the Appendix C calls (D-227): all are accepted except C11. Sub-project 1, server core (D-99).
Update 2026-12-03: D-184 to D-193 applied. All provisional calls go to the operator in one batch before any sub-project design work starts (D-188). Gate A is the first step of the execution sequence (`../06-product-design/06-roadmap.md` H.6).
Update 2026-12-03: D-194 to D-203 applied. New calls C103 to C115.
Update 2026-12-03: contradiction fixes between this model and the product design. New calls C116 and C117.
Update 2026-12-03: second contradiction fixes. OP added to the create rows of §4 (call C116, pending Gate A). Purge reach to the second fleet machine (new call C118). Gate A moved before step 1.
Update 2026-12-03: D-206 to D-218 applied (final review round 3). New calls C119 to C127. No new approval code.
Update 2026-12-03: Gate A ruled every call (D-227). `[call]` tags now mark accepted calls unless Appendix C.1 says cut. The 25 Gate A cuts are applied, and each changed place carries [D-227].
Update 2026-12-03: D-228 applied (Gate A cut details). Each changed place carries [D-228].
Update 2026-12-05: D-245 (the second ruling batch of D-242) and D-246 (the feedback server) applied to the prose of §6, §9.2 and §10. Each changed place carries [D-245] or [D-246]. The §4 tables are generated from the process definition. D-248 applied their feedback changes.
Update 2026-12-05: D-248 (the third ruling batch) applied to §3.23, §4.23 (through the process definition), §9.1, §9.2, §10 and Appendix C (C125). Each changed place carries [D-248].
Update 2026-12-05: D-249 (the gap rulings after the D-248 apply) applied to §3.23, §4.23 (through the process definition) and §10. Each changed place carries [D-249].
Update 2026-12-05: D-250 (batch 4) applied to §3.23, §4.23 (through the process definition: the Filing Pending withdrawal), §9.2 (the contract check, the replay order and the repeated-loop brake) and §10. Each changed place carries [D-250].
Update 2026-12-05: D-251 (the gap rulings after the D-250 apply, J1 to J4 and K1) applied to §10, and K1 to the generated §4.23 table. Each changed place carries [D-251].
Update 2026-12-05: D-252 (batch 5, the consumer agent, `../12-consumer/batch5.md`) applied to the prose of §3.20 (no skill cap, P3; host-memory files, P4), §6.4.1 (several sessions X8, worktree binding P18, heartbeat helper P16, quarantine pause P8, resume P12, the loop P17), §6.5 (the switch-mode disable X4), §9.1 (delegation grant and pre-check P2, credential test P14) and §9.2 (fail-closed when configured and proved X3, Keycloak down P1, quarantine P8, OpenCode gate P10, offline replay narrowed P5). No generated table changed. Each changed place carries [D-252].
Sources in precedence order: `decisions-log.md`, then `tamheed-analysis/11`, `09`, `07` and `08`, then `06`. Files `10` and `05` are input.
Tags: [D-xx] or [F-xx] = an operator decision says it. [call Cn] = a design call (Appendix C). A [call] was a proposal until Gate A ruled on it (D-227).
Text carried over from the proposal files `06` to `09` and `11` without a log row is a [call], with its source in Appendix C.

## Part map

| Part | Holds |
|---|---|
| `00-index.md` | status, precedence, tags, summary, units, actors |
| `01-types.md` | section 3, the work item types |
| `02-transitions.md` | section 4, the transitions and approval codes |
| `03-links.md` | section 5, the link types and link use |
| `04-backlog-sprints-releases-claims.md` | section 6: backlog, structure changes, sprints, claims, releases, git events |
| `05-bugs-gates-journal.md` | sections 7, 8 and 9: bugs, gates, journal, approvals, recovery and operations |
| `06-feedback-boards-metrics.md` | sections 10 and 11 |
| `07-appendices.md` | A coverage, B review dispositions, C calls and open questions, D the scenario sweep folds |

Section numbers (§3 to §11) stay the same in every part. A reference such as §6.4 names the section, wherever its part is.

## 1. Summary

1. The process is "Tamheed Agile Factory process". It inherits Azure DevOps Agile as a model only, with its own store and link types.
2. One unit of effort: the hour. An agent hour is active session time. No story points exist.
3. Default types in use: Epic, Feature, User Story, Task, Bug, Issue, Test Plan, Test Suite, Test Case, Shared Steps, Shared Parameters.
4. Custom types: Production Bug, Spike, Acceptance Criterion, Decision, Risk, Constraint, Change Request, Waiver, Lesson, Deferred Work, Execution Gate, Feedback, and project-defined register types.
5. A requirement is a User Story of kind Requirement or Non-functional. Constraint keeps constraints, invariants and success metrics.
6. Acceptance Criterion is immutable once Ready and is the subject of Met verdicts. Test Case holds tests with Pass or Fail results.
7. Merged types (Decision and ADR, Lesson and Convention and Skill, Spike kinds, Issue kinds) use kind-aware rules.
8. Hierarchy: Epic > Feature > User Story > Task, User Story > Bug > Task, Feature > Spike. Production Bug has no parent.
9. A claim is exclusive. A code claim binds one branch per item. An assignment claim has no branch. Verified needs the merge into the integration branch and a passing run on the merge commit. Only the Verifier or the operator sets it.
10. One ranked product backlog per project. Each repo is an Area Path. Each project runs in Flow or Sprint mode.
11. Sprints are sealed with a baseline. Seal level S1 is the default. A Release iteration groups sprints. Hotfix and Patch releases have none.
12. Releases need blocking release gates with populations, including a regression run. A Waiver can waive one, never silently.
13. Every gate reports its population. An absence gate passes when empty. A coverage gate stays indeterminate when empty. Two cases read not applicable: the release kind makes it so, or only legacy-settled items left the population (call C124).
14. Nothing is removed: corrections append, and git events open Bugs instead of editing verdicts. The git export is byte-stable.
15. Feedback about Tamheed Agile Factory itself is a governed item that the operator approves before it is sent to the feedback server of the product repo. [D-246]

## 2. Units and actors

### 2.1 The hour

| Rule | Tag |
|---|---|
| The hour is the only unit of effort. Story points do not exist in any type, metric or report. | [D-77] |
| One agent hour is the active session time spent on the item, as the connector measures it. | [D-71] |
| Original Estimate, Remaining Work and Completed Work are real numbers in hours, on the capacity scale: agent active session time. Velocity and burndown use the same scale. | [D-77] [D-115] |
| The Planner sets every estimate: per-kind defaults until 3 actuals of a kind exist, then from actuals. The operator is never asked and can edit any estimate. Consumer agents never estimate their own work. | [D-138] [D-116] |
| A backlog item carries its own Original Estimate, which the Definition of Ready needs. | [call C5] |
| When an item has Tasks, its Remaining Work is the sum of its Tasks. Its own value is then read-only. | [call C5] |
| The server writes Completed Work for agents from connector measurement. The operator enters own hours in the web UI. | [D-71] [call C5] |
| Capacity is hours per member per day, per sprint, for agents and the operator. | [D-51] |
| Capacity members are the operator and the consumer agent actors. Sub-agents are not capacity members. | [call C6] |
| Velocity counts verified hours only. | [D-77] |
| Verified hours of a sprint = the baseline Original Estimate of members whose outcome is Done. Completed Work shows beside it. | [D-143] |
| Cost is a separate measure, in USD. | [D-43] |

### 2.2 Actors

| Code | Actor | Claims | Writes verdicts | Sets a verified state | Tag |
|---|---|---|---|---|---|
| CA | Consumer agent: one actor per connector token, sessions recorded below it | Yes | Agent-reported only, with evidence | No | [D-48] [D-47] [D-141] |
| MA | Main agent: the coordinator and gatekeeper, not the product owner. It runs planning with the sub-agents, answers `whats_next`, relays requests to the operator, applies approved moves and refuses moves that break rules | No | No | No | [D-06] [D-201] |
| AN, PL, CU, SR | Analyst (intake, requirements, criteria), Planner (what and how much: order, splits, estimates, capacity fit, scope proposals), Curator, Screener | AN and CU only: assignment claims on own items (AN: Issue, research Spike. CU: Lesson). PL and SR claim nothing | No | No | [call C3] [D-165] [D-192 B3] [call C92] |
| AR | Architect sub-agent: Decisions and ADRs (drafts for approval), Constraints and non-functional stories with the Analyst, Risks, design-gap triage, change impact, technical Spikes | No. It owns technical Spikes. A consumer agent or the operator holds the code claim of each one (§4.7) | No | No | [D-163] [D-166] [D-203] [call C113] [call C116] |
| RM | Release Manager sub-agent: release iterations, version proposal, notes in English and Arabic, finish story, stabilization list, deploy and rollback records, Hotfix and Patch scheduling. It prepares Go | No | No | No | [D-164] |
| VE | Verifier sub-agent | No | Yes | Yes, never on an item it claimed | [D-47] |
| OP | The operator, one person for each installation in v1 [D-245] | Yes | Yes. It records the PR pass when the Verifier cannot run | Yes, never on an item it claimed | [D-02] [D-47] [D-185] |
| CI | The container pipeline | No | Test results only | No | [D-47] [D-17] |
| SM | Scrum Master sub-agent, behind the main agent | No | No | No | [D-117] |
| SV | Server rule (automatic move) | No | No | No | [call C3] |

- The claiming actor never sets a verified state on its own item. [D-47]
- The operator is the product owner. The main agent is the coordinator and gatekeeper, not the product owner. [D-201]
- The current Product Goal is the objective of one Epic that the operator marks as the goal (§3.2). The board and each sprint plan show it. [D-201] [call C103]
- All nine agents stay. A sub-agent runs only when it is called. The pilot (§11) measures calls and cost per closed story per agent. It reports an agent it never called as "unexercised". [D-197] [D-217]
- Approvals come only from the operator, through the web UI or the consumer chat. The first answer the server receives wins, and both channels show the result. [D-12] [D-34] [D-121 R6]
- The Scrum Master runs the events: the standup report, planning with the Planner, review with the Verifier and the retrospective with the Curator. It watches flow health, guards the sealed sprint and chases what waits on the operator. In Flow mode it is the flow manager. [D-117]
- The daily report lists entries only, with no recap prose. The entries are pending decisions, exceptions, chores, operator checks and restructuring batches with their undo. [D-117] [D-227]
- The Planner decides what and how much. The Scrum Master runs how the work flows. They meet at planning and close. [D-165] [D-120]
- The Scrum Master reads everything and writes only Impediment issues, reports, notifications and outcome proposals. It never sets scope, priority or verdicts, never approves, and never writes code or estimates. Its nudges reach consumer agents only through the main agent's session brief. [D-117] [D-118]
- During an away plan a Scrum Master close outcome applies automatically only when it matches the away plan and the D-120 default rule. Any other proposal becomes Returned and is listed for the operator's return (§6.2.1). The Scrum Master keeps everything else that needs the operator ranked in the waiting list. [D-131] [D-198]

### 2.3 Family rules

D-121 approved rules R1 to R15 (full text in `../03-scenario-catalog.md`). A rule wins over an earlier decision it narrows. [D-121]

| Rule | Short form | Applied in | Tag |
|---|---|---|---|
| R1 | nothing is removed, corrections append | §3.1, §5, §7.3, §9 | [D-121 R1] |
| R2 | identity is fixed | §3.1, §6.8, §9 | [D-121 R2] |
| R3 | git is fact, Closed is frozen | §6.5, §6.7, §7.3 | [D-121 R3] |
| R4 | claim fencing | §6.4 | [D-121 R4] |
| R5 | claims follow workability | §6.3, §6.4 | [D-121 R5] |
| R6 | approvals bind content and are live | §9.1 | [D-121 R6] |
| R7 | shared branches only through an item's PR | §6.4.3, §6.6, §6.7 | [D-121 R7] |
| R8 | fail closed, and say so | §6.4.2, §6.7, §9.2 | [D-121 R8] |
| R9 | offline replay | §9.2 | [D-121 R9] |
| R10 | one writer, derived exports | §9 | [D-121 R10] |
| R11 | structure changes are explicit | §6.8 | [D-121 R11] |
| R12 | process changes keep data | §3.1, §9.2 | [D-121 R12] |
| R13 | risky operations on a copy | §9.2 | [D-121 R13] |
| R14 | untrusted text has no power | §7.3, §9.2 | [D-121 R14] |
| R15 | idempotent outbound writes | §6.5.1, §9.2, §10 | [D-121 R15] |
