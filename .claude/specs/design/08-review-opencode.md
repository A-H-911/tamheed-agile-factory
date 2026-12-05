# OpenCode devil's-advocate review, round 1

Status: RAW REVIEW, NOT VERIFIED. Each claim must be checked against the specs before it changes a decision.
Reviewer: the OpenCode agent `opencode-tamheedagile` (OpenCode 2.4.3, Plan mode, model "Ergo 1.0" through OpenRouter),
read-only contract, 2026-12-03. Brief: the operator's devil's-advocate instruction, items 1 to 4 only. Independence:
the reviewer formed its findings first, then read `07-review-codex.md` and `04-review-adversarial.md` and tagged each
finding NEW, RAISED-FIXED or RAISED-OPEN. The reviewer did not read `tamheed-analysis/05` or `10`.
Integrity: a checksum comparison of all `.claude/` files before and after the review showed no change.
The text below is copied from the reviewer's screen. Line wraps are kept.

## Reply

READ-ONLY REVIEW: I used only read, grep and glob; ran no commands; changed nothing; started no agents or tasks; shared nothing; avoided both private files; and answer only in this pane.
Verdict
1. [reasoning] Hold approval of the product design and the six detailed designs. The architecture is credible, but several false-green and dead-end paths remain.
2. [inspected] D-150 confirms the process while leaving Appendix C unaccepted. Product-design K calls also remain proposals, so “no open items” is misleading.
3. [inspected] D-180 to D-183 appear in both design trees. Their presence is not proof: the D-183 Change Request fix still lacks a machine-checkable change set.
4. [reasoning] The largest gaps are the test-evidence chain, non-consumer claims, detective-only git enforcement, and late validation of workload, packaging and recovery.
5. [inspected] Earlier reviews produced many real fixes. I tag the remaining findings NEW or RAISED-OPEN and verified fixes RAISED-FIXED.
Weaknesses summary
- [inspected] Decision-to-section traceability is strong, but D-183 found four gate defects after the sweep claimed “0 open”; identifier coverage is not semantic coverage.
- [inspected] The model carries 24 types, 15 link families, nine agents and many provisional mechanics for one operator; routine chores and server-side agent work remain harder than the happy path.
- [inspected] Trace 2 covers one repo and four stories. It does not measure real operator minutes, multi-repo failure, Windows, migration debt, away mode or the unattended loop.
- [reasoning] Several statements overclaim: “tested bytes deploy”, “the server refuses” git operations, and “a trusted run” proving delivery.
Assumptions
- [inspected] Confirmed: per-project SQLite, a deterministic engine, a supervised agent worker and separate runners form a coherent failure-boundary architecture.
- [inspected] RAISED-FIXED: chat-question binding, per-case runner fields, editorial criteria, empty-population rules, candidate manifests, partial promotion and restore-id reservation are now written.
- [researched] Confirmed with limits: supplied host research supports Claude Code fail-closed hooks only on supported versions and configurations; OpenCode blocking and answer capture still need their spikes.
- [reasoning] Rejected: a trusted run proves only that configured checks ran. It does not prove test quality, criterion coverage, build provenance or deployed bytes.
- [reasoning] Rejected: the server cannot refuse pushes, merges or tags through a read-only mirror. Hooks are bypassable guard rails; forge-side prevention is absent.
- [reasoning] Rejected: the coverage matrix does not establish correctness. D-183 and the counterexamples below disprove that inference.
- [inspected] Unresolved: ADK pause/resume, ADK sessions, A2A conformance, dual MCP revisions, host capture, sandbox isolation and bundled Python have no recorded runtime results.
- [inspected] Unresolved: operator authentication, test-result ingestion, trusted building, Flow release scope and non-consumer claims lack contracts.
Risks — Blockers
- [reasoning][NEW] B1, test results are not ingestible as specified. 06/04-interfaces.md F.5 defines per-case reports, but no repository artifact, parser or adapter maps a declared test command to Automation Refs. Mitigation: a versioned
result manifest, framework adapters, and known-good/known-bad fixtures.
- [reasoning][RAISED-OPEN] B2, criteria can pass without criterion-level evidence. 01/05 §8 G-TRACE requires a Ready criterion and decision leg, not a test or inspection of that criterion; rule T covers Tasks and Bugs only. Mitigation: require
current evidence for every live criterion and audit Verifier Met verdicts.
- [reasoning][NEW] B3, non-consumer claims cannot execute. 01/04 §6.4.1 permits claims only on story, Spike, Bug and Production Bug with branch/worktree, while 06/03 E.2.2/E.2.6 grants Issue, research-Spike and Lesson claims without a server
heartbeat or workspace. Mitigation: define non-code assignment/server claims or remove those rights.
- [reasoning][RAISED-OPEN] B4, D-183 does not make Change Request merging verifiable. 01/01 §3.18 and 01/02 §4.18 say “approved changes” but store no typed old/new field or link operations, so an unrelated edit can still look related.
Mitigation: approve and atomically apply or validate a structured change set.
- [reasoning][RAISED-OPEN] B5, bypassed merges can reach a release without a defined block. 01/04 §6.7 detects unverified merges, but rel-untracked covers commits with no item and rel-scope-verified covers only scope items. Mitigation: forge
branch/tag protection with server status, or a blocking check for every unverified commit in the release ref.
Risks — Major
- [reasoning][RAISED-OPEN] M1, the manual verification path is incomplete. 01/02 §4.3 lets only VE record the PR check required by the merge hook, although D-133 tells the operator to verify when the Verifier is unavailable. Mitigation: let OP
write pr_check_record; test the budget-stop path.
- [reasoning][NEW] M2, one active claim per session serializes verification. 01/04 §6.4.1 returns a passed claim to Active and keeps it until Closed, so the consumer cannot claim the next item while post-merge verification runs. Mitigation: a
non-editing “verifying” state that frees the session.
- [reasoning][RAISED-OPEN] M3, there is still no lightweight chore path. 01/04 §6.4.3 and D-57 force dependency or CI chores through a full story, while D-146 accepts chores only after the fact. Mitigation: a standing per-repo Chore enabler
with rule T and PR checks but no seal.
- [reasoning][NEW] M4, aggregate concurrency is undefined. D-31 names item revisions, but sprints, releases, templates and link-set invariants are not work items. Mitigation: revision every aggregate and recheck cross-item invariants in the
same transaction.
- [reasoning][NEW] M5, out-of-order results have no deterministic precedence. 01/01 §3.12 and 01/05 §7.3 say “latest” while binding results to commits and attempts. A late report for an older commit could displace a newer result. Mitigation:
order by commit ancestry and attempt validity, not arrival time.
- [reasoning][RAISED-OPEN] M6, the second-daemon boundary remains unproven. D-168/D-177 and S9 do not say whether Compose uses privileged Docker-in-Docker or rootless isolation. Mitigation: specify rootless/non-privileged deployment, or choose
a VM boundary; execute negative S9 tests.
- [reasoning][RAISED-OPEN] M7, the one-hour/four-hour recovery objectives are not operational. 06/05 G.6 has no M1 availability assumption, credential/network runbook, cross-store consistency proof or alert when snapshot age exceeds one hour.
   Tamheed Agile Factory plan review  ✕  +
Mitigation: a full-loss drill and RPO/RTO monitoring.
- [reasoning][NEW] M8, one snapshot repository couples tenant histories. D-155 plus a purge rewrites and force-pushes the shared repository, changing every project’s commit ids and expanding purge blast radius. Mitigation: per-project
repositories or refs, or explicitly accept and test global rewrites.
- [reasoning][RAISED-OPEN] M9, implementation would rest on unapproved mechanics. D-150 excludes Appendix C, and 06/00 K still contains proposals such as K2, K4, K5 and K9. Mitigation: disposition every provisional call before freezing sub-
project interfaces.
- [reasoning][RAISED-OPEN] M10, D-181 has no measurement protocol. 06/06 H.2 gives thresholds but no source for operator minutes, false-green oracle, sample window, baseline or required host/mode coverage. Mitigation: approve an acceptance
protocol with independent gate audits and known-bad fixtures.
- [reasoning][NEW] M11, Flow release scope is not deterministic. 01/04 §6.5 says “verified items and commits” without a selection query, unlike Sprint scope. Mitigation: snapshot an explicit scope at branch cut and show it at Go.
- [reasoning][RAISED-OPEN] M12, away mode is both fragile and loosely bounded. 01/04 §6.2.1 lets free capacity or estimate edits void pre-seals, while automatic close outcomes are not tied to outcomes named in the away plan. Mitigation: bind
exact outcome rules and exempt non-scope edits.
- [reasoning][RAISED-OPEN] M13, batch approval can approve an invalid subset. D-136 and 06/04 F.8 allow unticking, but no transaction rechecks prerequisites among selected items or limits rubber-stamp batch size. Mitigation: revalidate the
subset atomically and cap or group batches.
- [reasoning][NEW] M14, backlog restructuring is a prompt-injection write path. D-125 lets the Planner and main agent re-parent or re-rank without approval after reading repository text, which R14 does not forbid. Mitigation: taint tracking,
bulk limits and one-tap compensating reversal.
- [reasoning][NEW] M15, operator authentication is unspecified. 06/04 F.8 and 06/05 G.2 name sign-in and fresh sign-in but no bootstrap, password/MFA, session expiry, throttling or offline recovery. Mitigation: a complete SP1/SP4
authentication and recovery design.
- [reasoning][NEW] M16, supported host version floors are missing. 06/01 C.2.9 claims Claude Code hard blocking, but the supplied research dates fail-closed behavior to particular versions and D-74 tests chat capture, not every enforcement
hook. Mitigation: publish host floors and test crash, timeout and bad output per hook.
- [reasoning][RAISED-OPEN] M17, migration can import verification debt and an unsafe resume point. H.3 bars legacy states from gates but gives no delta/re-freeze protocol or semantic reconciliation beyond counts. Mitigation: early real-store
previews, sampled meaning checks and one explicit “safe to write” answer.
- [reasoning][RAISED-OPEN] M18, the headline metrics can mislead. D-143 “verified hours” are frozen estimates, D-138 starts from defaults, and agent active hours are noisy across waits and parallel sessions. Mitigation: rename the measure and
lead with throughput, cycle time and estimate calibration.
- [reasoning][RAISED-OPEN] M19, the agile references are incomplete. 01/04 §6.2 and sprint_create have no Sprint Goal; Flow has advisory WIP only, with no explicit replenishment, SLE or aging policy. Mitigation: add a Sprint Goal and
lightweight Kanban policies, or stop presenting Flow as Kanban.
- [reasoning][NEW] M20, purge scope omits derived sensitive stores. D-128 and 06/05 G.8 do not name ADK sessions, runner logs/workspaces, telemetry backends or ntfy. Mitigation: extend the purge manifest and state what external systems cannot
erase.
- [reasoning][NEW] M21, the selected SQLite runtime is an unvalidated dependency. 01/01 C.2.2 needs JSONB-era SQLite, an authorizer and WAL behavior on Docker volumes, but no spike covers the bundled Python on all OSes. Mitigation: an SP1
store probe with ATTACH-denial and backup tests.
- [reasoning][NEW] M22, “consumers talk only to the main agent” conflicts with direct MCP writes. 06/04 F.1/F.2 routes deterministic calls to SP1, bypassing the main agent as D-07 and R14 intend. Mitigation: redefine the main agent as the
judgment/conversational voice and the engine as the deterministic gatekeeper.
   Tamheed Agile Factory plan review     +
- [reasoning][RAISED-OPEN] M23, release construction and deployment remain partly attestations. 06/01 C.2.8 says tested bytes deploy, but no trusted builder, artifact-upload contract or deployment observer verifies the digest. Mitigation:
trusted builds and observed receipts, or label both steps operator-attested.
Risks — Minor
- [inspected][RAISED-OPEN] m1, residual state-machine inconsistencies remain: Final Cause is “at Resolved” in D-64 but “at Closed” in 01/05 §7.2; Waiver and Change Request revocation differ; Hypothesis auto-close and Execution Plan approval
lack transition/AP rows.
- [reasoning][NEW] m2, worktree retention has no cleanup policy. D-104 creates one per claim and branches always stay, but disk reclamation and Windows read-only artifacts are unaddressed; add retention-based worktree cleanup.
- [reasoning][NEW] m3, telemetry privacy is declarative only. 06/01 C.2.11 forbids text while GenAI conventions can capture prompts; require an attribute allowlist and redaction tests.
 • Tamheed Agile Factory plan review     +
- [inspected][NEW] m4, stale control documents remain: O-01/O-02 still say research started despite D-25/D-27, and project memory stops at D-166; close or update them before execution.
- [reasoning][NEW] m5, the private security-feedback path has no mechanism. D-69 names private vulnerability reporting, but F.9 specifies only public issue filing; provide a manual private-report handoff with no public fallback.
D-180 to D-183 application check
- [inspected] D-180: applied in 01/04 §6.5 and 06/01 C.2.8, 06/03 E.2.9 and 06/06 H.5. I found no missing or contradictory location.
- [inspected] D-181: applied in 01/06 §11 and 06/06 H.2. The missing measurement protocol is a verification gap, not a missing decision row.
- [inspected] D-182: applied in 01/05 §9.2 and 06/01 C.2.3/C.2.13 and 06/05 G.6. The RPO alert and M1 readiness remain unspecified.
- [inspected] D-183: applied in 01/01 §3.18, 01/02 §4.18, 01/04 §6.6, 01/05 §8/§9.2 and 06/05 G.4/G.6. B4 is the remaining semantic gap.
Recommended changes
- [reasoning] Make one machine-readable process definition the source for transitions, gates, permissions and generated counterexample tests; require an independent oracle, not only coverage tags.
- [reasoning] Freeze the evidence contract before SP1/SP2: result ingestion, criterion coverage, result precedence, test integrity, known-bad fixtures and trusted build/deploy provenance.
- [reasoning] Resolve non-consumer claims, the operator PR-check path and verification-time claim parking before generating the access matrix or connector protocol.
- [reasoning] Add forge-side branch/tag protection if the operator accepts a status-writing token; otherwise add a blocking unverified-merge release check and correct the “server refuses” wording.
- [reasoning] Run early walking-skeleton probes for ADK orchestration, SQLite runtime, packaging and full M2-loss recovery; do not leave S10 or restore proof until M6.
- [reasoning] Simplify the normal path with a Chore route and explicit disposition of low-value provisional calls, while preserving the claimed/verified split.
- [reasoning] Require an early field pilot on a real slice before the full build, then apply D-181 to both modes, both hosts, multi-repo release, Windows and injected failures.
QUESTIONS for the operator
- [reasoning] Will you permit a status-writing forge token for branch/tag protection, or do you accept detect-only hooks plus a new blocking unverified-merge release check?
- [reasoning] May the six designs add non-code assignment/server claims and let OP record PR checks, and will you approve a no-seal Chore path? These amend D-57, D-105 and D-153.
- [reasoning] Do you accept per-project snapshot repositories or refs to avoid cross-project history rewrites, or must D-155’s single repository remain with global-rewrite tests?
- [reasoning] Which repository and prior release anchor D-181, and will you require the early field pilot before M2 rather than only final v1 acceptance?
- [reasoning] Is the M1 guaranteed available as the restore target with Docker, credentials and tailnet access, and may an M0 full-loss drill gate further build work?
What I did not read
- [inspected] I did not read the two barred private files, the full raw scenario worksheets, or every predecessor volume. I read the required prior reviews in full.
- [inspected] I inspected no live field store, host binary, runtime spike or test execution; all runtime claims remain unverified here.
FLEET-DONE m2-tamheedlight-202612030623-mx4f ok

## Verification (2026-12-03, independent read-only check plus spot checks)

Method: a separate agent tried to refute each finding against the decisions log, the process model (PM) and the
product design (PD). The main session confirmed M1, M7 and M8 by direct reading.

| Id | Verdict | Owner | Evidence, short |
|---|---|---|---|
| B1 | Real | Builder | PD/04 F.5 needs per-case outcomes keyed by Automation Ref. No result format, parser or adapter exists. |
| B2 | Partly | Operator (D-147) | Closing already needs every live criterion "latest Met", and a verdict cites a run or a commit. No Test Case must test the criterion. A bare commit is enough. |
| B3 | Real | Builder | PM/00 §2.2 and PD/03 give AN Issue and CU Lesson claims. PM/04 §6.4.1 allows claims only on story, Spike, Bug and Production Bug, with branch and heartbeat. |
| B4 | Partly | Builder | PM/01 §3.18 has the rule. The only content field is "Change Summary (html)", so field changes are not typed. |
| B5 | Partly | Builder | In-scope unverified merges block. An unverified merge of an out-of-scope item on the release ref has no blocking check. Forge protection would change D-56 and D-134. |
| M1 | Real | Builder (confirm) | Only VE writes `pr_check_record` (PD/04 F.2.8). D-133 asks the operator to verify by hand, but that cannot pass the D-105 merge hook. |
| M2 | Partly | Builder | After the PR pass the claim is Active until Closed, which blocks the session's next claim during post-merge verification. |
| M3 | Partly | Operator (D-57, D-72) | Enabler route exists, but needs a Feature, claim, Tasks with Test Cases, PR and S1 seal approval. |
| M4 | Partly | Builder | No revision check for sprints, releases, templates or membership. One writer task per project serializes writes. |
| M5 | Mostly handled | Builder | A late Pass for an older commit cannot give a false green. A late Fail can give a false red. |
| M6 | Real | Builder | How the second Docker daemon runs in Compose is not specified. |
| M7 | Partly | Builder | Backup age warns after one day (PM/05 §9.2, PD/01, PD/05 G.6) against the D-182 one-hour limit. No M1 readiness check, no full-loss drill. |
| M8 | Real | Operator (D-155, D-128) | One snapshot repo: a purge rewrites every project's history and the snapshot heads in other projects' recovery manifests. |
| M9 | Partly | Operator (D-150) | 64 provisional calls stay open by design. Question: rule on them before interfaces freeze? |
| M10 | Real | Builder | D-181 has thresholds but no data source, window, baseline or false-green oracle. |
| M11 | Real | Builder | Flow release scope has no selection rule. |
| M12 | Partly | Operator (D-131) | Estimate-edit claim is wrong. Binding away outcomes is a decision. |
| M13 | Partly | Builder | No atomic recheck of a ticked subset of a batch. |
| M14 | Partly, premise weak | Builder | MA and PL do not read the mirror. No bulk limit and no one-tap revert. |
| M15 | Real | Builder | Operator sign-in has no design (bootstrap, factor, expiry, throttling, recovery). |
| M16 | Partly | Builder | No published host version floor. |
| M17 | Partly | Builder | No step to re-verify in-flight imported items. |
| M18 | Partly, opinion | Operator if renamed (D-143) | Throughput and cycle time already exist. |
| M19 | Partly | Builder | No Sprint Goal field. The "Flow presented as Kanban" claim is wrong. |
| M20 | Partly | Builder | Purge scope does not name ADK sessions, LLM-call logs, runner logs, ntfy. |
| M21 | Miscited, partly | Builder | "JSONB" is invented. No probe for SQLite authorizer, ATTACH denial, WAL on Docker volumes. |
| M22 | Partly | Builder | Wording only: D-07 allows direct MCP calls. Fix "consumers talk only to the main agent" in PD/00. |
| M23 | Partly | Builder | "The tested bytes deploy" (PM/04 §6.5) and residual risk "None" (G.3) overclaim. No trusted builder. |
| m1 | Real | Builder | Final Cause at Resolved (D-64) against at Closed (PM/05 §7.2), and other small state rows. |
| m2 | Real | Builder | No worktree cleanup policy. |
| m3 | Partly | Builder | No telemetry attribute allowlist or redaction test. |
| m4 | Real | Builder | O-01 and O-02 still say "Research started". Memory note stops at D-166. |
| m5 | Partly | Builder | No private security-report mechanism. |

Rejected review claims (do not act on): "the server refuses git operations" (the spec says it only detects, D-134);
"the coverage matrix claims correctness"; "no open items is misleading"; the M21 JSONB premise; M19 "Flow presented
as Kanban"; the M12 estimate-edit claim; the M14 repository-text premise. The D-180 to D-183 application check holds.


## Round 2 (2026-12-03, 15:01): workflows, agile fit, agents, pros and cons

Same brief as the Codex final round, plus a recheck of round-1 Blockers and Majors. Copied from the screen; tool-trace lines removed. NOT VERIFIED.

READ-ONLY CONTRACT: inspection and public-reference research only; no commands, writes, agents, sharing, private-file reads, or answers outside this pane.
Refs: PM=design/01-process-model; PD=design/06-product-design; tags use 07-review-codex.md and 08-review-opencode.md.
Q0 — CONSISTENCY
- Q0-1. [inspected][RAISED-FIXED] D-184–D-191 and D-193 landed in both trees; D-192 is mapped in PM Appendix A and PD I.5, with exceptions below.
- Q0-2. [inspected][NEW] H.6 lists Build before Gate C, contradicting D-191 and H.2/G.6: the M1 drill must pass before M1 passes (06-roadmap.md H.2,H.6; 05-quality-security-ops.md G.6).
- Q0-3. [inspected][NEW] H.7 excludes operator audit time from the 30-minute bar, but D-181 excludes nothing: “operator effort” means all of it (06-roadmap.md H.7; decisions-log.md D-181).
- Q0-4. [inspected][NEW] Gate B measures one story, yet D-190 applies a weekly bar; H.7 supplies neither a story budget nor an extrapolation (06-roadmap.md H.2,H.6–H.7).
- Q0-5. [inspected][NEW] H.6 step 5 demands passing cross-project evidence before Gate B/full build, although H.5 needs integrated SP1/SP2/SP3/SP6 behavior that does not yet exist (06-roadmap.md H.5–H.6).
- Q0-6. [inspected][RAISED-OPEN] D-192 corrects “tested bytes” in PM/PD, but binding D-175 still says the release “deploys the tested bytes” (decisions-log.md D-175,D-192; PD 05 G.3).
- Q0-7. [inspected][NEW] D-192 B1 is incomplete at onboarding: F.5.1 requires adapter/report paths, while first-week intake records only test command/platform (PD 04 F.5.1; PM 04 §6.9).
- Q0-8. [inspected][RAISED-OPEN] D-192 B4 is inconsistent: §3.18 requires a Change Set at Proposed, but §4.18’s create row omits it (PM 01 §3.18; 02 §4.18).
- Q0-9. [inspected][NEW] PD I.5 sends D-185 to E.2.4, but operator PR-check rights are in E.2.5/E.3.6; E.2.4 only reports them (07-coverage-matrix.md I.5; 03 E.2.4–E.2.5,E.3.6).
Q1 — WORKFLOWS
- Q1-1. [inspected][NEW] Flow story: traced OK—intake/AP-REQ, estimate, claim/worktree, Tasks/tests, PR, Verifying, merge, merge-run, VE Closed (PM 02 §4.3; 04 §§6.4,6.9; 05 §7.3).
- Q1-2. [inspected][NEW] Sprint story: traced OK—Release and sprint exist, DoR/capacity/membership and AP-SEAL precede the same verified path (PM 04 §§6.2–6.4; 02 §4.3).
- Q1-3. [inspected][NEW] Sprint Bug: traced OK—open-story Bugs follow the parent; Resolved reopens it; Closed-story Bugs become members or backlog work (PM 05 §7.1; 02 §4.5).
- Q1-4. [inspected][NEW] Production Bug: traced OK—deployed-release check, triage/Found In, claim/membership, fix evidence, Final Cause and verified close are owned (PM 01 §3.7; 02 §4.6).
- Q1-5. [inspected][RAISED-FIXED] Chore: traced OK—repo link creates the enabler; a Task takes its own claim/branch, PR check and merge-commit pass, without seal (PM 02 §4.4; 04 §6.4.3).
- Q1-6. [inspected][NEW] Spike: traced OK through CA/AR code or AN assignment claims, Findings, derivative and VE close; AR’s own code-right is defective (Q3-3) (PM 02 §4.7; 04 §6.4.1).
- Q1-7. [inspected][RAISED-OPEN] Change Request: gap—the create transition can omit the Change Set that §3.18 requires, weakening the otherwise sound typed merge path (Q0-8; PM 02 §4.18).
- Q1-8. [inspected][NEW] Sprint plan/seal/daily/close: traced OK—PL proposes goal/members, AP-SEAL baselines, SM batches S1 changes, AP-CLOSE records outcomes/report (PM 04 §§6.2–6.3).
- Q1-9. [inspected][RAISED-FIXED] Release/rollback: traced OK—finish claim, manifest, combined run, Go, per-repo promotion, partial state, observed/attested receipt and rollback all have owners (PM 04 §§6.5–6.7; PD 01 C.2.8).
- Q1-10. [inspected][NEW] Feedback: gap—§10 converts accepted feedback and closes it Converted, but §4.23 permits Converted only from Proposed (PM 06 §10; 02 §4.23).
- Q1-11. [inspected][NEW] Repo intake: gap—the workflow never captures the result adapter/report paths required before any trusted result can map (Q0-7; PM 04 §6.9).
- Q1-12. [inspected][RAISED-OPEN] Migration: gap—archive can precede a failed connector switch; no owner gives the single “safe to resume writing” answer or semantic acceptance check (PD 06 H.3.1–H.3.2; 07-review-codex.md deep review 1).
- Q1-13. [inspected][RAISED-OPEN] M2-loss recovery: gap—nightly-copy rows name stores/mirror pins, not the catalog or sessions.sqlite, although sign-in and the recovery manifest need them (PD 01 C.2.13,C.3; 05 G.2.1,G.6).
- Q1-14. [inspected][RAISED-FIXED] Purge: traced OK for reachable copies—sessions/logs/ntfy are named, project branches are isolated, and exposed secrets require rotation/forge follow-up (PM 05 §9.2; PD 05 G.8).
Q2 — AGILE FIT
- Q2-1. [researched] Scrum has PO/SM/Developers; Sprint, Planning, Daily, Review and Retrospective; Product Backlog/Product Goal, Sprint Backlog/Sprint Goal, Increment/DoD; refinement is ongoing and Developers size (Scrum Guide 2020).
- Q2-2. [researched] Kanban requires an explicit workflow, WIP control/pull, policies, an SLE and WIP/throughput/work-item-age/cycle-time metrics; replenishment is a pull signal, not a mandated meeting (Kanban Guide 2025).
- Q2-3. [researched] ADO Agile supplies Epic/Feature/User Story/Task plus Bug/Issue, New/Active/Resolved/Closed flows, backlog levels, areas/iterations, capacity and boards/taskboards (Agile workflow; capacity).
- Q2-4. [inspected][RAISED-FIXED] Tamheed mirrors hierarchy, ranked backlog, iterations, hour capacity, boards and claimed/verified states; D-192 adds the missing Sprint Goal (PM 00 §2; 01 §3.1; 04 §§6.1–6.3; 06 §11).
- Q2-5. [inspected][NEW] No Product Goal or single accountable PO exists: MA is called “product owner,” while PL proposes order and OP approves value. Make OP the PO and MA coordinator; add one Product Goal field, budget ≤1 min/week (PD 03 E.
2.1,E.2.3; PM 04 §6.1; Scrum Guide).
- Q2-6. [reasoning][NEW] AN/PL provide continuous refinement, but PL rather than the doing agents sizes. That fits non-accountable AI workers; keep it, retain calibration metrics, and add 0 minutes beyond existing intake approvals (PM 00 §2.1;
04 §6.9; Scrum Guide).
- Q2-7. [inspected][NEW] DoD is implicit across rule T, criteria and merge verification, not one inspectable commitment. Generate a single DoD view from those checks; 0 min/week (PM 01 §3.1; 02 §4.3; 05 §7.3; Scrum Guide).
- Q2-8. [inspected][NEW] Async daily reports suit one operator, but close lacks stakeholder increment inspection and retrospective lacks a committed improvement. Add a combined review/retro with one improvement item, budget ≤5 min/week (PM 00
§2.2; 04 §6.2; PD 03 E.2.4,E.2.6).
- Q2-9. [inspected][RAISED-OPEN] Flow still lacks explicit project WIP control, SLE, work-item age and replenishment policy; one claim per session is not project WIP. Adopt generated policies/aging and a configurable WIP, budget ≤2 min/week (
PM 04 §6.4; 06 §11; Kanban Guide).
- Q2-10. [reasoning] Justified ADO departures: one implicit team, hours instead of points, a separate Production Bug, and trusted post-merge verification fit one human plus replaceable agents; activity-level capacity is unnecessary (PM 00 §§2.
1–2.2; 04 §6.1; Microsoft Learn).
- Q2-11. [reasoning] Adoption budget: ≤8 min/week total (1+0+0+5+2), with audits included in the remaining 22; these are test budgets, not measured savings (PD 06 H.7; D-181).
Q3 — AGENTS AND CONSUMER RULES
- Q3-1. [inspected][RAISED-OPEN] MA: role clear and essential, but “plans/breaks work” overlaps PL, and unapproved D-125 application remains an injection write path; require taint labels, bulk caps and one-tap inverse (PD 03 E.2.1; PM 04 §6.8)
.
- Q3-2. [inspected][RAISED-FIXED] AN: clear intake/criteria role; assignment claims now work, MA/VE/OP check it, and it cannot finalize cause or approve. Keep it; injected text can still create bad items, so retain screening and approval gates
(PD 03 E.2.2; PM 02 §4.8).
- Q3-3. [inspected][NEW] AR: clear design role, but E.4 grants technical-Spike code claims while E.2.8 supplies no code/worktree tools. Let AR own the Spike and CA hold the code claim; merge AR into an on-demand L3 mode of AN (PD 03 E.2.8,E.4;
PM 02 §4.7).
- Q3-4. [inspected][RAISED-OPEN] PL: scope/estimate role is distinct from SM and OP checks seals, but injected item text can drive unlimited re-parent/rank proposals with no compensating action. Keep PL; add the Q3-1 controls and estimate
calibration (PD 03 E.2.3; PM 04 §6.8; 06 §11).
- Q3-5. [inspected][NEW] SM: clear flow role and worth keeping, absorbing CU; however it opens/activates Impediments without an eligible assignment claim, and away mode still auto-applies future proposals. Route Impediments to AN or grant SM
assignment; forbid automatic Split (PD 03 E.2.4,E.4; PM 02 §4.8; 04 §6.2.1).
- Q3-6. [inspected][RAISED-FIXED] RM: clear, on-demand release role; OP approves Go/rollback and VE supplies evidence, while partial promotion and attested receipts are explicit. Keep separate from SM to avoid delivery-pressure self-checking (
PD 03 E.2.9; PM 04 §§6.5–6.6).
- Q3-7. [inspected][NEW] VE: independence earns its cost, but it can author and Ready tests, then use them to close work, and can opt tests out of regression. Move acceptance-test authorship to CA/AN and require OP approval or independent
audit for opt-outs (PD 03 E.2.5; PM 02 §4.11; 05 §7.4).
- Q3-8. [inspected][NEW] CU: narrow, non-approving lesson role duplicates SM’s retrospective. Merge CU into SM with on-demand L2 drafting; OP’s AP-LES remains the check (PD 03 E.2.4,E.2.6; PM 01 §3.20).
- Q3-9. [inspected][NEW] SR: useful isolation, weak justification as a standing agent. Replace it with deterministic redaction plus an isolated, on-demand AN screening mode—not MA—and keep AP-FILE web-only (PD 03 E.2.2,E.2.7; 04 F.9).
- Q3-10. [inspected][RAISED-FIXED] CA: hooks, two tokens, exclusive claims, branch/worktree fencing, no approval/verdict/estimate rights and VE/OP checks are coherent; Verifying frees the session and D-189 catches bypassed merges at Go (PD 03
E.3.1–E.3.2; PM 04 §§6.4,6.7).
- Q3-11. [inspected][RAISED-FIXED] All agents: budget/model outages leave deterministic moves alive, VE has reserve plus D-185 fallback, and wrong verdicts append/dispute/re-verify; residual risks are same-OS hook bypass and novel injection (
PD 03 E.5; 05 G.3; PM 05 §§7.3,9.2).
Q4 — PROS, CONS AND HIGHEST-VALUE CHANGES
- Q4-1. [inspected] Workflows—pro: explicit owners, revisions, evidence and recovery; con: CR creation, feedback conversion, migration resume and backup scope still have dead ends (Q1-7,Q1-10–Q1-13).
- Q4-2. [inspected] Agile fit—pro: strong verification and Sprint Goal; con: missing Product Goal and real Flow WIP/SLE/age policies, plus only implicit DoD/review/retro commitments (Q2-5–Q2-9).
- Q4-3. [reasoning] Agents—pro: producer/verifier separation and deterministic brakes; con: nine roles create handoffs, with AR/SM/VE rights defects and CU/SR overlap (Q3-1–Q3-9).
- Q4-4. [reasoning] Overall: architecture and traceability are strong, but hold execution-plan approval until Q0-2–Q0-5 and Q0-7–Q0-8 are corrected; no runtime claim is yet evidence (07-review-codex.md; PD 06 H.4–H.7).
- Q4-5. [reasoning] Top change 1: repair acceptance and sequencing—count every operator minute, give Gate B a real threshold, execute H.5 at milestones, and place Gate C inside M1; this makes early stop/go honest (Q0-2–Q0-5).
- Q4-6. [reasoning] Top change 2: cut routine ceremony and roles from nine to six (AN absorbs AR/SR modes; SM absorbs CU), while generating Product Goal/DoD/SLE/review artifacts without new meetings; target ≤20 routine + ≤10 audit minutes (Q2-
11,Q3-3,Q3-8,Q3-9).
- Q4-7. [reasoning] Top change 3: bound project WIP and protect verification—pull only below the limit, prioritize the oldest verification queue, remove VE test-authorship conflict, and run known-bad fixtures; this targets both the one-hour
wait and zero false greens (Q2-9,Q3-7; PD 06 H.7).
ROUND-1 BLOCKER/MAJOR VERIFICATION — written contracts; runtime remains unproven
- R-1. [inspected][RAISED-FIXED] B1 FIXED—versioned result manifest, Automation Ref mapping, adapters, raw evidence and known-bad fixtures exist (PD 04 F.5.1; 05 G.4).
- R-2. [inspected][RAISED-FIXED] B2 FIXED—every live criterion needs current Pass or named inspection evidence; bare commits fail (PM 01 §3.14; 05 §§7.3,8; PD 03 E.2.5).
- R-3. [inspected][RAISED-FIXED] B3 FIXED—assignment claims have server leases, renewal, takeover and AN/CU tools, separate from consumer code claims (PM 04 §6.4.1; PD 04 F.2.4,F.2.8).
- R-4. [inspected][RAISED-OPEN] B4 PARTLY—typed old/new changes and restricted application fix unrelated edits, but the Proposed create row still omits Change Set (Q0-8; PM 01 §3.18; 02 §4.18).
- R-5. [inspected][RAISED-FIXED] B5 FIXED—all unverified-merge commits on the release ref block Go, regardless of scope, without claiming forge prevention (PM 04 §§6.6–6.7; PD 01 C.2.8).
- R-6. [inspected][RAISED-FIXED] M1 FIXED—OP can record a head-bound, operator-verified PR check through the web, satisfying the hook (PM 02 §4.3; 04 §6.4.3; PD 04 F.2.8,F.8).
- R-7. [inspected][RAISED-FIXED] M2 FIXED—Verifying permits only the passed merge, needs no heartbeat and no longer consumes the session’s active claim (PM 04 §§6.4.1–6.4.2; 06 §11).
- R-8. [inspected][RAISED-FIXED] M3 FIXED—the standing Chore enabler supplies claim/branch/PR/rule-T without Feature, seal or approval (PM 04 §6.4.3; PD 02 D.2.1).
- R-9. [inspected][RAISED-FIXED] M4 FIXED—sprints, releases, templates and memberships have revisions; cross-item rules recheck in the same transaction (PM 05 §9; PD 01 C.2.1).
- R-10. [inspected][RAISED-FIXED] M5 FIXED—ancestry and valid-attempt order replace arrival order; divergent lines do not overwrite one another (PM 05 §7.3; PD 04 F.5).
- R-11. [inspected][RAISED-FIXED] M6 FIXED in design—rootless, non-privileged nested Docker is specified with VM fallback and negative S9 tests; execution is an M1 gate (PD 01 C.2.8,C.3; 06 H.4 S9).
- R-12. [inspected][RAISED-OPEN] M7 PARTLY—one-hour alerts, RPO/RTO views, M1 target and drill landed, but catalog/session backup scope and Gate C order remain defective (Q0-2,Q1-13; PD 05 G.6).
- R-13. [inspected][RAISED-FIXED] M8 FIXED—each project has its own snapshot branch; purge rewrites only that branch, and D-193 states the residual forge exposure (PM 05 §9.2; PD 05 G.8).
- R-14. [inspected][RAISED-FIXED] M9 FIXED—Gate A rules every process/product call before the six designs; dangerous individual calls remain reviewable (PD 06 H.6 Gate A; PM 07 Appendix C).
- R-15. [inspected][RAISED-OPEN] M10 PARTLY—H.7 adds sources, four-week window, baselines and oracles, but excludes audit effort and leaves the one-story pilot without a weekly test (Q0-3,Q0-4; PD 06 H.7).
- R-16. [inspected][RAISED-FIXED] M11 FIXED—Flow scope is an explicit default list, snapshotted at branch cut and shown at Go (PM 04 §6.5; PD 03 E.2.9).
- R-17. [inspected][RAISED-OPEN] M12 PARTLY—away plans remain bounded to named seals/outcomes, but future SM proposals still auto-apply without deterministic outcome rules or a Split prohibition (PM 04 §6.2.1; PD 03 E.2.4).
- R-18. [inspected][RAISED-FIXED] M13 FIXED—the selected subset is revalidated atomically, including inter-item rules, and no item applies on failure (PM 05 §9.1; PD 04 F.8).
- R-19. [inspected][RAISED-OPEN] M14 NOT FIXED—D-125 still applies unapproved restructuring from item text, with no taint marker, bulk cap or one-tap compensating reversal (PM 04 §6.8; PD 04 F.2.3).
- R-20. [inspected][RAISED-FIXED] M15 FIXED—bootstrap, passkey/password+TOTP, cookies, throttling, recovery codes, restore and audit are specified (PD 05 G.2.1; 04 F.8).
- R-21. [inspected][RAISED-FIXED] M16 FIXED in design—per-host floors, crash/timeout/bad-output tests and soft-enforcement fallback are mandatory; actual versions correctly await S3/S4 (PD 01 C.2.9; 06 H.4).
- R-22. [inspected][RAISED-OPEN] M17 PARTLY—in-flight imports need fresh claim/PR/merge/current evidence, but semantic acceptance and the post-archive safe-writing route remain absent (PD 06 H.3; Q1-12).
- R-23. [inspected][RAISED-OPEN] M18 PARTLY—throughput/cycle time exist, but “verified hours” still leads velocity and estimate/active-hour calibration is not a headline (PM 00 §2.1; 06 §11).
- R-24. [inspected][RAISED-OPEN] M19 PARTLY—Sprint Goal landed; Product Goal and Kanban WIP control/SLE/work-item-age/replenishment did not (Q2-5,Q2-9; PM 04 §6.2; 06 §11).
- R-25. [inspected][RAISED-FIXED] M20 FIXED—purge names ADK sessions, LLM/runner logs and workspaces and ntfy, while D-193 and unreachable-copy disclosure bound the claim (PM 05 §9.2; PD 05 G.8).
- R-26. [inspected][RAISED-FIXED] M21 FIXED in design—S11 probes authorizer, ATTACH denial, WAL crash behavior, online backup and runtime versions on every packaging path (PD 06 H.4 S11).
- R-27. [inspected][RAISED-FIXED] M22 FIXED—MA is the judgment/conversational voice while deterministic MCP calls go directly to the engine gatekeeper (PD 00 Summary,A.6; 01 C.1; 03 E.1).
- R-28. [inspected][RAISED-OPEN] M23 PARTLY—trusted builds and observed/attested receipts are designed, but D-175 retains the unqualified “tested bytes” wording (Q0-6; PD 01 C.2.8; 05 G.3).
QUESTIONS
- [reasoning] Q-1: Will you approve one plan revision for Gate C placement, milestone-based H.5 evidence, adapter onboarding and the CR create row before approving H.6?
- [reasoning] Q-2: Will you count audits/manual work in D-181 and choose either a four-week Gate B or an explicit per-story time/wait budget?
- [reasoning] Q-3: Do you accept OP as the single PO, generated Product Goal/DoD, ≤5-minute review/retro and ≤2-minute flow review per week?
- [reasoning] Q-4: May the roster become six—AN absorbs AR/SR modes and SM absorbs CU—and may VE lose acceptance-test authorship and unilateral regression opt-out?
- [reasoning] Q-5: Will you set an initial project WIP limit of three, derive SLEs after four weeks, forbid away-mode auto-Split, and require deterministic close outcomes?
- [reasoning] Q-6: Must catalog and agent sessions join every recovery copy, and must migration expose one explicit “safe to write” state before final switch?
- [reasoning] Q-7: Will you require taint labels, bulk limits and one-tap inverse operations for D-125 restructures, and supersede D-175’s “tested bytes” wording?
- [inspected] Not read: barred tamheed-analysis/05-field-knowledge.md and 10-mapping-review.md; no live store, host binary, runtime spike or test execution.
- [inspected] Public research was limited to Scrum Guide, Kanban Guide and Microsoft Learn; 07 and 08, including the latter’s verification claims, were rechecked against current text.
FLEET-DONE m2-tamheedlight-202612031501-k44s ok

## Verification of the final round, both reviewers (2026-12-03)

An independent read-only check tried to refute each defect claim in this round and in the Codex final round
(`07-review-codex.md`). Owner: B = builder fix, O = operator decision.

| Claim | Verdict | Owner | Evidence, short |
|---|---|---|---|
| Codex Q0-2: inspection record unlocks merge | Partly, miscited | B | PM/05 §9.2 says an operator inspection record "satisfies the merge hook". D-185 allows only a head-bound PR check. |
| Codex Q0-2: CI writes verdicts | Real | B | PM/05 §7.3 lists CI as a verdict writer. PM/00 §2.2 and PD F.5 say results only. |
| Codex Q0-3, Q1-11: Chore enabler validator | Real | B | PM/01 §3.4 "Required at Active: a parent Feature (except finish story) and a claim" contradicts the enabler rules. |
| Codex Q0-5: Waiver wording | Partly | B | Wording only. Open: can AP-FORCE clear rel-unverified-merge? |
| Both: step 5 needs passing evidence before Gate B | Real | O | H.6 step 5 against H.2 M0 "integrated result stays open until its milestone". |
| Both: Gate C row placement | Partly | B | Row order only. H.2 and G.6 already bind the drill to the M1 exit. |
| Both: audit minutes excluded | Real | O (D-181) | H.7 excludes audit time. D-181 has no exclusion. |
| Codex Q0-8: per-anchor sums | Real | O (D-181) | No deduplicated combined operator week. |
| Codex Q0-8: pending verifications | Real | B | Open requests at cutoff are not counted. |
| OpenCode Q0-4: one-story pilot vs weekly bar | Real | O (D-190) | No per-story budget or extrapolation. |
| OpenCode Q0-6: D-175 "tested bytes" | Partly | B | Add to the precedence list: D-192 M23 qualifies D-175. |
| OpenCode Q0-7: adapter and report paths at intake | Real | B | F.5.1 needs them. PM §6.9 intake does not capture them. |
| OpenCode Q0-8: CR create row | Partly | B | §4.18 create cell omits the Change Set that §3.18 requires. |
| OpenCode Q0-9: D-185 mapping | Wrong | - | I.5 already lists E.3.6. |
| Codex Q1-4: Production Bug conversion | Real | B | Converted rows need a Final Cause that is set only at Resolved. Same gap for Bug. |
| Codex Q1-5: chore Task close | Real | B | Verifying claim refuses writes. A Task has no VE close row. |
| Both: Architect code claims | Real | B or O (D-166) | AR has no claim_take, worktree or connector. |
| Both: away mode | Real | O (D-131) | No rule for an SM proposal that differs from the away plan. Split is unattended. |
| Codex Q1-10: Received to Accepted | Real | B | Missing row in §4.23. |
| OpenCode Q1-10: Converted only from Proposed | Mostly wrong | - | Inbound conversion is post-v1 and starts in Proposed. |
| Codex Q1-12: migration resume by type | Real | B | H.3.2 rule cannot apply to Decisions, Issues, Test Plans. |
| OpenCode Q1-12: switch fails after archive | Real | B | No state or owner for a failed switch after the archive. |
| OpenCode Q1-13: backup scope | Partly | B | catalog.sqlite has no stated hourly copy. |
| Both: restructuring path | Real premise | O (D-125) | No taint label, bulk cap or inverse. |
| Codex Q3-2: Analyst closes items | Real | B | E.2.2 grants and forbids closes. |
| Codex Q3-3: Decision create | Real | B | §4.15 lists AR and MA. E.2.1 says from the Architect. |
| Both: Verifier test rights | Real premise | O (D-91, C85) | VE creates and readies Test Cases and may opt out a reproducing test. |
| OpenCode Q3-5: Impediment owner | Partly | B | Who resolves an Impediment is unspecified. |
| OpenCode Q2-5: product owner, Product Goal | Real | O (D-117) | MA is "product owner" in D-117 and E.2.1, the operator in PM §10. No Product Goal. |
| Both: flow controls | Real premise | B to show, O (D-49) to enforce | No item age or SLE. Column limits advisory. |
| OpenCode Q2-7: Definition of Done | Real, low value | B | No single DoD view. |
| Codex Q3-10: stalled Verifying claim | Partly | B | Operator end-claim exists. Add an exit test. |

Do not act on: OpenCode Q0-9, OpenCode Q1-10, Codex Q0-5 "any check may be waived", Codex Q3-10 owner worry,
Codex Q4-3 "nine always-active loops" (not in the spec), and the OpenCode "traced OK" or "FIXED" verdicts on
Production Bug, chore, R-8 and Analyst rights (Codex is right on those).


## Round 3 (2026-12-03, 16:51): every aspect, gaps, enhancements, pros and cons

Same brief as Codex final round 3. Copied from the screen; tool-trace lines removed; every finding number A1-1 to B6-7 present. The reviewer reported that one broad search surfaced one line from each barred private file; it says it did not use them. NOT VERIFIED.

READ-ONLY CONTRACT: I used only read/grep/glob and public-reference research; no commands, writes, agents, sharing, or answers outside this pane.
Refs: PM=design/01-process-model; PD=design/06-product-design; DL=decisions-log.md.
A1 — Problem fit and scope
- A1-1. [inspected][RAISED-OPEN] UNPROVEN—the problem is real: context cost, prompt-only discipline, fragmented repos and host lock-in. The verification-first sidecar is the right shape, but v1 spans six sub-projects, 24 types and two hosts (
PD 00 A.1–A.4; DL D-181).
- A1-2. [reasoning][NEW] Biggest gap: scope can defeat the 30-minute goal before field evidence arrives. Build instead a Claude Code/OpenCode, Flow-only, single-repo verification slice first; Gate B and H.7 must prove value before restoring
breadth.
A2 — Architecture
- A2-1. [inspected][RAISED-FIXED] WILL WORK at design level—the deterministic engine survives agent-worker failure, while MCP, A2A, hooks and web share one install; separate processes give useful failure boundaries (PD 01 C.2.1,C.3,C.5).
- A2-2. [reasoning][RAISED-OPEN] Biggest gap: rootless nested Docker plus standalone operation on macOS/Windows is the fragile point. Enhancement: S9–S11 on the actual Apple Silicon/Windows machines, including hook/approval latency during
export, backup and sustained tests.
A3 — ADK, providers and routing
- A3-1. [inspected][RAISED-OPEN] UNPROVEN—ADK pause/resume, session durability, A2A conformance and LiteLLM behavior remain assumptions; independent approval records are a good fallback (PD 00 B.1; 03 E.5; 06 H.4 S1,S2,S7).
- A3-2. [reasoning][NEW] Biggest gap: MA classifies request level, but no golden set measures misrouting, quality or cost per class. Enhancement: versioned routing fixtures with per-agent accuracy, latency and spend thresholds before enabling
automatic escalation.
   Tamheed Agile Factory plan review  ✕  +
+ 1 thought
A4 — SQLite store, export and access
- A4-1. [inspected][RAISED-FIXED] WILL WORK at expected scale—one file per tenant, one writer, JSON custom fields and deterministic JSONL fit the workload; relational links avoid a graph service (research/data-store.md Summary,Finalist 1; PD
01 C.2.2–C.2.3).
- A4-2. [reasoning][RAISED-OPEN] Biggest gap: authorizer, WAL and online backup are runtime-dependent, and the benchmark was in-memory rather than Docker. Enhancement: S11 on every shipped runtime, ATTACH-denial tests, real-store query/load
tests and export-restore digest comparison.
A5 — Work item model and relations
- A5-1. [inspected][RAISED-FIXED] WILL WORK—ADO-style hierarchy, explicit criteria/tests, typed links and custom types provide strong traceability without requiring ADO (PM 00 §§1–2; 01 §§3.1–3.25; 03 §5).
- A5-2. [reasoning][NEW] Biggest gap: D-204 generates actors/transitions, not the meaning of gates, evidence, release scope or recovery. Enhancement: extend the definition to preconditions, effects, populations and invariants, checked against
independently authored counterexamples and mutation tests.
A6 — Workflows and lifecycle
- A6-1. [inspected][NEW] WON’T WORK as a release-approval guarantee—ordinary story/Bug/Chore paths are now coherent, but a tag pushed without Go still becomes Shipped with only an advisory; AP-GO is therefore bypassable after the fact (PM 04
§§6.5–6.7; 07 C31).
- A6-2. [reasoning][NEW] Enhancement: introduce Quarantined/UnapprovedTag, block deployment and subsequent Go until OP accepts or rolls back, and add forge tag protection where available.
- A6-3. [inspected][NEW] Change Request revocation can leave a partially applied approved plan: applied entries stay while unapplied entries never merge. Enhancement: atomic Change Set application or explicit partial state plus compensating
Change Request (PM 01 §3.18; 02 §4.18; 05 §9.1).
A7 — Agile fit
- A7-1. [researched][RAISED-FIXED] WILL WORK as a pragmatic hybrid, not pure Scrum/Kanban—Product Goal, Sprint Goal, generated DoD, item age and historical finish targets now cover earlier omissions (PM 01 §3.2; 04 §§6.1–6.4; 06 §11; Scrum
Guide; Kanban Guide).
- A7-2. [reasoning][RAISED-OPEN] Biggest gap: Sprint close remains report-centric, and D-202 rejects total WIP control while Kanban requires explicit control. Enhancement: show the working increment and one improvement at close; make the
unattended picker obey queue-age advice unless OP overrides.
A8 — Nine agents, rights, budgets and levels
- A8-1. [inspected][RAISED-FIXED] UNPROVEN—on-demand invocation is the right cost control, role boundaries are clearer, and Verifier reserve/budget brakes protect deterministic work (PD 03 E.1–E.5; DL D-197).
- A8-2. [reasoning][NEW] Biggest gap: one claim-to-Closed story cannot exercise Release Manager, sprint SM, Curator or Screener, so it cannot measure cost per closed story for all nine. Enhancement: Gate B scenario fixtures for release, sprint
close, retrospective and hostile feedback, with per-agent quality/cost results.
- A8-3. [reasoning][NEW] L1 Planner/SM may be false economy if bad plans cause rework. Enhancement: compare L1/L2 on the same planning and close fixtures; route by measured error cost, not model price alone.
A9 — Consumer hosts, protocols and frameworks
- A9-1. [inspected][RAISED-OPEN] UNPROVEN—small pointer/plugin footprint and MCP-first design are sound; A2A has no native consumer host, so its bridge is necessary (research/protocols-and-hosts.md §§1–6; PD 01 C.2.9; 04 F.2–F.4).
- A9-2. [inspected][RAISED-OPEN] S3/S4/S6/S8 must settle OpenCode fail-closed behavior, answer capture, Windows worktrees and dual MCP revisions. Enhancement: version-pinned contract tests with web/soft-enforcement fallback; keep Codex/Grok
Build(Cursor) later.
- A9-3. [reasoning][NEW] Biggest gap: “works beside ECC/Superpowers” depends on framework-output adapters that have no golden corpus. Enhancement: replay real framework sessions and verify item/evidence/lesson mappings without changing either
framework.
A10 — Parallel consumers, claims, worktrees and merges
- A10-1. [inspected][RAISED-OPEN] UNPROVEN—exclusive claims, branch/worktree binding, Verifying, takeover and stalled-claim exit are strong, but parallel semantic integration is untested (PM 04 §§6.4,6.7; PD 06 H.5).
- A10-2. [reasoning][NEW] Biggest gap: two independently green PR heads can conflict when merged; post-merge failure is detected only after integration. Enhancement: test the exact prospective merge result before merge, using a merge queue or
serialized integration lease.
A11 — Approvals and trust
- A11-1. [inspected][RAISED-FIXED] UNPROVEN—content-bound questions, first-answer-wins, away-mode restrictions and web-only high-risk operations are coherent; D-198 removes unattended Split (PM 05 §9.1; 04 §§6.2.1,6.8).
- A11-2. [inspected][NEW] D-199 caps parent/Area moves but not rank changes, so injected text can still reorder the whole backlog without AP-MOVE. Enhancement: cap material rank batches too and rate-limit all restructuring; undo must report
partial failures.
- A11-3. [reasoning][RAISED-OPEN] Biggest residual risk: same-OS hooks cannot stop a determined agent reading the approval token. Enhancement: require fresh web sign-in for AP-GO, AP-FORCE, AP-CR and AP-WV; measure the small added time rather
than hiding it.
A12 — Security
- A12-1. [inspected][RAISED-OPEN] UNPROVEN—tenant files, token scopes, sign-in, CSP, redaction and runner separation form good layers; S9 and the isolation suite still decide whether the boundaries hold (PD 05 G.1–G.4; 01 C.2.8).
- A12-2. [reasoning][RAISED-OPEN] Biggest gap: rootless containers share the host kernel while dependencies are explicitly in scope, and static tailnet bearer tokens are long-lived. Enhancement: use the VM fallback for higher-risk jobs, short-
lived audience-bound tokens, restrictive tailnet ACLs and escape/negative tests.
A13 — Verification and Tamheed Agile Factory’s own tests
- A13-1. [inspected][NEW] UNPROVEN—rule T, per-case ingestion and counterexample suites are strong, but a Pass remains “current” for the case revision even when linked Shared Steps or Parameters changed; old evidence can therefore survive
changed test inputs (PM 01 §§3.12–3.14; 05 §7.3).
- A13-2. [reasoning][NEW] Enhancement: fingerprint case, shared steps/parameters, command, adapter and image; any change invalidates the Pass. Add known-bad tests for each fingerprint component.
- A13-3. [reasoning][RAISED-OPEN] Verifier-written tests remain a self-review path; flagging only sampled cases misses the rest. Enhancement: independently audit every Verifier-authored case used by a release, and retain mutation/known-bad
fixtures per adapter (PM 05 §7.4; PD 06 H.7).
A14 — Observability, web and bilingual control plane
- A14-1. [inspected][NEW] UNPROVEN—the eventual control plane has the right health, cost and flow views, but Gate A requires a grouped ruling web page before any implementation exists; H.6 names neither its builder nor its ruling-import format
(PD 06 H.6 Gate A; 01 C.2.10–C.2.11).
- A14-2. [reasoning][NEW] Biggest gap: the first required UI is unscheduled and bilingual validation arrives at M4. Enhancement: a pre-step static Gate A generator with signed/versioned JSON rulings, then generate UI labels and Arabic/English
end-to-end fixtures from the same source.
A15 — Documentation, diagrams and guides
- A15-1. [inspected][NEW] UNPROVEN—requirements say docs, diagrams and guides ship bilingually, but there is no content inventory, executable quickstart, Arabic quality review or diagram-drift test (PD 00 G11; 05 G.4,G.10; 06 H.1).
- A15-2. [reasoning][NEW] Biggest gap: English STE lint and matching Arabic structure do not prove correctness or usability. Enhancement: generate references/diagrams from D-204, execute every quickstart in the pipeline, and require Arabic
linguistic review plus screenshot tests per release.
A16 — Distribution and no GitHub CI
- A16-1. [inspected][RAISED-OPEN] UNPROVEN—a Docker-native pipeline is viable, but clean brew/choco installs, bundled Python, Linux installation and three-OS runner packaging converge at M6 (PD 00 B.5; 04 F.10; 06 H.2,H.4 S10).
- A16-2. [reasoning][NEW] Biggest gap: package signing, notarization, provenance and rollback are not specified, while the $5 host-E2E cap can skip evidence. Enhancement: move install probes to M0, publish signed checksums/SBOM/provenance, and
test install/upgrade/uninstall on clean machines.
A17 — Upgrades and compatibility
- A17-1. [inspected][RAISED-OPEN] UNPROVEN—current/previous protocol and export support plus copy-first store migration are sensible; real-store upgrade rehearsals remain the deciding evidence (PD 04 F.11; 05 G.7).
- A17-2. [reasoning][NEW] Biggest gap: D-204 creates a new rule-source version, but old items/events and in-flight approvals have no explicit process-definition version/migration semantics. Enhancement: version the definition per revision,
replay under recorded rules, and test N/N-1 upgrades on real stores.
A18 — Recovery, backup and purge
- A18-1. [inspected][RAISED-FIXED] UNPROVEN—hourly catalog copies, Gate C at M1 exit, purge-aware restore and second-machine purge close earlier gaps (PM 05 §9.2; PD 05 G.6,G.8; 06 H.6).
- A18-2. [inspected][RAISED-OPEN] Agent sessions appear in the recovery manifest but not in any copy schedule; hourly catalog, project snapshots and nightly stores also need one consistent recovery point. Enhancement: back sessions up or
declare them rebuildable, then prove a common manifest.
- A18-3. [reasoning][NEW] Gate C should inject catalog loss, session loss, an approval revocation and a newer purge record, measuring actual lost work and time to claims—not merely successful file restoration.
A19 — Migration from tamheed
- A19-1. [inspected][RAISED-FIXED] UNPROVEN—freeze, failed-switch thaw, archive-after-switch and per-type resume now have owners; real fidelity reports are still due (PD 06 H.3; PM 04 §6.5).
- A19-2. [inspected][NEW] Biggest gap: an imported in-flight code item needs “the merge,” but its legacy commit may already be integrated; no empty/no-op merge route is defined. Enhancement: accept an existing ancestor merge commit and run
current evidence on it, without manufacturing commits.
- A19-3. [reasoning][RAISED-OPEN] Counts alone do not prove meaning. Enhancement: early real-store previews with sampled links, approvals, splits, attachments and rejected decisions, plus one explicit safe-to-write state per repo.
A20 — Cost and budgets
- A20-1. [inspected][RAISED-OPEN] UNPROVEN—atomic reservations, Verifier reserve and per-agent measurement are sound, but $5/day, $60/month and the $5 host-E2E cap are assumptions, not a workload model (PD 03 E.5; 05 G.9; DL D-156,D-174).
- A20-2. [reasoning][NEW] Biggest gap: one story cannot price sprint, release, feedback or failure paths, and skipped host checks create repeat cost. Enhancement: build a per-scenario cost distribution and set budgets from p50/p95 story/
release costs, including reruns and audits.
A21 — Roadmap and execution plan
- A21-1. [inspected][RAISED-FIXED] WILL WORK as a sequence—Gate A first, D-204, bounded step-5 proof, skeleton plan/build/pilot, other plans, M1/Gate C and then M2–M6 remove the prior ordering defects (PD 06 H.6).
- A21-2. [reasoning][NEW] Biggest gap: Gate A itself has no implementation pre-step, and the one-story pilot cannot validate every agent or integrated milestone case. Enhancement: fund the Gate A artifact/ruling importer and separate per-agent
scenario benchmarks before full build.
- A21-3. [reasoning][NEW] D-204 must not become a self-oracle: generated tables can agree while encoding the wrong process. Enhancement: independently authored acceptance examples, mutation tests and human-readable diffs for every generated
rule change.
A22 — D-181 acceptance and H.7
- A22-1. [inspected][NEW] WON’T WORK as a reliable strict test yet—H.7 samples at least four weeks, but D-194/H.2 apply the minute bar to “one combined calendar week” without saying every week, a preselected week or the worst week must pass (
DL D-181,D-194; PD 06 H.2,H.7).
- A22-2. [reasoning][RAISED-OPEN] Open verification requests are reported but excluded from the median, creating survivorship bias; a never-finishing request can improve the reported result by omission. Enhancement: count it as over target or
make acceptance indeterminate until it closes.
- A22-3. [reasoning][NEW] The +50% pilot tolerance and budget reset can normalize an over-budget start. Enhancement: pre-register the minute formula, require every acceptance week ≤30 minutes, include all Verifier-written release evidence, and
count later escaped false greens.
B1 — Overall pros and cons
- B1-1. [inspected][RAISED-FIXED] Pro: the engine, journal, claim/evidence split, tenant boundaries and release manifests are unusually auditable; D-194–D-205 fix most earlier structural defects.
- B1-2. [inspected][RAISED-FIXED] Pro: Gate A, D-204, the kept skeleton, per-agent measurement and milestone-specific proof create real stop points before full investment (PD 06 H.6).
- B1-3. [reasoning][RAISED-OPEN] Con: runtime risk remains concentrated in ADK, host hooks, nested Docker, packaging and migration; several decisive proofs still sit at M5/M6.
- B1-4. [reasoning][NEW] Con: the acceptance rule can currently certify a favorable week while slow requests and unsampled Verifier-written tests hide failure; breadth also threatens the operator-time goal.
B2 — Top ten enhancements, ranked by value against cost
- B2-1. [reasoning][NEW] 1. Invalidate stale test evidence with a full input fingerprint; value very high, cost low (A13).
- B2-2. [reasoning][NEW] 2. Require exact prospective-merge testing or a merge queue; value very high for false greens/rework, cost medium (A10).
- B2-3. [reasoning][NEW] 3. Fix acceptance: every week counts, open waits cannot vanish, audit all Verifier-written release tests; value very high, cost low (A22).
- B2-4. [reasoning][NEW] 4. Extend D-204 to semantics and independent counterexamples; value high, cost medium (A5,A21).
- B2-5. [reasoning][NEW] 5. Build the Gate A generator/ruling importer and all-agent scenario harness; value high, cost low (A8,A14,A21).
- B2-6. [reasoning][NEW] 6. Add already-merged migration resume and run real-store previews early; value high, cost medium (A19).
- B2-7. [reasoning][NEW] 7. Quarantine unapproved tags and make Change Sets atomic/compensated; value high, cost medium (A6).
- B2-8. [reasoning][NEW] 8. Define one consistent recovery point including sessions or rebuild proof; value high, cost low (A18).
- B2-9. [reasoning][NEW] 9. Make unattended pulling obey queue-age advice and load-test many consumers; value high for the wait bar, cost low/medium (A7,A10).
- B2-10. [reasoning][NEW] 10. Move package probes early and add signed provenance; value medium/high, cost medium (A16–A17).
B3 — What to cut or defer from v1
- B3-1. [reasoning][NEW] If the 30-minute bar is primary, defer Sprint and away modes and accept Flow-only anchors; amend H.7 coverage accordingly (PM 04 §§6.1–6.3; PD 06 H.7).
- B3-2. [reasoning][NEW] Defer multi-repo atomic promotion and the unattended loop; retain single-repo releases and operator-started loops until queue behavior is measured (PM 04 §§6.4–6.5).
- B3-3. [reasoning][NEW] Defer standalone/brew/choco and native external A2A peers; Docker plus the MCP bridge retires S7/S10 risk earlier, while Cursor/Grok remain later (PD 00 B.1,B.5; 06 H.4).
- B3-4. [reasoning][NEW] Defer project-defined register types, the visual template editor and low-use link types; keep the generated core process and add customization only after field evidence (PM 01 §3.24; 03 §5.1).
B4 — Most likely failure
- B4-1. [reasoning][NEW] The most likely failure is rejection at acceptance: parallel agents create verification queues, approvals/audits consume the 30-minute budget, and one stale or self-authored test creates a false green (A8,A10,A13,A20,
A22).
B5 — Chance of meeting D-181
- B5-1. [reasoning][NEW] 25% for current scope on the first acceptance, low confidence because no runtime data exists; the dominant risks are wait time, operator ceremony and any false green, not raw engine throughput.
- B5-2. [reasoning][NEW] 50–60% after one measured, scope-reduced iteration, if B2-1–B2-5 land and Sprint/multi-repo/unattended scope is deferred; this is judgment, not a measured forecast.
B6 — Questions that change the design
- B6-1. [reasoning][NEW] Must every acceptance week stay ≤30 minutes with open waits counted, and will you pre-register the pilot minute formula before seeing results (A22)?
- B6-2. [reasoning][NEW] May a serialized exact-merge test become mandatory before merge, even if it reduces parallel merge throughput (A10)?
- B6-3. [reasoning][NEW] Will you quarantine unapproved tags and require atomic or compensated Change Set application (A6)?
- B6-4. [reasoning][NEW] May v1 become Flow-only, single-repo, Docker-first and manually triggered, with Sprint/away/multi-repo/unattended/standalone deferred (B3)?
- B6-5. [reasoning][NEW] Should any Shared Steps, Parameters, command, adapter or image change invalidate Pass immediately (A13)?
- B6-6. [reasoning][NEW] Must agent sessions join the common recovery point, or do you accept a journal-rebuild fallback proved by Gate C (A18)?
- B6-7. [reasoning][NEW] Do you require fresh web step-up for Go, Force, Change Request and Waiver approvals, accepting the measured extra minutes (A11)?
- [inspected] Not read: no live store, runtime spike, pilot, host binary or test result; not every predecessor/research file. I did not intentionally open barred 05/10; one broad grep incidentally surfaced one line from each, unused.
FLEET-DONE m2-tamheedlight-202612031651-9sh1 ok
