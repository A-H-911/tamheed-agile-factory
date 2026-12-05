# Tamheed Agile Factory product design: agents and access levels

Part E of the product design. Read `00-overview.md` first for status and tags.
Update 2026-12-03: the E.4 matrix is generated from the process definition (D-229). E.2.2 lists Constraint.
Tool names come from `04-interfaces.md` section F.2. Transition rows come from process model §4 ("Who" columns).

**[D-153] The operator approved the roster and access tables in E.2 to E.4. D-163 to D-165 extend them to a roster of 9.**
A cell with an older D-row tag restates that decision. Every other cell is approved by D-153, as extended by D-165.
Roster: main agent, Analyst, Architect, Planner, Scrum Master, Release Manager, Verifier, Curator, Screener. [D-165]
The "Who" columns of process model §4 apply D-163, D-164 and D-194 to D-203. This part follows them. [D-163] [D-164] [D-203]

## E.1 Agent runtime

| Rule | Tag |
|---|---|
| The main agent is the only conversational voice for consumers, through A2A and the bridge tool. Deterministic MCP tools reach the engine directly, and the engine is their gatekeeper | [F-01] [D-07] [D-192] |
| Sub-agents work behind the main agent. Their nudges reach consumers through the session brief. The Scrum Master's `notify` writes brief notices shown in the main agent's voice | [D-118] [D-240] |
| Every agent acts through engine tools under its own principal. No agent opens a store file | [D-121 R10] [call K2] |
| Each sub-agent can use its own model and level | [D-08] [D-28] |
| Each sub-agent has brakes on rate, cost and repeated loops. The operator can stop any sub-agent at once | [D-147] |
| Every verdict records the model and level that produced it | [D-147] |
| An agent that reads untrusted text cannot approve or change process, budget or settings | [D-121 R14] |
| Agent conversation state lives in the ADK session store per project, if the spike passes | [D-35] |
| The main agent is an ADK agent. Sub-agents are agent tools of it. Only the main agent has an A2A card | [D-27] [D-37] [call] |
| Every external side effect (a sent feedback report, a notice, a paid call, a push) binds to a durable journal event and a consumer identity. A repeat is deduplicated | [call] [D-246] |
| After a crash, an uncertain remote outcome is reconciled before any retry. Offline hours and cost replay deduplicated | [call] [D-121 R15] |
| A retraction is authorized against the original writer's principal and delegated role, not its class. Identity survives token rotation | [call] [D-121 R1] |
| A sub-agent runs only when it is called: by the main agent, by an engine event, or by a schedule event. No sub-agent runs an idle loop | [D-197] [call] |
| The Scrum Master's schedule events are the daily report, sprint end, stale claims and stalled `Verifying` claims. The daily report time is a project setting, default 07:00 project time | [D-117] [D-203] [call C109] [call] [D-240] |
| All nine agents stay. The Gate B pilot measures calls and cost per closed story per agent. A merge of agents is considered again after the pilot. The Screener stays a separate agent, as the boundary for hostile text | [D-197] [D-165] |

## E.2 Agent roster and access

Columns: tools (F.2 groups or engine tools), reads, creates, moves (process model §4), and what the agent never does.

### E.2.1 Main agent (MA)

| Aspect | Access | Tag |
|---|---|---|
| Role | Coordinator and gatekeeper, not the product owner. The operator is the product owner. Runs planning with the sub-agents, answers "what next", relays requests to the operator, reviews done-claims, refuses bad moves | [D-06] [D-201] |
| Tools | All read tools, `whats_next`, write tools, `approval_request`, `backlog_apply`, A2A task handling | [call] |
| Reads | Every item, link, journal event and metric of its project | [call] |
| Creates | Change Request, Waiver. The Architect creates Decisions. The main agent only relays a draft to the operator | §4.15, §4.18, §4.19 [call C85] [D-163] [D-203] |
| Moves | Approval moves, only with a live approval. Requirement story to Approved, criterion to Ready. Decision, Constraint, Change Request, Waiver to Approved. Risk to Accepted. Lesson to Approved or Promoted. Prompt to Approved | [D-83] §4 |
| Moves | Epic and Feature Active to Resolved when every child is Closed. Lesson to Superseded or Obsolete | §4.1, §4.2, §4.20 [call C85] |
| Moves | Applies the Planner's backlog restructuring without approval, up to the project's daily cap (default 10 moves). Above the cap, each further move needs AP-MOVE. The daily report shows each applied batch with a one-tap undo | [D-125] [D-199] [call C104] |
| Moves | Applies a regression opt-out that the Verifier proposed, after AP-OPTOUT | §4.11 [D-200] [call C105] |
| Moves | Applies Go after AP-GO. The Release Manager prepares the Go request | [D-83] [D-164] |
| Never | approves anything | [D-12] [D-16] |
| Never | sets a verified state, writes a verdict, or estimates | [D-47] [D-85] [D-116] |
| Never | writes consumer code | [D-06] |
| Never | changes process, budget or settings without the operator's approval | [D-83] [D-121 R14] |

### E.2.2 Analyst (AN)

| Aspect | Access | Tag |
|---|---|---|
| Role | Intake, requirements and acceptance criteria: extraction, ambiguity, contradiction, clarification. Splits requirements per slice and per repo | [D-163] [D-80] [D-122] |
| Tools | Read tools, `item_create`, `item_update`, `item_move`, `link_add`, `assignment_take`, `assignment_release`, `screen_text` results, mirror read | [call] [D-192] [call C92] |
| Reads | Project items. Repo content from the mirror. Intake documents. All of it is untrusted text | [D-121 R14] [D-56] |
| Creates | Epic, requirement User Story, Production Bug, Issue, Test Case, Acceptance Criterion, Constraint (with the Architect), Change Request, Deferred Work, Execution Gate, Prompt document | §4 [call C85] [D-163] [D-229] |
| Co-authors | Constraints and non-functional stories, with the Architect | [D-163] |
| Creates | Spikes of research about needs, users or the domain | [D-166] |
| Moves | Production Bug to Triaged, except design-gap triage. Issue New to Active. Under its assignment claim: a research Spike to Active and to Resolved, and its Issue Active to Resolved | §4.6, §4.7, §4.8 [call C85] [D-163] [call C92] |
| Resolves | An Impediment that blocks an item it claimed | §4.8 [D-203] [call C115] |
| Moves | Editorial edits of approved text, when the Verifier states the meaning is unchanged | [D-137] |
| Assigned | Issue items, and Spikes of research about needs, users or the domain. Each is an assignment claim: no code, no branch, no worktree. The server holds its lease (§6.4.1, `04` F.2.4) | §2.2 [call C3] [D-166] [D-192] [call C92] |
| Proposes | The cause of a Bug at triage | [D-64] |
| Never | sets the final cause. That is the Verifier or the operator | [D-64] |
| Never | approves, writes verdicts, or estimates | [D-12] [D-47] [D-116] |
| Never | closes any item. It voids nothing, supersedes no criterion and abandons no Spike. The Planner or the operator voids an item that the Analyst created | [D-203] [call C114] [D-227] |
| Never | drafts Decisions or Risks, or runs technical Spikes. That is the Architect | [D-163] [D-166] |
| Never | changes process, budget or settings, because it reads untrusted text | [D-121 R14] |

### E.2.3 Planner (PL)

| Aspect | Access | Tag |
|---|---|---|
| Role | What and how much: ordering proposals, splitting, estimates, capacity fit, sprint and release scope proposals | [D-165] [D-116] [D-138] [D-125] |
| Tools | Read tools, `item_create`, `item_update`, `item_move`, `estimate_set`, `sprint_create`, `restructure_propose` | [call] |
| Reads | Project items, actual hours, capacity, membership | [D-51] [D-71] |
| Creates | Epic, Feature, Enabler story, Task, Bug, Spike, Issue, Change Request, Waiver, Deferred Work, Execution Gate, Prompt document, sprints | §4 [call C85] [call C29] [D-163] |
| Moves | Epic and Feature to Approved, Feature to Active. Deferred moves. Removed moves under a Change Request. Won't fix closes of a Bug or Production Bug. Duplicate and Cannot reproduce closes of a Bug only, never of a Production Bug | §4.1 to §4.7, Won't fix §4.5 and §4.6, Duplicate §4.5 [call C85] |
| Moves | Issue to Active or Withdrawn. Deferred Work to Activated. Execution Gate to Active. Test and criterion retirements. Spike to Abandoned | §4.7 to §4.22 [call C85] |
| Moves | Void of an item that the Analyst created | §4.6, §4.11, §4.14 [D-203] [call C114] |
| Proposes | Sprint scope and release scope. It fits carried items into the next sprint's hours at close | [D-165] [D-120] |
| Proposes | Backlog restructuring. The main agent applies it up to the daily cap. Moves above the cap wait for AP-MOVE | [D-125] [D-199] [call C104] |
| Sets | Every estimate: per-kind defaults until 3 actuals exist, then from actuals | [D-138] |
| Never | approves, writes verdicts, claims, or writes code | [D-12] [D-47] [D-06] |
| Never | moves Closed or Removed items, changes a sealed member's membership, or moves a claimed item to another repo | [D-125] |
| Never | runs events, opens impediments, guards the seal, proposes close outcomes, or writes reports. That is the Scrum Master | [D-165] |
| Never | runs release iterations or drafts Decisions and Risks | [D-164] [D-163] |

### E.2.4 Scrum Master (SM)

| Aspect | Access | Tag |
|---|---|---|
| Role | How the work flows: events, impediments, the sealed-sprint guard, close outcome proposals, reports, chasing approvals. Flow manager in Flow mode | [D-165] [D-117] |
| Tools | Read tools, `report_write`, `notify`, `impediment_open`, `outcome_propose`, `approval_rank`, `item_move` (Impediment moves only) | [call] |
| Reads | Everything in its project | [D-117] |
| Creates | Issue of kind Impediment, reports, notifications, outcome proposals | [D-117] §4.8 |
| Moves | Impediment New to Active | §4.8 |
| Batches | Pending sealed-sprint changes into one daily approval set | [D-142] |
| Proposes | Close outcomes: Carried, Returned or Split | [D-120] |
| Away plan | During an approved away plan, a proposed close outcome applies automatically only when it matches the away plan and the D-120 default rule. Any other proposal applies as Returned and is listed for the operator's return. No Split runs while the operator is away | §6.2.1 [D-131] [D-198] |
| Reports | The daily report lists entries only, with no recap prose. The entries are pending decisions, exceptions, chores, operator checks and restructuring batches with their undo | [D-117] [D-227] |
| Reports | Chores done under each repo's standing Chore enabler, and every operator-verified PR check, in the daily report | [D-187] [D-185] [call] |
| Reports | Each restructuring batch that the main agent applied, with its one-tap undo, in the daily report | [D-199] [call C104] |
| Lists | A `Verifying` claim with no merge, or no chore Task close, for the stall time (default 24 hours), in the waiting list | §6.4.1 [D-203] [call C109] |
| Never | sets scope, priority or verdicts, approves, writes code or estimates | [D-117] |
| Never | proposes ordering, splits, estimates, capacity fit or scope. That is the Planner. The two meet at planning and close | [D-165] [D-120] |
| Never | talks to consumer agents directly. Nudges go through the main agent | [D-118] |

### E.2.5 Verifier (VE)

| Aspect | Access | Tag |
|---|---|---|
| Role | Checks done-claims against evidence, checks pull requests, starts trusted runs, writes verdicts | [D-47] [D-103] [D-134] |
| Tools | Read tools, mirror read, `trusted_run_start`, `pr_check_record`, `verdict_write`, `inspection_record`, `item_move`, `item_create` | [call] [D-186] |
| Reads | Every item, link, run, PR and commit of its project | [call] |
| Creates | Bug, Test Suite, Test Case, Shared Steps, Shared Parameters, Waiver, Lesson | §4 [call C85] |
| Moves | Resolved to Closed for every verified type, after the merge run. Resolved back to Active on a failure | [D-47] [D-103] §4 |
| Moves | With a live operator approval only: Epic Resolved to Closed (AP-EPIC, or the coincident AP-GO), and a requirement story with no live criterion to Closed by force (AP-FORCE) | §4.1, §4.3 [D-83] [D-22] [D-227] |
| Moves | Production Bug New to Closed as Cannot reproduce or Duplicate | §4.6 [D-227] |
| Moves | Decision to Implemented. Risk to Mitigated, Materialized, Retired (on the Architect's proposal, D-231) or Closed. Execution Gate outcomes unless Human Required. Feedback to Verified. Impediment and other Issues Resolved to Closed | §4.8, §4.15, §4.16, §4.22, §4.23 [call C85] [call C115] |
| Moves | Acceptance Criterion to Superseded, under an approved Change Request (AP-CR) | §4.14 [D-124] [call C114] |
| Moves | Bug and Production Bug to Closed as Converted. It sets the Final Cause in that move | §4.5, §4.6 [D-64] [D-203] |
| Writes | Verdicts and PR checks | [D-85] [D-147] |
| Writes | A Met verdict on a live Acceptance Criterion cites one of two records. One is a linked Test Case with a current Pass. The other is an inspection record that says what was checked. A bare commit citation does not count | [D-186] |
| Checks | Commits on a release ref that came from an unverified merge, in scope or not. Go stays blocked until it checks each one or the operator accepts it | [D-189] |
| Decides | The Final Cause of a Bug or Production Bug: while Resolved for Fixed, in the move for Converted. Whether an editorial edit keeps the meaning | [D-64] [D-137] [D-203] |
| Checks | That the finish merges and tags the tested commit, and that the finish deploys the candidate's recorded build | [D-175] [D-192] |
| Records | The deploy receipt's source: observed or operator-attested | [D-175] [D-192] |
| Writes | The combined-run criterion verdict from the runner's result, naming the criterion revision and the candidate manifest | [D-178] [D-47] |
| Checks | Per-case results. A skipped or missing Test Case is unproven | [D-171] [D-85] |
| Proposes | A regression opt-out of a reproducing test, with a reason. It applies only after the operator's one-tap AP-OPTOUT. The main agent applies it | §7.4 [D-91] [D-200] [call C105] |
| Writes | Test Cases, and moves them to Ready. Each case it created or readied reads "Verifier-written". Every Verifier-written case that a release uses is audited by the operator when it is readied, besides the sample. The audit has a per-release cap of 3. Above the cap, known-bad checks run on the rest | §7.4 [D-200] [D-213] [call C105] [call C120] [D-220] [D-226] |
| Waits | When only models below the Verifier floor remain | [D-133] |
| Never | claims items, so it never verifies an item it claimed | [D-47] |
| Never | approves, sets scope, or writes code | [D-12] [D-06] |

### E.2.6 Curator (CU)

| Aspect | Access | Tag |
|---|---|---|
| Role | Drafts lessons, conventions and skills. Runs the retrospective with the Scrum Master | [call C3] [D-117] |
| Tools | Read tools, `item_create` for Lesson and Prompt document, `item_move` (Impediment resolve only), `link_add`, `assignment_take`, `assignment_release` | [call] [D-192] [call C92] |
| Reads | Journal, retrospective data, framework outputs that the connector maps to lesson candidates | [D-59] |
| Creates | Lesson (Proposed), Prompt document (Draft) | §4.20, §4.24 |
| Assigned | Lesson items, as assignment claims without a branch. The server holds the lease (§6.4.1, `04` F.2.4) | §2.2 [call C3] [D-192] [call C92] |
| Resolves | An Impediment that blocks an item it claimed | §4.8 [D-203] [call C115] |
| Never | approves or promotes a lesson. AP-LES is the operator's | [D-83] |
| Never | writes skill files into repos | [call] |

### E.2.7 Screener (SR)

| Aspect | Access | Tag |
|---|---|---|
| Role | Screens untrusted text that can reach a consumer or a model. Builds and redacts feedback bundles | [call C3] [call C18] |
| Tools | `screen_text`, `bundle_build`, `feedback_propose` | [call] |
| Reads | Regex-flagged text, all imported text, all inbound feedback text, and feedback context only | [call] [D-240] |
| Creates | Outbound Feedback (Proposed). Screen results on text fields | §4.23 |
| Never | files feedback. AP-FILE is web-only | [D-68] |
| Never | approves or changes process, budget or settings, because it reads untrusted text | [D-121 R14] |

### E.2.8 Architect (AR)

| Aspect | Access | Tag |
|---|---|---|
| Role | Decisions and ADRs, Constraints and non-functional stories with the Analyst, Risks and mitigation, design-gap triage, change-impact analysis, technical Spikes | [D-163] |
| Tools | Read tools, `trace_query` for impact analysis, mirror read, `item_create` (also for Decision, ADR and Risk drafts), `item_update`, `item_move`, `link_add`, `impact_report` | [D-163] [call] [D-227] |
| Reads | Project items, links and repo content from the mirror. Repo content is untrusted text | [D-121 R14] [D-56] |
| Creates | Decision (Draft or Proposed), Risk, Constraint, technical Spike. Of the User Stories, only a Non-functional story, co-authored with the Analyst. The main agent only relays a Decision draft to the operator | [D-163] [D-203] §4.3, §4.7, §4.15 to §4.17 |
| Moves | Decision Draft to Proposed, and Deferred. Risk to Active, Materialized or Rejected. Proposes Risk State Retired with a reason, which the Verifier moves [D-231]. Technical Spike to Abandoned | [D-163] §4.7, §4.15, §4.16 [call C113] [D-231] |
| Triages | Bugs and Production Bugs whose proposed cause is a design gap | [D-163] [D-64] |
| Proposes | Risk State Retired through a typed proposal record, which the Verifier's move cites | [D-231] [D-237] |
| Writes | Change-impact reports on Change Requests and Decisions | [D-163] |
| Owns | Technical Spikes: it sets Hypothesis, Metric, Threshold and Method, and may append to the Findings. Every Experiment and PoC runs under a code claim of a consumer agent or the operator. The claimer writes the Findings and the Outcome and moves the Spike to Resolved | §3.8 [D-163] [D-166] [D-203] [call C113] [call C116] [D-227] |
| Never | claims an item. It has no code claim, branch or worktree | §2.2 [D-203] [call C113] |
| Never | approves a Decision, Constraint or Risk acceptance. AP-DEC, AP-CON and AP-RISK are the operator's | [D-83] |
| Never | sets the final cause of a Bug, writes verdicts, or estimates | [D-64] [D-47] [D-116] |
| Never | changes process, budget or settings, because it reads untrusted text | [D-121 R14] |

### E.2.9 Release Manager (RM)

| Aspect | Access | Tag |
|---|---|---|
| Role | Release iterations: version proposal, notes in English and Arabic, finish story, stabilization list, deploy and rollback records, Hotfix and Patch scheduling. Prepares Go | [D-164] |
| Tools | Read tools, `item_create` (finish story), `release_create`, `version_propose`, `notes_draft`, `stabilization_set`, `candidate_prepare`, `combined_run_request`, `deploy_record`, `go_prepare` | [call] |
| Reads | Releases, scope, release checks, tags and deployments from the mirror and connectors | [D-164] [D-56] |
| Creates | Release iterations, the finish story per repo row, deploy and rollback records | [D-164] [D-145] [D-129] |
| Moves | Release to Planned. Tag-only stabilization start. Drops open Severity 3 and 4 items from the stabilization list before Ready | [D-164] [D-145] |
| Schedules | Hotfix releases for urgent fixes, and Patch releases for planned Production Bug fixes that cannot wait for the next release (D-228). Tamheed Agile Factory's own routine accepted feedback ships in the next scheduled release, not in a Patch. Scheduling a list item still needs AP-SEAL | [D-164] [D-72] [D-227] |
| Prepares | The AP-GO request: version, notes in both languages, dropped items, waived checks | [D-164] [D-52] [D-81] [D-96] |
| Prepares | The list of unverified-merge commits on the release ref in the Go request (rel-unverified-merge, §6.6). Go stays blocked while one is neither checked by the Verifier nor accepted by the operator. No Waiver and no AP-FORCE clears it | [D-189] [D-203] [D-227] |
| Marks | A build outside the trusted build, and a deploy receipt without evidence read on the deployment target, as "operator-attested" in the Go request and reports. A registry digest alone never makes a receipt observed | [D-192] [D-218] [D-227] [call] |
| Coordinates | The candidate build: version committed first, then a manifest of each repo's source commit and artifact digest. The finish story opens first, and a consumer agent works it under a claim | [D-175] [D-179] |
| Requests | The trusted build. SP1 runs it as a sandbox launcher job. SP1 also reads the deployed digest on the target for an observed receipt. For the product's own release, the CLI on the home server reads the running digest and sends the receipt, as SP1's probe | [D-237] [D-240] |
| Records | The combined run, Go and the deploy receipt against that manifest. Any change makes a new candidate with a new run and Go | [D-175] [D-169] |
| Records | Promotion per repo: expected and observed refs, tag and outcome. Main fast-forwards from the expected head to the tested commit. A diverged main means a new candidate. Tag-only uses a `release/X.Y.Z` branch | [D-175] [D-179] [D-180] [D-172] |
| Records | A partial promotion stays recorded with its kept tag. Its recovery is a new candidate, version, combined run and Go. Row states come from the mirror only. A partially promoted release is final, and the server refuses its deploy record | [D-180] [D-235] |
| Shows | In Flow mode the release scope is an explicit list. At the branch cut the server snapshots it, and the AP-GO request shows the snapshot (§6.5) | [D-192] [call C96] |
| Records | The deployment receipt against the manifest, with its source: operator-attested, or observed on the deployment target. The shipped candidate takes no new commits after Go. Later merge-backs proceed | [D-179] [call] |
| Records | Builder provenance on the candidate: builder identity, build definition, resolved dependencies, output digest, in SLSA terms | [D-175] [call] |
| Never | waives or forces the combined run | [D-176] |
| Never | records a deploy of a release marked "unapproved tag", or prepares the next Go in the same repos while the mark stays. The server refuses both until the operator accepts the tag or rolls the release back. No Waiver and no AP-FORCE clears the mark | [D-209] [call C121] |
| Never | approves Go, a rollback or a Waiver. The operator approves | [D-164] [D-83] [D-129] |
| Never | sets sprint or release scope, except the stabilization list of a release in Stabilizing (§6.5). The Planner proposes the scope | [D-165] [D-164] |
| Never | writes verdicts or code | [D-47] [D-06] |

## E.3 External actors

### E.3.1 Consumer agent (CA)

| Aspect | Access | Tag |
|---|---|---|
| Identity | One actor per connector token, one host in one repo. Each machine's token is its own actor. Sessions recorded below it | [D-48] [D-240] |
| Tokens | The MCP token, which can never approve. Hooks hold the approval token | [D-26] |
| Tools | Read, plan, write, claim, evidence and converse groups. `feedback_propose` | [call] |
| Reads | Its own project only | [D-15] |
| Creates | Task, Bug, Production Bug, Issue, Risk, Change Request, Deferred Work, Test Case, Shared Steps, Shared Parameters, Lesson, Feedback | §4 [call C85] |
| Moves | Claim moves of User Story, Bug, Production Bug and Spike: to Active, to Resolved. Resolved back to Active before the PR check. This includes the technical Spikes that the Architect owns | §4.3 to §4.7 [call C63] [call C113] |
| Works | The release finish story under its own claim, before candidate preparation | [D-179] |
| Works | Chore Tasks under the repo's standing Chore enabler (§6.4.3): a claim, a branch, a PR check and a passing test. No Feature, seal or approval | [D-187] |
| Moves | Task moves. Test Case and Shared Steps to Ready | §4.4, §4.11, §4.12 [call C85] |
| Closes | Its own Task under rule T | [D-108] |
| Closes | Its own chore Task after the post-merge pass at the merge commit, while its claim is `Verifying`. This is the one close that a `Verifying` claim allows | §4.4, §6.4.1 [D-203] [call C107] |
| Resolves | An Impediment that blocks an item it claimed | §4.8 [D-203] [call C115] |
| Writes | Evidence, handoffs and agent-reported verdicts. They never count for Closed | [D-141] |
| Merges | Its own pull request, after the PR check passes. The Verifier records it, or the operator records an "operator-verified" check. Only a PR check bound to the head commit satisfies the merge hook. An inspection record never does | [D-105] [D-185] [D-203] |
| Never | approves, sets a verified state, or writes a trusted verdict | [D-26] [D-47] [D-85] |
| Never | estimates its own work, or moves items between sprints | [D-116] [D-120] |
| Never | changes hook scripts, connector settings, MCP files or the per-host rules file [D-252] without the operator's approval | [D-132] [D-252] |

### E.3.2 Connector hooks (HK)

| Aspect | Access | Tag |
|---|---|---|
| Tokens | The approval token, read only by hook scripts. Never exposed through env vars or MCP | [D-26] |
| Calls | Hook API only: brief, checks, git pings, heartbeat, hours, handoff, approval capture, contract status, drift, replay | [call K6] |
| Never | sends an approval the operator did not give in the host dialog | [D-16] |

### E.3.3 Local tool (LT)

| Aspect | Access | Tag |
|---|---|---|
| Identity | A local tool that the operator accepts receives its own token | [D-140] |
| Writes | Only through server tools, as a batch, with the same rules, revision checks and journal | [D-140] |
| Types | The types and fields the operator names when it accepts the tool | [call] |
| Never | opens the database. Never approves. Approvals it needs come from the operator | [D-140] [D-121 R10] |

### E.3.4 Trusted runner (RN) and the sandbox

| Aspect | Access | Tag |
|---|---|---|
| Identity | A server-controlled service with its own token. Never the consumer agent | [D-151] |
| Calls | Runner protocol only: lease a job, fetch the candidate's commits and artifacts from the server, report per-case results against the manifest | [call K7] [D-171] [D-175] |
| Writes | The result of its own leased job, bound to job id and commit | [D-134] [call] |
| Never | reads server data or other repos. No network beyond the repo allowlist | [D-152] |
| Isolation | Home server: a second Docker daemon, no access to the server's daemon or volumes. Unprivileged jobs without sockets or runner credentials. Windows: the token-holding identity is apart from the test process | [D-168] [D-177] |
| Runner VM role | Each job runs in a disposable Linux VM with its own private Docker daemon. The job never gets the server's daemon or the sandbox's daemon (`01` C.2.8) | [D-241] |

### E.3.5 CI pipeline

| Aspect | Access | Tag |
|---|---|---|
| Writes | Test results only, never verdicts. It writes with a CI token for one project | [D-47] [D-203] [D-240] |
| Counts | Only results from the trusted run count for Closed. A consumer's own output is evidence only | [D-134] |

### E.3.6 Operator (OP)

| Aspect | Access | Tag |
|---|---|---|
| Role | The product owner. It marks one live Epic as the Product Goal. While an Epic holds it, only the operator edits that Objective | [D-201] [call C103] |
| Approvals | Every approval code, in the web UI or the consumer chat, AP-MOVE and AP-OPTOUT included. AP-FILE and AP-OPS in the web UI only | [D-12] [D-34] [D-68] [D-121 R13] [D-199] [D-200] |
| Verifies | Any verified state, never on an item the operator claimed | [D-47] |
| Verifies | Records a PR check in the web UI when the Verifier cannot run. The journal and reports mark it "operator-verified". This head-bound PR check is the only operator record that satisfies the merge hook | [D-185] [D-133] [D-203] |
| Inspects | Writes an inspection record that says what was checked. It can make a criterion Met. It is criterion evidence only and never unlocks a merge | [D-186] [D-203] |
| Decides | The Final Cause of a Bug or Production Bug, as the Verifier does | §7.2 [D-64] [D-203] |
| Accepts | An unverified-merge commit on a release ref, so it stops blocking Go | [D-189] |
| Forces | Forced moves under AP-FORCE. AP-FORCE never passes rel-combined-e2e and never clears rel-unverified-merge | [D-83] [D-176] [D-203] [D-227] |
| Controls | Ends any claim, a stalled `Verifying` claim included. Stops or resumes any sub-agent. Raises budgets. Issues and revokes tokens | [D-121 R4] [D-147] [D-43] [D-15] [call C109] |
| Undoes | A restructuring batch, with one tap in the daily report. Each inverse move runs under its own rules | [D-199] [call C104] |
| Never | is bypassed by an auto-answer or a delegate, except an approved away plan | [D-121 R6] [D-131] |

## E.4 Summary matrix

Y = allowed, - = never, P = proposes only, A = only with a live operator approval.
This matrix is generated from `../process/process-definition.yaml` (D-204). The rows "Create items" and "Approval moves" are derived from the moves of process model §4, and the other rows are held in the definition. Edit the definition, not this table.

| Right | MA | AN | AR | PL | SM | RM | VE | CU | SR | CA | LT | RN | OP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Read project items | Y | Y | Y | Y | Y | Y | Y | Y | flagged | Y | Y | - | Y |
| Create items | Change Request, Feedback (Outbound), Waiver | Acceptance Criterion, Change Request, Constraint, Deferred Work, Document (kind Prompt), Epic, Execution Gate, Feedback (Outbound), Issue, Production Bug, Spike (Research about needs, users or the domain), Test Case, User Story (requirement) | Constraint, Decision, Feedback (Outbound), Risk, Spike (Experiment, PoC), User Story (Non-functional story only, co-authored with AN) | Bug, Change Request, Deferred Work, Document (kind Prompt), Epic, Execution Gate, Feature, Feedback (Outbound), Issue (not Impediment, except one with Dependency = true), Spike, Task, User Story (Enabler), Waiver, sprints | Feedback (Outbound), Issue (Impediment only) | Feedback (Outbound), User Story (finish story, before candidate preparation), Release | Bug, Feedback (Outbound), Lesson, Shared Parameters, Shared Steps, Test Case, Test Suite, Waiver | Document (kind Prompt), Feedback (Outbound), Lesson | Feedback (Outbound) | Bug, Change Request, Deferred Work, Feedback (Outbound), Issue, Lesson, Production Bug, Risk, Shared Parameters, Shared Steps, Task, Test Case | batch | - | Y |
| Draft Decisions and Risks | - | - | Y | - | - | - | - | - | - | Risk | - | - | Y |
| Approval moves | A: User Story to Approved (AP-REQ); Test Case to Ready (regression opt-out) (AP-OPTOUT); Acceptance Criterion to Ready (AP-REQ, or AP-CON for a Constraint); Decision to Approved (AP-DEC); Risk to Accepted (AP-RISK); Constraint to Approved (AP-CON); Change Request to Approved (AP-CR); Waiver to Approved (AP-WV); Lesson to Approved, Lesson to Promoted, Lesson to Closed (Superseded, Obsolete) (AP-LES); Document (kind Prompt) to Approved (operator approval) | A: Spike to Active (AP-SEAL if unplanned under S1) | A: Spike to Closed (Abandoned) (AP-SEAL under S1) | A: Epic to Closed (Removed), Feature to Closed (Removed) (AP-CR if approved); User Story to Closed (Removed or Cut) (AP-CR); Bug to Closed (Won't fix), Production Bug to Closed (Won't fix) (AP-DEC on the Decision); Spike to Closed (Abandoned) (AP-SEAL under S1) | - | - | A: Epic to Closed (AP-EPIC, or the coincident AP-GO); User Story to Closed (AP-FORCE if indeterminate); Acceptance Criterion to Closed (Superseded) (AP-CR) | - | - | A: User Story to Active, Spike to Active (AP-SEAL if unplanned under S1); Bug to Active (AP-SEAL if own member under S1); Production Bug to Active (AP-SEAL to put it on a sprint under S1 or on a Hotfix or Patch list. Severity 1 after the fact) | - | - | Y |
| Approve | - | - | - | - | - | - | - | - | - | - | - | - | Y |
| Code claim (branch and worktree) | - | - | - | - | - | - | - | - | - | Y | - | - | Y |
| Assignment claim (no code, no branch) | - | Issue, research Spike | - | - | - | - | - | Lesson | - | - | - | - | - |
| Claim a chore Task under the Chore enabler | - | - | - | - | - | - | - | - | - | Y | - | - | Y |
| Record a PR check | - | - | - | - | - | - | Y | - | - | - | - | - | web, operator-verified |
| Accept an unverified-merge commit for Go | - | - | - | - | - | - | check | - | - | - | - | - | Y |
| Trusted verdict | - | - | - | - | - | - | Y | - | - | - | - | result | Y |
| Verified state | - | - | - | - | - | - | Y | - | - | - | - | - | Y |
| Estimate | - | - | - | Y | - | - | - | - | - | - | - | - | Y |
| Scope proposals | - | - | - | Y | - | - | - | - | - | - | - | - | Y |
| Flow events and reports | - | - | - | - | Y | - | - | - | - | - | - | - | Y |
| Release iteration records | - | - | - | - | - | Y | - | - | - | - | - | - | Y |
| Work the finish story | - | - | - | - | - | - | - | - | - | Y | - | - | Y |
| Coordinate the candidate build | - | - | - | - | - | Y | - | - | - | - | - | - | Y |
| Prepare Go | - | - | - | - | - | Y | - | - | - | - | - | - | - |
| Restructure backlog | Y up to the cap, A above | - | - | P | - | - | - | - | - | - | - | - | Y |
| Regression opt-out | A | - | - | - | - | - | P | - | - | - | - | - | Y |
| Set the Product Goal | - | - | - | - | - | - | - | - | - | - | - | - | Y |
| Final Cause of a Bug | - | - | - | - | - | - | Y | - | - | - | - | - | Y |
| Resolve an Impediment (one with Dependency = true: its assignee, D-228) | - | blocked claimer | - | - | - | - | - | blocked claimer | - | blocked claimer | - | - | Y |
| Process, budget, settings | A | - | - | - | - | - | - | - | - | - | - | - | Y |

Sources: [D-06] [D-47] [D-85] [D-116] [D-117] [D-125] [D-140] [D-151] [D-121 R14] [D-163] [D-164] [D-165] [D-185] [D-187] [D-189] [D-192] [D-199] [D-200] [D-201] [D-203] [call C3]. The matrix is approved by [D-153] and extended by [D-165], D-185, D-187, D-189 and D-199 to D-203. The assignment claim row follows §6.4.1 and [call C92] under [D-192]. The Architect's code claim cell follows [call C113]. The Verifier's approval moves follow §4.1 (AP-EPIC), §4.3 (AP-FORCE) and §4.14 (AP-CR). The operator's create, code claim and finish story cells follow D-153 and [call C116]. Gate A accepted C116 (D-227). The Analyst closes no item, and the Scrum Master proposes no Impediment resolution (D-227). An Impediment with Dependency = true is resolved by its assignee, and the Planner may create it (D-228).

## E.5 Model router and budgets

### E.5.1 Levels and routing

| Rule | Tag |
|---|---|
| Models are configurable per agent and per request class | [D-28] |
| The main agent classifies each request and routes it to a level | [D-28] |
| A deployment can be all local, all Claude, or mixed | [D-28] |
| Claude runs through an API key or a cloud provider. No subscription login | [D-28] |
| Three levels: L1 local or small, L2 mid, L3 top | [call] |
| Default mapping: main agent L2, Verifier L3, Architect L3, Analyst L2, Release Manager L2, Planner L1, Scrum Master L1, Curator L2, Screener L1 | [call] |
| Request classes for routing: the four F.3 task types for the main agent. Sub-agents route per agent | [D-240] |
| The engine works with no model. The setup asks for a remote provider key, with a cost warning, or for a local endpoint. A Claude preset is offered. No spend by default | [D-245] |
| A new install uses one model for every agent (`00` A.7). The setup checks that choice against the Verifier floor. | [D-245] |
| Each project sets a Verifier floor. The default floor is L3 | [D-133] [call] |
| A provider outage backs off, then uses the next model of the same level, else the task waits | [D-121 R8] |
| ADK's LiteLLM adapter reaches the providers. An own level table selects the model | [call K9] |
| Repo content sent to cloud models has secret hits masked. The SP1 scan module, with its pattern version, runs in the worker | [call C78] [D-240] |
| A per-project switch routes every agent that reads repo content to local models only. Off by default | [D-158] |
| The stored prompt and completion text of an LLM call: text capture is a setting, off by default. When it is on, both directions are scanned before storage, only the operator reads the text, the text expires, and a purge drops it (`05` G.8). This narrows the R18 gap ruling | [D-245] |
| Captured prompt and completion text is kept 30 days by default, a setting. Shortening the retention applies to existing captures. Expired text stays expired after a restore [D-248]. SP1 runs a daily job that deletes expired captured prompt and completion text [D-249] | [D-248] [D-249] |

### E.5.2 Budgets and brakes

| Rule | Tag |
|---|---|
| Each project has a daily and a monthly budget | [D-43] |
| A warning at 80%. At 100% paid models stop. Local models run until the operator raises the budget | [D-43] |
| A new project starts with $5 per day and $60 per month. This default is provisional. The first field release measures cost per agent and per closed story, and the operator then sets it | [D-156] [D-174] |
| Each budget reserves a slice for the Verifier, proposed 30%, that other agents cannot use | [D-174] |
| The Verifier draws the shared part of the budget first, then its reserve. Other agents stop at the budget minus the reserve | [D-240] |
| Cost shows per agent, item and sprint | [D-43] |
| Cost reports include the host's own model spend when the host exposes it, through the host-spend observation of `04` F.4. The label "Tamheed Agile Factory only" applies only when the host exposes none | [D-53] [D-240] |
| Host spend that fits no single item shows as "unattributed host spend" of the project | [D-241] |
| Verification waits only when the Verifier reserve is spent and only models below the floor remain. CI results keep flowing. The brief asks the operator | [D-133] [D-174] |
| Deterministic paths never need an LLM. A spent budget or a model outage cannot block a state move, a gate, rule T or an approval | [D-121 R14] |
| Brakes on write rate, refusal rate and cost rate pause a sub-agent. Paused sub-agents show in the brief | [D-147] |
| Brakes run server side. An SP2 module in the server process sets the pause. SP1 refuses the calls of a paused agent | [D-240] |
| Brake thresholds are project settings. The defaults are 30 writes, 10 refusals and $1 per sub-agent per hour, reset after the pilot | [D-240] |
| The repeated-loop brake: the same tool with the same argument hash and the same result hash, 5 times in the one-hour window, pauses the sub-agent. A poll whose answer changes does not count. The pause is a notice with one-click resume | [D-147] [D-250] |
| Wrong verdicts of a paused window are marked disputed and re-verified. The window holds every verdict that the agent wrote in the brake's measuring window | [D-147] [D-240] |
| The budget guard reserves the cost of each paid call atomically before the call, then settles the real cost. Parallel calls never share a remaining balance. Unsettled reservations survive a worker restart | [D-171] [D-178] |
| The reserved amount is an upper bound from a price table. It counts every billable unit (system text, tools, cached input). Every call sets a maximum output. The price is fixed on the reservation. A paid call whose cost cannot be bounded is refused. The real usage settles it after the call | [D-250] |
| A paid call whose response is lost keeps its effect identity and settles at its reserved amount. The task fails with "paid call lost". The dispatching agent may start a new task, which is new work under the normal budget and brakes | [D-218] [call] [D-240] |
| The effect identity holds until the operator reconciles the lost call. The operator enters the billed amount in the web | [D-240] |
| After a lost paid call, the same work is not dispatched again until the lost call is reconciled or the operator approves the repeat | [D-241] |
