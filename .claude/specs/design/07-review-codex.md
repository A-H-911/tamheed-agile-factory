# Devil's-advocate review by the Codex agent (2026-12-03)

Status: INPUT. Reviewer: the Codex agent (GPT-6.2-Astra) in this workspace, under a read-only contract. Subject: the product design (`06-product-design/`) before approval. Kept verbatim from its pane reply.

Verdict

1. Hold product-design approval. The current contracts allow a genuine operator answer to authorize the wrong action and a genuine test run to stand in for a test that never ran.
2. The product fits one operator best at three moments: choosing the next item, handing work to another machine, and deciding whether a change is safe to close. Use those as the acceptance path for all six designs.
3. Keep Python, ADK, per-project SQLite and one installation. Give the deterministic engine, agent workers and trusted runners explicit failure boundaries.
4. Trace 2 reduced the modeled workload to 8 answers in Flow and 12 in Sprint. The same fortnight still took 23–25 Verifier decisions and 20–30 trusted runs in one repo. Operator time and fleet throughput remain unmeasured. Week trace §6.4
5. The local decisions log ends at D-166. The coverage matrix stops at D-165. The brief cites 170, so coverage of D-167 through D-170 remains unverified. Decisions log · Coverage matrix §I.5

Blocker

• B1. Chat approval binds stored content but leaves the displayed question unchecked. The consumer relays the question. The hook checks for the request ID and empty answers. A valid ID can accompany different wording or choices, and the genuine answer then passes the server hash check.
  This requires no token theft and falls outside the risk accepted in D-34. Architecture §C.7 · Interfaces §F.4

• B2. The runner cannot supply rule T’s proof as specified. job_report returns exit code, totals and a log digest. Rule T needs a current Pass for each linked Test Case. A suite can exit successfully with the relevant case skipped. Neither the job nor its reply identifies which case
  revision and automation reference actually ran. Interfaces §F.5 · Process model §7.3

• B3. The launcher has authority over the data it promises to isolate. A separate container holding the shared Docker daemon socket still has daemon authority over server volumes. A clean workspace on the Windows runner likewise establishes cleanliness, not isolation from the runner
  credential. S9 tests network reach but leaves both privilege boundaries unproved. Architecture §§C.2.8, C.5 · Roadmap §H.4

• B4. An ordinary Git-flow release can fail its finish-story check. The finish PR merges the release branch into main, so its diff includes the product changes being released. D-149 restricts that PR to version and changelog files. The design needs to distinguish the finish changes since
  Go from the full merge diff. Tag-only mode also needs an explicit source branch for that PR. Process model §§6.4.3–6.5 · Decisions D-78, D-149

Major

• M1. Git cannot reconstruct some claimed enforcement facts. Two worktrees producing identical commits leave the same mirror evidence. A ref can also change twice between fetches. The server can prove observed SHAs and forge PR facts. Worktree identity, intervening ref changes and
  unobserved actions need an explicit “unknown” status. Architecture §§C.2.4, C.6

• M2. One process makes an agent failure a fleet outage. A stuck ADK adapter or excessive memory use shares a failure boundary with heartbeats, approval intake and every project’s pre-tool checks. The default offline policy then blocks tracked work across the fleet. Per-project SQLite
  writers do little for this failure. Architecture §§C.2.1, C.3 · Interfaces §F.4

• M3. Tenant identity is underspecified at the agent boundary. C.5 draws an API-to-agent path around token binding. F.3 introduces task IDs, replies and streams, and E.1 introduces resumable ADK sessions. Binding only the initial request leaves the tenant and actor on resume, subscription
  and delegated tool calls ambiguous. Architecture §C.5 · Interfaces §F.3

• M4. The web fallback renders the riskiest data under the strongest identity. Item bodies can contain HTML and imported interview slates become attachments. F.8 gives the operator session approval and token powers. The threat model covers model injection but leaves browser rendering,
  attachment isolation and cross-site request protection unspecified. Process model §3.1 · Interfaces §F.8 · Quality §G.3

• M5. The multi-repo acceptance gate lacks an evidence path. D-122 requires a Feature-level end-to-end criterion spanning split stories. F.5 supplies one repo and one commit per job, while D-152 isolates other repos. Two independently green repos can still be incompatible. Define how to
  test the exact combination intended for release, using versioned artifacts. Interfaces §F.5 · Process model §§6.6, 6.8

• M6. The backup unit is smaller than the recovery unit. Project exports, catalog identities, ADK sessions, mirror pins and pending approvals can come from different times. Restore assumes a working web approval path even after home-server loss. An older M1 copy can also reintroduce purged
  content. Specify a common recovery manifest, independent operator sign-in and a purge record checked before activation. Interfaces §§F.7–F.8 · Quality §§G.6–G.8

• M7. Per-project writers share one snapshot history. An export from project B can overlap a history rewrite for project A. A consistent SQLite copy of either project does not serialize the shared git ref. Give that remote one writer and make a purge invalidate previously queued pushes.
  Architecture §§C.2.2–C.2.3 · Quality §G.8

• M8. Migration can preserve a label while upgrading its authority. H.3 keeps legacy requirement states and marks confirmations unverified. It leaves open whether those states satisfy release gates or count as verified delivery. Source Alias is also unique per project, while predecessor
  IDs are package-local and one old requirement can split into several stories. Roadmap §H.3.2 · Process model §9 · Predecessor store

• M9. The host spikes can pass while the installed connector is absent. A denial test exercises a loaded plugin. A missing or disabled plugin cannot submit its own failure report. Track the last successful check by host build, execution mode and loaded configuration. Require documented
  fail-closed behavior for OpenCode level 2 under D-29. Keep Codex explicitly later and soft-enforced. Roadmap §H.4 S3–S4 · Host research §§3–6

• M10. Paid calls can collectively exceed the cap. E.5 checks price before a call and records cost afterward. Parallel calls or retries can each see the same remaining balance. G.9 also allows the $5 test run to stop with skips without saying whether skipped host checks qualify that build
  for release. Agents §E.5.2 · Quality §G.9

• M11. Two spike fallbacks silently change v1. S7 allows bridge-only operation despite D-37 requiring a native A2A peer endpoint. S10 allows Docker-only despite D-154 requiring bundled standalone Python. Under M0 either fallback counts as success. These outcomes require a replacement
  implementation or an explicit operator decision. Roadmap §§H.2, H.4

Minor

• Research Spikes lost their owner in the product access table. E.2.2 limits Analyst claims to Issues. D-166 and process §4.7 give needs, user and domain research to the Analyst. Correct the matrix before generating permissions from it. Agents §E.2.2 · Process model §4.7
• The pointer line count misses the main context-cost question. The host also receives MCP tool schemas, the brief and framework instructions. Compare actual startup tokens and time to first useful action against tamheed in the same field repo. Overview §A.1 · Interfaces §F.2

Top seven recommendations

1. Make the server own the approval presentation, including exact text, choices, selected item IDs, hashes and context. Recheck them when applying the move. Use web approval when the host cannot establish what it displayed or how the answer originated.

2. Define one evidence contract across SP1, SP2 and SP3. Bind each result to the leased attempt, runner, test configuration, case revision and commit. Treat skipped, missing and unmapped cases as unproven. Carry the tested artifact versions into the multi-repo release record.

3. Keep one CLI and Compose stack. Run ADK in a supervised worker with bounded queues and scoped engine calls. Reserve paid-call cost atomically. Demonstrate that stopping ADK leaves hooks, web approvals and SQLite writes responsive.

4. Give test execution its own daemon or disposable VM. On the M2, rehearse Linux/arm64, a native-platform job, cold dependency setup, restart and disk pressure. Measure hook latency while tests run. An unavailable platform should leave a visible waiting job.

5. Add worked release histories to the product contract for Git flow, tag-only and a two-repo release. Record the approved pre-finish SHAs, permitted finish changes, tested artifacts and final tag SHAs. Show what the server can establish after a missed hook.

6. Rehearse migration and recovery on copies. Import two packages with colliding IDs and one split requirement. Preserve legacy state and evidence provenance separately. Interrupt the connector switch, then restore onto a clean machine and verify exactly one active writer, intact evidence
   and no revived approval.

7. Use one actual field release as the usability test. Measure operator minutes, interruptions, startup tokens, false blocks, verification wait and cost per closed story. Exercise both supported hosts with the operator’s usual plugins. Record a skipped contract test as missing evidence for
   that host/build.

Cut or defer from v1

Defer arbitrary historical queries, the optional collector deployment profile, and compatibility code for a previous product protocol major until such a release exists. Keep the required OTel export and both mandated MCP revisions. Run the nine approved roles on demand or on their named
events. Keep Codex, Grok Build and brownfield adoption on their already-deferred schedule. Preserve the confirmed test types and approval rules.

Reading limits

I reviewed all eight product-design parts, all eight process-model parts, the local decisions log, consolidated scenario catalog, both earlier reviews, week trace and four research reports. I sampled the predecessor analysis. I did not read every predecessor volume, the three raw scenario
worksheets, live field stores or host implementations. Host feasibility here is a judgment about what the design and supplied research establish. No runtime or host tests were performed.


## Round 2 (2026-12-03), after D-167 to D-173

Verdict

1. Hold approval on the release-evidence contract. A release can pass combined E2E, change its version or build inputs at Go, and ship bytes the combined run never tested.
2. D-168 is acceptable for this operator’s fleet under the conditions below. The second daemon removes the direct server-socket dependency. Shared-kernel, credential and resource risks remain.
3. The other gaps can be assigned to named sub-projects. The statuses below assess the written design. No host, recovery or sandbox test was run in this review.

First-round findings

 ID                           Status             Evidence and remaining issue
━━━━━━━━━━━━━━━━━━━━━━━━━━━  ━━━━━━━━━━━━━━━━━  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 B1 · Chat approval           Resolved           The hook and server compare the displayed text, choices and item IDs. A mismatch sends the request to the web. S4 should demonstrate that comparison against the final dialog with the operator’s usual plugins loaded. Architecture §C.7,
                                                 Interfaces §F.4, Roadmap §H.4.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 B2 · Rule T proof            Resolved           The job enumerates case IDs, revisions and automation references. The report returns individual outcomes. Missing, skipped and unmapped cases cannot satisfy rule T. Interfaces §F.5, Process §§7.3, 8.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 B3 · Runner authority        Partly resolved    The launcher loses access to the server daemon and volumes. S9 still needs to cover the boundary between test code and the runner that signs its report, including on Windows. Architecture §C.2.8, Quality §G.3, Roadmap §H.4 S9.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 B4 · Finish PR               Resolved           The check examines commits added since the recorded Go head. Tag-only has a source branch cut from main. This fixes the original whole-PR diff defect. Process §6.5, Decisions D-171–172.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M1 · Git observability       Resolved           Unobservable worktree or ref history is explicitly unknown. Remove the older blanket sentence in §6.4.3 promising that the mirror detects a worktree breach. Architecture §C.2.4, Process §§6.4.3, 6.7.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M2 · Agent failure           Resolved           D-167 puts ADK behind a supervised process and bounded queues. Verify hook and web latency during worker memory pressure as well as after a clean stop. Architecture §§C.2.1, C.3, C.5.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M3 · Tenant identity         Partly resolved    Resume, subscription and delegated calls now recheck tenant and actor. The diagram still sends requests directly from the API to the worker queue, bypassing the depicted authentication step. Architecture §C.5, Interfaces §F.3, Quality §G.1.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M4 · Web fallback            Resolved           Sanitized HTML, strict CSP, an isolated attachment origin and CSRF protection cover the original gap. Interfaces §F.8, Quality §G.3.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M5 · Combined E2E            Partly resolved    Every release now requires a combined job, including a one-repo release. The protocol still fetches one git commit and accepts reports against one commit. It lacks a binding from tested artifacts to deployed artifacts. Interfaces §F.5,
                                                 Process §§6.5–6.6.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M6 · Recovery unit           Partly resolved    A common backup manifest and independent operator sign-in are specified. Recovery still needs a purge record newer than the backup and a rule for approvals answered or revoked during the lost window. Quality §§G.6, G.8.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M7 · Shared snapshot repo    Resolved           One writer owns the remote history and purge invalidates queued pushes. Its restart test should include a push whose remote outcome was unknown when the writer stopped. Architecture §C.2.3, Quality §G.8.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M8 · Migration authority     Partly resolved    Legacy states and verdicts no longer satisfy gates. Source Alias remains unique per project, although two packages can reuse an ID and one source row can produce several stories. Roadmap §H.3.2, Interfaces §F.9, Process §9.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M9 · Absent hooks            Partly resolved    Last-good status now includes build, mode and configuration. Silence alone cannot distinguish a disabled connector from an idle or offline host. The missing plugin also cannot deliver its own warning brief. Architecture §C.2.9, Interfaces
                                                 §F.6, Quality §G.3.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M10 · Cost race              Resolved           Atomic reservations address simultaneous calls. Skipped checks count as missing evidence for that host build. SP2 should retain unsettled reservations across worker restart. Agents §E.5.2, Quality §§G.4, G.9.
───────────────────────────  ─────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 M11 · Spike fallbacks        Resolved           M0, S7 and S10 explicitly return any decision-changing fallback to the operator. Bridge-only and Docker-only no longer qualify automatically. Roadmap §§H.2, H.4.

New findings, ranked

• Blocker — Go can approve a different product from the one tested. E2E runs before Ready. The operator can override the version at Go, and finish commits then change version files. Even a permitted version-only edit can change a binary or image. The deploy event records a tag and outcome,
  with no comparison to the tested artifact digest. This affects single-repo releases too. Process §§6.5–6.6 · Interfaces §F.5

• Major — The new gate inherits two incompatible exception rules. D-169/D-173 require a run for every release. Section 6.6 allows a Waiver for any release check, and §8 allows forced moves. Specify separately whether a failed run may be waived and whether Go can ever proceed without a run.
  Those decisions have different audit consequences. Process §6.6 · Process §8

• Major — The combined run has two possible verdict writers. The Feature rule says the run writes the criterion verdict. F.5 assigns the verdict to the Verifier and gives the runner evidence-only authority. Use a runner result followed by a Verifier verdict that names the criterion
  revision and tested artifact set. Types §3.3 · Interfaces §F.5

• Major — The worker boundary has two contracts. F.2.8 still places sub-agent engine tools “in process.” C.5 shows the new worker but queues requests before the depicted auth check. SP1 and SP2 need one agreed sequence that authenticates before enqueue, binds the task to its caller, and
  authenticates the worker’s delegated call. Interfaces §F.2.8 · Architecture §C.5

• Minor — Coverage stops two decisions early. The behavior for D-172 and D-173 appears in the process model, but the product matrix claims complete coverage through D-171 and the relevant process rows cite earlier decisions. Coverage §I.5 · Process §§6.5–6.6

Conditions for approval

1. Settle release identity before the six designs rely on it. Give the candidate an immutable manifest containing each repo’s source SHA and artifact digest. Bind the combined result, criterion verdict, AP-GO and deployment receipt to that manifest. Promote the tested bytes. A version
   override or rebuild that changes a digest creates a new candidate and requires another combined run and Go. Walk through one version override and one two-repo partial deployment. Record the Waiver/force interpretation alongside them.

2. Keep D-168, with an explicit trust limit and S9 exit test. The sandbox runs repo code and dependencies before merge. If both daemons share a Linux kernel on the M2, kernel compromise remains a path across the boundary. Test jobs also share physical resources and may reach allowlisted
   services. Require unprivileged jobs, no daemon sockets or runner credentials in jobs, no writable state shared across projects, and disk, CPU and memory limits. On Windows, separate the token-holding service identity from the process executing the tests. S9 should demonstrate those
   properties and responsive server hooks under load. Deliberately hostile third-party workloads would warrant a separate kernel boundary or an explicit operator decision to accept that risk. Architecture §C.2.8 · Roadmap §H.4 S9

3. Assign the remaining cross-project cases explicitly. SP1/SP2 own authenticated queueing and verdict authority. SP1/SP6 own a restore drill from a backup predating both a purge and an approval revocation. SP5 owns a package-qualified, one-to-many import map. SP3/SP4 should show
   “enforcement unknown since last contact” unless independent evidence establishes that a connector is disabled. These can be detailed-design exit tests once the product contract names the expected outcome.


## Round 3 (2026-12-03), after D-174 to D-178

Verdict

1. Approve with named conditions as the basis for the six detailed sub-project designs.
2. D-175 and D-176 resolve the round-2 release-identity blocker. The remaining release issue is who may prepare and promote the candidate under the existing claim and git rules.
3. All three prior conditions are met at product-design level. S9 and the release and recovery walk-throughs remain tests to execute.

1. Is release identity resolved? Yes. The version is committed before the build. One immutable manifest binds every repo’s source commit and artifact digest to the combined run, criterion verdicts, Go and deployment receipts. A version override, new commit or rebuild requires a new
candidate, run and Go. A missing or failed combined run cannot be waived or forced. Process §§6.5–6.6 · Interfaces §F.5

2. Are the approval conditions met?

• Release evidence — yes. The runner reports the result and the Verifier binds the criterion revision to the manifest. H.5 assigns the version-override and two-repo partial-deployment cases to SP1, SP2 and SP6. Types §3.3 · Roadmap §H.5
• Sandbox trust limit — yes, with proof pending. D-177 states the workload scope, credential separation, resource limits and shared-kernel risk. S9 gates trusted runs on the M2 and Windows checks. Quality §G.3 · Roadmap §H.4 S9
• Cross-project ownership — yes. H.5 assigns authenticated queueing, verdict authority, restore after purge and revocation, package-qualified one-to-many import, connector silence and unsettled cost reservations. Each has an expected outcome. Roadmap §H.5

3. New contradictions and conditions

• Release preparation has no authorized claim at the point it needs one. Section 6.5 gives the Release Manager the pre-build version commit but opens the finish story only at Go. The Release Manager cannot claim, the server mirror is read-only, and the consumer merges its own checked PR.
  Open the finish story before candidate preparation, bind it to a consumer claim, and have the Release Manager coordinate the build and record deployment. Process §6.5 · Agents §§E.2.9, E.3.1, E.4

• Exact-commit promotion needs a git rule. A forge-generated merge or squash after Go produces a different SHA even when the files are identical. Require promotion of the tested SHA, for example by fast-forward from an expected main head. If main diverges, build and approve a fresh
  candidate. Scope “no new commits” to the candidate being shipped so later merge-backs can proceed. Add a diverged-main case to H.5. Process §6.5

• Correct two exit-test details. H.5 should restrict trusted criterion verdicts to the Verifier or operator, preserving D-141’s agent-reported verdicts. S9 should retain explicit checks for denied network destinations and inaccessible server volumes alongside its new credential and load
  tests. Roadmap §§H.4–H.5 · Agents §E.3.1

The six designs can proceed. Settle the release actor and promotion rule before freezing the SP1, SP2 and connector interfaces.


## Deep review part 1 (2026-12-03), operator brief verbatim

Recovered from the Codex session log because the pane lost the top. Absolute paths removed.

**READ-ONLY REVIEW** [reasoning] I read files and public documentation only, changed nothing inside or outside the repository, ran no state-changing commands, started no agents, and am answering only in this pane.

## 1. Weaknesses in the original plan

- [reasoning] **Hold the product contract before freezing the six detailed designs.** Under the written rules, a rejected Decision can satisfy `decisions-approved`, an unrelated edit can mark an approved Change Request implemented, and a failed test can discharge a risk for release readiness. These are three ways to show the operator a green gate for the wrong reason. [Transitions §§4.15–4.18](.claude/specs/design/01-process-model/02-transitions.md:163) · [Gate definitions §8](.claude/specs/design/01-process-model/05-bugs-gates-journal.md:89)
- [reasoning] **The round-three release identity fix holds.** D-175–D-179 bind testing and Go to an immutable candidate. The remaining gap occurs *during promotion*: repo A can already have an irreversible tag when repo B diverges. The model specifies recovery from a partial deployment and from a diverged main individually. Neither tells the Release Manager what to do when both repositories belong to one partly promoted candidate. [Release lifecycle §§6.5–6.5.1](.claude/specs/design/01-process-model/04-backlog-sprints-releases-claims.md:120) · [Roadmap §H.5](.claude/specs/design/06-product-design/06-roadmap.md:101)
- [reasoning] **The predecessor establishes the problem more convincingly than the trace establishes the solution.** The predecessor analysis records 23 upgrade briefs for two consumers and seven discipline skills failing to fire in a crowded host. The revised trace estimates eight batched operator answers in Flow and twelve in Sprint, but also 30 trusted runs before reuse. It uses one repo, predates the final candidate rules, and measures neither operator minutes nor time waiting for verification. [Field issues §§2, 6](.claude/specs/tamheed-analysis/04-field-issues-quality.md:135) · [Week trace §§1, 6.4](.claude/specs/design/05-week-trace.md:327)
- [reasoning] **The architecture can stay.** One authoritative engine, per-project SQLite, a supervised ADK worker, a read-only mirror and a separate runner fit the one-operator premise. The weak points are what crosses those boundaries and what can be established after a crash. This review checked document contracts, counterexamples, inventory counts and primary documentation. Host behavior, restore time, sandbox isolation and field workload remain unmeasured here. [Product overview §K](.claude/specs/design/06-product-design/00-overview.md:212) · [Roadmap §§H.2, H.4–H.5](.claude/specs/design/06-product-design/06-roadmap.md:25)

## 2. Assumptions checked

| Status | Assumption and evidence |
|---|---|
| Confirmed | [reasoning] The inventories are complete **by identifier**. I independently compared the predecessor CAP rows with product §D.2 and found 144 distinct IDs on each side, each mapped once. The product matrix has 197 decision rows, comprising 18 foundations and 179 D-decisions. This establishes traceability and makes individual semantic mismatches worth pursuing. [Capability map §D.2](.claude/specs/design/06-product-design/02-capability-map.md:18) · [Coverage §I.5](.claude/specs/design/06-product-design/07-coverage-matrix.md:225) |
| Confirmed | [researched] Azure Boards Agile uses stories for backlog work, tasks and bugs for execution, and Features and Epics for portfolio rollups. That supports Tamheed’s familiar hierarchy. Microsoft leaves room for a project to choose how much of it to use. [Microsoft Agile process guidance](https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/agile-process?view=azure-devops) |
| Confirmed | [researched] Scrum protects the Sprint Goal while allowing scope renegotiation as the team learns. Kanban defines started and finished points, WIP control, a service-level expectation and four flow measures, including the age of unfinished work. These give the operator concrete references for judging the two modes. [Scrum Guide](https://scrumguides.org/scrum-guide.html) · [Kanban Guide](https://kanbanguides.org/the-kanban-guide/2025.5/) |
| Confirmed, bounded | [researched] Claude Code documents `onFailure: "block"` for supported hooks and versions. OpenCode documents a permission-evaluation hook. Those documents support specific integration mechanisms. Installed configuration, plugin failure behavior and trustworthy question-answer capture still require the host tests. [Claude Code hooks](https://code.claude.com/docs/en/hooks) · [OpenCode server plugins](https://opencode.ai/docs/build/plugins/server) |
| Rejected | [reasoning] A trusted runner proves which configured check ran. A test can still assert nothing useful, use stale shared parameters or pass the wrong user journey. The threat table’s “None for Closed” overstates assurance. The predecessor recorded a check that passed precisely the defect it was designed to catch. [Quality §G.3](.claude/specs/design/06-product-design/05-quality-security-ops.md:67) · [Field issues, Field project A FB-023](.claude/specs/tamheed-analysis/04-field-issues-quality.md:75) |
| Rejected | [researched] A successful GitHub PR merge does not generally preserve the tested head SHA. The default merge creates a merge commit, and GitHub rebase-and-merge creates new SHAs. D-179 therefore needs a promotion route compatible with the actual repository rules. [GitHub merge methods](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github) |
| Rejected | [reasoning] Unattended operation has field precedent only for parts of the workflow. The predecessor’s corrected account records one five-pass lab rehearsal and no field run of the loop. Keep D-41 as a v1 requirement and treat recovery, parking and repeated side effects as open acceptance evidence. [Field knowledge, verification and corrections](.claude/specs/tamheed-analysis/05-field-knowledge.md:100) |
| Unresolved | [reasoning] The per-project database and supervised worker are credible choices. The store report’s graph-query benchmark leaves full exports, many small writes, concurrent test output, low disk space and hook latency on the M2 unmeasured. The provisional budget and Verifier reserve likewise leave actual queue time unknown. [Store research, Summary](.claude/specs/research/data-store.md:6) · [D-174](.claude/specs/decisions-log.md:205) |
| Unresolved | [reasoning] Native A2A, both MCP revisions, durable ADK resume, hard enforcement on each supported host, and clean standalone installs have named spikes. A fallback or a skipped host check proves only the capability explicitly demonstrated. Codex remains a later connector. [Roadmap §§H.2, H.4](.claude/specs/design/06-product-design/06-roadmap.md:84) |

## 3. Risks and mitigations by aspect

**Workflow, work items and relations**

- [reasoning] **Blocker — false approval and risk discharge.** `decisions-approved` fails only on Proposed, so a linked Deferred or Closed/Rejected Decision passes. `risks-discharged` asks only whether a link exists, although closing that same Risk requires a live Met or Pass. Use positive predicates for effective approved decisions and current trusted discharge evidence. Test rejected, deferred, superseded, failed and retracted cases against both item closure and release readiness. [Transitions §§4.15–4.16](.claude/specs/design/01-process-model/02-transitions.md:163) · [Gates §8](.claude/specs/design/01-process-model/05-bugs-gates-journal.md:90)
- [reasoning] **Blocker — Change Requests can both falsely merge and permanently block.** An approved CR closes when every target gains a revision. Editing a tag on its sole target can satisfy that rule without delivering the approved change. Conversely, `rel-crs-merged` includes a rejected or revoked CR targeting release scope and demands Merged. Bind approval to the intended field or link change, record its application once, and distinguish outstanding obligations from rejected proposals. [CR transition §4.18](.claude/specs/design/01-process-model/02-transitions.md:192) · [Release checks §6.6](.claude/specs/design/01-process-model/04-backlog-sprints-releases-claims.md:182)
- [reasoning] **Major — the board can misstate delivery.** Closed renders as “Verified,” yet Duplicate, Removed, imported unverified work and branch-tested Tasks have different meanings. Define terminal, delivered and independently verified separately. Use the same definitions in the board, verified hours, throughput and release scope. Show the operator the disposition on the card. [Types §§3.1–3.5](.claude/specs/design/01-process-model/01-types.md:14) · [Boards §11](.claude/specs/design/01-process-model/06-feedback-boards-metrics.md:23)
- [reasoning] **Major — a Feature-level criterion can cover the wrong split.** Two cross-repo requirements can share a Feature. `rel-e2e-met` needs to identify the criterion and expected repo stories for *each* split, including a missing member. Record that membership explicitly and test a Feature with two splits where only one has a passing end-to-end journey. [Links §5](.claude/specs/design/01-process-model/03-links.md:14) · [Release checks §6.6](.claude/specs/design/01-process-model/04-backlog-sprints-releases-claims.md:184)
- [reasoning] **Major — Scrum and Flow can both hide the bottleneck.** A sealed-scope approval is a deliberate Tamheed control. In Sprint, show whether a proposed change threatens the Sprint Goal. In Flow, one active claim per session permits nine sessions to build a long Verifier queue. Report the oldest unfinished item and time waiting at verification and approval, alongside throughput. Use an advisory pull policy when the queue grows. [Claims §6.4](.claude/specs/design/01-process-model/04-backlog-sprints-releases-claims.md:72) · [Metrics §11](.claude/specs/design/01-process-model/06-feedback-boards-metrics.md:33)

**Release, testing and evidence**

- [reasoning] **Blocker — partial promotion has no defined recovery.** If A is tagged and B’s expected head moves, the old Go cannot finish and A’s tag cannot be undone. Record expected and observed refs, tag and outcome per repo. Preserve A’s tag, keep the aggregate visibly incomplete, and define which version and candidate may finish recovery. Include a lost acknowledgment immediately after the first tag. [Release lifecycle §6.5](.claude/specs/design/01-process-model/04-backlog-sprints-releases-claims.md:140) · [Exit tests §H.5](.claude/specs/design/06-product-design/06-roadmap.md:112)
- [reasoning] **Major — a bug-only Hotfix lacks a guaranteed criterion subject.** Every release gets a combined run, and §6.5 directs the Verifier to write a criterion verdict. A Hotfix can contain only a Production Bug. A Ready criterion cannot test that Bug or the Release, and §8 makes `rel-acs-met` inapplicable. Always record a manifest-bound release result. Specify when a separate criterion verdict exists and which revision it names. Exercise a one-repo emergency Hotfix with no in-scope story. [Criterion §3.14](.claude/specs/design/01-process-model/01-types.md:159) · [Release §6.5](.claude/specs/design/01-process-model/04-backlog-sprints-releases-claims.md:122) · [Gates §8](.claude/specs/design/01-process-model/05-bugs-gates-journal.md:70)
- [reasoning] **Major — passing evidence can survive a changed test.** The job names the Test Case revision, while Shared Steps and Shared Parameters are separate linked records. Pin the revisions actually executed, command, test image and inputs. Give each lease attempt an identity so a late report from an expired attempt cannot supersede the current result. For a critical journey, demonstrate that a known-bad fixture fails. [Test types §§3.11–3.13](.claude/specs/design/01-process-model/01-types.md:145) · [Runner §F.5](.claude/specs/design/06-product-design/04-interfaces.md:219)
- [reasoning] **Major — a manifest and a deployment report answer different questions.** A source SHA beside a digest identifies the claimed pair. A consumer can also report the expected digest without observing production. Record the trusted builder, inputs and output digest, then identify the source of each deployment receipt. Display “operator attested” or “observed by deployment system” as applicable. Preserve evidence for the artifact actually rolled back. [Deployments §6.5.1](.claude/specs/design/01-process-model/04-backlog-sprints-releases-claims.md:164) · [Quality §G.3](.claude/specs/design/06-product-design/05-quality-security-ops.md:68)
- [researched] SLSA build provenance distinguishes the output artifact, build definition, resolved dependencies and builder identity. These fields supply a small, established vocabulary for the preceding change without requiring a v1 certification program. [SLSA build provenance](https://slsa.dev/spec/v1.2/build-provenance)

**Agents, server, framework and tools**

- [reasoning] **Major — nine roles can repeat one external side effect.** F.6 resumes a consumer from a journal position. A worker can file feedback, send a notice or start a paid call and die before checkpointing. Bind effects to a durable event and consumer identity, reconcile uncertain remote outcomes, and deduplicate offline hours and cost. Exercise a duplicate event and a crash after external success. Rate brakes bound damage but cannot establish whether an action already happened. [Agent runtime §E.1](.claude/specs/design/06-product-design/03-agents-and-access.md:11) · [Events §F.6](.claude/specs/design/06-product-design/04-interfaces.md:233)
- [reasoning] **Major — trusted writers and retractors have different definitions.** §9 allows the writer’s *class* to retract a record and lists `agent` as a class. The Verifier and consumer have different authority but can both be agents. Authorize retraction against the original principal and delegated role, retain identity across token rotation, and attempt consumer retraction of a Verifier verdict through each write interface. [Journal §9](.claude/specs/design/01-process-model/05-bugs-gates-journal.md:108) · [Verdict authority §H.5](.claude/specs/design/06-product-design/06-roadmap.md:107)
- [researched] ADK supports application-scoped state shared across users and sessions for the application, and user-scoped state across that user’s sessions. A single operator can therefore be a misleading partition key for project data. [ADK state scoping](https://adk.dev/sessions/state/)
- [reasoning] **Major — tenant isolation must survive handoffs.** Exercise projects A and B with identical item numbers, one human, concurrent sessions and opposite local-only settings. Include ADK memory, delegated tools, A2A streaming, caches, briefs, logs and traces. Carry the local-only restriction through a summary that quotes source code. Test revocation while a queued task is awaiting execution. [Architecture §C.5](.claude/specs/design/06-product-design/01-architecture.md) · [Routing §E.5.1](.claude/specs/design/06-product-design/03-agents-and-access.md:272) · [D-158](.claude/specs/decisions-log.md:189)
- [reasoning] **Major — the control plane and agents have different availability needs.** A supervised worker contains an ADK crash. It does less for shared disk exhaustion, an export monopolizing I/O or very long reads. Measure hook and approval tail latency under simultaneous trusted runs, export and backup. Reserve space for the journal and recovery, expose the oldest queued job, and exercise the operator’s manual verification path during provider outage. [Architecture §§C.2.1–C.2.3](.claude/specs/design/06-product-design/01-architecture.md:36) · [Quality §§G.6–G.9](.claude/specs/design/06-product-design/05-quality-security-ops.md:122)

**Setup, consumer integrations, security and operator interaction**

- [reasoning] **Major — a server claim and a usable local worktree can disagree.** The server can grant a claim just before the Windows worktree operation fails or its acknowledgment is lost. Make acquisition resumable with the same claim ID, expose incomplete setup, and reconcile before takeover. Exercise two hosts, a stale session and a rescue push. The mirror can attest pushed refs only. [Claims §6.4](.claude/specs/design/01-process-model/04-backlog-sprints-releases-claims.md:74) · [Claim tools §F.2.4](.claude/specs/design/06-product-design/04-interfaces.md:99)
- [reasoning] **Major — chat approval has an accepted same-user trust limit and a separate batch-integrity problem.** A matching question hash gives useful evidence under D-34’s trust assumption. An operator can still untick a prerequisite while approving its dependent item. Re-evaluate the selected subset in one transaction. Exercise web/chat races, a stale selection, and Arabic mobile presentation with mixed-direction IDs and digests. [Approvals §9.1](.claude/specs/design/01-process-model/05-bugs-gates-journal.md:126) · [Threat model §G.3](.claude/specs/design/06-product-design/05-quality-security-ops.md:53)
- [reasoning] **Major — D-177 is a bounded trust decision.** Keep the second daemon for the operator’s repositories and dependencies. A compromised dependency executes within that boundary and can consume shared host resources or reach allowlisted services. Run S9 with the actual Apple Silicon configuration, a cold dependency cache, sustained disk pressure and the Windows service/test identities. Keep trusted closure unavailable on a platform whose isolation checks have failed. [D-177](.claude/specs/decisions-log.md:208) · [S9](.claude/specs/design/06-product-design/06-roadmap.md:96)
- [researched] **Conditional major — phone approvals have an undeclared delivery dependency if the operator uses iOS.** Stock ntfy needs an upstream poll notification for instant iOS delivery. It forwards a message ID and hashed topic URL, and the phone fetches the content from the self-hosted server. Test a locked phone off Wi-Fi and make the tailnet inbox usable after a missed notification. [ntfy iOS delivery](https://docs.ntfy.sh/config/#ios-instant-notifications)
- [reasoning] **Major — setup can claim support too early.** Record the host build, loaded configuration, hook type, platform and execution mode that passed. Include the operator’s usual plugins, nested sessions, shell edits and an absent connector. Preserve the documented web fallback and visible soft-enforcement state. Keep Codex outside the v1 host claim. [Enforcement §B.8](.claude/specs/design/06-product-design/00-overview.md:201) · [Roadmap S3–S4](.claude/specs/design/06-product-design/06-roadmap.md:90)

**Recovery, migration and maintainability**

- [reasoning] **Blocker — restore can reuse an externally known item ID.** An Issue created after the last surviving backup and export may have no branch. An offline client can still know its ID. Restarting above the maximum *seen* permits reallocation, and replayed evidence can attach to the wrong Issue. Reserve ID ranges durably outside the loss window or use an immutable internal identity on every reference. Fence the old home and quarantine replay from an unmatched restore generation. [Journal and restore §§9–9.2](.claude/specs/design/01-process-model/05-bugs-gates-journal.md:164)
- [reasoning] **Major — a successful import can conceal operational loss.** Preserve the package-qualified one-to-many map already required. Reconcile counts and sampled meanings for ended links, rejected decisions, splits, attachments, historical approvals and unverified delivery. Interrupt the final switch after the source is frozen and before the new connector works. The operator needs one answer to “where may I safely resume writing?” [Migration §§H.3, H.5](.claude/specs/design/06-product-design/06-roadmap.md:42)
- [reasoning] **Major — a milestone can pass on a prototype that never exercised the promised system.** M0 includes S6, whose stated pass is a full Windows claim-to-Closed run, while M1 supplies the engine and M3 the connector. Split each such exit into an early dependency probe and a later integrated result. Keep the latter outstanding until it passes through the real interfaces. [Milestones §H.2 and S6](.claude/specs/design/06-product-design/06-roadmap.md:93)

## 4. Recommended changes and why

1. [reasoning] **Give SP1 one authoritative decision table for the gates.** For every blocking transition, specify its population, qualifying disposition, evidence authority, revision, empty result and exception rule. Make the concrete counterexamples above examples shared by engine, agent, board and release designs. This prevents four implementations of “verified.”
2. [reasoning] **Extend the release record through promotion and observation.** Add per-repo expected and observed refs, immutable partial outcomes, builder provenance and receipt authority. Require an example using the pilot repo’s real protection settings and one where the second repo fails after the first tag. Preserve D-176’s mandatory combined run.
3. [reasoning] **Give retries and recovery explicit identities.** Specify identities for the project incarnation, principal, claim, runner attempt, journal effect and external receipt wherever retries can cross a boundary. Use those identities in the restore, migration and duplicate-event examples. This protects both the audit trail and the operator from repeated work.
4. [reasoning] **Keep the full approved model available and make the normal path small.** A routine Flow story should present its requirement, criterion, owner, next action and evidence. Expose specialized types when relevant. Keep the nine roles on demand, one consumer-facing voice and one operator inbox. Count interruptions, review time and verification wait to see whether this actually reduces ceremony.
5. [reasoning] **Make D-170 capable of failing.** Choose a real repo and a comparable prior release, define tolerable operator effort and verification delay before seeing the results, and count false greens as well as false blocks. Record whether both supported hosts were exercised. One field release can establish usefulness for this operator while leaving unexercised paths explicitly unproven.
6. [reasoning] **Use one compatibility and recovery record across the six designs.** For each host, protocol, runner, package and recovery path, name the tested version and topology, expected result, owner, and last evidence. Distinguish documentation, an isolated probe, an integrated test and a field observation. This reduces the chance of recreating the predecessor’s per-consumer upgrade briefs.

## QUESTIONS

- [reasoning] If repo A has already tagged a candidate and repo B then diverges, may the release remain permanently recorded as partially promoted, with a new version and fresh Go for the replacement? I recommend that policy because it preserves A’s published history and gives the operator an unambiguous recovery action.
- [reasoning] Which real repository and prior release should anchor D-170, and what operator time or verification delay would make you reject v1 even if it ships successfully?
- [reasoning] After loss of the M2, how much recorded work may be lost, and how long may normal claims remain unavailable? Those two limits determine whether the nightly M1 copy and snapshot export meet the intended recovery requirement.

FLEET-DONE m2-tamheedlight-202612030457-3ju3 ok

## Deep review part 2 (2026-12-03, 09:34): refined execution plan and approval checkpoint

Verbatim reply. Absolute paths were changed to paths relative to .claude/specs/.

**READ-ONLY REVIEW.** I read files only, changed nothing anywhere, ran no state-changing commands, started no agents, and am answering in this pane.

## 5. Refined execution plan

Proceed only after the operator approves the revised plan below. Treat D-180–D-183 and their corresponding spec changes as the current requirements.

| Step | Work, validation and expected output |
|---|---|
| 1. Close the process rules | SP1 reconciles [D-183’s four gate fixes and ID reservation](decisions-log.md) throughout the confirmed model. Validate rejected and deferred decisions, absent or failed risk evidence, unrelated target revisions, rejected CRs, restore after an externally known ID was issued, and replay after restore. **Output:** consistent gate and recovery contracts, with counterexample tests that demonstrate no false green or ID reuse. |
| 2. Specify recovery and release completion | SP1/SP6 detail the [D-182 recovery objective](decisions-log.md): at most one hour of work lost and claims restored within four hours on M1. Rehearse hourly and post-batch snapshot pushes, loss of M2, sign-in, and restore. SP1/SP2/SP6 detail [D-180 partial promotion](decisions-log.md), including lost acknowledgment after repo A’s tag. **Output:** recovery runbook and durable per-repo promotion states; evidence that recovery uses a new version, candidate, combined run and Go. |
| 3. Write the six detailed sub-project designs | Draft SP1–SP6 against the same process model, decision log, interface contracts and threat boundaries. Assign each cross-project flow one owner and one contract. **Output:** six designs with dependencies, failure behavior, data ownership, security boundaries, acceptance tests, and named unresolved decisions. |
| 4. Validate the risky foundations before committing to implementation | Run the required [H.4 spikes](design/06-product-design/06-roadmap.md), keeping platform-specific integrated tests for the milestones that need them. Validate ADK pause/resume and restart, SQLite session recovery, Claude Code and OpenCode blocking and approval capture, Windows integration, A2A and MCP conformance, the M2 sandbox boundary and distribution installs. A fallback that changes a decision returns to the operator. **Output:** version-pinned results, logs and explicit pass, fail or operator decision for each spike. |
| 5. Prove the cross-project exit cases | Before any implementation plan is approved, exercise the [H.5 exit tests](design/06-product-design/06-roadmap.md): authenticated worker queueing and verdict authority; restore after purge and approval revocation; package-qualified one-to-many import; connector silence; unsettled cost after worker restart; immutable candidates and partial deploy; diverged main; duplicate side effect after crash; and restore after an externally known issue ID. **Output:** passing test evidence or a returned design change for every case. |
| 6. Build implementation plans | Sequence by dependencies, not just the M1–M6 labels. Keep a usable engine, operator approvals and reliable recovery ahead of automated closeout. Each plan names repository changes, migration and rollback path, observability, test fixtures, measurable exit criteria and owner. **Output:** six actionable implementation plans linked to design contracts and passing spike evidence. |
| 7. Accept v1 through both field anchors | Test Tamheed Agile Factory’s own next release and a migrated Field project B or Field project A release against the prior tamheed release. The [strict D-181 bar](decisions-log.md) rejects v1 above 30 operator minutes per week, above one-hour median verification wait, or with any false green. **Output:** measured results for both anchors and an explicit accept or reject record. |

**Where part-one blockers and majors are handled**

- **Gate false greens and restored ID reuse:** Step 1, SP1 counterexample tests. **Blockers.**
- **Partial promotion and recovery limits:** Step 2, SP1/SP2/SP6 rehearsal against D-180 and D-182. **Blockers.**
- **Hotfix evidence and multi-repo split coverage:** Step 3 contracts, then Step 5 release cases. **Majors.**
- **Test evidence freshness, agent side-effect deduplication, writer authority, tenant isolation, local-only handling and queue behavior:** Steps 3 and 5, with SP1/SP2 interfaces and failure tests. **Majors.**
- **Claim/worktree setup, host enforcement and phone approval delivery:** Steps 3–5, exercised on supported hosts and fleet machines. **Majors.**
- **Migration fidelity, spike-to-integration gaps, and operator workload:** Steps 4, 6 and 7. **Majors.**

## 6. Final approval checkpoint

**Operator approval requested:** approve this revised execution plan to begin detailed design of SP1–SP6, then run the listed spikes and exit tests, and then prepare the six implementation plans. This approval authorizes planning and validation work; it does not approve implementation or v1 release. The acceptance thresholds remain the strict D-181 bar, with D-182 recovery objectives and D-183 gate and ID fixes treated as required exit criteria.

FLEET-DONE m2-tamheedlight-202612030934-nir9 ok


## Final round (2026-12-03, 15:01): workflows, agile fit, agents, pros and cons

Brief: the operator asked for a final devil's-advocate round on workflows and gaps, how agile teams work and whether the process mirrors it, the agents and their rules, and pros and cons. Verbatim reply, absolute paths made relative to .claude/specs/. NOT VERIFIED.

[inspected] Read-only review. I read files and public reference pages, changed nothing, ran no state-changing commands, started no agents, and answer only in this pane.

[reasoning] **Approve the execution plan with conditions.** Settle how the single operator’s time is counted and what evidence is due before Gate B. Make the conflicting authority and transition rules below exit criteria for SP1–SP3. The architecture and the nine-role roster can stand. (Roadmap §§H.5–H.7, decisions D-181, D-190, D-192.)

[inspected] References below use **PM** for `01-process-model`, **PD** for `06-product-design`, and the file number followed by its section. “Traced OK” means the documents specify the path. RAISED-FIXED means fixed in design. The comparison reviews are `07-review-codex.md` and `08-review-opencode.md`.

### Q0 · Did D-184 through D-193 land consistently?

**Q0-1 · RAISED-FIXED · [inspected] D-184 and D-193.** Both trees give each project a snapshot branch, restrict the rewrite to that branch, and require rotation of an exposed secret. The operator is told which copies remain outside the system’s control. (PM/05 §9.2, PD/01 §C.2.3, PD/05 §G.8.)

**Q0-2 · NEW · [inspected] D-185 and D-186.** The operator’s web PR check and the two valid forms of criterion evidence landed. PM/05 §9.1 nevertheless says a manual PR check **or criterion inspection** satisfies the merge hook. Only a passing PR check bound to the current head, backed by a trusted run, should unlock merge. Also, PM/05 §7.3 still names CI as a verdict writer while PM/00 §2.2 limits CI to results. Test both denials. (PM/04 §6.4.3, PD/04 §§F.2.8, F.5, F.8, decisions D-178, D-185–186.)

**Q0-3 · NEW · [inspected] D-187.** The standing chore enabler is created Active without a parent or claim. The same type definition still requires both at Active and exempts only finish stories from the parent requirement in its “Required” row. A validator generated from that row could reject every new repo link. (PM/01 §3.4, PM/02 §4.3, PD/01 §C.2.9.)

**Q0-4 · RAISED-FIXED · [inspected] D-188.** Gate A includes both sets of calls, one grouped page, recommendations and discussion of unticked calls before detailed design. The particular H.7 accounting call needs a ruling, below. (PM/00 status, PM/07 Appendix C, PD/06 §H.6.)

**Q0-5 · RAISED-OPEN · [inspected] D-189.** The new check covers out-of-scope commits, and the web API accepts an operator decision on them. PM/04 §6.6 still says *any* check except combined E2E may be waived, immediately before forbidding a waiver for unverified merges. List both exceptions and test that a generic waiver cannot clear this check. (PM/04 §§6.6–6.7, PD/03 §§E.2.5, E.2.9, PD/04 §F.8.)

**Q0-6 · NEW · [reasoning] D-190 and D-191.** The one-story pilot and M1-loss drill landed. H.6 step 5 asks for passing cross-project evidence before the skeleton, including SP5 import and SP6 recovery, while H.2 leaves integrated proof to the relevant milestone. Specify which pre-pilot cases use disposable prototypes, which Gate B proves live, and which wait for implementation. Put Gate C explicitly **at M1 exit** in the execution table. (PM/06 §11, PM/05 §9.2, PD/06 §§H.2, H.5–H.6.)

**Q0-7 · RAISED-FIXED · [inspected] D-192.** The principal mechanisms now have concrete homes: typed change sets, assignment claims, ordered results, revision checks, atomic batch rechecks, Sprint Goal, Flow scope, ingest fixtures, rootless-runner and SQLite probes, sign-in, host floors, and build/deploy attestation. The probes are specified; their results are still due. (PM/01 §3.18, PM/04 §§6.2–6.5, PM/05 §§7.3, 9–9.2, PD/01 §§C.2.8–9, PD/04 §§F.2, F.5.1, PD/05 §G.2.1, PD/06 §H.4.)

**Q0-8 · NEW · [reasoning] D-192 measurement conflicts with D-181’s strict bar.** H.7 excludes the mandatory operator audit and sums minutes per anchor. Two simultaneous 20-minute workloads can both appear green for one human who spent 40 minutes. Completed request-to-record pairs can also hide indefinitely pending verification. Record one deduplicated operator-week total, retain anchor breakdowns, include audit minutes, and disclose unfinished waits at cutoff. (Decisions D-181, D-192, PM/06 §11, PD/06 §§H.2, H.7.)

### Q1 · End-to-end workflows

**Q1-1 · NEW · [inspected] Flow story — traced OK.** Analyst captures source and criterion, Planner supplies Feature, MVP gets its decision leg, operator approves story and criterion, consumer claims and resolves, PR passes, consumer merges, Verifier closes on the merge run and current criterion evidence. (PM/02 §§4.2–4.4, 4.14, PM/04 §§6.1, 6.4, PM/05 §§7.3, 8.)

**Q1-2 · NEW · [inspected] Sprint story — traced OK.** Same evidence chain, with estimate, readiness, release-parented sprint, capacity and seal before work, or governed admission later. Membership outcomes and item closure are separately recorded. (PM/02 §4.3, PM/04 §§6.2–6.4.)

**Q1-3 · NEW · [inspected] Sprint Bug — traced OK.** An open-story Bug follows its parent’s branch and merge. An independently scheduled Bug gets its own claim. The fix Task, reproducing case, severity rules, merge run and independently assigned Final Cause have owners. (PM/02 §§4.3–4.5, PM/05 §§7.1–7.4.)

**Q1-4 · NEW · [inspected] Production Bug — gap.** Intake requires a deployed repo release. Analyst/Architect triage and the fix/verification path exist. For conversion, §4.6 requires a *Final Cause* in New, Triaged or Active, while §7.2 assigns that field while Resolved. Add an atomic conversion decision by Verifier/operator or a Resolved conversion row. (PM/02 §4.6, PM/05 §7.2, PD/03 §§E.2.2, E.2.5, E.2.8.)

**Q1-5 · NEW · [inspected] Chore — gap.** The consumer claims the Task, gets a PR pass, merges, then must close its own Task after a trusted merge pass. The PR pass leaves the claim `Verifying`, in which F.2 permits merge but refuses claimed store writes. Give the engine a conditional close or permit exactly that evidence-backed Task transition. (PM/02 §4.4, PM/04 §§6.4.1–6.4.3, PD/04 §§F.2, F.2.4.)

**Q1-6 · RAISED-OPEN · [reasoning] Spike — gap.** Analyst research now has a branchless assignment and a Verifier close. Architect-owned code experiments require a code claim, worktree, push and PR, but the Architect’s access table supplies mirror reads and engine tools without a code workspace or connector. Specify the execution principal or assign code execution to a consumer. (PM/02 §4.7, PM/04 §6.4, PD/03 §E.2.8, PD/04 §§F.2.4, F.2.8.)

**Q1-7 · RAISED-FIXED · [inspected] Change Request — traced OK.** Proposed links and typed changes → content-bound AP-CR → guarded target edits → server verifies every entry and increments Plan Revision. A stale old value requires a new proposal; revocation preserves applied history. (PM/01 §3.18, PM/02 §4.18, PD/04 §F.2.3.)

**Q1-8 · RAISED-OPEN · [inspected] Sprint plan, seal, daily batch, close — gap in away mode.** The normal path has owners, atomic subset validation and one outcome per member. Away mode preauthorizes only named outcomes yet automatically applies later Scrum Master proposals. Specify what happens when the proposed carry, return or split differs from the preauthorization. (PM/04 §§6.2–6.3, PM/05 §9.1, PD/03 §E.2.4.)

**Q1-9 · RAISED-FIXED · [inspected] Candidate, combined run, Go, deploy, partial promotion, rollback — traced OK** under the specific D-189 rule. Versioned manifest → combined pass → bound Go → checked fast-forward/tag → per-repo receipt. Partial promotion preserves the tag and requires a new version/run/Go. Rollback records operator acceptance and changes production visibility. (PM/04 §§6.5–6.7, PD/03 §E.2.9, PD/06 §H.5.)

**Q1-10 · NEW · [inspected] Feedback to a public issue — gap after filing.** Screener redacts, operator approves exact text, server files idempotently. A maintainer can move Filed → Received or Accepted, but the transition table has no Received → Accepted row. Acknowledging before accepting strands a valid report. (PM/02 §4.23, PM/06 §10, PD/01 §C.8.)

**Q1-11 · NEW · [inspected] Repo intake — gap.** `connect`, operator link approval, mirror, test command/platform and Analyst intake have owners. Linking also creates the standing enabler, exposing the contradictory Active validator in Q0-3. Exercise first link on an empty project, including a retry. (PD/01 §C.2.9, PD/04 §F.3, PM/01 §3.4, PM/05 §7.3.)

**Q1-12 · RAISED-OPEN · [inspected] Migration — gap.** Preview, freeze, final copy, fidelity checks, archive and protected connector switch are explicit. The rule for *every* imported non-Closed item requires a new claim, PR and merge. A Proposed Decision, open Issue or active Test Plan cannot follow that path. Requalify evidence and choose the resume point by type and state. (PD/06 §§H.3.1–H.3.2, PM/04 §§6.4.1, 6.5, PM/02 §§4.8–4.9, 4.15.)

**Q1-13 · RAISED-FIXED · [inspected] M2-loss recovery — traced OK as a design.** Restore on M1, authenticate locally, validate common manifest and purge history, reconcile approvals/IDs/lost work, then reopen claims. Gate C measures ≤1 hour lost and ≤4 hours to claims available. (PM/05 §9.2, PD/05 §§G.2.1, G.6, PD/06 §§H.5–H.6.)

**Q1-14 · RAISED-FIXED · [inspected] Purge — traced OK as a design.** Identify unreachable copies, rotate exposed credentials, approve on web, scrub and swap, invalidate queued pushes, rewrite the project branch, retain a content-free tombstone, and bar stale restore copies. Nightly M1 replacement is explicitly delayed. (PM/05 §9.2, PD/05 §G.8, PD/06 §H.5.)

### Q2 · Agile fit for one operator

**Q2-1 · NEW · [researched] Scrum accountabilities and commitments.** The Product Owner orders the Product Backlog toward a Product Goal. Developers plan the Sprint Backlog toward a Sprint Goal and create a usable Increment meeting the Definition of Done. The Scrum Master is accountable for Scrum and team effectiveness. Refinement continuously clarifies and sizes backlog items. [2020 Scrum Guide, Scrum Team and Scrum Artifacts](https://scrumguides.org/scrum-guide.html)

**Q2-2 · NEW · [researched] Scrum events.** The fixed-length Sprint contains Planning, daily developer inspection and adaptation, Review of the outcome with stakeholders, and a Retrospective to improve how the team works. Scope can be renegotiated while protecting the Sprint Goal. Review is a working session; usable increments may ship earlier. [2020 Scrum Guide, Scrum Events](https://scrumguides.org/scrum-guide.html)

**Q2-3 · RAISED-OPEN · [reasoning] Sprint fit.** Ranked backlog, Analyst refinement, Planner capacity, sealed Sprint Goal, evidence-based completion and SM/Curator retrospective mirror useful practices. The operator retains product authority; AI developers have less autonomy, a seal freezes more scope, and a report alone cannot establish user value. Those departures suit one operator if the close screen shows the running outcome and allows backlog adaptation. Reuse an Epic objective as the current Product Goal and ask one outcome question at close, **estimated 1–2 operator min/week combined**. (PM/00 §2.2, PM/01 §§3.2–3.4, PM/04 §§6.1–6.3, PD/03 §E.2.)

**Q2-4 · RAISED-OPEN · [researched] Kanban.** Teams define start/finish, explicit flow policies and WIP controls. Capacity signals when to replenish from ready work. They use WIP, throughput, unfinished-item age and cycle time; an SLE forecasts a duration with a probability, normally from historical cycle times. Replenishment can be continuous. [Kanban Guide, Definition of Workflow and Flow Metrics](https://kanbanguides.org/the-kanban-guide/)

**Q2-5 · RAISED-OPEN · [reasoning] Flow fit.** Ranked ready work, atomic claims, advisory column limits, throughput and cycle time fit. Freeing a session at PR pass can feed an already saturated Verifier. Show unfinished-item age, queue WIP and a historical percentile SLE; have `whats_next` recommend clearing that queue before pulling more work. **Estimated 0 routine operator min/week**, up to **1 minute** to inspect exceptions in the existing report. Keep the D-181 median as a separate acceptance measure. (PM/04 §§6.1, 6.4.1, PM/06 §11, PD/04 §F.2.2, PD/06 §H.7.)

**Q2-6 · NEW · [researched] Azure DevOps Agile.** Epic and Feature backlogs roll up User Stories; Tasks detail work, Bugs track defects, and Issues track impediments. Typical story states are New, Active, Resolved and Closed. Iteration Paths select sprint work, boards show its state, and sprint capacity accounts for each member’s available time and days off. [Azure Boards Agile process](https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/agile-process?view=azure-devops) · [Sprint capacity](https://learn.microsoft.com/en-us/azure/devops/boards/sprints/set-capacity?view=azure-devops)

**Q2-7 · RAISED-FIXED · [reasoning] Azure fit.** The hierarchy, board levels, iterations and capacity translate well. Separate Approved, independent Closed, criterion revisions and Production Bugs answer real AI-fleet questions: who authorized the work, what passed, and where it shipped. One implicit team is appropriate. Keep specialized records available through the ordinary story view; expose throughput alongside estimated verified hours. **Estimated 0 extra operator min/week** for automatic presentation. (PM/01 §§3.2–3.6, PM/04 §§6.1–6.2, PM/06 §11.)

### Q3 · Agents and consumer rules

**Q3-1 · RAISED-OPEN · [reasoning] Main agent — clear; retain.** One conversational owner earns its cost. Engine checks and operator-bound approvals limit its authority. Its approval-free power to apply Planner restructuring can still amplify misleading item text into many rank or parent changes. Preview affected items and support a compensating reversal. (PM/00 §2.2, PD/03 §§E.1, E.2.1, PD/04 §F.2.8.)

**Q3-2 · NEW · [inspected] Analyst — clear remit; inconsistent rights.** Intake, clarification and criteria earn a distinct on-demand role. Source text is untrusted; operator approval and Verifier evidence check its interpretation. E.2.2 both permits closing a Production Bug as duplicate/cannot reproduce and says the Analyst never closes items. Encode these exact dispositions and restrict verified closure separately. (PM/02 §§4.6, 4.14, PD/03 §E.2.2.)

**Q3-3 · NEW · [reasoning] Architect — clear design authority; incomplete execution rights.** Retain on demand for ADRs, risk and technical uncertainty. Operator approves its decisions and Verifier checks findings. Do not give it broad git access to repair the Spike gap. Also reconcile MA’s Decision-create row with E.2.1’s assignment to Architect. (PM/02 §§4.7, 4.15, PD/03 §§E.2.1, E.2.8, Q1-6.)

**Q3-4 · RAISED-OPEN · [reasoning] Planner — clear; retain.** Independent estimates prevent consumers grading their own effort. Planner proposes scope; main applies restructuring; operator seals. Defaults before three actuals are weak forecasts. Show the sample count and keep routine capacity arithmetic deterministic. Its handoff to SM is justified when a split or carry affects sprint capacity. (PM/04 §§6.2–6.3, PM/06 §11, PD/03 §§E.2.3–4.)

**Q3-5 · RAISED-OPEN · [reasoning] Scrum Master — clear; use selectively.** Reports, aging and reminders earn automation. Model calls earn their cost when an impediment or carry needs judgment. SM cannot set priority or verdicts, but its proposed outcomes can take effect unattended. Have the engine match them against the approved away plan before applying them. (PM/04 §§6.2.1, 6.3, PD/03 §§E.1, E.2.4.)

**Q3-6 · RAISED-FIXED · [reasoning] Release Manager — clear; retain at release time.** Bilingual notes, candidate coordination and per-repo recovery warrant one owner. Planner proposes scope, consumer writes release commits, Verifier checks evidence and operator gives Go. Preserve observed versus operator-attested provenance in the final report so a mistaken receipt can be challenged. (PM/04 §§6.5–6.6, PD/03 §E.2.9, PD/04 §F.2.8.)

**Q3-7 · RAISED-OPEN · [reasoning] Verifier — clear; retain independently.** It cannot claim code, but can author a Test Case, judge the criterion and opt the case out of regression. A mistaken interpretation can survive a rerun of the same test. Keep the independent audit, surface opt-outs, and exercise retraction after Closed. On budget exhaustion, preserve the model floor, visible queue and separately authorized operator path. (PM/05 §§7.3–7.4, PD/03 §§E.2.5, E.5, PD/06 §H.7.)

**Q3-8 · NEW · [reasoning] Curator — clear; share scheduling with SM, retain separate rights.** Its output is a draft Lesson or Prompt. Operator approval before promotion limits persistent bad advice. An empty retrospective need not trigger a paid call. Invoke it when there is a candidate lesson with cited evidence. (PM/02 §§4.20, 4.24, PD/03 §§E.1, E.2.4, E.2.6.)

**Q3-9 · RAISED-FIXED · [reasoning] Screener — clear; retain separately.** It reads hostile text, can propose/redact and cannot file. Mechanical scans and operator approval of exact public text provide independent checks. On budget stop or uncertainty, keep the bundle pending. Merging filing rights into this role would defeat the safeguard. (PM/06 §10, PD/03 §§E.1, E.2.7, PD/04 §§F.2.7–8, F.9.)

**Q3-10 · RAISED-OPEN · [reasoning] Consumers — clear boundary with a residual gap.** One leased item, branch and worktree; exact-head PR pass; merge-only `Verifying` state; no trusted verdict or approval via MCP. Pinned host tests and “enforcement unknown” are appropriate. Hooks can miss local actions. Demonstrate that bypassed merges block Go and that a stalled merge-only claim has a recoverable owner, including after token revocation. (PM/04 §§6.4, 6.7, PD/01 §C.2.9, PD/03 §E.3, PD/06 §§H.4–H.5.)

### Q4 · Pros, cons and the three highest-value changes

**Q4-1 · RAISED-OPEN · [reasoning] Workflows.** A passing story can be traced to a person, criterion revision and merge commit. The maintenance cost is keeping type rules, transition rows, access tables and hook contracts in agreement. The chore path demonstrates how one stale sentence can block an entire repo. (PM/01 §3.4, PM/02 §§4.3–4.4, PD/04 §F.2.)

**Q4-2 · RAISED-OPEN · [reasoning] Agile fit.** Flow lets routine work proceed without sprint administration; Sprint adds a goal, capacity and an accountable scope decision. Both can optimize starting work while the fleet waits for the same Verifier. Operator time and unfinished-item age reveal that failure sooner than verified hours. (PM/04 §§6.1–6.4, PM/06 §11, PD/06 §H.7.)

**Q4-3 · RAISED-OPEN · [reasoning] Agents.** Separate principals make evidence, approval and public disclosure auditable. Nine always-active reasoning loops would compete for one budget and create extra handoffs. Retain the rights boundaries and measure invocations, queue age and cost per closed story before making any specialist routine. (PD/03 §§E.1–E.5, PD/05 §G.9, PD/06 §H.7.)

**Q4-4 · RAISED-OPEN · [reasoning] Overall.** A real pilot, two release anchors and an M1 restore drill give the operator credible stop decisions. The design loses that advantage if mandatory labor disappears from the bar or if a one-story pilot must first deliver much of SP1–SP6. (PD/06 §§H.2, H.5–H.7, decisions D-181, D-190–191.)

**Q4-5 · NEW · [reasoning] Priority 1 — fix the acceptance arithmetic at Gate A.** Count all mandatory human minutes once on a common calendar, tag by anchor and activity, and include open verification requests in the cutoff report. Agree how a week with incomplete evidence is judged before the first measurement. (PD/06 §H.7, PM/06 §11.)

**Q4-6 · NEW · [reasoning] Priority 2 — give Gate B a small executable contract.** Use one real story through the hook, PR head, merge commit and independent Closed; run negative cases for an inspection offered as a PR pass and a wrong verdict writer. Design the remaining H.5 cases now and assign their live proof to named milestones. (PM/05 §§7.3, 9.1, PD/06 §§H.2, H.5–H.6.)

**Q4-7 · RAISED-OPEN · [reasoning] Priority 3 — make verification capacity govern replenishment.** Have the picker surface aged verification work, preserve the Verifier reserve, and trigger specialist models only when a decision needs them. Compare queue age, median wait and operator interruptions on both anchors. **Estimated 0–1 operator min/week**, shared with Q2-5. (PM/04 §6.4, PM/06 §11, PD/03 §E.5, PD/06 §H.7.)

### QUESTIONS

**1 · [reasoning]** Will Gate A count mandatory release-audit time and apply the 30-minute limit to the operator’s combined week across overlapping anchors, while preserving each anchor’s breakdown? The current H.7 calculation can reverse the acceptance outcome. (D-181, PD/06 §H.7.)

**2 · [reasoning]** May step 5 specify all cross-project cases and prove only the pilot dependencies live before Gate B, leaving each remaining live test at its owning milestone? This fixes what planning approval authorizes people to build. (D-100, D-190, PD/06 §§H.2, H.5–H.6.)

[inspected] **What I did not read:** the two barred private predecessor files, the full predecessor and research collections, or every raw scenario worksheet. I inspected specifications and public practice guides; I did not inspect live field stores, host binaries, or executed spike, pilot or restore results.

FLEET-DONE m2-tamheedlight-202612031501-k0q4 ok


## Final round 3 (2026-12-03, 16:51): every aspect, gaps, enhancements, pros and cons

The operator asked for a final devil's-advocate review "in every possiple aspect". Same brief as OpenCode round 3. Verbatim reply, absolute paths made relative. NOT VERIFIED.

[inspected] Read-only review. I read files and public references only, changed nothing, ran no state-changing commands, started no agents, and answer only in this pane.

**A0-1 · [reasoning] NEW — Approve planning with conditions.** Gate A should settle how incomplete verification waits and small audit populations affect acceptance. Step 1 should preserve independently written expected outcomes alongside the generated rules. Before approving the retained skeleton, require a timed rehearsal of the release audit. The strongest reason to proceed is the predecessor’s demonstrated failure of prompt-only discipline. The strongest reason to stop later is evidence that operating the cure takes more than 30 minutes a week. (D-181, D-194–196, D-204–205; PD/06 §§H.5–H.7; `tamheed-analysis/04-field-issues-quality.md` summary.)

[inspected] **References:** PM means `design/01-process-model`; PD means `design/06-product-design`. File numbers and section numbers follow. RAISED-FIXED means the **design** now addresses the earlier finding. Runtime proof is identified separately.

### A · Verdict by aspect

**A1-1 · [reasoning] RAISED-OPEN — UNPROVEN · Problem fit and scope.** Seven discipline skills failed to fire in a crowded host, and two consumers accumulated 23 upgrade briefs. An authoritative server, thin connectors and independently verified closure address observed costs. Evidence for the return on 24 types, nine agents and two modes is weaker. If starting smaller, I would build claim → checked PR → trusted merge run → Closed, one inbox and one migration path. The retained skeleton gives you that comparison. Record which later capabilities actually save operator time at the two field anchors. (`tamheed-analysis/04-field-issues-quality.md` summary; `design/05-week-trace.md` §6.4; PD/06 §§H.2, H.7.)

**A2-1 · [reasoning] RAISED-OPEN — UNPROVEN · Architecture.** Engine, MCP, A2A ingress and web share the server; ADK runs in a **separate supervised process**. That is a sensible split for one machine. The shared failure is disk and I/O contention among runs, exports, backups and hook checks. At M1, measure hook response tails and approval availability during all four, then kill and restart the worker. Exercise standalone too: it still depends on the test daemon and launcher for trusted closure. (PD/01 §§C.2.1–3, C.2.8, C.3; PD/05 §§G.3–G.4.)

**A3-1 · [reasoning] RAISED-OPEN — UNPROVEN · ADK, providers and routing.** S1/S2 test durable pause and sessions; S7 tests A2A. None establishes that two models labelled L3 produce equally dependable tool calls or verdicts. Run the same fixed cases through each eligible Verifier model, including outage fallback, malformed structured output and local-only routing. A replacement passes the floor by demonstrated behavior. (PD/03 §E.5.1; PD/06 §H.4; `research/agent-framework.md`, “Finalist 2: Google ADK”.)

**A3-2 · [researched] NEW —** ADK documents multiple model integrations. That establishes an integration route; the project’s own acceptance corpus must establish interchangeability for its work. [Google ADK model integrations](https://adk.dev/agents/models/)

**A4-1 · [reasoning] NEW — UNPROVEN · Store, extensions, access and export.** One writer per project, role-limited connections, versioned templates and deterministic JSONL fit the fleet. The gap is an operation touching the catalog **and** a project, such as linking a repo and creating its standing Chore enabler. S11 proves SQLite features, not recovery of that operation. Interrupt it after each durable write and retry. Require one visible repo link, one enabler, correct access and a repeatable export. (PD/01 §§C.2.2–3, C.2.9; PD/04 §F.7; PD/05 §G.1; PD/06 §H.4 S11.)

**A4-2 · [researched] NEW —** SQLite documents that WAL transactions involving multiple attached databases are atomic per database, not across the set. Tamheed also prohibits `ATTACH`. Cross-store completion therefore needs an explicit application contract. [SQLite WAL, overview](https://sqlite.org/wal.html)

**A5-1 · [reasoning] RAISED-FIXED — WILL WORK · Work items and relations.** Epic → Feature → Story → Task is usable; first-class Criteria, Waivers and Production Bugs earn their complexity by answering what passed, who accepted an exception and where a defect shipped. D-204 addresses conflicting hand-maintained rights. Its remaining risk is agreement on a wrong rule. Keep hand-authored examples of permitted and forbidden graphs, including a criterion superseded during verification and a change affecting multiple targets. (PM/01 §§3.3–3.5, 3.14, 3.18–19; PM/03 §5; PD/06 §H.6 step 1.)

**A6-1 · [reasoning] NEW — WON’T WORK · Proof of production deployment from a registry alone.** The claim-to-close and immutable-release paths are coherent. The specific “observed” receipt rule also permits reading a digest from the registry. A registry can contain candidate B while production still runs A after a failed rollout. Require target/environment evidence tying B to a successful deployment, or retain the explicit operator attestation. Test that publishing B alone cannot mark B observed in production. (PM/04 §§6.5–6.5.1; PD/01 §C.2.8; PD/03 §E.2.9.)

**A7-1 · [reasoning] RAISED-FIXED — WILL WORK · Agile fit.** The operator owns the Product Goal; the Sprint Goal, generated Definition of Done, ordered backlog and capacity make Sprint understandable. Flow has aging and replenishment advice without a compulsory ceremony. The weakness is timing: advice begins when the **oldest** wait already exceeds the target, and independent sessions can continue claiming. Show estimated queue drain time in the existing picker. Keep it advisory under D-202 and measure whether the advice changes pulls. (PM/04 §§6.1–6.4.1; PM/06 §11; D-201–203.)

**A7-2 · [researched] RAISED-FIXED —** Scrum associates the three commitments with the Product Backlog, Sprint Backlog and Increment. Kanban uses WIP control, age, throughput, cycle time and a probabilistic service expectation. Azure Boards supplies a work-item hierarchy and planning tools. Tamheed can borrow all three without asking one human to simulate team meetings. [2020 Scrum Guide](https://scrumguides.org/scrum-guide.html) · [Kanban Guide](https://kanbanguides.org/the-kanban-guide/) · [Azure Boards Agile process](https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/agile-process?view=azure-devops)

**A8-1 · [reasoning] RAISED-FIXED — UNPROVEN · Nine agents.** Main coordinates; Analyst extracts; Architect handles technical decisions; Planner orders and estimates; Scrum Master manages flow; Release Manager assembles releases; Verifier judges evidence; Curator drafts lessons; Screener isolates hostile text. On-demand calls, separate rights and a Verifier reserve address earlier objections. A one-story pilot gives no cost or quality evidence for a specialist it never invokes. Report “unexercised” for those roles and revisit their cost after their first actual release, retrospective or feedback case. (PD/03 §§E.1–E.5; PD/06 §§H.2, H.7; D-197, D-200.)

**A9-1 · [reasoning] RAISED-OPEN — UNPROVEN · Consumer integration.** Host plugin, 3–5-line pointer, direct MCP tools and an A2A bridge keep routine enforcement independent of skill activation. The weak point is the **installed combination** of host, plugin, ECC, Superpowers and configuration. Run S3/S4/S7/S8 plus one field case with the operator’s actual plugin set, including an update mid-session. Verify that a failed capture falls back to web and a missing hook reports unknown. Keep Codex and Cursor outside v1 readiness claims. (PD/01 §C.2.9; PD/04 §§F.2–F.4, F.11; PD/06 §§H.2, H.4; `research/protocols-and-hosts.md` §§3–6.)

**A10-1 · [reasoning] RAISED-FIXED — UNPROVEN · Parallel branches and claims.** Exclusive claims, same-branch takeover, merge-only `Verifying` and the stalled-claim exit test are a credible concurrency design. Two individually passing PRs can still conflict behaviorally after sequential merges. At M1/M3, have both pass at their heads, merge both, fail the second merge run, and restart its original session while it owns another item. Require one repair owner, correct evidence and no double-active claim. (PM/04 §§6.4.1–6.4.3; PD/01 §C.6; PD/06 §§H.4 S6, H.5.)

**A11-1 · [reasoning] RAISED-FIXED — UNPROVEN · Approvals and away mode.** Content-bound answers, atomic subset rechecks, web-only operations and D-198’s bounded away outcomes address the main failure paths. A shared OS identity remains an explicitly accepted chat trust limit. S4 should prove the *displayed* question and authenticated answer match under the real plugin configuration. Also replay an answer after content changes, and a proposed away Split after the plan expires. Both must leave actionable history without applying the stale authority. (PM/04 §6.2.1; PM/05 §9.1; PD/01 §C.7; PD/05 §G.3; PD/06 §H.4 S4.)

**A12-1 · [reasoning] RAISED-OPEN — UNPROVEN · Security boundary.** Project-scoped tokens, authenticated worker calls, web sign-in, tailnet access and restricted runner credentials are worthwhile. The second daemon shares underlying infrastructure; D-177 limits trust to the operator’s repos and dependencies. Run S9 on the intended Apple Silicon setup, and the Windows identity test on Windows. Pair that with two projects using identical item IDs and different cloud-routing policies. Drive a repo-derived summary through delegation and fallback; verify tenant and local-only restrictions follow it. (PD/01 §§C.2.5–C.2.9; PD/03 §E.5.1; PD/05 §§G.1–G.3; PD/06 §§H.4–H.5.)

**A13-1 · [reasoning] RAISED-OPEN — UNPROVEN · Verification and the product’s own suite.** Rule T, exact commits, pinned adapters, raw reports, rejected missing cases, mutation checks and integration tests give strong evidence of execution. A valid report can still come from a test whose assertion no longer distinguishes good behavior from bad. Add a fixture that passes every parser and fails a separately authored behavioral expectation. In the release audit, rerun a defect-revealing input against the candidate. Coverage percentage and a second run of the same assertion cannot settle that question. (PM/05 §§7.3–7.4; PD/04 §§F.5–F.5.1; PD/05 §§G.3–G.4; PD/06 §H.7.)

**A14-1 · [reasoning] NEW — UNPROVEN · Monitoring, reports and bilingual UI.** Scoped traces, a telemetry allowlist, population-aware metrics and “unknown since last contact” are good foundations. A health screen on the failed server cannot report its own outage. Use the existing M1 to observe one end-to-end heartbeat and distinguish “server unavailable” from “no work.” At M4 verify one actionable notice, no notification storm, and identical next actions on the Arabic mobile and English desktop views. (PD/01 §§C.2.10–13; PD/04 §F.8; PD/05 §§G.4–G.6; PD/06 §H.2 M4.)

**A15-1 · [reasoning] NEW — UNPROVEN · Documentation and diagrams.** English lint, matching Arabic structure and release-bound guides establish deliverables. They do not establish that the translated recovery or approval instructions work. Execute the Arabic guide on a clean restore target and the English guide on a clean consumer. Include mixed-direction branch names, commands and digests. Generate shared state diagrams from D-204 and have a reader perform the task using the published guide alone. (PD/05 §§G.4, G.10; PD/06 §§H.1, H.6; D-19, D-204.)

**A16-1 · [reasoning] NEW — UNPROVEN · Distribution.** Git flow, a local Docker pipeline and native runners suit a private fleet. An accepted candidate crosses GHCR, Homebrew, Chocolatey, Linux installation and connector channels; one semver does not prove that each channel installed the accepted artifact. At S10/M6, fresh-install from the real channels, verify installed digests against the release manifest, and interrupt publication halfway. Reconcile already-published artifacts without reusing a version for changed bytes. (PD/01 §C.2.14; PD/04 §§F.10–F.11; PD/06 §§H.2, H.4 S10.)

**A17-1 · [reasoning] NEW — UNPROVEN · Upgrade and compatibility.** Copy-and-swap migration protects a store. It does not by itself protect an approval, job or claim issued under the previous process definition. Rehearse an upgrade with all three outstanding and an older connector still online. Record the process-definition version on the decision; resume under compatible semantics or invalidate with a visible reason. Verify the downgrade refusal and fix-forward path on the same fixture. (PM/05 §9.1; PD/04 §F.11; PD/05 §G.7; D-204.)

**A18-1 · [reasoning] NEW — UNPROVEN · Recovery, backup and purge.** Hourly catalog copies, project snapshots, a common manifest, immediate M1 purge and Gate C improve recovery. The critical counterexample is an M2 that appears lost, is replaced, then returns with valid local state and an old snapshot writer. At Gate C, reconnect it after M1 grants the first claim. Prove only M1 can authorize work or publish snapshots, a purged value stays gone, and a recovery code consumed since the restored backup cannot become usable again. Time the drill through an actual new claim. (PM/05 §9.2; PD/05 §§G.2.1, G.6, G.8; PD/06 §§H.5–H.6.)

**A19-1 · [reasoning] RAISED-OPEN — WON’T WORK · Migration of an ordinary in-flight Task as written.** D-203 fixes the archive/switch order. Its code-item list still requires every imported Task to obtain a new claim, PR, merge and current criterion evidence before Closed. Ordinary Tasks use the parent claim and normally close before the parent resolves for merge; only chore Tasks take their own claim. Applied literally, the imported parent and child wait on each other. Restore the ordinary Task under its parent claim and normal rule T. Prove it with a real-store preview and a failed switch followed by a second import. (PM/02 §§4.3–4.4; PM/04 §§6.4–6.5; PD/06 §§H.3.1–H.3.2.)

**A20-1 · [reasoning] RAISED-OPEN — UNPROVEN · Cost and budgets.** Atomic reservations and a protected Verifier slice prevent parallel callers from spending the same balance. They cannot establish the charge for a provider request whose response was lost. Test a timeout after provider acceptance, worker restart and month rollover. Keep the charge visibly uncertain, avoid a blind retry, and reconcile or conservatively settle it under a documented rule. Measure time blocked as well as dollars; a cheap queue can still fail D-181. (PD/03 §§E.1, E.5.2; PD/05 §G.9; PD/06 §§H.5, H.7.)

**A21-1 · [reasoning] RAISED-FIXED — WILL WORK · Execution sequence, with one clarification.** Gate A first, one rule source, six detailed designs, named spikes, separately approved retained skeleton, Gate B, remaining plans, then Gate C at M1 exit is a defensible sequence. Step 5 still says “prove live” before step 6a approves skeleton construction. Identify which evidence can come from disposable spike code; collect the integrated proof on the approved skeleton before judging Gate B. This preserves both D-196 and the value of an early stop. (PD/06 §§H.1–H.6; D-196, D-204.)

**A22-1 · [reasoning] NEW — UNPROVEN · Acceptance can still give opposite answers from the same data.** D-194 correctly counts the audit and both anchors in one operator-week. H.7 reports open waits without saying how they affect the median. Four requests complete in 10 minutes and six remain open at two hours: the completed median passes while a majority has already breached one hour. Score all requests entering a fixed cohort; where evidence cannot decide the median, record “insufficient evidence.” Define the audit sample when a release closes fewer than five stories, including a bug-only release. Rehearse both examples before Gate A settles H.7. (PM/06 §11; PD/06 §§H.2, H.7; D-181, D-194–195, D-205.)

### B1 · Overall pros and cons

**B1-1 · [reasoning] RAISED-FIXED — Strongest advantage.** The system can answer four different questions with four different records: what the consumer claimed, what actually ran, who judged the evidence, and which candidate the operator authorized. That is a material improvement over prompt discipline and gives the operator a useful explanation when closure is refused. (PM/05 §§7.3, 9–9.1; PD/04 §§F.2, F.5; PD/06 §H.5.)

**B1-2 · [reasoning] RAISED-OPEN — Largest operating cost.** The operator is the final authority for process changes, exceptions, releases, audits and recovery. Combining requests reduces interruptions; deciding whether five stories and every passed release check deserve trust still takes attention. The old two-week trace already estimated 8 batched answers in Flow or 12 in Sprint and 20–30 trusted runs, before the present audit protocol. (`design/05-week-trace.md` §6.4; PD/06 §H.7.)

**B1-3 · [reasoning] NEW — Largest maintenance cost.** D-204 reduces contradictions within generated tables. Independent product contracts still govern time, evidence, external side effects and recovery. Generated agreement does not catch a source rule that deadlocks an imported Task or a registry observation that overstates deployment. Cross-boundary examples deserve the same maintenance priority as the schema. (PD/06 §§H.5–H.6; PM/04 §§6.5–6.5.1.)

### B2 · Top ten enhancements, ranked by value against cost

| Rank | Finding | Enhancement and payoff |
|---|---|---|
| B2-1 | [reasoning] NEW · Low cost | Fix the H.7 cohort, open-wait and small-release rules with worked examples. This removes three ways to dispute the final result after spending months building it. (PD/06 §H.7.) |
| B2-2 | [reasoning] RAISED-OPEN · Low cost | Time one representative release audit before skeleton approval. Separate human attention from machine wait; use the measured minutes to calculate the weekly time left for ordinary work. (PD/06 §§H.6–H.7.) |
| B2-3 | [reasoning] RAISED-OPEN · Low cost | Keep independently authored positive and negative examples outside the D-204 generator. A deliberately wrong rule must break a test even when every generated table agrees. (PD/05 §G.4; PD/06 §H.6 step 1.) |
| B2-4 | [reasoning] RAISED-OPEN · Low cost | Add the ordinary imported Task and parent as the smallest SP5 fixture. Prove claim, Task close, parent merge and verified close without force. (PM/02 §§4.3–4.4; PD/06 §H.3.) |
| B2-5 | [reasoning] NEW · Low cost | Name separate evidence for artifact publication and production deployment. Reject “observed deployed” while the target still serves the old digest. (PM/04 §6.5.1; PD/01 §C.2.8.) |
| B2-6 | [reasoning] RAISED-OPEN · Moderate cost | Seed a wrong behavior that still emits valid passing JUnit. Prove the independent behavioral check catches it and verify the disputed-verdict path. (PM/05 §7.3; PD/04 §F.5.1; PD/06 §H.7.) |
| B2-7 | [reasoning] NEW · Moderate cost | Extend Gate C with the returning former server and consumed recovery code. This tests exclusive authority and revocation through actual failover. (PD/05 §§G.2.1, G.6; PD/06 §H.6.) |
| B2-8 | [reasoning] NEW · Low cost | Add per-project operation IDs and interruption cases for writes spanning catalog and project stores. Start with repo link and repeat after restore. (PD/01 §§C.2.2, C.2.9; PD/06 §H.5.) |
| B2-9 | [reasoning] RAISED-OPEN · Moderate cost | Run a pinned host/provider matrix on the actual fleet configuration. Preserve each denial, web fallback, verdict disagreement and provider timeout as a reusable compatibility fixture. (PD/03 §E.5; PD/06 §H.4.) |
| B2-10 | [reasoning] NEW · Moderate cost | Exercise one mixed-version upgrade and interrupted multi-channel publish. Verify outstanding approvals and the digests actually installed on all three operating systems. (PD/04 §§F.10–F.11; PD/05 §G.7.) |

### B3 · Cut or defer from v1

**B3-1 · [reasoning] RAISED-FIXED — Keep the connector boundary narrow.** Ship the two committed hosts and the hooks, pointer and tools they need. Defer Codex/Cursor packaging, more host-specific skills and additional framework adapters until a field consumer needs one. Test ECC/Superpowers coexistence in v1. (PD/01 §C.2.9; PD/06 §H.2.)

**B3-2 · [reasoning] RAISED-OPEN — Cut routine model calls and operator-facing ceremony.** Keep all nine approved roles and all approved types. Generate routine reports, capacity arithmetic and empty retrospective outcomes deterministically. Keep optional advisories and specialized forms out of routine claim-to-close work. Record zero invocations where appropriate. (PM/05 §8; PD/03 §§E.1–E.5; D-197.)

**B3-3 · [reasoning] NEW — Defer breadth of certification.** Support configurable providers, exportable telemetry and extensible result adapters. Initially certify the model routes, dashboards and adapters used by the two anchors; publish that tested set. Keep the committed OS channels, bilingual guides, migration, isolation and restore drill in scope. (PD/03 §E.5.1; PD/04 §§F.5.1, F.10; PD/05 §§G.4–G.6; PD/06 §§H.2, H.7.)

### B4 · Single most likely failure

**B4-1 · [reasoning] RAISED-OPEN — A green pilot buys confidence in the wrong unit of work.** One routine story can fit its per-story estimate while a release week containing audit, approvals, one outage and two anchors exceeds 30 minutes. D-205 permits a reviewed pilot overrun and resets its estimate; it leaves the weekly field threshold intact. Keep the original estimate, the measured pilot and the release-week audit rehearsal visible as three separate observations. (D-181, D-194–195, D-205; PD/06 §§H.2, H.7.)

### B5 · Probability of meeting the strict bar

**B5-1 · [reasoning] NEW — My estimate is about 35%, conditional on reaching the first complete two-anchor field window.** This is a judgment, not a measured success rate. Batching, Flow mode, trusted-run reuse and on-demand specialists make a pass plausible. The largest downward factor is a weekly human-time ceiling shared across both anchors, including independent audits. The next is a single wrong gate rejecting the release. I have less reason to doubt a typical one-hour verification wait than the 30-minute human budget. A timed representative audit and a concurrent verification run would change this estimate more than another document review. (`design/05-week-trace.md` §6.4; PD/06 §§H.2, H.7.)

### B6 · Questions for the operator

**B6-1 · [reasoning] NEW — At Gate A, should an unresolved cohort be allowed to pass when its completed-request median is under one hour?** I recommend declaring failure when a majority has already exceeded the limit, and withholding acceptance where pending outcomes could still change the answer. This determines what the product computes and when v1 may be accepted. (D-181, D-194; PD/06 §H.7.)

**B6-2 · [reasoning] NEW — For a release with fewer than five Closed stories, may the audit inspect every eligible story and report the actual population, including zero for a bug-only release?** I recommend yes, with every passed release check still audited and no substitution of unrelated stories. Otherwise a valid small release cannot satisfy the stated minimum. (PM/04 §6.5; PD/06 §H.7.)

[inspected] **What I did not read:** the two prohibited private predecessor files, every line of every historical worksheet or research volume, live field stores, host binaries, and executed spike, audit, pilot or restore results.

FLEET-DONE m2-tamheedlight-202612031651-eog9 ok
