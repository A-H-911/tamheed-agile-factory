# Tamheed Agile Factory product design: capability map v2

Part D of the product design. Read `00-overview.md` first for status and tags.
Inventory: the 144 CAP rows of `../../tamheed-analysis/01` to `05`, grouped into 25 areas by `00-capability-map-draft.md`.
The draft's fates are STALE. Every fate below comes from the decisions log. CAP ids drop the `CAP-` prefix.

## D.1 Fate legend

| Fate | Meaning |
|---|---|
| Will do | Tamheed Agile Factory does it in v1. "Where" names the sub-project (SP1 to SP7, D-99, D-246) and the process section |
| Will do, changed | The intent stays. The mechanism changes. Section D.3 lists each old behaviour that does not migrate |
| Will not do | Dropped on purpose. Section D.3 gives the mitigation |
| Deferred | Not in v1. Section D.3 gives the stopgap |

Sub-projects: SP1 server core, SP2 agents, SP3 connectors, SP4 web control plane and observability, SP5 tamheed import tool, SP6 distribution, SP7 feedback server. [D-99] [D-246]

## D.2 Capability areas

| Area | Name | CAP ids | v2 fate | Where | Draft fate, now | Tag |
|---|---|---|---|---|---|---|
| CA-01 | Intake, modes and clarification | M-01, M-02, M-03, M-04, M-05, M-06, M-07 | Will do, changed | SP2 Analyst. SP1 project mode. §6.1 | Sub-agent, kept | [D-06] [D-73] [D-59] [call C3] |
| CA-02 | Requirements with provenance | M-09, S-13 | Will do | SP1. User Story of kind Requirement or Non-functional, §3.4 | Custom type, now a story kind | [D-62] [D-22] |
| CA-03 | Decisions and ADRs | M-10, M-11, S-27 | Will do | SP1. Decision with kinds Decision and ADR, §3.15. SP2 Architect drafts | Kept | [D-61] [D-124] [D-137] |
| CA-04 | Risks, assumptions, dependencies, questions | S-32 | Will do | SP1. Risk §3.16, Issue kinds §3.9. SP2 Architect for Risks | Kept | [D-93] [D-94] [D-83] |
| CA-05 | Roadmap, slicing, prompts and "what next" | M-20, M-26, P-20, P-21 | Will do, changed | SP1 hierarchy. SP2 main agent. Prompt documents §3.25 | Prompts were archived, now kept | [D-06] [D-111] [call C2] |
| CA-06 | Execution journal and recording obligations | M-18, M-19, M-24, S-28, S-29, S-30, S-41, P-18 | Will do, changed | SP1 journal §9. SP3 hooks | Kept | [D-121 R1] [D-10] [D-30] [D-56] |
| CA-07 | Evidence-backed verdicts | M-12, S-26 | Will do, changed | SP2 Verifier. SP1 rule T §7.3. Acceptance Criterion §3.14 | Sub-agent, plus own criterion type | [D-47] [D-61] [D-85] [D-134] |
| CA-08 | Readiness, gates and waivers | M-08, M-13, M-14, M-15, M-32, S-18, S-19, S-20, S-21, S-22, S-23, S-25, S-53 | Will do, changed | SP1 gates §8. Waiver §3.19 | Kept | [D-22] [D-135] [D-96] [D-61] |
| CA-09 | Scope change and deferred work | M-23 | Will do | SP1. Change Request §3.18, Deferred Work §3.21 | Kept, plus own Deferred Work type | [D-124] [D-63] |
| CA-10 | Defects and feedback | Q-19 | Will do, changed | SP1 Bug and Production Bug §3.6, §3.7. SP7 feedback server §10 [D-246] | Feedback is now a governed channel | [D-45] [D-88] [D-63] [D-67] [D-68] |
| CA-11 | Lessons and skill promotion | M-29, P-19, P-31 | Will do, changed | SP2 Curator. Lesson §3.20. Brief | Kept | [D-61] [D-97] [D-30] [D-83] |
| CA-12 | Session handoff and resume | M-25, S-42, S-43, P-06, P-07, P-08, P-09, P-10, P-11 | Will do, changed | SP3 hooks. SP1 brief and journal | Kept | [D-30] [D-42] |
| CA-13 | Operator approvals, interviews and identity | M-16, M-17, M-31, S-24, S-31, S-52, P-26, P-27 | Will do, changed | SP2 approval service. SP1 records §9.1. SP3 capture. SP4 inbox | Kept, now with the D-74 safeguard | [D-12] [D-16] [D-34] [D-74] [D-83] |
| CA-14 | Static review page and file exports | S-47, S-48, P-29 | Will not do | SP4 views. SP1 git export and read tools | Kept as dropped | [D-41] [D-38] [D-140] |
| CA-15 | Reports and standup | M-30, S-51, P-30 | Will do, changed | SP2 Scrum Master. SP4 views. Report snapshots | Curator, now Scrum Master | [D-117] [D-83] |
| CA-16 | Store, write path and concurrency | M-22, S-01, S-02, S-03, S-04, S-05, S-06, S-07, S-08, S-09, S-11, S-12, S-33, S-34, S-35, S-36, S-39, S-55, P-25 | Will do, changed | SP1 store and engine | Kept | [D-25] [D-31] [D-03] [D-121 R10] |
| CA-17 | Integrity and round-trip proof | S-46 | Will do | SP1 integrity check and export round trip | Kept | [D-38] [call C37] [call C77] |
| CA-18 | Typed relations and traceability | S-14, S-15, S-16, S-17, S-40 | Will do | SP1 links §5, G-REL | Kept | [D-61] [D-22] [call C27] |
| CA-19 | Injection screening | M-21, S-44, P-22 | Will do, changed | SP2 Screener. SP1 write scan | Kept | [D-121 R14] [call C78] |
| CA-20 | Extension and customization | S-10, S-37, S-38 | Will do | SP1 process templates, custom types and fields | Kept | [F-04] [D-25] [D-39] [D-82] |
| CA-21 | Migration from tamheed and version upgrades | S-49, P-03, Q-18, Q-21 | Will do, changed | SP5 separate import tool [D-245]. SP1 and SP6 upgrades | Kept | [F-12] [F-17] [D-40] [D-130] |
| CA-22 | Brownfield adoption | M-28, S-50 | Deferred | None in v1 | Kept as deferred | [D-41] |
| CA-23 | Consumer connector | P-01, P-02, P-04, P-12, P-13, P-14, P-15, P-16, P-17, P-23, P-24, P-32, P-33, P-34, S-45 | Will do, changed | SP3 | Kept | [F-03] [D-30] [D-59] [D-132] |
| CA-24 | Unattended loop | M-27, P-28 | Will do, changed | SP2 and SP3 loop with server picker | Deferred, now in v1 | [D-41] [D-102] [D-147] |
| CA-25 | Quality gate and release engineering | P-05, S-54, Q-01, Q-02, Q-03, Q-04, Q-05, Q-06, Q-07, Q-08, Q-09, Q-10, Q-11, Q-12, Q-13, Q-14, Q-15, Q-16, Q-17, Q-20, Q-22, Q-23 | Will do, changed | SP6 pipeline. Tests in every sub-project | Kept | [F-15] [D-17] [D-32] |

Count: M 32, S 55, P 34, Q 23, 144 in total. Each CAP id is in exactly one area.

### D.2.1 Capabilities tamheed never had

| Capability | Where | Tag |
|---|---|---|
| Multi-tenant server, one store per project | SP1 | [F-02] [D-09] [D-25] |
| A2A conversation with the main agent | SP1 edge, SP2 | [D-07] [D-37] |
| Claims, branches, worktrees, leases | SP1, SP3 | [D-101] [D-102] [D-104] |
| Sprints, releases, capacity, velocity in hours | SP1 | [D-73] [D-76] [D-77] [D-145] |
| Trusted test runs in a sandbox | SP1 | [D-134] [D-151] [D-152] |
| LLM provider abstraction, model levels, budgets | SP2 | [F-10] [D-28] [D-43] |
| Web control plane in English and Arabic | SP4 | [F-09] [D-19] |
| Observability and OpenTelemetry | SP4 | [F-06] [D-18] |
| Feedback channel through the feedback server, with a moderated public status page. Routine accepted feedback ships in the next scheduled release | SP7, SP1 | [D-63] [D-67] [D-227] [D-246] |
| A standing Chore enabler per repo. Chores such as dependency bumps and CI fixes take a claim, a branch, a PR check and a passing test under it. No Feature, no seal, no approval. Chores show in the daily report | SP1, SP2 Scrum Master, SP3 `connect` | [D-187] [D-57] [D-72] |
| A Product Goal: the Objective of one live Epic that the operator, as product owner, marks. The backlog board and each sprint plan show it | SP1, SP4 | [D-201] [call C103] |
| Flow advice without a project WIP limit: item age, a target finish time from history, and the verification queue age in `whats_next` and on the board | SP1, SP4 | [D-202] [call C106] |
| A generated Definition of Done view per type, from the Closed rules that exist | SP4 | [D-203] |
| A restructuring guard: a daily cap of applied moves per project, AP-MOVE above it, and a one-tap undo per batch in the daily report | SP1, SP2, SP4 | [D-199] [call C104] |

## D.3 Behaviours that do not migrate, with mitigations

Every old behaviour that does not carry over as it was has a row in D.3.1 to D.3.5. [F-12]
D.3.6 names the CAP ids that carry over, so every id has an explicit fate.
"Importer" means the SP5 migration utility (D-40). It is a separate tool outside the product [D-245]. It writes one fidelity report line per row that applies to a repo. [D-40] [call]

### D.3.1 Intake, planning and journal (CA-01 to CA-07)

| CAP | Old behaviour | v2 | Mitigation | Tag |
|---|---|---|---|---|
| M-01 | A 22-stage workflow in prompt text | Not kept as text | The process template's states, transitions and gates enforce the order in the server | [D-01] [D-150] |
| M-02 | The agent infers a mode from the input | Replaced | Five entry paths chosen at `connect`. Flow or Sprint mode per project | [D-59] [D-73] |
| M-03 | Mode stored on the package row | Data only | The importer stores it as project metadata. Imported projects start in Flow | [D-73] [call] |
| M-04, M-05 | Five profiles that bias families and research depth | Replaced | Process templates. The importer records the profile and the operator picks a template | [D-39] [call] |
| M-06 | Stage inferred from the gate report | Replaced | The brief shows gate results, open items and the next ranked item | [D-30] [D-22] |
| M-07 | Research depth tiers in prompt text | Replaced | Spike of kind Research with a timebox. The Analyst sets depth per intake | [D-166] [call] [D-227] |
| M-26 | Slice kickoff skill: plan first, stop, test first | Not shipped as a skill | Frameworks carry the method. Every Task needs a Test Case. Kickoff prompts need approval | [D-59] [D-86] [D-111] [F-13] |
| M-24, P-18 | A recording-obligations table in the note | Not kept as text | Hooks hard-block. The server refuses. The brief lists open obligations | [D-10] [D-30] [D-57] |
| M-19, S-41 | `work_bind` stamps a commit on entities | Replaced | The mirror reads pushed commits. Branch, commit and pull request links bind them. The importer keeps old refs as links | [D-56] [D-107] [call] |
| M-12, S-26 | A trigger moves a requirement to Implemented when all criteria are Met | Removed | The Verifier moves the story to Closed after the merge run. No triggers. The importer keeps stored states. An item settled in tamheed imports as "legacy-settled": it never blocks a gate and never counts as verified delivery | [D-103] [call C40] [call] [D-215] [call C124] |
| M-10 | A Draft decision cannot be stored | Changed | A Decision of kind ADR may be Draft. G-DEC-STATUS still refuses Draft for kind Decision | [call C86] [D-61] |
| M-11, S-27 | Approved ADRs, criteria, lessons and reports are frozen | Changed | Changes need an approved Change Request. A wording-only edit passes when the Verifier states the meaning is unchanged. Report snapshots get a successor | [D-124] [D-137] [D-83] |

### D.3.2 Gates, scope, defects and lessons (CA-08 to CA-11)

| CAP | Old behaviour | v2 | Mitigation | Tag |
|---|---|---|---|---|
| S-21 | 36 readiness rules at three scopes | Reduced | 6 gates and 5 blocking rules in v1. The import report lists each rule v1 does not run | [D-22] [D-227] |
| S-22 | An empty family never passes unless an omission is recorded | Changed | Absence checks pass when empty. Coverage checks stay indeterminate when empty. Every check shows its population | [D-135] [D-22] |
| M-14, S-53 | Judgment gates and Warn gates checked by the agent | Changed | Verifier advisories, named as advisory | [call C86] |
| M-08 | Generation classes per family | Removed | No project-wide check of required types runs. Per-story readiness, trace and criterion checks stay | [D-227] |
| S-24 | Only the operator authors a waiver, by prompt rule | Strengthened | A Waiver needs AP-WV from the operator | [D-83] [D-96] |
| S-25 | Implemented guard with an agent force flag | Strengthened | A force needs AP-FORCE and writes its own event. AP-FORCE never passes rel-combined-e2e and never clears rel-unverified-merge | [D-83] [D-176] [D-203] [D-227] |
| S-32 | Risk discharge on the operator's word | Strengthened | Accepting a risk needs AP-RISK. Discharge needs current trusted discharge evidence: a Discharged By criterion whose latest live verdict is Met with current evidence, or a Discharged By Test Case with a current Pass. A link alone does not discharge a risk, and only the Verifier retires one (§8 risks-discharged) | [D-83] [D-22] [D-183] [D-231] |
| Q-19 | Feedback rows exported upstream by a script | Replaced | Outbound Feedback sent to the feedback server after web approval [D-246]. The importer lists old feedback rows. The operator re-files chosen ones | [D-67] [D-68] [call] [D-246] |
| P-31 | The agent writes a skill file after promotion | Changed | After AP-LES the server holds the skill text. The connector writes the file (§3.20) | [D-83] [D-59] [call C85] |
| P-19 | Approved lessons in the note: pinned plus 10, 180 characters | Changed | Approved lessons in the session brief under its line budget | [D-30] |

### D.3.3 Resume, approvals and exports (CA-12 to CA-15)

| CAP | Old behaviour | v2 | Mitigation | Tag |
|---|---|---|---|---|
| P-07 | The hook finds the package from an English sentence in CLAUDE.md | Removed | `connect` writes a per-machine config with the project and the server address | [D-59] |
| P-09 | A "state re-injection" line on compaction | Replaced | A handoff at compaction. The next brief shows it | [D-42] |
| P-10 | The hook always exits 0 on any error | Changed for enforcement | Enforcement hooks fail closed and say so, with the last good contact. The brief hook prints one notice line | [D-121 R8] [D-11] [call] |
| P-11 | An opt-in hook trace file | Replaced | Redacted local connector diagnostics. No telemetry exporter on a consumer machine. The format is in the LLD [D-252] | [D-18] [call] [D-252] |
| M-17, S-31, P-26 | An agent-sent `operator_confirm` flag | Removed | Approvals come only from hook capture or the web. The importer marks past confirmations "agent-asserted, unverified" | [D-16] [D-34] [call] |
| S-52 | Interview slate pages | Replaced | Web forms and batch approvals. The importer keeps slate files as attachments | [D-136] [call] |
| P-27 | STOP interview procedure in a skill | Replaced | Approval requests. The server builds the chat question text | [D-121 R6] |
| S-47 | Digest-stamped exports for scripts | Replaced | Read tools with a read token, or the git export. Governed writes through tools only | [D-140] [D-38] |
| S-48, P-29 | Static `review.html` and CSV files in the repo | Will not do | Control-plane views and the snapshot repo | [D-41] [F-09] [D-03] |
| S-51, P-30 | Stored standup deltas with replay, pages in the repo | Replaced | The Scrum Master's daily report from revisions. Frozen report snapshots as the record of AP-CLOSE or AP-GO. The importer archives old reports | [D-117] [D-83] [call] [D-227] |

### D.3.4 Store and write path (CA-16 to CA-20)

| CAP | Old behaviour | v2 | Mitigation | Tag |
|---|---|---|---|---|
| S-01, S-02 | The JSONL text store in the repo is the truth | Replaced | The server store is the truth. The snapshot repo keeps diffable JSONL | [D-03] [D-38] |
| S-06, S-07, M-22, P-25 | A lock file with holder observation | Removed | One writer per project inside the server. No lock files | [D-121 R10] [D-31] |
| S-05, S-36 | Stale-tree guard and `expect_unchanged` | Replaced | Every write names the revision it read | [D-31] |
| S-12, S-11 | Typed id prefixes and a derived id index | Replaced | One integer id namespace per project. Source Alias keeps the tamheed id and is searchable. Legacy id markers in imported text resolve through it | [call C23] [D-121 R2] [D-218] |
| S-35 | Substitute and merge writes | Changed | Partial field updates with a revision check | [D-31] [call] |
| S-55 | Package name and symlink-safe path writes | Changed | The server writes no files in consumer repos. Projects have slugs | [call] |
| S-17 | Edge retire removes the triple | Changed | A link ends. It is never removed. As-of reads show ended links | [D-121 R1] [call C74] |
| S-14 | 16 tamheed relations | Mapped | The importer maps each relation to a §5 link type. The fidelity report lists merges and splits | [D-40] [call C25] [call C27] |
| M-21, S-44, P-22 | A five-pattern regex screen at emission only | Changed | Untrusted text has no power. The Screener checks flagged text. A write scan runs on every write. The regex stays as a floor | [D-121 R14] [call C78] [call] |
| S-10 | Entity registry with prefix and class | Replaced | Type rows of the process template | [D-25] [D-39] |

### D.3.5 Migration, connector, loop and release engineering (CA-21 to CA-25)

| CAP | Old behaviour | v2 | Mitigation | Tag |
|---|---|---|---|---|
| Q-21 | Per-consumer upgrade briefs with paid rehearsals | Removed | Server-side upgrades on a copy, rehearsed in the pipeline on copies of stores | [D-121 R13] [call] |
| P-03 | Version rollback by marketplace ref | Changed | Fix forward. Roll back only when the store is unreadable. Connector version floor | [D-130] [D-121 R8] |
| M-28, S-50 | Brownfield adopt: scan, then Proposed rows | Deferred | The Analyst runs a normal intake on the repo. Inferred items stay Proposed | [D-41] [call] |
| P-02 | Project-scope install plus a machine record | Changed | Committed plugin enable plus per-machine tokens. A user-scope install is refused | [D-59] [call C76] |
| P-04 | A bundled stdio MCP server run by `uv` | Replaced | A remote HTTP MCP server. Unreachable server follows the D-11 levels | [D-07] [D-11] [D-14] |
| P-12, P-13, P-14 | 28 skills: front door, discipline, scenario | Reduced | No cap on product skills. Each one must earn its place in review [D-252]. Discipline lives in refusals and hooks, and in one rules file per host that the connector writes [D-252]. The rules file is committed beside the pointer and managed by the connector. A change always needs the operator's approval (D-132 class one) and rides in the upgrade approval. A user edit stops and shows the drift [D-252]. The connector writes only the pointer, the promoted lesson files and this rules file in host memory: never host auto memory, other instruction files, global files or user text, and it never reads or scans private host memory [D-252]. Method comes from frameworks. Whether each product skill is also a slash command, and the load on demand and context budget of promoted lesson files, are LLD open items [D-252] | [F-03] [F-13] [call] [D-252] |
| P-15 | Skill cues in tool results | Changed | Changing rules travel in tool results | [D-87] |
| P-16, P-17 | Root wiring and a managed note span rebuilt each emit | Replaced | A 3-5 line pointer. At the connector switch the `connect` switch mode disables the tamheed plugin under the AP-PROC approval, and that disable is the freeze [D-252]. The switch mode then removes the old span and writes the pointer. It makes every edit as one AP-PROC change, after the final import. Claims stay blocked until a fresh session shows that the old note does not come back. A failed switch restores the old plugin state [D-252] | [D-30] [D-132] [D-208] [call] [D-240] [D-252] |
| P-23 | A self-removing stale-reference block | Replaced | Notices in the brief | [D-30] |
| P-24 | Standalone `.mcp.json` with absolute paths | Removed | No absolute paths in committed files. Per-machine config. The host MCP config holds no token; the connector command refreshes tokens. The connector command is the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240 Q22) [D-252] | [D-59] [D-252] |
| P-32 | Stock guide refresh in the repo | Replaced | Guides served by the control plane and published with releases | [F-07] [call] |
| P-33 | Reload keeps stale tool lists | Mitigated | Stable tool names. "Tools changed, restart the host session" on an old listing | [D-87] [call C76] |
| P-34 | Scenario skill descriptions hidden from the model | Not needed | No scenario skills ship | [call] |
| M-27, P-28 | Loop with seven stop conditions in prompt text | Changed | v1 loop with stop words, server brakes, parking and an atomic picker | [D-41] [D-147] [D-102] |
| Q-12 | Cross-OS test matrix on GitHub Actions | Replaced | Docker pipeline on the home server plus runners of other platforms, on the same machine or another | [F-15] [D-17] [D-151] [call] [D-245] |
| Q-13 | Browser checks of report pages | Replaced | UI end-to-end tests in English and Arabic | [D-32] |
| Q-15, Q-16, Q-17 | Eval lint, behavioural evals, lab beats | Replaced | Real-host end-to-end runs under a $5 cap per pipeline run | [D-32] [D-157] |
| Q-22 | A plan ledger file | Replaced | Tamheed Agile Factory tracks its own plans as work items after v1 | [call] |
| Q-23 | Coverage not tracked | Changed | The local pipeline fails below 80% line coverage on the server code | [D-32] [D-159] |
| P-05 | Inline dependency pin in the script header | Changed | Pinned dependencies in the image build | [call] |

### D.3.6 Behaviours that carry over

Every CAP id not listed in D.3.1 to D.3.5 carries over with the same intent. Each lands as below.

| Area | CAP ids | Lands in | Tag |
|---|---|---|---|
| CA-02 | M-09, S-13 | G-REQ-SRC refuses a requirement story without Source Kind and Source Span | [D-62] [D-22] |
| CA-05 | M-20, P-20, P-21 | No kickoff without an Approved prompt. The brief lists the approved-prompt roster | [D-111] |
| CA-06 | M-18, S-28, S-29, S-30 | A typed append-only journal. Server-only events with system actors | [D-121 R1] [call C87] |
| CA-08 | M-13, M-15, M-32, S-18, S-19, S-20, S-23 | One readiness engine, coverage gates, G-COMPLETE, gate runs, expiring Waivers | [D-22] [D-135] [D-96] [D-227] |
| CA-09 | M-23 | Change Request first, Merged last, enforced by the server | [D-124] [call C85] |
| CA-11 | M-29 | Lesson to skill promotion through AP-LES | [D-83] [D-61] |
| CA-12 | M-25, S-42, S-43, P-06, P-08 | The session-start brief with the last handoff and open items, under a line budget | [D-30] [D-42] |
| CA-13 | M-16, M-31 | Forced moves need AP-FORCE and write their own event. Named approval points, AP-MOVE and AP-OPTOUT included (§4) | [D-83] [D-199] [D-200] |
| CA-15 | M-30 | The Scrum Master's daily report | [D-117] |
| CA-16 | S-03, S-04, S-08, S-09, S-33, S-34, S-39 | Store constraints, transactions, schema migrations, refusal of newer files, all-or-nothing batches, create apart from update, paged search | [D-25] [F-17] [call C73] [call] |
| CA-17 | S-46 | Integrity check and a zero-diff export round trip | [call C77] [call C37] |
| CA-18 | S-15, S-16, S-40 | Endpoint rules at write, G-REL, trace queries | [D-22] [call C27] [call C74] |
| CA-20 | S-37, S-38 | Custom fields checked at write. Project-defined register types | [D-25] [D-82] |
| CA-21 | S-49, Q-18 | Preview imports from committed JSONL at a pinned schema, then a final import and the connector switch. The archive is a tagged commit plus a zip. No way back after the archive except a manual re-entry from the archive commit. Semver with explicit migrations | [D-40] [F-17] [D-208] [D-216] [D-218] |
| CA-23 | P-01, S-45 | A marketplace in the product repo. An approved kickoff before a handoff | [call] [D-111] |
| CA-25 | S-54, Q-01, Q-02, Q-03, Q-04, Q-05, Q-06, Q-07, Q-08, Q-09, Q-10, Q-11, Q-14, Q-20 | Build checks in the Docker pipeline | [D-17] [call] |

## D.4 Will NOT do (anti-goals)

| # | Tamheed Agile Factory never... | Reason | Tag |
|---|---|---|---|
| N1 | writes consumer code | The consumer agent writes code. Tamheed Agile Factory manages the project | [D-06] |
| N2 | syncs with Azure DevOps or needs an ADO account | Azure DevOps is a model only | [D-21] |
| N3 | runs GitHub CI | Infrastructure is Docker | [F-15] |
| N4 | replaces ECC, Superpowers or other frameworks | It works beside them and records what the work is | [F-13] [D-59] |
| N5 | uses GitHub-issue epics in connected repos | Tamheed Agile Factory is the tracker there | [D-58] |
| N6 | syncs one project across servers | One home server per project | [D-05] |
| N7 | uses a graph database as the store | SQLite fits the size. A derived index only past about 1M links | [D-25] |
| N8 | uses story points | Hours everywhere | [D-77] |
| N9 | logs in with a Claude subscription | Offered and not chosen | [D-28] |
| N10 | accepts an agent-sent "approved" flag as proof | Only hook capture or the web proves an approval | [D-16] |
| N11 | auto-answers, delegates or queues approvals | Approvals are live. The away plan is the one bounded exception. It applies only the close outcomes that match it, and never a Split | [D-121 R6] [D-131] [D-198] |
| N12 | lets a claiming actor set a verified state on its own item | Only the Verifier or the operator sets it | [D-47] |
| N13 | counts agent-reported verdicts for Closed | Closed needs the Verifier's trusted run or the operator | [D-141] [D-134] |
| N14 | lets anything but the server open a store file | One writer, derived exports | [D-121 R10] [D-140] |
| N15 | removes history, except by an audited purge | Corrections append | [D-121 R1] [D-128] |
| N16 | lets an agent that reads untrusted text approve or change process | Untrusted text has no power | [D-121 R14] |
| N17 | runs a static review page | Replaced by the control plane and snapshots | [D-41] |
| N18 | bridges feedback between tenants | Feedback goes through the public channel | [D-67] |
| N19 | files feedback on a chat approval alone | Filing is public and cannot be undone | [D-68] |
| N20 | lets the consumer agent estimate its own work | The Planner estimates | [D-116] [D-138] |
| N21 | presents hooks as a security sandbox | Hooks and the agent share an OS user. Hooks are guard rails. The server sees only pushed breaches | [D-34] [D-134] |
| N22 | ships the LangGraph Agent Server or Mastra | License and dependency risks | [D-27] |
