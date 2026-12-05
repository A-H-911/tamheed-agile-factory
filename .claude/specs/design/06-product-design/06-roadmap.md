# Tamheed Agile Factory product design: roadmap

Part H of the product design. Read `00-overview.md` first for status and tags.

## H.1 Build order

Core first. Docs and tests run through all sub-projects. [D-99] [F-07] [D-24]
Full designs of all seven sub-projects come before any implementation plan. SP7, the feedback server, is the seventh. [D-100] [D-246]
The execution sequence in H.6 orders the work from now to v1 acceptance. The prune pass comes first. Gate A (the D-188 batch ruling) follows, before step 1. [D-188] [D-190] [D-191] [D-214]

| Order | Sub-project | Holds | Tag |
|---|---|---|---|
| 1 | Server core | Store, process engine, rules, gates, journal, git export, MCP tools | [D-99] |
| 2 | Agents | Main agent and sub-agents, model routing, budgets, approvals | [D-99] |
| 3 | Connectors | Claude Code and OpenCode, `connect` and onboarding | [D-99] |
| 4 | Web control plane and observability | Web UI in English and Arabic, views, OpenTelemetry | [D-99] [D-19] |
| 5 | tamheed import tool | The separate import tool: importer, fidelity reports, previews and the archive | [D-99] [D-245] [D-246] |
| 6 | Distribution | Docker, brew, choco, the pipeline | [D-99] |
| — | Feedback server (SP7) | Reports, triage, the public status page, its own Keycloak and PostgreSQL. Built in M5, with its own end-to-end exit test (H.2) | [D-246] [D-248] |

Calls on the order:
- The Docker test stage exists from milestone M1, because tests run through all sub-projects. The full pipeline product lands in SP6. [D-17] [D-99] [call]
- The M1 delivery slice of SP6: the server image, the Compose stack with the second daemon, Keycloak and PostgreSQL, the launcher image, `up` with the setup wizard, `restore prepare`, `connect --reauth` and the Docker test stage. The standby package is not in the M1 delivery list. It ships with the standby add-on [D-248]. M6 adds brew, choco, the Linux script, the runner package, publish and signing. [D-240] [D-245]
- SP1 also holds the hook API, the mirror and the trusted-run jobs, because rule T and claims depend on them. [D-134] [call]
- SP1 holds the approval records and the checks that need them. The approval service itself is SP2, as D-99 says. [D-99] [call K3]
- The M1 page is the first slice of the one web app, with the Settings area. There is no throwaway page and no parity test. Approvals need the web from the first claim. [D-12] [D-74] [call] [D-245]

## H.2 Milestones

| Milestone | Content | Exit test | Tag |
|---|---|---|---|
| M0 Spikes | The spikes of H.4 as early dependency probes | Each probe passes, or its fallback is recorded. A fallback that would change a decision goes to the operator first, never silently. An integrated result stays open until its milestone passes through the real interfaces | [D-170] [D-35] [call] |
| Pilot | Walking skeleton on Tamheed Agile Factory's own repo: thin hooks, Verifier and sandbox. The skeleton is real code, built under its own approved plan, and kept | One story runs from claim to Closed. Week trace 2 (`../05-week-trace.md` section 6) gives the budget per story: about 2 to 3 operator answers, and 5 operator minutes, the minute budget that Gate A set (D-227). The budget is an estimate from a paper trace. The pilot passes when the story stays within that budget. Up to 50% over the budget passes with a review, and the measured numbers reset the budget [D-205]. More than 50% over stops the build. The verification wait is under 1 hour, and nothing passes wrongly. The pilot also measures calls and cost per closed story per agent. Else the full build does not start | [D-190] [D-195] [D-196] [D-197] [D-227] |
| M1 Core skeleton | SP1: store, engine, gates, journal, export, mirror, MCP tools, hook API, home sandbox runs | A scripted client takes a story from claim to Closed after merge, with all checks. Gate C passes: a same-machine restore from the backup destination into isolated staging, with the original fenced | [D-99] [D-103] [D-191] [call] [D-245] |
| M2 Agents | SP2: main agent, Analyst, Architect, Planner, Verifier first. Then Scrum Master, Release Manager, Curator, Screener. Router, budgets, A2A | An intake becomes approved stories through web approvals. The Verifier closes a story | [D-99] [D-27] [call] |
| M3 Connectors | SP3: OpenCode first, then Claude Code. `connect`, worktrees, hard block, chat capture | A new repo of the pilot setup runs on Tamheed Agile Factory end to end. Both hosts pass this exit test. The one-machine restore drill runs again with real connectors (`05` G.6.1) [D-248]. The one-machine free-path exit test runs here [D-248] | [D-99] [D-04] [call] [D-245] [D-248] |
| M4 Control plane | SP4: boards, inbox, health, cost, agent runs, the live agent activity view (D-219), EN and AR | UI end-to-end tests pass in both languages | [D-99] [D-19] [D-32] |
| M5 Migration | SP5: the separate import tool with preview imports and fidelity reports. The product's generic import and final import. SP7: the feedback server [D-248] | A preview import of each tamheed repo with a full fidelity report. SP7 passes its own end-to-end exit test: registration, report, triage, pull, released from release notes, daily status return, and a security report that never shows on the public page [D-248] | [D-99] [D-40] [D-245] [D-246] [D-248] |
| M6 Distribution and v1.0 | SP6: images, tap, Chocolatey package, Linux script, runner package. All three package channels | Install on macOS, Windows and Linux from the release channels | [D-99] [F-14] [D-20] [D-245] |
| v1 acceptance | Two anchors: Tamheed Agile Factory's own next release, and a migrated Field project B or Field project A release compared to its last tamheed release | Measured: operator minutes, interruptions, startup tokens, false blocks, verification wait, cost per closed story. Reject v1 if any week of the window exceeds 30 operator minutes (the release audit is counted apart, at most 20 minutes per release), the verification wait fails on its fixed cohort, or any false green occurs. The wait reads "insufficient evidence" while pending requests could still change the result. Operator minutes count on one combined calendar week across both anchors. The minute formula is fixed at Gate A. v1 certifies only the model routes, dashboards and result adapters that the two anchors use, and publishes that tested set. The H.7 protocol gives sources, window and baseline | [D-170] [D-181] [D-192] [D-194] [D-206] [D-207] [D-226] |

- The unattended loop ships in v1. It is proven with stop words, brakes and parking before M6. [D-41] [D-147]
- The Codex connector comes later, after the first two hosts. Neither Cursor nor Grok Build is in v1. Both are listed as possible later hosts. [F-03] [D-29] [D-245]
- Images and packages stay private until Tamheed Agile Factory runs its own development for a full release cycle. Before that, images are private container images on GHCR only. Then public GHCR, tap and choco. [D-02] [D-161] [D-245]
- A new exit test for constraint 2: a new one-machine install on the free path (free container runtime, OpenCode with a local model, no phone, no second machine) takes one story from claim to Closed. It runs at M3, owned by SP6, with every sub-project contributing. [D-242] [D-245] [D-248]
- The standby add-on is designed in v1. It does not gate the one-machine M1. Its exit test is the two-machine loss drill (`05` G.6.1). [D-245]
- The acceptance measures (operator minutes, the two-anchor timing, the Oracle 2 audit, the Verifier-test audit) are one switchable feature, off by default, on for the product's own acceptance (H.7). [D-245]
- SP7, the feedback server, is built in M5, with its own end-to-end exit test. [D-246] [D-248]

## H.3 tamheed migration roadmap

### H.3.1 Phases

| Phase | Step | Mitigation | Tag |
|---|---|---|---|
| 0 | Both run. Existing repos stay on tamheed. New repos start on Tamheed Agile Factory | None needed | [D-04] |
| 1 | The separate import tool runs repeatable preview imports from each repo's committed tamheed JSONL, read at a pinned schema [D-245]. A census of package data across all branches and worktrees runs before each preview. The tool never opens a copy through tamheed | Each preview produces a fidelity report: mapped, split, needs a mitigation | [D-40] [D-218] |
| 2 | The operator reviews the fidelity report and the D.3 rows that apply to the repo | Every non-migrating behaviour has its mitigation in `02` D.3 | [F-12] [call] |
| 3 | One final import on the operator's command, at a slice boundary: no work item is in progress or in review | tamheed stays the writer of record. Nothing is archived yet. The repo link with AP-PROC and `connect` come next, then the connector switch. The final import is an AP-OPS approval | [D-40] [D-203] [D-208] [D-240] |
| 4 | Connector switch in the repo, after the final import and the repo link with `connect`: disable the tamheed plugin, remove the tamheed note span, write the pointer. A `connect` switch mode makes every edit as one AP-PROC change [D-240] | The plugin disable is the freeze: tamheed writes stop. No tamheed release is built for the migration. The switch changes protected files, so it needs the operator's approval. Until it passes, the server refuses claims on the repo's items | [D-132] [D-30] [D-203] [D-208] [call C111] |
| 4a | Archive, after the connector switch of the repo passes. The separate import tool handles it [D-245] | The archive is a tagged commit plus a zip of the tamheed store. The zip becomes a project attachment. Nothing reopens it through tamheed. Tamheed Agile Factory becomes the writer of record for the repo | [D-40] [D-203] [D-208] [call C111] [D-240] |
| 5 | The project starts in Flow mode | Switch to Sprint mode by an operator gate | [D-73] |
| 6 | tamheed stays installed for repos that did not migrate | Each repo migrates when the operator chooses | [D-04] |

### H.3.2 Rules during migration

| Rule | Tag |
|---|---|
| No tamheed release is built for the migration. tamheed writes stop when the operator disables the tamheed plugin at the connector switch. That disable is the freeze. tamheed stays the writer of record until the connector switch of that repo passes | [D-208] [D-203] [call C111] |
| If the final import fails its checks, the switch does not run. The tamheed store stays the truth and nothing is archived | [D-121 R13] [D-208] [call] |
| Every re-import compares against the previous final import, so no write between the two is lost silently | [D-208] |
| A repo's archive is made only after the connector switch of that repo passes. It is a tagged commit plus a zip, and nothing reopens it through tamheed. The archive is the last migration step for the repo | [D-40] [D-203] [D-208] [call C111] |
| If the switch fails, the repo reads "switch failed". The operator enables the plugin again, and tamheed writes again. The server refuses claims on the repo's items. A new final import runs before the next switch, and it compares against the previous final import. It loads a new project. The previous project is retired, kept and not purged, after the operator confirms. The operator owns the recovery, with the main agent | [D-203] [D-208] [call C111] [D-240] |
| The order for a repo is: the final import, then the repo link with AP-PROC and `connect`, then the switch, then the archive | [D-240] |
| The switch commit lands on a shared branch. The operator accepts it as a chore with a reason, through the D-146 path | [D-240] |
| A preview masks a write-scan hit and lists it. The final import refuses while a hit is neither fixed in tamheed nor passed by the operator | [D-240] |
| A scan hit in the archive zip follows the final-import rule: the archive step waits until the hit is fixed in tamheed or the operator passes it | [D-241] |
| The old preview stays until its replacement and that replacement's fidelity report are both ready | [D-241] |
| After the archive there is no way back through a tool. To return a repo to tamheed, the operator reopens its archive commit and enters new work by hand. No reverse export is built | [D-216] |
| Source Alias keeps each tamheed id. Legacy id markers in imported text resolve through Source Alias | [call C23] [D-218] |
| Requirements that span slices split into one story per slice | [D-80] |
| Past operator confirmations import as approvals marked "agent-asserted, unverified" | [call] |
| Stored requirement states import as stored. No cascade re-runs | [call] |
| Imported legacy states and verdicts never satisfy a gate. Only Tamheed Agile Factory evidence counts | [D-171] |
| An item that was settled in tamheed imports as "legacy-settled". It never blocks a gate, never counts as verified delivery and shows a legacy badge. New work in its scope gets the normal gates. The SP5 mapping table (H.3.4) names the settled tamheed states | [D-215] [D-171] [call C124] |
| An imported item in flight (not Closed) resumes by type and state (§6.5) | [D-192] [D-203] |
| A code item in flight is a User Story, Bug, Production Bug, Spike with code or chore Task. Before Closed it needs a new claim, a PR check, the merge, a post-merge run and current criterion evidence | [D-192] [D-203] [D-218] |
| An imported ordinary Task resumes In Progress under its parent's claim (§4.4). It needs no claim, branch or merge of its own. Until its parent has a new claim, it accepts no write | [D-218] [call C124] |
| An imported code item whose commit is already merged into its merge target uses that merge commit. It needs no new pull request or merge, and waits in Resolved with no claim. The Verifier runs a trusted run and current criterion evidence on that commit. A pass closes the item, with its imported ordinary Tasks in the same move, and counts as the check of the merged range. A fail returns it to Active, and the fix needs a new code claim (§6.5) | [D-218] [call C124] |
| A Decision, Issue, Test Plan or other non-code item in flight needs re-approval or re-review by its normal owner. The normal owner is the actor of the item's next move in §4. A move that needs an approval asks the operator again | [D-203] [call C110] |
| An imported Closed item stays Closed and is legacy-settled. It never counts as verified delivery | [D-203] [D-171] [D-215] |
| tamheed claims and locks do not migrate. An agent claims again under Tamheed Agile Factory | [call] |
| Imported text passes the write scan and the Screener before any consumer sees it | [D-121 R14] [call C78] |
| Link use is measured in preview imports | [call C26] |
| A baseline Release is created at import | [call C28] |

### H.3.3 Per consumer repo

This table describes the pilot setup and names the operator's machines. [D-245]

| Repo | Consumer machine | Specific risk | Mitigation | Tag |
|---|---|---|---|---|
| The tamheed repo itself | The Windows PC | It ships the plugin that other repos use | It migrates last, or stays on tamheed. Its agent stays the knowledge source | [D-04] [D-60] [call] |
| Field consumer repo 1 | The Windows PC | Windows worktrees and line endings. Scripts built on tamheed exports | Spike S6. Registered scripts move to read tools | [D-104] [D-140] [call] |
| Field consumer repo 2 | Another fleet machine | Heavy use of interview slates | Slates become web forms and batch approvals. Old slates become attachments | [D-136] [call] |
| A new repo | Any fleet machine | None | It starts on Tamheed Agile Factory with a normal intake | [D-04] |

- The order is the operator's choice. The proposal: the repo with the least work in flight goes first. [D-04] [call]
- Consumers on other machines reach the home server through remote access. There is no sync. [D-05] [D-15] [D-245]

### H.3.4 SP5 import tool deliverables

| Deliverable | Content | Tag |
|---|---|---|
| Importer mapping table | One row per tamheed type and kind. Each row maps every column. It maps each state to a target state, with Resolved and Closed explicit. It maps each relation by kind pair and each journal event. It gives the id and alias rule, the approval-evidence class and the gate eligibility. Each row has one test row | [D-218] |
| Fixture test | The mapping table is tested on the tamheed lab fixture before the first preview of a field repo | [D-218] [call] |
| Source read | The importer reads committed JSONL at a pinned schema version. It never opens a copy through tamheed | [D-218] |
| Package-data census | Before each preview, a census lists the package data across all branches and worktrees of the repo | [D-218] |
| Accepted mapping choices | The mapping table takes the choices of the SP5 design as written (`../08-subprojects/sp5-migration-feedback.md` sections 1.3 to 1.5). A settled item maps to Closed with the matching Disposition and carries Legacy Settled. A DEF- row is always a Bug. Each story of a split row carries the alias plus a slice qualifier. A WBS- row becomes a Task under the story it implements, when it implements one requirement in its own slice. Else it becomes a User Story of kind Enabler under the slice Feature. Documents, diagrams, glossary and reports become project attachments. MS- becomes an Iteration Path node with its date. Omissions and a lone HYP- become fidelity lines. The approval-evidence classes are "agent-asserted, unverified" and "none" | [D-240] |

## H.4 Spikes before building

| Id | Spike | Question | Pass criteria | Fallback | Gates | Tag |
|---|---|---|---|---|---|---|
| S1 | ADK pause and resume for approvals | Can a conversation wait for an approval for days and resume after a restart? | Wait over a restart. Resume on the answer event. No duplicate side effects | Approval records stay independent. The conversation rebuilds from the journal | M2 | [D-27] [call K3] |
| S2 | ADK SQLite session store | Does it hold under real use? | Parallel sub-agents, a crash during an approval pause, resume after restart, one store per project file. Backups do not copy sessions: after a restore, each agent resumes from its last handoff and the journal (C126) | An own store on the D-25 schema | M2 | [D-35] |
| S3 | OpenCode fail-closed blocking | Does a plugin crash or timeout block the action? S3 also lists OpenCode's real load paths, including files that a plugin imports and symbolic links. The OpenCode protected-file list follows it (`04` F.4) [D-250] | A deny holds on crash, timeout and bad output, on the pinned version | OpenCode runs at level 1, shown as "soft enforced". If the connector cannot block a change to a protected file, the drift hash catches it at session start and before a commit, and tracked work stops until the operator approves [D-250] | M3 | [D-29] [call] [D-250] |
| S4 | Chat answer capture, Claude Code and OpenCode | Does the hook receive the operator's answer, and can it tell a timeout or pre-filled answer? For OpenCode, does the form reply belong to the question tool? | The answer shape is stable on pinned versions of both hosts. Timeout and pre-filled answers are detectable. The contract test exists | Chat approval off for that host. Web approval only | M3 | [D-74] [D-16] [call] |
| S6 | Windows worktrees and line endings | Do worktrees, long paths, hooks and LF exports work on Windows? | Probe in M0: worktree, path and export checks on a Windows machine [D-245]. Integrated in M3: a full claim-to-Closed run with zero diff on export round trips | Connector-side path and line-ending rules. A Windows runner for tests | M0, M3 | [D-104] [D-38] [D-151] [call] |
| S7 | A2A 1.0 SDK conformance | Does the Python A2A SDK pass the conformance kit for our task types? | The kit passes for JSON-RPC with streaming | Bridge-only would change D-37. The operator decides: own A2A layer, or a new decision | M2 | [D-37] [D-170] |
| S8 | MCP dual revision | Does the Python MCP SDK serve both revisions from one endpoint? | Both forms pass the same tool contract tests | A thin revision adapter in front of the SDK | M1 | [D-87] [call] |
| S9 | Sandbox trust limit | Does the second daemon hold the D-177 trust limit? How does it run? | Denied network hosts fail and allowlisted hosts pass. Server volumes are not reachable. Unprivileged jobs. No daemon sockets or runner credentials in jobs. No writable state shared across projects. CPU, memory and disk limits hold. Windows: the token identity is apart from the test process. Hooks stay responsive under test load. Negative tests: each of these jobs fails. One asks for a privileged container. One mounts a host path. One opens the server's daemon socket. One reaches the VM host. The second daemon runs rootless in a non-privileged container, never privileged (`01` C.2.8). The spike also runs on the free container programs of S15 [D-245] | A rootless daemon in its own VM, if it passes the same tests. It changes the Compose stack. Gate A allows it only if S9 shows that a rootless daemon cannot run in a non-privileged container. Else no trusted runs | M1 | [D-168] [D-177] [D-192] [call] [D-227] |
| S10 | Bundled Python for brew and choco | Can both packages carry a Python runtime of a fixed version for the CLI? The spike stays for the CLI only [D-245] | Install and start on a clean macOS and Windows machine | Docker Compose is already the one install mode [D-245]. If the spike fails, the CLI installs with a host-native Python through the package manager, proved on clean macOS and Windows machines [D-248] | M6 | [D-33] [D-154] [D-170] [D-245] |
| S11 | SQLite runtime probe | Does the SQLite of the Docker image give what the store needs? The install mode with no Docker is dropped [D-245] | The authorizer callback works per connection. ATTACH is refused. WAL mode holds on Docker volumes with one writer and parallel readers, through a crash. The online backup API gives a consistent copy during writes. The SQLite version is recorded per runtime | Pin an own SQLite build in the image [D-245]. A store change goes to the operator | M1 | [D-192] [D-25] [call K4] |
| S12 | Daemonless image builder | Can a daemonless image builder build the product's own release images under the sandbox limits? | The builder builds the images under the sandbox limits. The launcher then builds them as a trusted build | The pipeline builds the images, and the manifest marks the build "operator-attested" | — | [D-240] |
| S13 | Runner VM role | Can each job of the runner VM role run in a disposable Linux VM with its own private Docker daemon? Where does the VM run? | Each job runs in a disposable Linux VM with its own private Docker daemon. The job never gets the server's daemon or the sandbox's daemon. The spike decides where the VM runs: the home server first, else another runner machine [D-245]. It reports to the operator | For the product's own repo only: the combined trusted run is the set of layers that run in the sandbox with no Docker. Docker stages stay marked pipeline evidence, and the release notes say so. D-173 and D-176 stay as they are | — | [D-241] |
| S14 | MCP session headers | Can the connector supply the session id and the connector version as MCP headers, through a host header mechanism? | The server binds each MCP call to its host session and connector version by the headers, on each host | On a host where the probe fails: claim tools take a session id that the brief supplies, and the server refuses an id that matches no open session of that token | M0 | [D-240] |
| S15 | Docker programs | Does Docker Compose run the stack on each certified runtime? | Docker Engine on Linux. On macOS and Windows, both Docker Desktop and one free program (Colima, Docker Engine in WSL2) | The D-227 VM fallback applies to the sandbox | — | [D-245] |
| S16 | Forgejo pull-request flow | Does the pull-request flow work on Forgejo as on GitHub? | A spike tests the pull-request flow on Forgejo | v1 ships with GitHub only, and the second forge moves after v1 | — | [D-245] |
| S17 | MCP sign-in through Keycloak, per host | Can Claude Code and OpenCode sign in to the MCP server through Keycloak? | The MCP sign-in works in Claude Code and in OpenCode. Both credential flows of a connector (the MCP credential and the approval credential, each a Keycloak client enrolled by device code) pass on each host [D-248] | Only the failing host's MCP path falls back to a server-issued token. Its approval hook, the other host and the runners keep Keycloak identities [D-248] | — | [D-245] [D-248] |
| S18 | Keycloak step-up, per factor | Can Keycloak prove a fresh sign-in by the second factor only, for each factor? | With a passkey, one new passkey confirmation proves it. With a password, the TOTP code does. The sign-in token profile carries `auth_time` [D-248] | A full sign-in again | — | [D-245] [D-248] |
| S19 | Feedback server through ngrok | Does the feedback server work when reached through ngrok's free plan? What does ngrok do at its quota? | The spike measures what ngrok does at its quota. The operator accepted that browser visitors see ngrok's warning page first. A test exhausts the quota and checks the retry after the reset [D-248]. A test runs public sign-ins and a backup while a local hook and an approval run, and checks that ngrok reaches neither admin console [D-248]. SP7 owns this load test of two Keycloak servers on one machine, with SP6 [D-249]. S19 runs with the other spikes, before the LLD [D-249]. S19 measures real use against the two limits, each 80% of a metered quota: requests and outbound bytes [D-250] | If the machine cannot carry the two Keycloak servers, the feedback stack moves to another host, never to a weaker identity setup [D-248]. The quota guard of `04` F.9 is not a fallback. It is always on: near either limit of the monthly budget the server refuses new reports, and installations retry | — | [D-246] [D-248] [D-249] [D-250] |
| S20 | Keycloak lockout, recovery codes and password length | Can Keycloak enforce the old lockout (10 failures in one hour, a 15-minute lock) and ten recovery codes? Can a Keycloak password policy enforce the minimum password length of 15 characters [D-249]? | Keycloak enforces these values. The spike checks the password length with the lockout values [D-249] | Keycloak's documented defaults: 30 failures, a wait up to 15 minutes, a reset after 12 hours, 12 codes. For the password length: if Keycloak cannot enforce 15 characters, the row returns to the operator. A lower default is never taken silently [D-250] | — | [D-248] [D-249] [D-250] |
| S21 | Feedback server registration by device grant | Does the feedback server create one client per installation by the device grant (`04` F.9)? | The feedback server creates one client per installation by the device grant | Maintainers issue single-use invitation codes in the triage UI. Never a shared client | — | [D-250] |

S1 to S4, S6 and S7 are required by the brief. S5 (GitHub issue label retention) is removed, because feedback goes to the feedback server [D-246]. S8 to S11 are [call]. S11 meets a D-192 requirement. S12 and S14 come from D-240. S13 comes from D-241. S15 to S18 come from D-245. S19 comes from D-246. S20 comes from D-248. S21 comes from D-250 [D-250]. Any fallback that would change a decision goes to the operator. [D-170] [D-192] [D-245] [D-246]

- The spikes run first. The LLD is then written on proven ground, with no provisional part (H.6). [D-245]

- Spikes S3 and S4 also set the first published host version floor for Claude Code and OpenCode (`01` C.2.9). [D-192] [call]

## H.5 Detailed-design exit tests

Each sub-project design names these tests and their expected outcome before its build starts. [D-178]

| Sub-projects | Exit test | Expected outcome | Tag |
|---|---|---|---|
| SP1, SP2 | Authenticated queueing and verdict authority | The server authenticates before enqueue and binds each task to its caller. Delegated worker calls are authenticated. Trusted criterion verdicts come only from the Verifier or the operator. Agent-reported verdicts stay, and never count for Closed | [D-178] [D-179] [D-47] [D-141] |
| SP1, SP6 | Restore from a backup older than a purge and an approval revocation | The newer purge record wins. Approvals answered or revoked in the lost window are asked again | [D-178] [D-128] |
| SP5 | Import map that is package-qualified and one-to-many | Source Alias is qualified by package. One source row may map to several stories | [D-178] [D-80] |
| SP3, SP4 | Connector silence | The brief and the control plane show "enforcement unknown since last contact" unless evidence shows the connector disabled | [D-178] |
| SP2 | Worker restart during paid calls | Unsettled cost reservations survive the restart | [D-178] [D-171] |
| SP1, SP2, SP6 | Release candidate walk-through: a version override and a two-repo partial deploy | Each change makes a new candidate with a new combined run and Go. Deploy receipts match the manifest digests. A receipt reads "observed" only from evidence read on the deployment target. A registry digest alone leaves it "operator-attested" | [D-175] [D-176] [D-218] [D-227] |
| SP1, SP2, SP3 | Diverged main at promotion | Main is not at the expected head, so the fast-forward is refused. A new candidate is built, run and approved | [D-179] |
| SP1, SP3 | Parallel merge failure: two pull requests pass at their heads, both merge, and the post-merge run on the second merge commit fails | The item of the second merge owns the fix, under its own claim. No Bug and no second claim opens. The first item keeps its own post-merge result. No item has two claims. A third merge whose run also fails waits as "blocked by the first failure", with its claim unchanged. The run on the first fix's merge commit decides. A pass clears every waiting failure. A fail makes the item of the earliest still-failing merge commit the one owner | [D-210] [call C122] [D-227] |
| SP1, SP2 | Partial promotion: repo A tagged, repo B diverged, with a lost acknowledgment after the tag | A's row reaches Tagged from the mirror alone. The release is partially promoted and final. A's tag stays, its deploy record is refused, and its version is never used again. Recovery is a new candidate, version, combined run and Go | [D-180] [D-235] |
| SP1, SP2, SP6 | Restore between repo A's tag and repo B's, with AP-GO answered in the lost window | A's tag reads "Go lost in restore", not "unapproved tag". AP-GO is asked again for the same manifest. An approval lets B's promotion go on | [D-235] [D-178] |
| SP1, SP6 | Home-server-loss drill run by the G.6.1 standby runbook, the exit test of the standby add-on | Every linked repo can claim again within 4 hours of the operator's confirmation. A lost-window claim is claimed again on its branch. Id reservations, purge records and revocations come from the backup destination | [D-182] [D-234] [D-245] |
| SP1, SP3 | Worktree setup fails after the claim is granted | A retry resumes the same claim id. Incomplete setup shows and is reconciled before takeover | [call] |
| SP2 | Duplicate event and a crash after an external effect | No second filing, notice or paid call. The uncertain outcome is reconciled | [call] |
| SP1, SP6 | Restore after an issue created in the lost window | No externally known id is reused | [D-183] |
| SP7, SP1, SP2, SP4 | Feedback server end to end | Registration, report, triage, pull, released from release notes, daily status return, and a security report that never shows on the public page | [D-248] |
| SP1, SP2, SP3 | A `Verifying` claim with no merge, or no chore Task close, for the stall time (default 24 hours) | The Scrum Master lists it in the waiting list. The operator ends it. A takeover claim on the item succeeds and binds the same branch. It starts `Verifying` while the head keeps its PR pass, else Active. The merge hook still refuses a head with no PR pass | [D-203] [call C109] |

## H.6 Execution sequence

This sequence follows the Codex refined plan (`../07-review-codex.md`, deep review part 2, section 5). It adds three operator gates: the D-188 batch ruling, the D-190 pilot and the D-191 drill. The step numbers 1 to 7 are the Codex numbers. D-196 splits step 6 into 6a and 6b, and puts the skeleton build and Gate B between them. Gate A comes before step 1, because steps 1 and 2 are SP1 and SP6 design work. [D-188] [D-190] [D-191] [D-196]

| Step | Work | Output | Tag |
|---|---|---|---|
| Prune pass | Before Gate A, Codex and OpenCode list the rules, approvals, types and calls to remove or merge. Each entry names the operator minutes it saves. The list is verified | A verified prune list. The Gate A page shows it as a "cut" column next to each call | [D-214] |
| Gate A | Batch ruling. Every provisional call goes to the operator on one generated static page: process model Appendix C and every [call] of this design. The page groups them by topic, each with a recommendation and its "cut" entry. The operator accepts all or unticks the calls to discuss | A ruling per call. Unticked calls are discussed before step 1. The operator also sets the pilot's minute budget per story and fixes the H.7 minute formula, before any measurement. Done on 2026-12-03 (D-227). Every call is accepted except C11, and 25 cuts are applied. The pilot budget is 5 operator minutes per story. The H.7 formula is as amended by D-225 and D-226 | [D-188] [D-195] [D-207] [D-214] [D-218] [D-227] |
| 1 | Close the process rules. SP1 writes one machine-readable process definition: types, states, moves, actors, approval codes and tool rights. The spec tables (process model §4, `03` E.4, `04` F.2) are generated from it, and a script checks that they agree [D-204]. Independent hand-written examples check gate and evidence meaning. They are written apart from the D-204 generator and never generated from the definition [D-218] [call]. SP1 reconciles the D-183 gate fixes and id reservation in the process model that D-150 accepted. Counterexample tests cover rejected and deferred decisions, absent or failed risk evidence, unrelated target revisions and rejected Change Requests. They also cover restore after an externally known id, and replay after restore. Progress: the D-183 fixes are reconciled, and the examples and counterexamples run in `design/process/examples/` (D-231). The G-* checks, every release check, the Waiver and the legacy-settled exclusion have examples (D-232) | Consistent gate and recovery contracts. Counterexample tests that show no false green and no id reuse | [D-183] [D-231] [D-232] |
| 2 | Specify recovery and release completion. SP1 and SP6 detail the D-182 objectives. SP1 and SP2 detail D-180 partial promotion, including a lost acknowledgment after repo A's tag. SP6 ships the sandbox launcher image (D-237) | A recovery runbook. Durable per-repo promotion states. Progress: the runbook is `05` G.6.1 (D-234). The promotion row states and partial promotion are in process model §6.5 (D-235) | [D-182] [D-180] [D-234] [D-235] [D-237] |
| 3 | Write the six sub-project designs against one process model, decision log, interface contracts and threat boundaries. Each cross-project flow has one owner and one contract | Six designs with dependencies, failure behaviour, data ownership, security boundaries, acceptance tests and named unresolved decisions. Progress: SP1 designed and ruled (D-237). The cross-design batch is ruled (D-240, D-241). D-246 adds SP7, the feedback server, as a seventh design [D-246] | [D-100] [D-237] [D-240] [D-241] |
| 4 | Check the risky foundations: the H.4 spikes (milestone M0). The plan holds one probe per spike. Each sub-project keeps its own output. The spikes run before the LLD | Version-pinned results and logs. Pass, fail or an operator decision per spike | [D-170] [D-240] [D-245] |
| Technology batch | A short technology batch (about 10 choices, with looked-up facts) is ruled before the LLD starts | A ruling per choice | [D-245] |
| LLD | Write the full low-level design on proven ground, after the spikes, with no provisional part (H.6.1) | A complete LLD | [D-244] [D-245] |
| 5 | Specify every cross-project exit case of H.5, each with its test and expected outcome. Prove live only the cases that the pilot depends on. Spike code proves the single-component probes at step 5. The skeleton proves each case that needs integrated parts, before Gate B. The other cases run at their milestones. One plan instruction adds the new tests of the six designs to the step-5 case list. Each test keeps its owner [D-240] | A specification per case. Passing evidence, or a returned design change, for each case the pilot depends on, with its proof source: spike code or skeleton | [D-178] [D-196] [D-218] [call] [D-248] |
| Design review page | The D-243 page, after the LLD and the exit-case specs (step 5) are complete [D-248]. It holds the high-level and the low-level design: every view in both Arabic and English, with a dark mode. It uses diagrams more than words and follows the C4 model. Sequence diagrams are required. It uses clear and simple English and has a glossary of terms. Each section shows its reasoning. The operator gives feedback on any section directly on the page | The operator's review and approval on the page | [D-243] [D-244] |
| 6a | Write the walking-skeleton implementation plan. The operator approves it | An approved skeleton plan | [D-196] |
| Skeleton | Build the walking skeleton on Tamheed Agile Factory's own repo: thin hooks, Verifier and sandbox. It is real code and is kept | A skeleton that can run one story from claim to Closed | [D-196] [D-190] |
| Gate B | Walking-skeleton pilot: one story from claim to Closed through hooks, Verifier and sandbox. The H.2 Pilot row gives the pass bar. Measured as H.7 says | Go or stop for the full build. Pilot findings feed step 6b | [D-190] [D-195] [D-181] |
| 6b | Write the other implementation plans. Order by dependencies, not only by milestone labels. A usable engine, operator approvals and reliable recovery come before automated closeout | Plans with repo changes, migration and rollback path, observability, fixtures, measurable exit criteria and an owner | [D-100] [D-196] |
| Build M1 | Milestone M1 (H.2) on top of the skeleton | The M1 exit test passes, Gate C included | [D-99] [D-196] |
| Gate C | Part of the M1 exit: a same-machine restore from the backup destination into isolated staging, with the original fenced (`05` G.6.1). D-191 says it must pass before the build goes past its first milestone. This design reads that as milestone M1: milestone M0 has no store to restore. The two-machine drill is the exit test of the standby add-on | A restore record. One scripted client per linked repo stands in for the connector. The record keeps the loss, the confirmation, the lost window, the first claim and the last repo able to claim. Only the outage notice drops [D-248] | [D-191] [D-196] [D-182] [call] [D-234] [D-236] [D-245] |
| Build M2 to M6 | Milestones M2 to M6 (H.2) | Each milestone passes its exit test | [D-99] |
| 7 | Accept v1 through both field anchors with the strict D-181 bar, measured as H.7 says | Measured results with a breakdown per anchor, and one accept or reject record for v1 | [D-181] [D-194] |

- The operator's approval of this sequence authorizes planning and validation work only. It does not approve a build or a v1 release. The skeleton build needs its own approved plan (step 6a). [D-100] [D-196]
- D-196 fixes the order: the skeleton plan, the skeleton build, Gate B, then the other plans. [D-196]
- The order is: the spikes, the technology batch, the LLD, the exit-case specs (step 5), the D-243 page and the operator's approval, then the skeleton build. [D-248]

### H.6.1 LLD method

| Rule | Tag |
|---|---|
| The spikes run first. The LLD is then written on proven ground, with no provisional part | [D-245] |
| The LLD is complete before the D-243 page: tables with every column and index, every API endpoint, the framework choice and the module structure | [D-244] |
| A derived detail and a mechanical choice are not asked. New policy, trust or cost is marked "new" and resolved with the operator before the page is published | [D-245] |
| A technology batch is ruled before the LLD starts | [D-245] |
| Each C4 component lists its files, exported functions with inputs, outputs and errors, its transactions and its tests. No function bodies. Plan step 6 becomes ordered task lists that cite the LLD | [D-245] |
| The builder target is Opus 5.5 at medium effort | [D-245] |
| The done-check before code: a blind packet test with the builder model, pairs of sender and receiver tested together, and a throwaway trial build of the hardest modules. A question or an invented rule reopens the packet | [D-245] |
| One source per kind: SQL for the schema, one interface catalog, one settings catalog, one bilingual C4 model. The diagrams, tables and page are generated from them and checked against the process definition | [D-245] |
| One owner for each open flow: FL-57 is SP2's. FL-58, FL-59, FL-60 and FL-63 are SP1's | [D-245] |
| The LLD also designs everything that a consumer agent (Claude Code or OpenCode in a consumer repo) uses or meets: skills, slash commands, hooks, plugins, the MCP tools as the agent sees them, the pointer and memory files, handoff, compaction, resume, orientation at session start, and the other session mechanics | [D-244] |
| The LLD defines the SV actor as a derived detail. It returns to the operator only if it adds new policy | [D-245] |

## H.7 D-181 measurement protocol

The protocol meets the D-192 requirement. Each mechanism is a [call]. The thresholds are D-181. [D-181] [D-192]
The acceptance measures (operator minutes, the two-anchor timing, the Oracle 2 audit, the Verifier-test audit) are one switchable feature, off by default, on for the product's own acceptance. [D-245]

| Measure | Data source | Rule | Tag |
|---|---|---|---|
| Operator minutes per week | Control-plane session events (active time, idle cut after 2 minutes). Chat approval dialog time from hook capture times. Journal events of operator actions with a manual time entry for work outside the product | Every operator minute counts, except the Oracle 2 audit, which has its own limit of 20 minutes per release. Each minute counts once, on one calendar week across both anchors, with a breakdown per anchor and per activity. Every week of the acceptance window must stay at or under 30 minutes. The minute formula is fixed at Gate A, before any measurement. A weekly operator self-report is a cross-check. A gap over 20% is investigated | [D-181] [D-194] [D-207] [D-226] [call] |
| Verification wait | Journal times: each PR check request to its PR check record, and each post-merge run request to the Verifier's verdict | A fixed cohort: every PR check and post-merge run request opened in the acceptance window, fixed at the window's end. The wait fails when more than half of the cohort waited more than 1 hour. A pending request counts against the bar once its wait passes 1 hour. The result reads "insufficient evidence" while pending requests could still move the cohort across half. Pending requests stay in the cohort and are never dropped. Waits for the operator, such as operator-verified checks, also show apart | [D-181] [D-185] [D-194] [D-207] [call C120] [call] |
| False green | Oracle 1: one seeded known-bad fixture per week (`04` F.5.1) and the gate counterexamples of `05` G.4 run through the live pipeline. Oracle 2: an independent gate audit after each release. The operator checks again every passed release check and at least 20% of Closed stories, rounded up [call]. A release with fewer than five Closed stories audits all of them. A bug-only release audits zero stories. Each check uses a fresh trusted run. Every Verifier-written Test Case that the release uses is audited when it is readied, up to a cap of 3 per release; known-bad checks run on the rest. That audit counts in the weekly bar | Any wrongly passed gate or fixture is a false green. One rejects v1. The Oracle 2 audit stays at or under 20 operator minutes per release, reported as its own line | [D-181] [D-192] [D-200] [D-207] [D-213] [call C105] [call C120] [call] [D-220] [D-225] [D-226] |
| Other measures | Interruptions, startup tokens, false blocks, cost per closed story, calls and cost per closed story per agent, from journal, brief and cost records. Also how often a parallel merge fails on its second merge commit (H.5). Each agent that the pilot or the window never called reads "unexercised", not zero cost | Reported, not part of the bar | [D-170] [D-197] [D-210] [D-217] [call] |

| Rule | Tag |
|---|---|
| Sample window: at least 4 consecutive weeks and one full release per anchor. The window binds the two anchors. The Gate B pilot measures one story against its per-story budget (H.2 Pilot row), not against the weekly bar | [D-195] [call] |
| Time the operator spends on the Oracle 2 audit is timed and reported as its own line, with a limit of 20 minutes per release. It is outside the 30-minute weekly bar. The audit of Verifier-written tests stays inside the bar | [D-194] [D-226] |
| Gate A rules on estimates, not measurements. The Gate B pilot times one story and the unit times of one story audit and one test audit. The first real release of the dogfooding anchor times the full audit. Real numbers replace the estimates. Any cut or cap that rests on the estimates comes back to the operator if real numbers move the week over 30 minutes | [D-225] |
| Baseline for the consumer anchor: its last tamheed release, measured from its records and the operator's estimate where no record exists. Baseline for the dogfooding anchor: the Gate B pilot's per-story result | [D-181] [D-190] [D-195] [call] |
| Coverage: across both anchors, both hosts, Flow and Sprint mode, one multi-repo release, one Windows consumer and one away period | [call] |
| Each anchor ends with a measurement report holding the raw data. The minute bar applies to the combined week, not per anchor. One accept or reject record covers v1 | [D-181] [D-194] [call] |
| An unexercised agent is measured at its first real release, sprint close, retrospective or feedback case | [D-217] |
| v1 keeps every approved role, type, mode and install channel. It tests and certifies only the model routes, dashboards and result adapters that the two anchors use. The accept record publishes that tested set | [D-206] |
