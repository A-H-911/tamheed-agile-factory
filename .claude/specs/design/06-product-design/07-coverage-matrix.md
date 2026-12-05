# Tamheed Agile Factory product design: coverage matrix

Part I of the product design. Read `00-overview.md` first for status and tags.
Each F- and D- row of `../../decisions-log.md` maps to the section that applies it and to a sub-project.
"§n" is a section of the process model in `../01-process-model/`. "PD" is this product design. SP1 to SP6 follow D-99. SP7, the feedback server, follows D-246. The word "all" in the sub-project column means SP1 to SP6. [D-246]
A row that a later row narrows or replaces names that row. The later row wins.

## I.1 First brief

| Row | Short form | Applied in | Sub-project |
|---|---|---|---|
| F-01 | Standalone agent server. The main agent is the only conversational voice. Deterministic MCP tools reach the engine directly (D-07, D-192 M22) | `00` A.6, `01` C.1, `03` E.1 | PD, SP2 |
| F-02 | One server per machine, full tenant isolation | `01` C.3, `05` G.1 | SP1 |
| F-03 | MCP, A2A and small connectors. Claude Code and OpenCode first | `01` C.2.9, `04` F.2 to F.4 | SP3 |
| F-04 | Azure DevOps style work items, extensible | §3, `02` CA-20 | SP1 |
| F-05 | Store with backup, restore, export, version control, access levels | `01` C.2.2, C.2.3, `05` G.6 | SP1 |
| F-06 | Observability, monitoring and reporting | `01` C.2.11, `05` G.5 | SP4 |
| F-07 | Documentation, diagrams and user guides | `05` G.10, `06` H.1 | all |
| F-08 | Project lifecycle management is the main use | `00` A.3 | no build: product or plan (D-238) |
| F-09 | A web control plane | `01` C.2.10 | SP4 |
| F-10 | LLM provider abstraction | `03` E.5 | SP2 |
| F-11 | A side agent for consumer agents | `01` C.1 | no build: product or plan (D-238) |
| F-12 | Migration utility with a mitigation per behaviour | `02` D.3, `06` H.3 | SP5 |
| F-13 | Works beside other frameworks | `02` D.4 N4 | SP3 |
| F-14 | brew, choco and a Linux path | `00` B.5, `06` H.2 | SP6 |
| F-15 | No GitHub CI. Docker infrastructure | `00` B.6, `05` G.4 | SP6 |
| F-16 | Git flow for development and releases | `01` C.2.14 | SP6 |
| F-17 | Backward compatibility across versions | `04` F.11, `05` G.7 | SP1, SP6 |
| F-18 | Capability map and migration roadmap | `02`, `06` H.3 | no build: product or plan (D-238) |

## I.2 Interview answers D-01 to D-50

| Row | Short form | Applied in | Sub-project |
|---|---|---|---|
| D-01 | Four reasons to build it | `00` A.1 | no build: product or plan (D-238) |
| D-02 | First users: the operator and the fleet | `00` A.2 | no build: product or plan (D-238) |
| D-03 | The store is the truth. Snapshots go to git | `01` C.2.3 | SP1 |
| D-04 | Both run. Each repo migrates on the operator's choice | `06` H.3 | SP5 |
| D-05 | One home server per project. No sync | `01` C.1 | SP1 |
| D-06 | Main agent: project manager and gatekeeper. Refined by D-201: coordinator, not product owner | `03` E.2.1 | SP2 |
| D-07 | MCP for deterministic work, A2A for judgment | `04` F.2, F.3 | SP1, SP2, SP3 |
| D-08 | Pluggable LLMs. A model per sub-agent | `03` E.5.1 | SP2 |
| D-09 | The tenant is a project | `05` G.1 | SP1 |
| D-10 | Enforcement levels. Default hard block | `00` B.8, `04` F.4 | SP3 |
| D-11 | Unreachable levels. Default block. Narrowed by D-121 R9 | `04` F.4 | SP3 |
| D-12 | Approvals in web and chat. First answer wins. Narrowed by D-121 R6 | `01` C.2.7, C.7 | SP2, SP3, SP4 |
| D-13 | Home server and install modes. Docker default. D-245 drops the mode with no Docker | `01` C.3 | SP6 |
| D-14 | Block everywhere by default | `04` F.4 | SP3 |
| D-15 | Localhost and private interface. Token per connector. D-245 makes remote access a setting and every identity a Keycloak identity | `05` G.2 | SP1, SP3 |
| D-16 | Approval proof by hook capture. Relaxed by D-34 | `01` C.7 | SP2, SP3 |
| D-17 | Container pipeline on the home server | `01` C.2.14, `05` G.4 | SP6 |
| D-18 | Built-in views plus OpenTelemetry | `05` G.5 | SP4 |
| D-19 | English and Arabic | `01` C.2.10 | SP4, all docs |
| D-20 | GHCR, Homebrew tap, Chocolatey, Linux script | `04` F.10 | SP6 |
| D-21 | Azure DevOps is a model only | `02` D.4 N2 | no build: product or plan (D-238) |
| D-22 | Gates, blocking rules, populations. Narrowed by D-227: 6 gates, 5 blocking rules, no opt-in advisories | §8, `05` G.5 | SP1 |
| D-23 | Work item model reopened. Settled by D-61 to D-63 and D-150 | §3 | SP1 |
| D-24 | A full testing suite | `05` G.4 | all |
| D-25 | SQLite per project plus a catalog | `01` C.2.2 | SP1 |
| D-26 | Two tokens per connector | `05` G.2 | SP1, SP3 |
| D-27 | Google ADK, Python edition | `00` B.1 | SP2 |
| D-28 | Model levels and routing. API key, no subscription | `03` E.5.1 | SP2 |
| D-29 | Hard block only on fail-closed hosts. D-245 lists Cursor and Grok Build as possible later hosts | `00` B.8, `06` H.4 S3 | SP3 |
| D-30 | Pointer plus session brief | `01` C.2.9 | SP3, SP1 |
| D-31 | Optimistic concurrency per item. Narrowed by D-121 R6 | `01` C.2.1 | SP1 |
| D-32 | Test suite layers | `05` G.4 | all |
| D-33 | Python server, TypeScript UI, bundled Python | `00` B.2 | PD, SP6 |
| D-34 | Chat approvals trusted. Narrowed by D-68 and D-121 R13 | `01` C.7, `05` G.3 | SP2, SP3 |
| D-35 | Spike the ADK SQLite session store | `06` H.4 S2 | SP2 |
| D-36 | Work item model status. Closed by D-150 | §3 | SP1 |
| D-37 | A2A 1.0 plus one MCP bridge tool | `04` F.3 | SP1, SP2, SP3 |
| D-38 | Deterministic JSONL export | `04` F.7 | SP1 |
| D-39 | Server-wide process templates | `01` C.2.10, `04` F.11 | SP1, SP4 |
| D-40 | Preview imports, then one final import. D-203 (a decision) moves the archive to after the repo's connector switch passes. Refined by D-208 and D-216 | `06` H.3, `04` F.9 | SP5 |
| D-41 | Adopt deferred. Loop in v1. Review page dropped | `02` CA-14, CA-22, CA-24 | SP2, SP3, SP5 |
| D-42 | Session handoff | `04` F.4 | SP3, SP1 |
| D-43 | LLM budgets | `03` E.5.2 | SP2 |
| D-44 | A Bug links to a User Story | §7.1 | SP1 |
| D-45 | Bug model and releases | §7.1, §6.5 | SP1 |
| D-46 | Further notes. Closed by D-85 to D-97 | §5 | SP1 |
| D-47 | Only the Verifier or the operator verifies | `03` E.2.5 | SP1, SP2 |
| D-48 | One actor per connector token | `03` E.3.1 | SP1, SP3 |
| D-49 | WIP advisory. One claim per session. Kept by D-202 | §6.4, `01` C.6 | SP1 |
| D-50 | No named teams in v1 | `00` A.4 | SP1 |

## I.3 Interview answers D-51 to D-100

| Row | Short form | Applied in | Sub-project |
|---|---|---|---|
| D-51 | Capacity in hours per member per day | §2.1 | SP1 |
| D-52 | The server proposes the release version | §6.5 | SP1, SP2 |
| D-53 | Host cost in reports | `03` E.5.2 | SP2, SP3, SP4 |
| D-54 | Board columns are states | `01` C.2.10 | SP4 |
| D-55 | The name Tamheed Agile Factory | `00` title | no build: product or plan (D-238) |
| D-56 | Read-only mirror per repo | `01` C.2.4 | SP1 |
| D-57 | Hard-block scope. Chores refined by D-187 | `01` C.6 | SP3 |
| D-58 | Tamheed Agile Factory is the tracker in connected repos | `02` D.4 N5 | SP3 |
| D-59 | Onboarding and framework adapters | `01` C.2.9 | SP3 |
| D-60 | The tamheed agent is the knowledge source | `06` H.3.3 | SP5 |
| D-61 | Split types where contracts differ. Narrowed by D-227: no Hypothesis Spike kind | §3 | SP1 |
| D-62 | Non-functional requirement as a story kind | `02` CA-02 | SP1 |
| D-63 | Deferred Work, Execution Gate, Feedback channel. Narrowed by D-227: routine feedback rides the next scheduled release | `02` CA-10 | SP1, SP5 |
| D-64 | Bug cause model | `03` E.2.2, E.2.5 | SP1, SP2 |
| D-65 | Same-day feedback ships in one Patch. Replaced by D-227: routine feedback rides the next scheduled release | `01` C.8 | SP5 |
| D-66 | Unverified released fixes stay open | `01` C.2.12 | SP5 |
| D-67 | Public feedback channel | `01` C.8 | SP5 |
| D-68 | Web approval of the exact text before a report leaves. D-246 reverses the GitHub filing and the operator's token: the installation sends the report to the feedback server with its own client identity | `01` C.8, `04` F.9 | SP7, SP4 |
| D-69 | Feedback repo. Private security reports. D-246 replaces the GitHub parts: security reports go encrypted on a separate route | `01` C.2.12 | SP5 |
| D-70 | Protected connector files. Narrowed by D-132 | `01` C.2.9 | SP3 |
| D-71 | Agent hour | `04` F.4 | SP3, SP1 |
| D-72 | Seal level S1 default. Chores need no seal (D-187) | §6.3 | SP1 |
| D-73 | Flow or Sprint per project | `06` H.3.1 | SP1 |
| D-74 | Chat capture safeguard | `01` C.7, `05` G.3, `06` H.4 S4 | SP3, SP2, SP6 |
| D-75 | One ranked backlog per project | §6.1 | SP1 |
| D-76 | Fixed sprint length | §6.1 | SP1 |
| D-77 | Hours everywhere | `02` D.4 N8 | SP1, SP4 |
| D-78 | Git flow or tag-only consumer branching | §6.5 | SP1, SP3 |
| D-79 | One Closed state plus Disposition | §3.1 | SP1 |
| D-80 | Split a requirement per slice | `06` H.3.2 | SP2, SP5 |
| D-81 | Release notes in English and Arabic | `01` C.8 | SP1, SP2 |
| D-82 | List-valued custom fields | `01` C.2.2 | SP1 |
| D-83 | The named approval set. Narrowed by D-227: an all-Done sprint closes without approval, report snapshots need none, and AP-REQ covers the stories of one Feature | `03` E.2.1 | SP1 |
| D-84 | All test types in v1 | §3.10 to §3.14 | SP1 |
| D-85 | Rule T | `03` E.2.5 | SP1 |
| D-86 | Every Task needs a Test Case | `02` D.3.1 | SP1 |
| D-87 | MCP revisions and stable tools | `04` F.11 | SP1 |
| D-88 | Production Bug has no parent | §7.1 | SP1 |
| D-89 | Bug under a Closed story | §7.1 | SP1 |
| D-90 | Bug under an open story | §7.1 | SP1 |
| D-91 | Regression suite membership. Refined by D-200 | `03` E.2.5 | SP1, SP2 |
| D-92 | Story to Decision trace | §8 | SP1 |
| D-93 | Materialized risk | §3.16 | SP1 |
| D-94 | Question resolution | §3.9 | SP1 |
| D-95 | Spike follow-up | §3.8 | SP1 |
| D-96 | Waiving release checks | `02` D.3.2 | SP1 |
| D-97 | Lesson source. D-227 merges its two kinds into kind Lesson | `01` C.2.5 | SP1, SP2 |
| D-98 | D-59 accepted by the operator | `01` C.2.9 | SP3 |
| D-99 | Build order | `06` H.1 | no build: product or plan (D-238) |
| D-100 | Full designs before plans. Refined by D-196 | `00` status, `06` H.1, H.6 | no build: product or plan (D-238) |

## I.4 Interview answers D-101 to D-183

| Row | Short form | Applied in | Sub-project |
|---|---|---|---|
| D-101 | One branch per claimed item | `01` C.6 | SP1, SP3 |
| D-102 | Exclusive claims with a lease | `01` C.6, `04` F.2.4 | SP1 |
| D-103 | Verified after merge | `01` C.6 | SP1, SP2 |
| D-104 | One worktree per claim | `01` C.2.9 | SP3 |
| D-105 | Merge gate by hook. Operator PR check added by D-185 | `01` C.6 | SP3, SP2 |
| D-106 | Claimable when predecessors merged | `01` C.6 | SP1 |
| D-107 | Mirror pins. Push at every progress event | `01` C.2.4 | SP1, SP3 |
| D-108 | The consumer agent closes its own Task under rule T | `01` C.6 | SP1 |
| D-109 | Extra approvals. Narrowed by D-149. D-227 removes the sprint date change after seal | §4 | SP1 |
| D-110 | Execution Gate outcome is an approval | §4 | SP1 |
| D-111 | Prompt documents | `02` CA-05 | SP1, SP2 |
| D-112 | Production Bug story links | §3.7 | SP1 |
| D-113 | Production Bugs block release readiness | §6.6 | SP1 |
| D-114 | Integration branch, merge-commit verdicts. D-227: Modifies, not Amends, carries the ADR-tier refusal | `01` C.6 | SP1 |
| D-115 | One estimate scale | §2.1 | SP1, SP2 |
| D-116 | The Planner estimates. Refined by D-138 | `03` E.2.3 | SP2 |
| D-117 | Scrum Master sub-agent. "Product owner" for the main agent replaced by D-201 | `03` E.2.4 | SP2 |
| D-118 | Scrum Master nudges through the main agent | `03` E.2.4 | SP2 |
| D-119 | Claimed item leaves the Active sprint | §6.4 | SP1, SP3 |
| D-120 | Default close outcome proposals. Narrowed by D-227: an all-Done sprint closes with no close gate | `03` E.2.4 | SP2 |
| D-121 | Family rules R1 to R15 | all parts, `05` | all |
| D-122 | A story across two repos splits per repo | `03` E.2.2 | SP2 |
| D-123 | Go after a failure becomes void. Refined by D-209 | §6.5 | SP1 |
| D-124 | Approved content needs a Change Request | `04` F.2.3 | SP1 |
| D-125 | Backlog restructuring. Refined by D-199 | `03` E.2.1, E.2.3 | SP2 |
| D-126 | Local tools read only. Replaced by D-140 | `03` E.3.3 | SP1 |
| D-127 | Off-site copies | `05` G.6 | SP1, SP6 |
| D-128 | Purge. Refined by D-184 and D-193 | `05` G.8 | SP1, SP4 |
| D-129 | Production rollback | §6.5.1, `05` G.10 | SP1 |
| D-130 | Upgrade gone wrong | `05` G.7 | SP1, SP6 |
| D-131 | Away mode. Refined by D-198 | `01` C.2.7, `03` E.2.4 | SP2, SP4 |
| D-132 | Protected connector files need approval | `01` C.2.9 | SP3 |
| D-133 | Verifier floor | `03` E.5 | SP2 |
| D-134 | Trusted test run | `01` C.2.8 | SP1 |
| D-135 | Empty checks | §8 | SP1 |
| D-136 | Batch approvals | `01` C.2.7 | SP2, SP4 |
| D-137 | Editorial edits | `03` E.2.2 | SP1, SP2 |
| D-138 | Estimates without asking | `03` E.2.3 | SP2 |
| D-139 | Branch and worktree per claimed item stays | §6.4.3 | SP3 |
| D-140 | Governed tool writes | `03` E.3.3 | SP1 |
| D-141 | Agent-reported verdicts | `04` F.2.5 | SP1 |
| D-142 | Seal level with daily batching | `03` E.2.4 | SP2 |
| D-143 | Velocity from frozen baselines | §2.1 | SP1, SP4 |
| D-144 | Execution Gates | §3.22 | SP1 |
| D-145 | Release design | `01` C.8 | SP1 |
| D-146 | Untracked commits | `01` C.2.4 | SP1 |
| D-147 | Sub-agent safety. Criterion evidence refined by D-186 | `03` E.1 | SP2 |
| D-148 | Call C22 superseded by D-135 | §8 | SP1 |
| D-149 | D-109 narrowed | §4 | SP1 |
| D-150 | Process model accepted. Provisional calls ruled by D-188 | `00` status | no build: product or plan (D-238) |
| D-151 | Trusted runner per platform | `01` C.2.8, `04` F.5 | SP1, SP6 |
| D-152 | Sandbox isolation | `01` C.2.8 | SP1 |
| D-153 | Access matrix approved as shown | `03` E.2 to E.4 | SP1, SP2 |
| D-154 | The `tamheed-agile-factory` CLI from brew and choco. D-245 drops `--standalone` | `00` B.5, `01` C.3, `04` F.10 | SP6 |
| D-155 | Nightly copies to the second machine, now to the optional backup destination by D-245. One private snapshot repo. A branch per project, by D-184 | `01` C.2.13, `05` G.6 | SP1, SP6 |
| D-156 | Default budget $5 per day, $60 per month. Provisional under D-174 | `03` E.5.2, `05` G.9 | SP2 |
| D-157 | $5 cap per real-host E2E run | `05` G.4, G.9 | SP6 |
| D-158 | Per-project local-only switch, off by default | `03` E.5.1, `05` G.3 | SP2 |
| D-159 | 80% line coverage gate | `05` G.4 | SP6 |
| D-160 | Localhost and tailnet only. No LAN listener. D-245: localhost by default, remote access is a setting. D-248: the chosen private network address only when remote access is on | `01` C.3, `05` G.2.1, G.3 | SP1 |
| D-161 | Private until a full dogfooding release cycle | `06` H.2 | SP6 |
| D-162 | Self-hosted ntfy over the tailnet. D-245 makes push optional | `01` C.2.7, C.3 | SP2, SP4, SP6 |
| D-163 | Architect sub-agent | `03` E.2.8, `01` C.2.5, `04` F.2.8 | SP2 |
| D-164 | Release Manager sub-agent. Narrowed by D-227: no Patch for routine feedback | `03` E.2.9, `01` C.2.5, C.8, `04` F.2.8 | SP2 |
| D-165 | Planner and Scrum Master boundary. Roster of 9. Kept by D-197 | `03` E.2.3, E.2.4, E.4, `01` C.2.5 | SP2 |
| D-166 | Spike Kind decides the owner. Notes move to the Release Manager | `03` E.2.2, E.2.8, E.4 | SP2 |
| D-167 | Supervised agent worker process | `00` K1, `01` C.2.1, C.3, C.5 | SP1, SP2, SP6 |
| D-168 | Second Docker daemon for trusted runs. Low-privilege Windows runner | `01` C.2.8, C.3, `04` F.5, `06` H.4 S9 | SP1, SP6 |
| D-169 | Combined trusted run on the release artifact set before Go | `01` C.2.8, `04` F.5, `05` G.4 | SP1, SP2 |
| D-170 | v1 acceptance by one real release. Spike fallbacks that change a decision go to the operator. Refined by D-181, D-190 and D-206 | `06` H.2, H.4 | no build: product or plan (D-238) |
| D-171 | Codex review builder fixes. Legacy states refined by D-215 | `01` C.2.3, C.2.4, C.2.8, C.7, `04` F.3 to F.5, F.8, `05` G.1, G.3, G.6, G.8, `06` H.3.2 | all |
| D-172 | Tag-only finish branch. Its after-Go commits are replaced by D-175 | `03` E.2.9 | SP1, SP2 |
| D-173 | Combined end-to-end run for every release | `01` C.2.8, `05` G.4 | SP1, SP2 |
| D-174 | Provisional budget default, Verifier reserve | `03` E.5.2, `05` G.9, `01` C.2.6 | SP2 |
| D-175 | Immutable release candidate and manifest | `01` C.2.8, `03` E.2.9, `04` F.5, `05` G.3 | SP1, SP2, SP6 |
| D-176 | Combined run never waived or forced | `01` C.2.8, `03` E.2.9, `04` F.2.8 | SP1 |
| D-177 | Sandbox trust limit and the S9 exit test | `01` C.2.8, `05` G.3, `06` H.4 S9 | SP1, SP6 |
| D-178 | Codex round-2 builder fixes and exit tests | `01` C.5, C.6, `04` F.2.8, F.5, `05` G.6, `06` H.5 | all |
| D-179 | Codex round-3 conditions: finish story, promotion, verdict authority | `01` C.2.8, `03` E.2.9, E.3.1, E.4, `04` F.2.8, `06` H.4, H.5 | SP1, SP2, SP3 |
| D-180 | Partial promotion record and recovery | `01` C.2.8, `03` E.2.9, `06` H.5 | SP1, SP2 |
| D-181 | Acceptance anchors and strict bar. Measurement protocol by D-192. Refined by D-194 and D-207 | `06` H.2, H.7 | SP1, SP4 (D-238) |
| D-182 | Recovery objectives: 1 hour of loss, 4 hours to restore. Drill by D-191. D-245: the 4-hour target only with a tested standby | `01` C.2.3, C.2.13, `05` G.6, `06` H.6 | SP1, SP6 |
| D-183 | Gate defects fixed by positive predicates. No reuse of known ids | `05` G.4, G.6, `06` H.5 | SP1 |

## I.5 Operator decisions D-184 to D-253

| Row | Short form | Applied in | Sub-project |
|---|---|---|---|
| D-184 | Snapshot branch per project. A purge force-pushes only that branch | `00` P, `01` C.2.3, C.2.13, C.3, `04` F.7, `05` G.1, G.6, G.8 | SP1, SP6 |
| D-185 | Operator PR check by web approval, marked "operator-verified" | `01` C.6, `03` E.2.4, E.3.1, E.3.6, E.4, `04` F.2.8, F.8, `05` G.2, `06` H.7 | SP1, SP3, SP4 |
| D-186 | Criterion evidence: a Test Case with a current Pass, or an inspection record | `01` C.2.8, `03` E.2.5, E.3.6, `04` F.2.8, F.5, F.8, `05` G.4 | SP1, SP2 |
| D-187 | Standing Chore enabler per repo | `01` C.2.9, `02` D.2.1, `03` E.2.4, E.3.1, E.4, `04` F.2.4 | SP1, SP2, SP3 |
| D-188 | Batch ruling of provisional calls before any sub-project design work (Gate A before step 1) | `00` K, `06` H.6 Gate A | no build: product or plan (D-238) |
| D-189 | Unverified-merge commits on the release ref block Go | `01` C.2.8, `03` E.2.5, E.2.9, E.3.6, E.4, `04` F.8, `05` G.3, G.4 | SP1, SP2 |
| D-190 | Walking-skeleton pilot gates the full build. Refined by D-195 and D-196 | `06` H.2, H.6 Gate B, H.7 | no build: product or plan (D-238) |
| D-191 | Second-machine restore target. Drill before milestone M1 passes. D-245: Gate C is a same-machine restore into isolated staging | `05` G.6, `06` H.2, H.6 Gate C | SP1, SP6 |
| D-192 | OpenCode review builder fixes. The process model (`../01-process-model/`) holds B4, M2, M4, M5, M11, M13, M17, M19 and m1. This design restates B4, M2, M4, M5, M11, M13, M17 and M19. Item m4 belongs to the control documents. D-227 cuts the m1 plan approval and the Hypothesis Spike close | B4 `04` F.2.3. M2 `01` C.6, `04` F.2.4, F.6. M4 `01` C.2.1, `04` F.2. M5 `04` F.5. M11 `03` E.2.9. M13 `04` F.8. M17 `06` H.3.2. M19 `04` F.2.8. B1 `04` F.5.1, `05` G.4. B3 `01` C.2.1, C.2.5, `03` E.2.2, E.2.6, E.4, `04` F.2.4, F.2.8. M6 `01` C.2.8, C.3, `05` G.3, `06` H.4 S9. M7 `01` C.2.13, `05` G.6. M10 `06` H.7. M15 `05` G.2.1, `04` F.8. M16 `01` C.2.9, `05` G.4, `06` H.4. M20 `05` G.8. M21 `06` H.4 S11. M22 `00` Summary, A.6, `01` C.1, `03` E.1. M23 `01` C.2.8, `03` E.2.9, `05` G.3. m2 `01` C.2.9. m3 `01` C.2.11, `05` G.4, G.5. m5 `04` F.9, `05` G.3 | all |
| D-193 | A purge does not un-leak. Rotate an exposed secret first | `05` G.3, G.8 | SP1, SP4 |
| D-194 | Every operator minute counts, audit included. One combined calendar week with breakdowns. Open requests at cutoff reported. Refined by D-207. Refined by D-226: the release audit counts apart, at most 20 minutes per release | `06` H.2, H.6, H.7 | SP1, SP4 (D-238) |
| D-195 | Pilot bar: one story within the week trace 2 budget, wait under 1 hour, no false green | `06` H.2, H.6 Gate A and Gate B, H.7 | SP1, SP4 (D-238) |
| D-196 | The skeleton is kept. Skeleton plan, build, pilot, then the other plans. Step 5 proves live only the pilot's cases. Gate C at the M1 exit | `06` H.2, H.6 | no build: product or plan (D-238) |
| D-197 | Roster stays nine. Sub-agents run only when called. Pilot measures calls and cost per agent. Refined by D-217 | `00` Summary, `01` C.2.5, `03` E.1, `06` H.2, H.7 | SP2 |
| D-198 | Away mode: only matching outcomes apply. Others Returned and listed. No unattended Split | `01` C.2.7, `02` D.4, `03` E.2.4, `04` F.2.8, F.8 | SP1, SP2 |
| D-199 | Restructuring guard: daily cap, AP-MOVE above it, one-tap undo per batch | `02` D.2.1, D.3.6, `03` E.2.1, E.2.3, E.2.4, E.3.6, E.4, `04` F.2.8, F.8 | SP1, SP2, SP4 |
| D-200 | Verifier test rights: AP-OPTOUT for an opt-out. Verifier-written cases in the audit. Refined by D-213 | `02` D.3.6, `03` E.2.1, E.2.5, E.4, `04` F.8, `06` H.7 | SP1, SP2, SP4 |
| D-201 | The operator is the product owner. Product Goal on one Epic, on the board and each sprint plan | `00` Summary, `01` C.2.5, `02` D.2.1, `03` E.2.1, E.3.6, E.4, `04` F.8 | SP1, SP2, SP4 |
| D-202 | No hard WIP limit. Queue-age advice in `whats_next`. Item age and target finish time on boards. Queue target default set by D-218 | `02` D.2.1, `04` F.2.2, F.8 | SP1, SP4 |
| D-203 | Final-round builder fixes. Merge hook, CI results, chore Task close, AP-FORCE and Waiver on rel-unverified-merge. Final Cause at Converted, feedback Received to Accepted, repo intake, Change Set at create. Migration order and resume, catalog copy, Analyst closes, Decision create. Architect Spikes, Impediment resolver, Definition of Done view, stalled `Verifying` claim. Migration refined by D-208 and D-216. D-227: the Analyst closes no item | `01` C.2.5, C.2.8, C.2.9, C.2.13, C.6, C.8, `02` D.2.1, D.3.2, `03` E.1 to E.4, `04` F.2, F.5, F.8, F.9, `05` G.3, G.4, G.6, `06` H.3, H.5 | all |
| D-204 | One machine-readable process definition generates and checks the process model §4 tables, the access matrix and the tool actor columns | `06` H.6 step 1 | SP1 (D-238) |
| D-205 | Pilot budget is an estimate: up to 50% over passes with a review, more stops the build | `06` H.2 Pilot row. Process model §11 | no build: product or plan (D-238) |
| D-206 | v1 keeps all roles, types, modes and channels. It certifies and publishes only the tested set the anchors use | `00` A.4, `06` H.2, H.7 | SP6 (D-238) |
| D-207 | Acceptance scoring: every week at or under 30 minutes, fixed verification cohort with "insufficient evidence", small-release audit, minute formula fixed at Gate A | `06` H.2, H.6 Gate A, H.7 | SP1, SP4 (D-238) |
| D-208 | Migration without a tamheed release. The plugin disable is the freeze. Switch right after the final import. Re-import compares. Archive is a tagged commit plus a zip | `02` D.3.5, D.3.6, `04` F.9, `06` H.3.1, H.3.2 | SP3, SP5 |
| D-209 | Unapproved tag blocks the deploy record and the next Go | `01` C.2.8, `03` E.2.9, `04` F.8, `05` G.3 | SP1, SP2, SP4 |
| D-210 | Parallel merges stay. Exit test for the failure path. Frequency measured | `06` H.5, H.7 | SP1, SP3, PD |
| D-211 | Compensating Change Request after a partly applied revoke | `04` F.2.3, F.8 | SP1, SP2, SP4 |
| D-212 | Approval trust. D-245 (X2) supersedes it: AP-FILE, AP-OPS and the lost-holder attestation need a fresh sign-in, by step-up (K7) | `04` F.8, `05` G.2.1 | SP4 |
| D-213 | Every Verifier-written test a release uses is in the audit | `06` H.7 | SP1, SP2, SP4 (D-238) |
| D-214 | Prune pass and "cut" column before Gate A | `00` K, `06` H.6 Prune pass, Gate A | no build: product or plan (D-238) |
| D-215 | Legacy-settled imports | `02` D.3.1, `04` F.9, `06` H.3.2 | SP1, SP5 |
| D-216 | No way back after the archive. No reverse export | `02` D.3.6, `06` H.3.2 | SP5 |
| D-217 | Unexercised agents reported, measured at first real use | `06` H.7 | SP2, PD |
| D-218 | Final review round 3 builder fixes | `00` K. `01` C.2.2, C.2.8, C.2.9, C.2.11, C.2.14, C.3. `02` D.3.4, D.3.6. `03` E.2.9, E.5.2. `04` F.2, F.2.2, F.5, F.5.1, F.9, F.10, F.11. `05` G.2.1, G.3, G.5, G.6, G.7. `06` H.3.1, H.3.2, H.3.4, H.5, H.6 | all |
| D-219 | Live agent activity view, planned for the SP4 design and M4 | `01` C.2.10, `06` H.2 M4 | SP2, SP4 (D-238) |
| D-220 | Bounded audit of Verifier-written tests, with a per-release cap. Refined by D-226. Gate A set the cap to 3 (D-227) | `03` E.2.5, `06` H.7 | SP1, SP2, SP4 (D-238) |
| D-221 | Default ticks of the cut column on the Gate A sheet | `06` H.6 Gate A | no build: product or plan (D-238) |
| D-222 | Measure before ruling. Refined by D-225: Gate A rules on estimates | `06` H.6 Gate A, H.7 | no build: product or plan (D-238) |
| D-223 | The H.6 execution plan is approved, for planning and validation only | `06` H.6 | no build: product or plan (D-238) |
| D-224 | Cut defaults refined: risky group B cuts and the second cut of each pair start unticked | `06` H.6 Gate A | no build: product or plan (D-238) |
| D-225 | Estimates replace the timing before Gate A. The pilot and the first real release time the real numbers | `06` H.7 | no build: product or plan (D-238) |
| D-226 | The release audit counts apart from the weekly bar, at most 20 minutes per release. The Verifier-written test audit stays inside the bar, cap 3 | `03` E.2.5, `06` H.2, H.7 | SP1, SP2, SP4 (D-238) |
| D-227 | Gate A ruling. Every call accepted except C11. 25 cuts applied. The C122 rule, the S9 condition for the VM fallback, and a pilot budget of 5 operator minutes per story | `00` status, `01` C.2.5, C.2.8, C.3, C.8, `02` D.2.1, D.3.1 to D.3.3, D.3.6, `03` E.2.2, E.2.4, E.2.5, E.2.8, E.2.9, E.3.6, E.4, `04` F.2.3, F.2.8, `05` G.3, G.4, `06` H.2, H.4, H.5, H.6. Every part of the process model | all |
| D-228 | Gate A cut details. A lesson is approved only at promotion. A dependency Impediment keeps its creator and resolver. Patch kept for planned Production Bug fixes. Criterion approval fallbacks. Verifier advisories stay | `03` E.2.9, E.4. Process model §3.9, §3.20, §4, §6.5, §8 | SP1, SP2 |
| D-229 | One process definition generates the process model §4 tables and the E.4 matrix. 16 E.4 cells corrected. The Analyst may create Constraints | `03` E.2.2, E.4 | SP1 (D-238) |
| D-230 | The F.2.8 Who column is generated. Kind paths and five E.4 rows are checked against the moves | `04` F.2.8, `03` E.4 | SP1 (D-238) |
| D-231 | Replay after a restore goes to the inbox. Risk Retired is moved by the Verifier. rel-crs-merged blocks on a partly applied revoked Change Request. Hand-written gate examples (D-218) | `03` E.2, `04` F.2 replay, `05` recovery | SP1, SP2 (D-238) |
| D-232 | G-TRACE reads not applicable outside its population. Hand-written examples for the G-* and release checks, the Waiver and the legacy-settled exclusion | `06` H.6 step 1 | SP1 (D-238) |
| D-233 | acs-met and rel-acs-met read not applicable when empty with no requirement story in scope | `06` H.6 step 1 | SP1 (D-238) |
| D-234 | Home-server-loss runbook, off-home records on the second machine, lost-window claims | `04` CLI, `05` G.6, G.6.1, `06` H.5 | SP1, SP3, SP6 |
| D-235 | Per-repo promotion states, partially promoted is final, Go lost in restore | `01` C.2.8, `03` E.2.9, `06` H.5 | SP1, SP2 |
| D-236 | Step 2 corrections: Tag elsewhere to the unapproved-tag path, Tagged needs main, hourly manifest contents, Gate C stand-in and M3 re-drill, ids run out, weekly readiness check, lost-window merges | `01` C.2.8, `05` G.6, G.6.1, `06` H.2, H.6 | SP1, SP2, SP3, SP6 |
| D-237 | Step 3 SP1 ruling: second-machine owner, step-2 contracts in F, M1 approval page, F.8 owner, feedback filing owner, cost reservation, import API, connector switch, lease and id range values, trusted build owner, unscreened text, activation interlock, purge completion | `01` C.2.1, C.2.8, C.2.9, C.2.10, C.2.13, `03` E.2.8, E.2.9, `04` F.1 to F.9, `05` G.2, G.3, G.5, G.6, G.6.1, G.8, `06` H.6. Process model §6.5 | SP1, SP2, SP4, SP5, SP6 |
| D-238 | The 36 unassigned matrix rows assigned to sub-projects or marked no build | `07` (this matrix), `08-subprojects/completeness.py` | no build: product or plan (D-238) |
| D-239 | Rename to Tamheed Agile Factory: display name, repo, CLI and package id, `TAF_` prefix, TAF origin code, logo, README, licence | `00`, all parts, README, `assets/` | SP3, SP4, SP6 |
| D-240 | Step 3 cross-design batch ruling (Q, B, D and E rows): identity inventory and enrolment, purge holder list, worker watchdog, second ntfy, epoch at first contact, feedback signal path, migration order and switch writer, SP2 state in SP1, release bundle, the names `taf` and `tamheed-agile-factory` | `01` C.2.4, C.2.7 to C.2.14, C.3, C.7, C.8, `02` D.3.5, `03` E.1, E.2.9, E.3.1, E.3.4, E.3.5, E.5, `04` F.1 to F.11, `05` G.2 to G.8, `06` H.1, H.3, H.4, H.6. Process model §3.23 | SP1, SP2, SP3, SP4, SP5, SP6 |
| D-241 | Follow-up rulings R1 to R17 and the SP6 U14 re-ruling: lost holder, repeat of a lost paid call, second ntfy tokens, filing process, epoch at enrolment, watchdog as main process, observation identity, archive tag and scan hit, receipt per attempt, import id allocation, cost settle caller, preview replacement, unattributed host spend, switch proof, runner VM role and its fallback | `01` C.2.8, C.2.9, C.2.11, C.2.12, C.3, C.8, `03` E.3.4, E.5.2, `04` F.2.8, F.4, F.5, F.8, F.9, `05` G.2, G.3, G.4, G.5, G.6.1, G.8, `06` H.3.2, H.4 | SP1, SP2, SP3, SP5, SP6 |
| D-242 | Product-wide constraints: no paid component, one machine is enough, a UI for every setting, Keycloak. Tailscale is part of the solution | `00` A.7, B, `01` C.2.10, C.3, `05` G.2, G.2.1 | SP1, SP2, SP3, SP4, SP5, SP6, SP7 |
| D-243 | The final design review page: the high-level and the low-level design in Arabic and English, every view in both, dark mode, diagrams more than words, the C4 model, sequence diagrams required, clear and simple English, a glossary, the reasoning of each section, feedback on any section and approval on the page | `06` H.6, H.6.1 | no build: product or plan |
| D-244 | Full low-level design before the build | `06` H.6, H.6.1 | no build: product or plan |
| D-245 | Second ruling batch of D-242: install profiles, backup destination, standby add-on, Docker only, free runtimes, GHCR only before public, GitHub and Forgejo, model at first start, OpenCode first, settings UI and setup wizard, Keycloak for every identity, step-up, delegation, LLD method, contradiction fixes X1 to X6 | `00` A, B, `01` C.1 to C.3, C.7, `02` D.1, D.3.5, `03` E.1, E.5, `04` F.1, F.2, F.4, F.8 to F.10, `05` G.2 to G.8, `06` H.1 to H.7. Process model §6.2.1, §6.4.3, §9.2, §11 | SP1, SP2, SP3, SP4, SP5, SP6, SP7 |
| D-246 | The feedback server: a separate server of the product repo with its own triage, Keycloak and PostgreSQL, registered installations, a moderated public status page, encrypted security reports, limits and a quota guard, accepted reports pulled into the product's project | `00` B.9, `01` C.2.4, C.2.12, C.3, C.4, C.8, `02` D.2, `04` F.1, F.6, F.9, `05` G.2, G.3, G.8, `06` H.1, H.4. Process model §10 | SP7, SP1, SP4 |
| D-247 | Gap rulings after the D-240 and D-241 apply: R18 (prompt and completion text in an LLM-call row, narrowed by D-245 L7), R19 (the filing component reports "filed", replaced by D-246), R20 (the release channels are the environments of the product's own project, and production is the home server that runs the release) | `04` F.8 (R20). Process model §6.5.1 (R20). R18 and R19 in the SP designs | SP2 (R18), SP1 and SP5 (R19, replaced by D-246), SP6 (R20) |
| D-248 | Third ruling batch (`../11-constraints/batch3.md`): id ranges and the backup destination refusal (C1), the M3 one-machine drill and its record (C2, G25, G29), the standby package out of M1 (C3), the chat delegation (C4), step-up window, setup code, session and lockout values (C5, C6, G20, G13), the MCP fallback per host and two Keycloak clients per connector (C7, C8), the private address listener (C9), the feedback server statuses, pull, release notes, redaction, owners, sending switch, quota, retries, milestone and two Keycloak servers (C10 to C13, F1 to F8), the pilot bundle and marketplace (G1, G26), web UI, settings catalog, import tool and free-path test owners (G7, G8, G9, G14), preview projects (G10), the backup destination contents (G24), the plan order (G28), capture retention (G30) | `00` B.4, B.9, `01` C.2.3, C.2.9, C.2.10, C.2.12, C.2.13, C.2.14, C.3, C.4, C.8, `03` E.5.1, `04` F.1, F.2, F.8, F.9, F.10, `05` G.2, G.2.1, G.3, G.4, G.6, G.6.1, G.8, `06` H.1, H.2, H.4, H.5, H.6. Process model §3.23, §4.23, §9.1, §9.2, §10, Appendix C (C125) | SP1, SP2, SP3, SP4, SP5, SP6, SP7 |
| D-249 | Gap rulings after the D-248 apply (`../11-constraints/apply-gaps-3.md`): Issue Number dropped for Report Id (H1), the pilot bundle replaces the N2 fallback wording (H2), the password length as a Keycloak policy checked by S20 (H3), security report states, readers and Released (H4, H6), withdrawal in Filing Pending (H5), the release API of the configured repo host (H7), the feedback server image in the signed bundle and S19 timing (H8), the CLI's local page for setup and local repair (H9), the daily capture expiry job (H10), TLS for the private address (H11), the changed-destination confirmation (H12), the owner of the two-Keycloak load test (H13) | `01` C.2.10, C.2.12, C.2.14, C.3, C.8, `03` E.5.1, `04` F.8 to F.10, `05` G.2.1, G.3, G.4, G.8, `06` H.4. Process model §3.23, §4.23, §10 | SP1, SP3, SP4, SP6, SP7 |
| D-250 | Batch 4 rulings (`../11-constraints/batch4.md`): bin changes B4-1 to B4-23 (OpenCode protected files B4-3, contract test at each host session start B4-6, attachment origin B4-8, recovery records B4-10, local journal order per repo B4-11, consumer positions B4-13, job order B4-14, cost reservation bound B4-15, repeated-loop trigger B4-16, import evidence B4-18, Compose data, backup and health B4-20, negative port tests B4-21, publish credentials B4-22), the open SP7 rows (server contract U3, registration U4, roles U5, reporter actions and withdrawal U8 with H5, publish U9, age keys U10, security report metadata U11, backup U14, quota limits U15, revoke and mark U16, changed address U17, admin screens U20, tokens U22, entry network U23, plain text and logs U24, release reader H7), the leftovers H3, H4, H8, H9, the host exit, and the new rows N1 with N1b (one-time recovery code), N2 (redaction of an encrypted report), N3 (settings and fixed values) | `01` C.2.7, C.2.9, C.2.10, C.2.12, C.2.13, C.2.14, C.3, C.7, C.8, `03` E.5.2, `04` F.4 to F.6, F.8 to F.11, `05` G.2, G.2.1, G.3, G.4, G.6, `06` H.4. Process model §3.23, §4.23, §9.2, §10 | SP1, SP2, SP3, SP4, SP5, SP6, SP7 |
| D-251 | Gap rulings after the D-250 apply (`../11-constraints/apply-gaps-4.md`, section "Rulings (operator, 2026-12-05)"): a waiting report and a changed server address J1, a security report encrypted again after a key revocation J2, the refused 51st report of a day J3, a failed key-file check on the installation J4, and from the fidelity check the withdrawal from Filing Pending at any time K1 | `01` C.2.12, C.8, `04` F.8, F.9, `05` G.3. Process model §4.23 (generated) and §10. Register FL-66 | SP1, SP4, SP7 |
| D-252 | Batch 5, the consumer agent (`../12-consumer/batch5.md`, section "Rulings"): confirmations X1 to X8 (S17 for MCP sign-in X1, device grant wording X2, fail-closed when configured and proved X3, switch-mode disable X4, no consumer exporter X7, several sessions per machine X8), and P1 to P18 (Keycloak down P1, delegation grant and pre-check P2, no skill cap P3, host-memory files P4, MCP writes with the high-water epoch P5, connector upgrade P6, unlink and uninstall P7, quarantine P8, package check P9, OpenCode session gate P10, token refresh P11, resume takeover P12, unseen paths P13, credential test P14, partial enrolment P15, heartbeat helper P16, loop authority P17, worktree binding P18). New spikes S22 to S28 | `01` C.2.7, C.2.9, C.2.10, `02` D.3.3, D.3.5, `04` F.2, F.2.4, F.4, F.8, F.10, F.11, `05` G.2, G.3, G.4, `06` H.3, H.4. Process model §3.20, §6.4.1, §6.5, §9.1, §9.2. Register FL-03, FL-04, FL-05, FL-11 to FL-14, FL-28, FL-35, FL-41, FL-43, FL-45, FL-48, FL-52, FL-55, FL-72, FL-73. Consumer grid, gaps and flows (`../12-consumer/`) | SP1, SP3, SP4, SP6 |
| D-253 | Batch 6, the spike plan (`../13-spikes/batch6.md`, section "Rulings"): who runs which spike D1, the ngrok quota test D2, paid model calls D3, spike code and results in the repo D4, a throwaway macOS account D5, fallbacks applied after a result D6, go or no-go for the LLD D7, devices D8, the failure outcomes F1 to F7, web-only approval at M3 Q1, session binding by MCP `_meta` Q2 | `06` H.2, H.4. Spike plan (`../13-spikes/`) | SP6, SP7 |

## I.6 Check result

- Rows mapped: F-01 to F-18 and D-01 to D-253, 271 rows. No row is unmapped. The last row is D-253. [D-240] [D-246] [D-247] [D-248] [D-249] [D-250] [D-251] [D-252] [D-253]
- Replaced or closed rows keep a line that names the row that settles them: D-16, D-23, D-36, D-46, D-65, D-70, D-109, D-116, D-126, D-148.
