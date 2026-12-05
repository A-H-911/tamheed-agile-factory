# SP1 server core: design

Status: DRAFT for the operator, revision 7 [D-252]. Revision 2 followed an independent review, and section 9 holds the dispositions. Revision 3 applies D-245 and D-246. Revision 4 applies D-248. Revision 5 applies D-250 [D-250]. Revision 6 applies D-251 [D-251]. Revision 7 applies D-252 [D-252]. Revision 8 applies D-253 [D-253]: `(D-253, Fn)` cites row Fn of `../13-spikes/batch6.md`, section "Rulings", never a D-248 row or a row of this design. Step 3 of PD H.6.
Template: `00-template.md`. Flows: `00-flow-register.md`. Coverage lists: `00-completeness.md`.
This design cites rules. It restates none. `[new Un]` marks a sentence that no source supports. Section 8 holds row Un. `(D-237 Un)` cites the D-237 ruling of row Un that settles a sentence. "See 8.3 (Qn)" cites a row of the addendum in section 8.3, which holds the SP1 work that D-240 and D-241 add.
`(D-245, Xn)` cites row Xn of the second ruling batch (`../11-constraints/batch.md`, section "Rulings"). That batch rules the consequences of D-242, the four product-wide constraints. `(D-246)` cites the feedback server rulings (the N6 lines of that batch). "See 8.4 (Xn)" cites a row of the addendum in section 8.4, which holds the SP1 work that D-245 and D-246 add or change.
`(D-248, Xn)` cites row Xn of the third ruling batch (`../11-constraints/batch3.md`, section "Rulings"). Its row ids C1 to C13, F1 to F8 and G1 to G30 are never findings, conflicts or calls of other files. "See 8.5 (Xn)" cites a row of the addendum in section 8.5, which holds the SP1 work that D-248 adds or changes.
`(D-250, Xn)` cites row Xn of the fourth ruling batch (`../11-constraints/batch4.md`, Parts A to D and section "Rulings"). `(D-250, SP7 Un)` cites row Un of SP7 section 8.1 as that batch rules it. The D-250 row ids B4-n, SP7 Un, Hn and Nn are never rows of this design. D-250 adds no addendum section: the changed text sits in the rows it changes [D-250].
`(D-251, Jn)` cites ruling Jn of `../11-constraints/apply-gaps-4.md`, section "Rulings (operator, 2026-12-05)". Its ids J1 to J4 and K1 are never rows of this design. D-251 adds no addendum section [D-251].
`(D-252, Xn)` and `(D-252, Pn)` cite row Xn or Pn of the fifth ruling batch, the consumer agent (`../12-consumer/batch5.md`, Parts A and B and section "Rulings"). Its ids X1 to X8 and P1 to P18 are never rows of this design, and never the D-245 rows X1 to X7 of 8.4. D-252 adds no addendum section: the changed text sits in the rows it changes [D-252]. `(D-252, L1)` and `(D-252, L2)` cite the gap rulings L1 and L2 of D-252 (`../12-consumer/apply-gaps-5.md`, section "Rulings"), never D-245 (L1). Points marked "Resolved by the D-252 apply (Mn)" follow the Mechanical table of that file [D-252]. "Session quarantine" (D-252, P8) is a state of a host session, not the `quarantine/` folder of 3.1 [D-252].
SP1 is sub-project 1 of D-99. The process model it runs is CONFIRMED (D-150). The decision log wins over this design (PD 00).

## 1. Scope

### 1.1 What SP1 builds

| Part | What SP1 does | Where the rule lives | Decisions |
|---|---|---|---|
| Store | One SQLite file per project, one server catalog, one writer task per project, read-only readers, a role authorizer, schema version per file, migrate at open after a copy | PD C.2.2, G.1, F.11 Store schema, [call K4] | F-02, F-05, D-05, D-09, D-25, D-82, D-31, D-121 R10, F-17 |
| Transactions | One command commits in one transaction or not at all: a move with its revision, links, journal events and claim, membership and approval rows (PM §9); an `items_batch` (F.2.3); a batch approval answer with its re-check (D-192 M13) | PM §9, F.2.3, PM §9.1 | D-31, D-192 |
| Cross-file operations | One operation id for a write to the catalog and a project store; resume from the id | PD C.2.2, PM §9 | D-218 |
| Process engine | Types, fields, states, transitions, links and kinds as template data; revision checks; cross-item rules re-checked in the same transaction | PM §3, §4, §5, PD C.2.1, [call K2] | F-04, D-23, D-36, D-46, D-61, D-62, D-79, D-84, D-86, D-93, D-94, D-95, D-97, D-110, D-111, D-112, D-137, D-144, D-149, D-228, D-39 |
| Bugs and causes | Placement, membership and Final Cause rules | PM §7.1, §7.2 | D-44, D-45, D-64, D-88, D-89, D-90 |
| Units, backlog, iterations | Hours, capacity, velocity from baselines, one ranked backlog, Flow or Sprint mode, fixed sprint length, seal levels, away-plan application, Product Goal, restructuring cap and undo, no named teams (PD A.4) | PM §2.1, §6.1 to §6.3, §6.2.1, §6.8 | D-51, D-77, D-115, D-143, D-73, D-75, D-76, D-72, D-109, D-198, D-201, D-199, D-50 |
| Approval records and their checks | Request states, content hash, first answer wins, batch re-check, revoke as inverse move, chat capture intake; the engine refuses an approval move without a live record. The approval service (request policy, sets, re-ask, notices) is SP2. The server keeps the 12-hour chat delegation record. The operator grants it in the web UI after a fresh sign-in, for one machine. Nothing on the machine holds it. Before the dialog shows, the connector's pre-check asks the server whether the question may be answered in chat: a live delegation for this machine, and a request type that is not web-only (AP-FILE, AP-OPS and the other web-only approvals never go to chat). The pre-check is not the authorization: at capture the server checks again the machine, the request, its type, the choices, the revision and the delegation. The delegation ends at 12 hours, at sign-out in the web UI, or by a revoke on the machine's screen (D-252, P2) [D-252] | F.1, PM §4 (codes), §9.1, [call K3] | D-83, D-124, D-211, D-200, D-153, D-252 |
| Rule T and evidence | Per-case results, result order, current Pass, inspection records, agent-reported verdicts, Met evidence | PM §7.3, F.5 | D-85, D-108, D-103, D-114, D-141, D-47, D-186, D-91 |
| Gates and checks | 6 gates, 5 blocking rules, execution-gate, release checks, populations, empty readings, Waiver, AP-FORCE limits, legacy-settled exclusion | PM §8, §6.6 | D-22, D-92, D-96, D-113, D-135, D-183, D-215, D-227, D-232, D-233, D-148 |
| Claims and leases | Code and assignment claims, lease and heartbeat, `Verifying`, fencing exceptions, takeover, parallel merge failure owner, chore claims, flow advice. Each host session is recorded under the machine actor and holds at most one code claim, and each code claim binds its own worktree. Assignment claims have no branch or worktree and never block a session (D-49, D-192 B3, PM §6.4.1). A write from a session that does not hold the claim is refused, by the session id (S14, with the D-241 brief-supplied session id as its fallback). Where no trustworthy session id exists, tracked writes are refused (D-252, X8, read with D-192 B3) [D-252]. A new session on the same machine takes over the Active claim at once only with positive evidence that the old session ended (its session-end event, or the connector's check that its process is gone) or with the old session's explicit handoff. The move is atomic from the expected owner. From then on the server refuses writes and heartbeats from the old session id. With no such evidence, the claim waits for its lease to end or for the operator's forced takeover in the web UI (D-252, P12) [D-252]. In the unattended loop each session, once initialized, picks and claims for itself through the picker, atomically (D-252, P17) [D-252] | PM §6.4, F.2.4 | D-49, D-101, D-102, D-106, D-119, D-187, D-202, D-210, D-252 |
| Journal and git export | Typed append-only journal; deterministic JSONL export; one snapshot writer; one branch per project; push at least hourly and after each write batch | PM §9, PD C.2.3, F.7 | D-03, D-38, D-184, D-182 |
| MCP tools | The read, plan, write, claim, evidence, converse and feedback groups on the server edge; two MCP revisions; stable names. Engine tools for sub-agents stay off MCP (F.2.8). The server is the wall for MCP writes. Each MCP write carries the client's highest seen epoch (a durable high-water mark on the machine), and a server with a lower epoch refuses the write (D-231). This catches a restored older server, which would accept its own epoch. The server also fences by session id and enforces each tool's own claim rules. A lost MCP write reply is reconciled by its request id at the next call (D-121 R15). MCP writes never queue (D-252, P5) [D-252] | F.2, F.11, [call K5] | D-07, D-37, D-87, D-15, D-26, D-48, D-252 |
| Local tools | Governed batch writes under the tool's own token. D-140 replaces D-126 | PD E.3.3 | D-140, D-126 |
| Hook API | The F.4 messages: brief, checks, git ping, heartbeat, agent hours, handoff, capture intake, contract and drift reports, replay. A session sends its initialization and contract report before its first tracked write (D-252, P8) [D-252] | F.4, [call K6] | D-30, D-42, D-71, D-121 R8, D-121 R9, D-252 |
| Session quarantine | The server quarantines a host session whose enforcement-hook self-check failed or is missing: SP1 refuses its claims and writes. With no initialization and contract report before its first tracked write, its writes are refused the same way. Reads, repair, handoff and the rescue push (under its existing rules) stay open. An Active claim of that session is paused. The brief says why, how to repair, and that SP1 cannot stop local file and git writes on that machine. A failed chat-capture check alone only turns chat approval off (D-252, P8). A host version that is not in the floor table, or that fails its enforcement-hook checks, quarantines its sessions until the operator restores a supported host or a compatible signed connector passes its checks (D-252, P6). A connector package mismatch or missing signed data quarantines the session until a repair (D-252, P9). A runtime self-check failure quarantines the session (D-252, X3) [D-252]. A host build older than the floor, and a rollback to an old build, are quarantined the same way; such a build does not run "soft enforced" (D-252, L1) [D-252]. Quarantine is per session id: a new session that passes its checks starts clean. Missing or unverifiable proof keeps the quarantine, also under a new session id. SP1 takes the P9 result from the trusted CLI's own check, bound to the session, not from the connector's report. The trusted CLI is the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240, Q22). Where a write-capable path that hooks cannot see cannot be turned off, SP1 refuses the session's tracked server operations (D-252, P8, P9, P13) [D-252] | batch 5 P8, P6, P9, X3, P13; D-252 L1 | D-252 |
| Health read for sessions | An unauthenticated health read gives the session the "sign-in service down" message for its brief while Keycloak is down. The health screen shows it too (D-252, P1) [D-252] | batch 5 P1 | D-252 |
| Mirror and forge reads | Read-only mirror per repo, deploy key, evidence pins, git events, untracked commits, unknown facts, timer fetch. GitHub with a free account and Forgejo are the two forges, both tested in v1. A spike tests the pull-request flow on Forgejo. Fallback if the spike fails: v1 ships with GitHub only (D-245, N3) | PD C.2.4, PM §6.7 | D-56, D-107, D-146, D-171, D-245 |
| Trusted-run jobs | Job queue, runner protocol, result ingestion, sandbox launcher on the second daemon, trusted candidate build, operator PR check, unverified-merge block. The sandbox stays core (D-245, S5). A repo that needs a platform the machine cannot run is accepted. The affected verification stays blocked and visible until a matching runner registers, on the same machine or another (D-245, M6). Job order is round robin across projects: a free runner takes the next project's oldest job that it can run. Inside one project, jobs run oldest first. A job with no matching runner never holds its project's turn. The lease is atomic (D-250, B4-14) [D-250] | F.5, F.5.1, PD C.2.8, PM §7.3 | D-134, D-151, D-152, D-168, D-177, D-185, D-189, D-245 |
| Release records | Release iterations, candidate manifest, combined run, Go, per-repo promotion rows, partial promotion, unapproved tag, deploy receipts, rollback, version rule, notes | PM §6.5, §6.5.1, §6.6 | D-45, D-52, D-78, D-81, D-123, D-129, D-145, D-169, D-172, D-173, D-175, D-176, D-179, D-180, D-209, D-235, D-236 |
| M1 web page | Approvals in the web from the first claim. The M1 page is the first slice of the one web app, with the Settings area. There is no throwaway page and no parity test (D-245, S10). The F.8 rendering rules apply: sanitized HTML, strict CSP, isolated attachments, CSRF on every change (D-171). English and Arabic (D-19, PD C.2.10). PD C.2.10 holds its M1 feature list (D-237 U4). SP4 builds the web UI from M1, and SP1 the API (D-248, G7) | PD H.1, F.8 | D-12, D-19, D-245, D-248 |
| Operator sign-in | The page needs G.2.1 sign-in from M1: setup code, factors, session, throttling, recovery codes, audit events. Changed by D-245 (K2): Keycloak holds sign-in, the operator role and the proof of a fresh sign-in (D-245, K2). One operator for each installation in v1 (D-245, K9). Factors and lockout: see 8.4 (K8). SP1 keeps its session cookie (Secure, HttpOnly, SameSite=Strict) and its lifetimes (12 hours idle, 7 days at most). Keycloak holds the lockout and the recovery codes (D-248, G20). One step-up counts for 5 minutes (D-248, C5). The single-use code from `up` is the only setup code (D-248, C6). The used-recovery-code list goes (D-248, G13). See 8.5 | PD G.2.1, F.8 sign-in rule | D-192, D-245, D-248 |
| Keycloak identities and token checks | See 8.4 (K1 to K7) and 8.5 (C4, C7, C8). A connector machine stays not linked until both its clients are enrolled, and SP1 refuses a client of a machine that is not fully enrolled. After a crash the same enrolment attempt resumes. Cancel or expiry revokes the clients that did enrol, in either order. If one credential is lost later, the machine returns to not linked until it is enrolled again (D-252, P15) [D-252] | 8.4, 8.5 | D-245, D-248, D-252 |
| Backup destination and its ledger | See 8.4 (M1, M2, M3) and 8.5 (C1, G24) | 8.4, 8.5 | D-245, D-248 |
| Standby add-on | See 8.4 (S1, S2, M4, M5) and 8.5 (C2, G24) | 8.4, 8.5 | D-245, D-248 |
| Setup wizard, settings and secrets | PD F.1 gives the setup wizard, the Settings screens and the secret screens to SP4 [D-245]. SP1 serves the Settings and secret screens through the one F.8 surface. SP1 holds the settings catalog and its API, and SP4 the screens. Each setting also names the component that checks and applies it. The setup and local repair screens work while SP1 is down (D-248, G8). The CLI serves the setup wizard and the local repair screen as a small local page on the machine, so they work while SP1 is down. SP4 builds the screens, SP6 the CLI side (D-249, H9). Before the settings catalog is built, each number is classed: a setting (the operator can change it, with a default), a protocol value (fixed by a contract), a measured fact, or a security floor. Only settings are editable. Protocol values, measured facts and security floors show read-only. A setting with a floor cannot go below it (D-250, N3) [D-250]. See 8.4 (U1 to U5, S9) | 8.4, 8.5, PD F.1 | D-245, D-248, D-249 |
| Generic snapshot import and the switch | See 8.4 (S8). The separate tool loads each preview into a read-only preview project through the import API (D-248, G10). See 8.5 (G10) | 8.4, 8.5 | D-245, D-248 |
| Feedback to the feedback server | The installation sends reports, security reports on a separate route and daily status checks to the SP7 feedback server. SP1 owns the sender and the pull: transport and state. SP2 builds and screens the report text. SP4 owns the screens. SP7 owns the server contract. The feedback server's Keycloak issues the installation's identity (D-248, F2). The pull of accepted reports is in v1 (D-248, C10). Feedback sending is off until the operator turns it on and the installation registers (D-248, F5). The server contract is one versioned contract in the one interface catalog (D-245, L6). The LLD fixes its routes, refusals, request ids and the pull confirm (D-250, SP7 U3). Registration, the recovery code and the destination rule: see 6.1 (Feedback server identity). The pull confirm, owner-only actions, withdrawal, encryption and the quota refusal: see section 5 (D-250) [D-250]. See 8.4 (D-246) and 8.5 (F1, F2, F5, F7, C10, C11) | PD F.1, F.9, 8.4, 8.5 | D-246, D-248 |
| Agent task admission | Authenticate before enqueue, bind the task to its caller, bounded queue, re-check on resume and subscription. Task semantics are SP2 | PD C.2.1, C.5, G.1, F.1 | D-167, D-178 |
| Recovery mechanics | Copies, recovery manifest, epoch, restore, purge, upgrade and rollback on a copy, id reservations, lost-window handling. One machine is the complete default. A backup destination and a standby machine are optional (D-245, S1). See 8.4 (M1 to M5) | PM §9.2, PD G.6, G.6.1, G.7, G.8 | D-127, D-128, D-130, D-155, D-183, D-191, D-193, D-231, D-234, D-236, D-245 |
| Process definition | Generates the PM §4 tables, the E.4 matrix and the F.2.8 Who column (D-229, D-230). It becomes the engine's rule source (D-204) | PD H.6 step 1, F.11 | D-204, D-229, D-230 |
| Acceptance measurement data | The journal sources of PD H.7: operator action events with manual time entries, chat approval dialog times from hook capture, and request and record times for each PR check and post-merge run. The "Verifier-written" flag of a Test Case, derived from the journal (PM §3.12), with the per-release audit and its cap (PM §11). SP1 computes the cohort, the audit sample and the audit list: see 8.3 (Q15). The acceptance measures are one switchable feature, off by default (D-245, S7) | PD H.2, H.7, PM §3.12, §11 | D-181, D-194, D-195, D-207, D-213, D-220, D-226, D-245 |
| Listener | Localhost by default. Remote access is a setting. Tailscale is the supported and recommended way, and a user's own private DNS name and certificate is the other way (D-245, M8). D-160 changes: the product listens on localhost by default, and on the chosen private network address only when remote access is on (D-248, C9) | PD C.3, G.3 | D-160, D-245, D-248 |
| Feedback items | Outbound Feedback items in the catalog, `feedback_propose`. The maintainers' installation pulls accepted reports from the feedback server and creates Inbound Feedback items: see 8.4 (D-246). SP1 makes the Feedback moves on the statuses that the feedback server reports (D-248, F1, F2). See 8.5 (F1, C10) | PM §10, PD C.2.12 | D-63, D-246, D-248 |
| Pause check | See 8.3 (Q29) | 8.3 | D-240 |
| Identity inventory and enrolment | See 8.3 (Q7, Q8, R1) | 8.3 | D-240, D-241 |
| Epoch in answers, home-loss notice (standby add-on only) | See 8.3 (Q1, Q2) | 8.3 | D-240, D-245 |
| Purge holder list | See 8.3 (Q3, R2) | 8.3 | D-240, D-241 |
| SP2 state and inter-agent messages | See 8.3 (Q5, Q6) | 8.3 | D-240 |
| Worker heartbeat watch | See 8.3 (Q13, R5) | 8.3 | D-240, D-241 |
| Feedback observation intake | Reversed in its GitHub parts by D-246. See 8.3 (Q14, R6) and 8.4 (D-246) | 8.3, 8.4 | D-240, D-241, D-246 |
| Cohort and audit read tools, new F.8 areas | See 8.3 (Q15, Q16) | 8.3 | D-240 |
| Archive tag and zip | See 8.3 (Q18, R8) | 8.3 | D-240, D-241 |
| Host-spend record | See 8.3 (Q19) | 8.3 | D-240 |
| Shared scan module, agent state relay, active intervals, code list | See 8.3 (SP2 U14, SP4 U4, SP4 U6, SP4 U12) | 8.3 | D-240 |
| Deploy receipt of the product's own release, import id allocation, cost settle check, switch check | See 8.3 (R10, R11, R15, R14) | 8.3 | D-241 |
| Runner client, weekly readiness check (standby add-on), backup and upgrade operations | See 8.3 (SP6 U2, SP6 U5, SP6 U10) | 8.3 | D-240, D-245 |
| Flow owners | FL-58, FL-59, FL-60 and FL-63: SP1 (D-245, L8) | 8.4 | D-245 |
| Capture retention | Captured prompt and completion text is kept 30 days by default (a setting). Shortening applies to existing captures. Expired text stays expired after a restore (D-248, G30). SP1 runs a daily job that deletes expired captured prompt and completion text (D-249, H10). See 8.5 (G30) | 8.5 | D-248, D-249 |
| Docs and tests | Docs and diagrams in English and Arabic; the G.4 layers for SP1 parts | PD G.4, G.10 | F-07, D-19, D-24, D-32, D-192, D-203 |

- D-121 (family rules R1 to R15) applies to every part. Each row names the rules it uses.
- D-153 approved the access matrix of PD E.4. D-230 leaves 18 E.4 rows that rest on E.2 prose unchecked by the generator. The gate and evidence predicates of PM §7.3 and §8 are hand-coded and checked by the examples (D-231). How the engine codes these beside the generated rights is open [new U32].
- Capability rows (PD D.2): CA-01 (project mode), CA-02, CA-03, CA-04, CA-05, CA-06, CA-07 (rule T), CA-08, CA-09, CA-10, CA-12 (brief, journal), CA-13 (records), CA-14 (export, read tools), CA-16, CA-17, CA-18, CA-19 (write scan), CA-20, CA-21 (upgrades). PD D.2.1: multi-tenant server, A2A edge, claims, iterations, trusted runs, Chore enabler, Product Goal, flow advice, restructuring guard.
- An Active claim has a 30-minute lease. The connector renews an Active code claim by a heartbeat every 5 minutes (D-237 U11, PD C.2.1). The event bus mechanism [new U29] and the mirror fetch interval [new U30] are open. SP1 keeps each consumer's journal position in the catalog, keyed by a stable subscription name, not by a credential, so a key rotation keeps it. The consumer advances it through an engine tool after its effect is done. Each effect deduplicates by event id, so a crash between the effect and the position save repeats nothing (D-250, B4-13). The job order across projects and runners is in the Trusted-run jobs row (D-250, B4-14) [D-250].
- The secret write scan refuses secret patterns on every write; the operator may pass a false positive in the web UI (PM §9.2, [call C78]). It needs no LLM (D-121 R14). Screening of untrusted prose by the Screener is a separate SP2 step (CA-19). Untrusted text that the Screener has not cleared is stored and marked "not screened". It stays out of briefs, prompts and consumer reads until cleared. Exports and backups carry it (D-237 U19, PD G.3).
- Health of the stack: each Docker service has a Compose health check with its native check (pg_isready, Keycloak's health endpoint). SP1 reads the health of the services it already calls and emits `health.changed`. The launcher reports the health of what it runs. SP1 gets no new path into an isolated part (D-250, B4-20) [D-250].

### 1.2 What SP1 does not build

| Part | Owner | Flow |
|---|---|---|
| Approval service: request policy, sets, away plan, re-ask, notices | SP2 (F.1) | FL-29 |
| A2A task semantics, agents, router, budgets, Screener | SP2 (F.1) | FL-06, FL-08, FL-25 |
| Hooks, worktrees, local journal, `connect` client | SP3 | FL-11, FL-28 |
| Full inbox, boards, health screen, OpenTelemetry | SP4 | FL-20, FL-23 |
| The separate tamheed import tool: it reads tamheed, builds the snapshot and the fidelity report, and handles previews and the archive (D-245, S8 follow-up) | SP5 (D-246) | FL-24 |
| The feedback server: reports, triage, status, the public status page | SP7 (D-246) | FL-26, FL-56, FL-65 to FL-70 |
| Images, packages, CLI, pipeline, runner package | SP6 | FL-40, FL-43 |

## 2. Dependencies

### 2.1 Sub-projects

| Sub-project | SP1 needs | SP1 gives | Flows |
|---|---|---|---|
| SP2 | Engine tool calls under agent principals; Verifier verdicts and PR checks; approval requests; the AP-GO re-ask after "Go lost in restore" | Engine tools, events, approval records and checks, job results, task admission, the durable cost record (PD C.2.2) | FL-09, FL-10, FL-17, FL-29, FL-30, FL-33 |
| SP3 | Hook messages with claim id and connector version; queued records with their epoch (D-231); MCP calls. The drift and contract reports from which SP1 marks a connector switch passed (D-237 U9, PD C.2.9). The initialization and contract report of each session before its first tracked write. The client's high-water epoch on each MCP write (D-252, P5, P8) [D-252] | Brief, allow or deny, refusals with next step, lost-window refusal. Session quarantine. The unauthenticated health read (D-252, P1, P8) [D-252] | FL-01 to FL-05, FL-11 to FL-14, FL-34, FL-55 |
| SP4 | Operator actions through F.8 | The one versioned F.8 surface with the application sessions behind the Keycloak sign-in, and CSRF (D-237 U5, PD F.8, D-245 K2); events; the M1 page, which is the first slice of the one web app (D-245, S10). SP4 builds the web UI from M1, SP1 the API (D-248, G7). SP1 holds the settings catalog and its API, SP4 the screens (D-248, G8) | FL-20, FL-22, FL-47, FL-48 |
| SP5 | An F.7 snapshot through the import API (F.1). The API loads it into a new or throwaway project (D-237 U8, PD F.9). The product keeps a generic import of a snapshot into a new project (D-245, S8 follow-up) | Export format; Outbound Feedback items; `feedback.signal` (see 8.3 (Q14)). Changed by D-246: feedback leaves SP5, and PD F.6 removes the `feedback.signal` observation | FL-07, FL-18, FL-24, FL-52 |
| SP6 | Server image, sandbox launcher image, second daemon in the Compose stack, Keycloak and PostgreSQL containers in the stack (D-245, K4), CLI commands `up`, `restore prepare` and `connect --reauth` (F.10, G.2.1). `up` gives the single-use code that creates the first administrator (D-245, U2). It is the only setup code: valid 15 minutes, localhost only, closed after use (D-248, C6) | The server side of restore, token re-issue and sign-in | FL-40, FL-41, FL-43, FL-47, FL-50 |
| SP7 | Accepted reports, which the maintainers' installation pulls, outbound only (D-246). The pull reads accepted ordinary reports only, never security reports (D-250, SP7 U5) [D-250]. The pull is in v1. Each accepted report is imported once by its stable report id, also after a crash (D-248, C10). The server keeps an accepted report available until the installation confirms a durable import, and sends it again until then (D-250, SP7 U3) [D-250]. The installation's identity, which the feedback server's Keycloak issues (D-248, F2). The server contract, which SP7 owns (D-248, F2) | Reports, security reports on a separate route, daily status checks, and the one registration of the installation (PD F.1, F.9, D-246). SP1 owns the sender and the pull: transport and state (D-248, F2) | FL-65 to FL-69 |

- One machine is the complete default. A backup destination and a standby machine are optional (D-245, S1). A standby machine is an optional add-on that turns on the off-home receiver, the watch, the outage notice, the restore target and the readiness check (D-245, S1). The standby add-on is designed in v1. It does not gate the one-machine M1 (D-245, S2).
- With the standby add-on, SP1 owns the standby process: the record receiver, the copies and the heartbeat watch. SP6 packages it. SP4 shows its state (D-237 U1, PD C.2.13, F.1). SP1 owns the weekly readiness check: see 8.3 (SP6 U5).
- The feedback flows FL-26, FL-53 and FL-56 have no SP5 part after D-246. See the register for their owners.
- SP1 runs the trusted build as a sandbox launcher job. SP1 reads the deployed digest on the target for an observed receipt. SP2 requests the build and records the receipt. SP6 ships the launcher image (D-237 U20, PD C.2.8). For the product's own release, see 8.3 (R10).
- D-180's promotion records belong to SP1 and SP2. SP6's part is the launcher image (D-237 U18, U20, PD H.6 row 2).

### 2.2 Spikes

| Spike | What it settles in SP1 | Gates |
|---|---|---|
| S11 SQLite runtime probe | Authorizer per connection, ATTACH refused, WAL with one writer, online backup API, SQLite version per runtime [new U26] | M1 |
| S9 Sandbox trust limit | The second daemon form and the D-177 limits for the sandbox launcher and the Windows runner identities [new U28]. The spike also runs on the free runtimes (D-245, S3 clarified) | M1 |
| S8 MCP dual revision | One endpoint serves both MCP revisions, or a thin adapter [new U27] | M1 |
| S6 Windows worktrees and line endings | LF export on Windows in the M0 probe; zero-diff round trip in M3 [new U33] | M0, M3 |
| S1 ADK pause and resume | Its fallback keeps approval records independent of the conversation. SP1 records already are ([call K3]) | M2 |
| S2 ADK SQLite session store | Sessions stay outside SP1 backups ([call C126]). A fallback store on the D-25 schema is SP2's | M2 |
| Keycloak MCP sign-in in Claude Code and OpenCode | Whether machine clients hold Keycloak identities. Fallback if the spike fails on Claude Code: only its MCP path falls back to a server-issued token (D-245, K1). Its approval hook, the other host and the runners keep Keycloak identities (D-248, C7). On OpenCode: native OAuth with Keycloak first, else a proved short-lived token that the connector delivers and renews, else OpenCode stays unlinked and its first-built place returns to the operator. Never a static token (D-253, F4). D-252 (X1) cites spike S17 (PD H.4, D-248). S14 stays for session and version binding [D-252] | Before the LLD (D-245, L1) |
| Connector enrolment by device code | A spike proves both flows per host: the two Keycloak clients of each connector, enrolled by Keycloak's device code (D-248, C8). D-252 (X1) names the spike S17 (PD H.4, D-248) [D-252] | Before the LLD (D-245, L1) |
| Keycloak lockout and recovery codes | A spike shows whether Keycloak can enforce the old values: 10 failures in one hour, a 15-minute lock, ten codes. Else Keycloak's documented defaults apply (D-248, G20). D-249 and D-250 (H3) name the spike S20. S20 also records the effective Keycloak password policy. If Keycloak cannot enforce 15 characters, the row returns to the operator. A lower default is never taken silently (D-250, H3) [D-250] | Before the LLD (D-245, L1) |
| S18 | The sign-in token profile carries `auth_time` (D-248, G29) | Before the LLD (D-245, L1) |
| Forgejo pull-request flow | Forgejo as the second forge in v1. Fallback if the spike fails: v1 ships with GitHub only, and the second forge moves after v1 (D-245, N3) | Before the LLD (D-245, L1) |
- The spikes run first. The LLD is then written on proven ground, with no provisional part (D-245, L1).

## 3. Data owned

### 3.1 Owned: SP1 defines, writes and versions

| Data | Holds | Source |
|---|---|---|
| `catalog.sqlite` | Projects, repos, actors, token hashes, templates, Outbound Feedback, settings, sign-in records. The SP1 deny list (D-245, K1). Keycloak holds sign-in (D-245, K2). The installation records: the replay inbox, the local epoch and the reserved id ranges (D-250, B4-10). Each consumer's journal position, keyed by a stable subscription name (D-250, B4-13) [D-250] | PD C.2.2, C.3, G.2, G.2.1 |
| `store.sqlite` per project | Items, revisions, links, journal, claims, approvals, runs and costs. The project records: candidate manifests and promotion rows. They travel in the F.7 snapshot, and a project purge reaches them (D-250, B4-10) [D-250] | PD C.2.2 |
| Snapshot branch per project | F.7 tables and manifest | F.7, D-184 |
| `mirrors/<repo-id>.git` | Read-only mirror with evidence pins | PD C.2.4, C.3 |
| `quarantine/`, `backups/` | Temp leftovers, newer files after a rollback, copies before risky operations | PD C.3 |
| Journal measurement events | Operator action events with manual time entries, capture times, request and record times (PD H.7) | PD H.7, D-181, D-207 |
| Raw test report files | Kept under their digests | F.5.1. They stay for the life of the project. A purge reaches them (D-237 U16, PD G.8) |
| Copies | Nightly store and pin copies, hourly catalog copy, hourly recovery manifest | PM §9.2. Gate C restores on the same machine from the backup destination (D-245, M5). With the standby add-on, SP1 owns the receiver and the copies (D-237 U1, PD C.2.13, D-245 S1) |
| Ledger on the backup destination | Id high mark, purge records, revocations, epoch (D-245, M1). The backup destination holds the project snapshots, the catalog copy, the recovery manifest and the id ledger. A standby machine, when present, receives copies. When they disagree, the backup destination is authoritative (D-248, G24) | The ledger goes to the backup destination at each event when the destination is reachable. D-234 rules the unreachable case (D-245, M1). Ids come from ranges reserved ahead. A new range waits for the destination's acknowledgment when a destination is set. With no destination, ranges are local. Changing or removing the destination first transfers the id high mark durably (D-248, C1). With the standby add-on, the off-home receiver is on (D-245, S1), and SP1 writes the off-home records to its authenticated endpoint. The endpoint answers each write synchronously (D-237 U2, PD G.2) |

- Revision 2 also listed used recovery codes as an off-home record. The used-recovery-code list goes. K5 voids recovery codes after a restore, and Keycloak keeps its own codes (D-248, G13).
- Captured prompt and completion text in LLM-call rows is kept 30 days by default (a setting). Shortening applies to existing captures. Expired text stays expired after a restore (D-248, G30). SP1 runs a daily job that deletes expired captured prompt and completion text (D-249, H10).
- Project records (candidate manifests, promotion rows) live in the project store. Installation records (the replay inbox, the local epoch, the reserved ranges) live in the catalog. One recovery manifest names each project's snapshot head beside the catalog copy (D-245, X1), so one manifest version restores both together. A restore checks the snapshot digests and reconciles with the ledger before writes resume. A purge also removes the purged project's records from the replay inbox (D-250, B4-10) [D-250].
- The hourly recovery manifest lives on one manifest branch of the snapshot repo. That branch holds digests and refs only (D-237 U15, PD G.6). The recovery manifest holds digests and references only. The catalog copy sits next to it (D-245, X1).
- Table schemas and indexes are open [new U24]. The row shape of each F.7 table is published and versioned under the format version (D-237 U17, PD F.7).

### 3.2 Read only or held for others

| Data | Owner | What SP1 does with it |
|---|---|---|
| A2A task state | SP2 (F.1) | SP1 admits and binds each task before enqueue (PD C.5, D-178). `task_status` runs on the SP1 MCP edge (F.2.6). SP1 stores the task state: see 8.3 (Q6) |
| `sessions.sqlite` per project | SP2 (D-35) | Purge reach only (PM §9.2) |
| Connector local journal | SP3 | Arrives as `replay` messages only |
| Cost policy and amounts | SP2 (PD C.2.6) | SP1 keeps the durable cost record (PD C.2.2). SP1 engine tools reserve and settle paid calls, in one project-store transaction each. SP2 calls them before and after each paid call (D-237 U7, PD F.2.8) |
| Forge state, pull requests | External | Through the forge read token ([call C71]) |
| Keycloak realm and its database | Keycloak and PostgreSQL containers in the stack, or an existing Keycloak (D-245, K4) | SP1 checks Keycloak tokens offline and keeps its own deny list (D-245, K1). The backup holds the Keycloak database and configuration (D-245, K4) |
| Accepted reports on the feedback server | SP7 (D-246) | The maintainers' installation pulls them, outbound only, and creates Inbound Feedback items in the product's project (D-246). Each accepted report is imported once by its stable report id, also after a crash (D-248, C10) |

## 4. Flows

| Flow | SP1 role | Note |
|---|---|---|
| FL-01 to FL-05, FL-07 | Owner, consumer | MCP groups. F.2 common contract. The server is the wall for MCP writes: the high-water epoch, fencing by session id and each tool's claim rules (D-252, P5, X8) [D-252] |
| FL-06 | Endpoint host | SP2 owns the task contract (F.1) |
| FL-09 | Owner, producer | Admission. A full queue refuses with "agent queue full" and a retry time (D-237 U21, PD F.3) |
| FL-10 | Owner, consumer | Engine tools. The Architect proposes Risk Retired through a typed proposal record, which the Verifier's move cites (D-231, D-237 U10, PD F.2.8) |
| FL-11 to FL-14 | Owner, consumer | Hook API, capture and record checks, replay. Session quarantine on a failed or missing self-check (D-252, P8) [D-252] |
| FL-15, FL-16 | Owner, consumer | Runner protocol and ingestion. Runner client: see 8.3 (SP6 U2) |
| FL-17, FL-18, FL-19 | Owner, producer | Events, export, snapshot push |
| FL-20, FL-47 | Owner, producer | SP1 owns the one versioned F.8 surface, the application sessions behind the Keycloak sign-in, and CSRF. SP4 owns the UI (D-237 U5, PD F.8). Keycloak holds sign-in, the operator role and the proof of a fresh sign-in (D-245, K2). One step-up counts for 5 minutes. A token refresh never restarts the window (D-248, C5) |
| FL-22 | Owner, producer of the API | The M1 page (D-237 U4, PD C.2.10). It is the first slice of the one web app, with the Settings area (D-245, S10). SP4 builds the web UI from M1, SP1 the API (D-248, G7) |
| FL-23 | Producer | Events carry project id, item ids, actor, revision and codes (F.6). Telemetry carries ids and measures under an allowlist (PD G.5). SP4 owns the export |
| FL-24 | Consumer | The import API takes an F.7 snapshot (D-237 U8, PD F.9). Import id allocation: see 8.3 (R11). The separate tool loads each preview into a read-only preview project through the import API, with the D-240 Q17 isolation and purge rules and D-241 R12. The final import is AP-OPS through the API (D-248, G10). The product keeps the final-import baseline (source commit, snapshot digest, fidelity report) and each comparison result as records of the project in the migration area. The project's purge reaches them, and the backup carries them. They are generic import evidence keyed by an import id, not a tamheed-specific API. The tool reads them only with an explicit read permission (D-250, B4-18) [D-250] |
| FL-25 | Producer | Untrusted text to the Screener. Uncleared text is stored, marked and kept from briefs, prompts and consumer reads (D-237 U19, PD G.3) |
| FL-26, FL-53 | Not owner | D-246 reverses the GitHub filing. SP7 designs and builds the feedback server (D-246). SP1 keeps the read credentials only (D-237 U6, PD F.1). A security report takes its own move on the encrypted route, never the ordinary filing move. AP-FILE approves the exact redacted text and the private destination before encryption (D-248, C11) |
| FL-27, FL-28 | Owner, consumer | Forge reads; repo link and intake. Unfamiliar code needs an explicit trust choice at repo intake (D-245, S5) |
| FL-29 | Records | SP2 owns orchestration (F.1) |
| FL-30 | Owner, store | SP1 engine tools reserve and settle, one project-store transaction each (D-237 U7, PD F.2.8). Settle check: see 8.3 (R15) |
| FL-32 | Owner | Promotion rows. PD F.6 and F.8 carry the row states. F.2.8 carries the `deploy_record` part (D-237 U3) |
| FL-33, FL-34 | Owner, producer | PD F.6 and F.8 carry Go lost in restore. F.2.4 and F.4 carry the lost-window claim refusal (D-237 U3) |
| FL-35, FL-55 | Owner | Server fencing and queued-record provenance. PD F.2, F.4 and F.5 carry both. Live calls carry no epoch (D-237 U3). Epoch in answers: see 8.3 (Q1, R1). Changed by D-252 (P5): each MCP write carries the client's highest seen epoch, and a server with a lower epoch refuses it [D-252] |
| FL-36 | Owner, producer | Standby add-on only (D-245, S1). SP1 owns the heartbeat watch (D-237 U1, PD C.2.13). Notice channel: see 8.3 (Q2). On one machine there is no outage notice (D-245, M4). The two-machine drill is the standby add-on's exit test (D-248, C2) |
| FL-37, FL-38 | Owner, producer | The ledger goes to the backup destination (D-245, M1). With the standby add-on, SP1 owns the record receiver and the copies (D-237 U1, PD C.2.13, D-245 S1). A new id range waits for the destination's acknowledgment when a destination is set (D-248, C1). When the backup destination and the standby disagree, the backup destination is authoritative (D-248, G24) |
| FL-39 | Owner, producer | Standby add-on only (D-245, S1). See 8.3 (SP6 U5) |
| FL-40, FL-41, FL-46 | Owner, consumer | Restore, re-issue, isolation. Activation needs the operator's confirmation and a probe that finds no answer at the old address (D-237 U22, PD G.6.1). M3 repeats the one-machine restore drill with real connectors. The drill record keeps everything except the outage notice (D-248, C2, G25) |
| FL-42, FL-49 | Owner | Risky operations; purge reach. SP1 sends one purge command to each holder. The purge completes only when every holder confirms (D-237 U23, PD G.8). Holder list: see 8.3 (Q3, R2) |
| FL-43 | Consumer | Server and sandbox launcher images (F.10) |
| FL-44, FL-45, FL-48, FL-54 | Owner, producer | Definition version, brief, token revocation, compatibility handshakes. Identity inventory and enrolment: see 8.3 (Q7, Q8) and 8.4 (K1) |
| FL-50, FL-51 | Owner | SP1 runs the trusted build as a sandbox launcher job and reads the deployed digest on the target (D-237 U20, PD C.2.8). The product's own release: see 8.3 (R10) |
| FL-52 | Owner, consumer | SP1 marks the switch passed when the connector's drift and contract reports show the approved files (D-237 U9, PD C.2.9). Switch check: see 8.3 (R14). Claims stay blocked until a fresh session shows that the old note does not come back (D-252, X4) [D-252] |
| FL-56 | Not owner | D-246 reverses the GitHub parts of Q14 and R6. See 8.3 (Q14, R6) |
| FL-57 | Watch | See 8.3 (Q13, R5). Owner SP2 (D-245, L8) |
| FL-58 | Owner, store, relay | See 8.3 (Q5, SP4 U4). Owner SP1 (D-245, L8) |
| FL-59 | Owner, consumer, store | See 8.3 (Q19). Owner SP1 (D-245, L8) |
| FL-60 | Owner, consumer, store | See 8.3 (SP4 U6). Owner SP1 (D-245, L8) |
| FL-61, FL-62 | Owner | See 8.3 (SP6 U10) |
| FL-63 | Owner, consumer | A CI token writes test results only (SP6 U15, D-240). Owner SP1 (D-245, L8) |
| FL-64 | Mirror reader, store | See 8.3 (Q18, R8) |
| FL-65 to FL-68 | Producer | Reports, daily status checks, the one registration, security reports on a separate route (PD F.1, F.9, D-246). SP1 owns the sender: transport and state. SP7 owns the server contract (D-248, F2). See 8.5 (F1, F2, F5, F7, C11) |
| FL-69 | Consumer on the maintainers' installation. Owner of the pull: transport and state | The maintainers' installation pulls accepted reports, outbound only, and creates Inbound Feedback items in the product's project (PD F.9, D-246). SP1 owns the pull: transport and state. SP7 owns the server contract (D-248, F2). The pull reads accepted ordinary reports only, never security reports (D-250, SP7 U5) [D-250]. The pull is in v1. Each accepted report is imported once by its stable report id, also after a crash (D-248, C10). The installation confirms each durable import. Until then the server keeps the accepted report available and sends it again (D-250, SP7 U3) [D-250] |
| FL-71 | Not owner | PD F.1 gives the setup wizard to SP4 [D-245]. See 8.4 (U2) |
| FL-79 to FL-81 | Server side | Connector upgrade, `unlink` and `uninstall`. SP1 is the server side of these exchanges. Owner SP3 (D-252, P6, P7) [D-252] |
| FL-72 | Owner, consumer | The token check against Keycloak, the offline check and the deny list (PD F.1, D-245). See 8.4 (K1, K3) and 8.5 (C7, C8). SP1 refuses a client of a machine that is not fully enrolled (D-252, P15) [D-252] |
| FL-73 | Owner, consumer | The server accepts a captured answer only with the operator's Keycloak delegation for that machine (PD F.4, D-245). See 8.4 (K6) and 8.5 (C4). The server keeps the delegation, answers the pre-check, and checks again at capture (D-252, P2) [D-252] |

## 5. Failure behaviour per boundary

| Boundary | Failure | Rule |
|---|---|---|
| Any SP1 boundary | Refuse with the boundary name and the last good contact | D-121 R8, PM §9.2 |
| Calls below the connector floor | Claims, writes and chat approvals refused, "update the connector". Reads stay open | F.2, D-121 R8, PM §6.4.2 |
| Older tool listing; renamed tool | "tools changed, restart the host session"; "renamed to X" for one minor version | F.11, [call C76] |
| Hook protocol, export reader, store file version | Hook path serves the current and previous major; export readers accept two majors; a newer store file is refused | F.11 |
| Runner below the runner floor | Receives no jobs | F.11 |
| Stale revision on any member of a command | The whole command refused; nothing commits | D-31, PM §9, F.2.3 |
| Write on a claim that is not Active | Refused, except the four listed writes | PM §6.4.2, D-121 R4, [call C117] |
| Server outage | Leases freeze | D-121 R4 |
| Connector unreachable | The connector decides: block by default, or queue facts | D-11, D-14. Claims and approvals never queue (D-121 R9) |
| Replay after an outage | Only the facts that the connector records apply. MCP writes never enter the journal [D-252] | D-121 R9, D-252 (P5) |
| Queued record with a lower epoch | Accepted into the replay inbox; evidence only after review | D-231, PM §9.2 |
| Returning former home server | Fenced: no write, claim or approval; connectors, runners and the standby machine refuse it | [call C125], D-245 (S1) |
| Hook capture mismatch | Chat approval refused for that request; web approval | D-171, PM §9.1 |
| Late, stale or void answer | Recorded, never applied | D-121 R6 |
| Batch answer with one failed check | No item applies | D-192 M13 |
| Agent queue full | Refused in the D-121 R8 form, with "agent queue full" and a retry time | D-237 U21, PD F.3 |
| Task resume or stream subscription | Tenant and actor checked again | D-171, PD G.1 |
| Agent worker stall | Engine, hooks, approvals and the web page stay up | D-167 |
| Runner report for another job, commit or token | Refused | F.5 |
| Report with another manifest or digest | Refused | D-175 |
| Repeated report | Idempotent | D-121 R15 |
| Non-zero exit code, report parse error, empty report on a job with cases | Failed job, never Pass | F.5.1 |
| Missing, skipped, duplicate or unmapped ref | Unproven, never Pass | F.5.1, D-171 |
| Fetch failure, expired deploy key, forge API error | Fails closed; moves that read git wait | PM §6.7, [call C71] |
| Unobservable git fact | Recorded as unknown, never proof | D-171 |
| Snapshot push with a lost acknowledgment | The remote is checked for the request id before a retry | D-121 R15, PD G.6 |
| Snapshot age over 1 hour | Health and brief warn | D-182, D-192 |
| Recovery promise | The promise follows the newest complete copy that passed a check. No backup destination: no protection against machine loss. The 4-hour target shows only with a tested standby | D-245 (M3) |
| No backup destination | The install runs, with a permanent warning | D-245 (M2) |
| Restore with no trusted ledger | The restore opens a new id namespace and keeps the old ids as aliases. The content stays marked "not reconciled" until the operator confirms the purges and revocations that came after the backup | D-245 (M2) |
| Secret pattern in a write | Write refused; the operator may pass a false positive in the web UI | PM §9.2, [call C78] |
| Corrupt store | Only its project goes offline | [call C77] |
| Disk full | Server read-only; operator told | [call C77] |
| Backup destination unreachable: id reservation | Ids from the range reserved ahead. The server uses the range it has, and refuses new items when that range runs out | D-234, D-245 (M1), D-248 (C1) |
| Backup destination changed or removed | The server first transfers the id high mark durably | D-248 (C1) |
| No backup destination: id reservation | Ranges are local | D-248 (C1) |
| Backup destination and standby disagree | The backup destination is authoritative | D-248 (G24) |
| Backup destination unreachable: purge | The purge waits | D-234, D-245 (M1) |
| Backup destination unreachable: revocation | Applies at once; shows "not yet off-site" until written | D-234, PM §9.2, D-245 (M1) |
| Reserved id range exhausted | New items refused, "id reservation needs the backup destination" (D-248, C1) | D-236. A range holds 1000 ids. The server reserves the next range at half use (D-237 U12, PD C.2.13) |
| Standby add-on: no standby machine after failover | Health and brief show "no second machine" daily | D-234, D-245 (S1) |
| Platform that the machine cannot run | The project is accepted. The affected verification stays blocked and visible until a matching runner registers, on the same machine or another | D-245 (M6) |
| Claim from the lost window | "claim unknown after restore, claim again" | D-234 |
| Release tag after a restore | "Go lost in restore" only when the tag is on the exact tested commit of a candidate whose AP-GO was pending at the backup point; AP-GO is asked again for the same manifest. Any other tag, or a refusal, takes the unapproved-tag path | D-235, D-209, PM §6.5 |
| Manifest selection at restore | The newest manifest whose every part is present and whose digests verify. With none such, no staging copy is built | D-234, PM §9.2 |
| Activation | The purge-record check runs before activation, whatever the digests show | PD G.6, D-128 |
| Restore before writes resume | When a trusted ledger exists, the restore checks the snapshot digests and reconciles with the ledger before writes resume [D-250]. With no trusted ledger, the row "Restore with no trusted ledger" applies (D-245, M2) [D-250] | D-245 (M2), D-250 (B4-10) |
| Purge of a project with records in the replay inbox | The purge also removes the purged project's records from the replay inbox [D-250] | D-250 (B4-10) |
| Home server still answers at restore | The operator powers it off or cuts it first (G.6.1 step 2). Activation needs both the operator's confirmation in the AP-OPS request and a probe that finds no answer at the old address | D-237 U22, PD G.6.1 |
| Promotion row in Main advanced past the stall time | Scrum Master waiting list | D-235. The stall time is the project stall time of PM §6.4.1 (D-237 U13, PM §6.5) |
| Purge with a queued snapshot push | Every queued push is invalidated; the one writer applies the rewrite alone | PD G.8, D-171 |
| Purge holder fails | The purge stays open and the server retries. It completes only when every holder confirms | D-237 U23, PD G.8 |
| Connector switch not passed or failed | Claims on the repo's items refused. Changed by D-252 (X4): the switch mode disables the tamheed plugin under the AP-PROC approval, and claims stay blocked until a fresh session shows that the old note does not come back. A failed switch restores the old plugin state [D-252] | PD H.3.1, PM §6.5, D-208, D-252 (X4) |
| Token revocation | The actor's claims end with reason Revoked | PD G.2, [call C65] |
| Deny that SP1 commits | Immediate | D-245 (K3) |
| Revoke made only in Keycloak | Lasts until the token expires. Machine tokens live 5 minutes | D-245 (K3) |
| Keycloak down for longer than the token life | Hooks stop. While the server is up, an unexpired, non-denied token keeps working, since SP1 checks tokens offline. After it expires, the session is fail-closed: no claim, no write, no tracked work. Claims and approvals never queue. The "queue facts" outage level is not used, because the server is reachable. A chat answer that cannot be captured waits in the web inbox. An unauthenticated health read gives the session the "sign-in service down" message for its brief, and the health screen shows it too. The Active claim's heartbeat stops, so its lease runs out as ruled [D-252] | D-245 (K1), D-252 (P1) |
| Enforcement-hook self-check failed or missing | Session quarantine: SP1 refuses the session's claims and writes. Reads, repair, handoff and the rescue push stay open. An Active claim of that session is paused [D-252] | D-252 (P8) |
| No initialization and contract report before the first tracked write | Writes refused as in session quarantine [D-252] | D-252 (P8) |
| Host version not in the floor table, or failing its enforcement-hook checks | Its sessions are in session quarantine until the operator restores a supported host or a compatible signed connector passes its checks [D-252] | D-252 (P6) |
| Host build older than the floor, or a rollback to an old build | Session quarantine, held by SP1: reads, repair, handoff and the rescue push stay open, and an Active claim pauses. A failure of the chat-capture check alone only turns chat approval off [D-252] | D-252 (L1, P8) |
| Connector package mismatch, or signed data missing | Session quarantine until a repair [D-252] | D-252 (P9) |
| MCP write whose high-water epoch is higher than the server's epoch | Refused. This catches a restored older server [D-252] | D-252 (P5), D-231 |
| MCP write to a tool that needs an existing claim, from a session that does not hold that claim | Refused, by the session id. A tool that takes a new claim needs no existing one; each tool's own claim rules apply. The session and epoch checks apply to every MCP write [D-252] | D-252 (X8, read with D-192 B3; P5) |
| No trustworthy session id | Tracked writes refused [D-252] | D-252 (X8, read with D-192 B3) |
| Lost MCP write reply | The next call reconciles it by its request id. It is never reported as "not sent" [D-252] | D-252 (P5), D-121 R15 |
| New session on the same machine asks for the Active claim | The claim moves at once, atomically from the expected owner, only with proof that the old session ended or with its handoff. Then writes and heartbeats from the old session id are refused. Else the claim waits for its lease to end or for the operator's forced takeover in the web UI [D-252] | D-252 (P12) |
| Client of a machine that is not fully enrolled | Refused. The machine stays not linked until both clients are enrolled. Cancel or expiry revokes the clients that did enrol, in either order [D-252] | D-252 (P15) |
| Chat pre-check: no live delegation for the machine, or a web-only request type | The question goes to the web inbox. The server checks again at capture: the machine, the request, its type, the choices, the revision and the delegation [D-252] | D-252 (P2) |
| Sign-in failures | Lock after 10 failures in one hour; ntfy tells the operator. Changed by D-245 (K8): Keycloak's own factors, with lockout on. The phone notice on a sign-in lock stays, when push is on. Keycloak holds the lockout and the recovery codes at the old values (10 failures in one hour, a 15-minute lock, ten codes) where a spike shows that Keycloak can enforce them, else at Keycloak's documented defaults (30 failures, a wait up to 15 minutes, a reset after 12 hours, 12 codes) (D-248, G20) | PD G.2.1, D-245 (K8), D-248 (G20) |
| Keycloak cannot step up for a factor | A full sign-in again | D-245 (K7) |
| Step-up older than 5 minutes | A new step-up is needed. A token refresh never restarts the window | D-248 (C5) |
| Setup code | Valid 15 minutes, localhost only, closed after use. It is the only setup code | D-248 (C6) |
| Session lifetimes | The session cookie is Secure, HttpOnly and SameSite=Strict. It ends after 12 hours idle, and after 7 days at most | D-248 (G20) |
| MCP sign-in spike fails on one host | On Claude Code, only its MCP path falls back to a server-issued token. Its approval hook, the other host and the runners keep Keycloak identities (D-248, C7). On OpenCode: native OAuth with Keycloak first, else a proved short-lived token that the connector delivers and renews, else OpenCode stays unlinked and its first-built place returns to the operator. Never a static token (D-253, F4). | D-248 (C7), D-253 (F4) |
| Existing Keycloak without administrator rights on its own realm | The setup refuses and says why | D-245 (K4) |
| Chat answer when the operator's delegation for that machine has expired | The approval waits in the web inbox | D-245 (K6) |
| Chat answer after expiry, sign-out or revocation of the delegation, or with a text mismatch | The question goes to the web inbox. Each answer is bound to its exact request, choices and revision. The delegation never lets an agent approve | D-248 (C4) |
| Sign-in after a restore | Every session ends. Every machine client enrols again. Recovery codes are void. The first access needs the local reset with OS access. The operator enrols a new factor | D-245 (K5) |
| Failed upgrade | Fix forward; roll back only when the store is unreadable | D-130 |
| Heartbeat watch | Standby add-on only (D-245, S1). The home server sends its heartbeat every minute. The standby machine sends the outage notice after 5 missed heartbeats | D-237 U14, PD G.5 |
| Outage on one machine | No outage notice. The next start reports the last-seen time and the restart time | D-245 (M4) |
| Ledger transport | Reachable: the server waits for a durable acknowledgment before it issues ids (D-245, M1). Changed by D-248 (C1): ids come from ranges reserved ahead, and a new range waits for the destination's acknowledgment. With the standby add-on, the endpoint answers each write synchronously, before the record takes effect. Unreachable: each record class follows PM §9.2 | D-234, D-237 U2, PD G.2 |
| Readiness check | Standby add-on only (D-245, S1). No failure rule beyond PM §9.2 | PM §9.2, D-236 |
| M1 web page | D-121 R8 | Technology: TypeScript, as D-33 (D-240, Q28) |
| Call of a paused agent | See 8.3 (Q29) | D-240 |
| Worker heartbeat stops | See 8.3 (Q13, R5) | D-240, D-241 |
| Purge holder lost or destroyed | See 8.3 (R2) | D-241 |
| Duplicate or older feedback observation | See 8.3 (R6). D-246 reverses its GitHub parts. An older or repeated status never undoes a newer one (D-248, F1) | D-241, D-246, D-248 |
| Feedback sending off | Nothing is sent until the operator turns sending on and the installation registers. Turning it off stops dispatch and retries at once and shows pending reports. Sending to a changed destination needs a confirmation. The confirmation shows the old and the new address and the number of reports waiting (D-249, H12). A report in Filing Pending can be withdrawn at any time, with sending on or off (D-249, H5; D-251, K1). The withdrawal cancels its queued dispatch and retries in the same step. A later status poll never reopens it. If the server refuses the withdrawal, the screen shows "withdrawn here; server withdrawal refused" with a way to resolve it [D-251]. The withdrawal is local at once. "It never leaves the installation" holds only for a report that was never sent. When a send was tried and its reply was lost, the installation checks the server by request id at the next contact. Only if the server got the report does the installation withdraw it there. For such a report the screen says "withdrawn here, and on the server at the next contact". A report that was never sent shows "withdrawn", with no server step (D-250, SP7 U8 with H5) [D-250] | D-248 (F5), D-249 (H5, H12), D-250 (SP7 U8, H5) |
| Server address changed | A changed server address needs a new registration. A queued report goes only to the destination and security key it was approved for [D-250]. After the new registration, the H12 confirmation approves the move of the waiting ordinary reports to the new address. A waiting security report moves only if the key fingerprint is unchanged. A report whose send to the old server had a lost reply is first checked with the old server, so its history does not split. The approved key is the approved key file of the release (D-251, J1, J2) [D-251] | D-250 (SP7 U17), D-251 (J1, J2) |
| Verify, reopen or withdraw on the server | Each goes through an owner-only route on the server (D-248, F1). Each action carries an action id and the status it expects. If a maintainer changed the status first, the server refuses the action with "status changed, reload" [D-250] | D-250 (SP7 U8) |
| Server busy near a quota limit | The server refuses new reports with "server busy, try after <date>". The installation keeps the reports and retries after that date. If the provider cuts the address first, the installation shows "unreachable" and keeps the reports [D-250] | D-250 (SP7 U15) |
| Daily report limit reached | The server refuses the 51st report of a day. The installation keeps it and retries with the same request id at the reset time that the server gives, not at local midnight. The backlog shows. No retry when sending is off or the report is withdrawn (D-251, J3) [D-251] | D-246, D-251 (J3) |
| Report retry with the same request id | An identical retry returns the first receipt. Different text under the same request id is refused and needs a new AP-FILE approval and a new request id. An encrypted security report retries its stored encrypted bytes | D-248 (F7) |
| Security report: failed encryption or refused receipt | The report stays pending | D-248 (C11) |
| Security report: encryption | The installation encrypts a security report with age to every key in the versioned key file of the product repo. The file lists two or more security public keys. Each release pins the file's fingerprint. Each report names the key file version [D-250] | D-250 (SP7 U10) |
| Security report: key file version revoked | The server refuses the revoked version at once. The installation keeps its reports until the release with the new key is installed. A report refused for a revoked key is encrypted again under a new request id, because one request id always sends the same bytes (D-248, F7). After a normal rotation the server accepts the old version for a set period, a setting [D-250]. Encrypting the report again needs no new AP-FILE approval. It uses only a verified pinned key file. The report's history records the old and the new key fingerprints. Never plaintext, never the old key (D-251, J2) [D-251] | D-250 (SP7 U10), D-251 (J2) |
| Security report: key-file check fails | The report stays unsent with "security key check failed", shown on the health screen. A damaged key file is repaired from the signed bundle. A bad or revoked release key needs a new release. A report is never sent with an untrusted key, and there is no manual export (D-251, J4) [D-251] | D-250 (SP7 U10), D-251 (J4) |
| Pull of accepted reports: crash | Each accepted report is imported once by its stable report id. The server keeps an accepted report available until the installation confirms a durable import, and sends it again until then (D-250, SP7 U3) [D-250] | D-248 (C10), D-250 (SP7 U3) |
| Restore of an installation that reports feedback | Re-registration recovers access to earlier reports (D-248, F2). The proof is the one-time recovery code that the operator saved outside the backup. Recovery uses the code up, shows a new code and revokes the old client. Maintainers see the event. Attempts are rate-limited. A lost code means a new registration with no earlier history. The earlier reports stay with the old record, and maintainers still see them (D-250, N1b) [D-250] | D-248 (F2), D-250 (N1, N1b) |
| SP1 down | The setup and local repair screens still work. The CLI serves them as a small local page on the machine (D-249, H9) | D-248 (G8), D-249 (H9) |
| Capture retention shortened | The shorter retention also applies to existing captures. Expired text stays expired after a restore | D-248 (G30) |
| Cost settle call from another principal or task | See 8.3 (R15) | D-241 |

## 6. Security boundary

### 6.1 Walls, tokens and identities

| Wall or token | SP1 enforces | Source |
|---|---|---|
| Token, request, store, connection, authorizer walls | Bind each request to the token's project before any engine call; one file per connection; ATTACH refused | PD G.1, [call K4], S11 |
| Agent worker wall | Tenant and actor re-checked on resume, stream subscription and every delegated engine call | PD G.1, D-171 |
| Mirror wall | A job fetches only its repo's commits, and for a combined job only the artifacts its manifest names by digest | PD G.1, F.5, D-152, D-175 |
| Event and telemetry walls | Events: ids, actor, revision and codes, never titles or text (F.6). Telemetry: ids and measures under an allowlist (PD G.5) | F.6, [call C47], D-192 |
| Export wall | One branch per project; only the server writes | PD G.1, D-184 |
| MCP token | Never approves; never reaches engine tools (F.2.8) | D-26, F.2.8 |
| Approval token | Accepted only on `approval_capture` | D-26, F.4 |
| Local tool token | Read tools and governed batch writes only | D-140 |
| Runner token | `runner_register`, `job_lease`, `job_heartbeat` and `job_report` for its own leased job; `job_fetch` of that job's commits and digest-named artifacts only; no item writes, no store reads | F.5, PD G.2, D-151, D-152 |
| Operator session | Keycloak holds sign-in, the operator role and the proof of a fresh sign-in. SP1 keeps the generated rights matrix and every process rule (D-245, K2). Filing feedback (AP-FILE), the risky operations (AP-OPS) and the lost-holder attestation need a fresh sign-in (D-245, X2). A fresh sign-in is proven by the second factor only (a step-up). With a passkey, one new passkey confirmation proves it. With a password, the TOTP code does. Fallback if Keycloak cannot step up for a factor: a full sign-in again (D-245, K7). One step-up counts for 5 minutes. A token refresh never restarts the window (D-248, C5). The sign-in token profile carries `auth_time`, proved by spike S18 (D-248, G29). SP1 keeps its session cookie (Secure, HttpOnly, SameSite=Strict) and its lifetimes (12 hours idle, 7 days at most) (D-248, G20). After a restore, see 8.4 (K5) | PD G.2.1, D-68, D-171, D-245, D-248 |
| Keycloak identities | Every identity is a Keycloak identity. Machines use the device grant and service accounts. SP1 checks tokens offline and keeps its own deny list. Fallback if the MCP sign-in spike fails on Claude Code: only its MCP path falls back to a server-issued token (D-245, K1). Its approval hook, the other host and the runners keep Keycloak identities (D-248, C7). On OpenCode: native OAuth with Keycloak first, else a proved short-lived token that the connector delivers and renews, else OpenCode stays unlinked and its first-built place returns to the operator. Never a static token (D-253, F4). Machine tokens live 5 minutes (D-245, K3). Each connector keeps two separate credentials, both Keycloak clients, enrolled by Keycloak's device code. The approval credential stays out of MCP. Enrolment also returns the server epoch (D-248, C8). For connectors, tokens come from Keycloak by its device grant: the client keeps the device code, the screen shows the user code, and the operator approves on the signed-in page. Other clients keep Q8 (D-252, X2). SP1 refuses a client of a machine that is not fully enrolled (D-252, P15) [D-252] | D-245, D-248, D-252 |
| Chat answer delegation | A chat answer also needs the operator's Keycloak delegation for that machine, bound to the exact question. The delegation lasts 12 hours (D-245, K6). PM §9.1 is amended: the delegation lets one machine carry the operator's own answers. Each answer is bound to its exact request, choices and revision. Expiry, sign-out, revocation or a text mismatch sends the question to the web inbox. It never lets an agent approve (D-248, C4). The operator grants it in the web UI after a fresh sign-in, for one machine. The server keeps it. Nothing on the machine holds it. The pre-check is not the authorization: at capture the server checks again the machine, the request, its type, the choices, the revision and the delegation (D-252, P2) [D-252] | D-245, D-248, D-252 |
| MCP writes | The server is the wall. Each MCP write carries the client's high-water epoch, and a server with a lower epoch refuses it. The server fences by session id and enforces each tool's own claim rules. Hooks are a second wall (D-252, P5) [D-252] | D-231, D-252 |
| Session id | A write from a session that does not hold the claim is refused, by the session id (S14, with the D-241 brief-supplied session id as its fallback). Where no trustworthy session id exists, tracked writes are refused (D-252, X8, read with D-192 B3) [D-252] | D-241, D-252 |
| Session quarantine | A failed or missing self-check, an unsupported host version or a package mismatch quarantines the session: SP1 refuses its claims and writes. SP1 cannot stop local file and git writes on that machine, and the brief says so (D-252, P8, P6, P9) [D-252] | D-252 |
| Unauthenticated health read | It gives the session the "sign-in service down" message for its brief (D-252, P1) [D-252] | D-252 |
| Feedback server identity | The feedback server's Keycloak issues the installation's identity. SP1 holds the client: transport and state (D-248, F2). The installation's operator starts registration in Settings. The device grant signs it in. SP7 creates one client per installation, never a shared client. New registrations per day have a cap. At the cap new registrations wait, and registered installations are not affected. Fallback if the spike of per-installation client creation (S21, PD H.4) fails: maintainers issue single-use invitation codes (D-250, SP7 U4). The operator enters a code on the same Feedback settings screen that starts registration. At the first registration the installation shows a one-time recovery code once, for the operator to save outside the backup. The installation does not keep the code, so a copy of its backup cannot recover. The code replaces the N1 recovery secret that was kept in the backup (D-250, N1b). A changed server address needs a new registration (D-250, SP7 U17) [D-250] | D-248, D-250 |
| Revocation | Ends the actor's claims with reason Revoked | PD G.2, [call C65] |
| Deploy key and forge read token | Read only | D-56, [call C71] |
| Operator forge token | Replaced by D-246. No operator forge token exists. SP1 keeps the read credentials only. D-246 reverses D-68 and the GitHub parts of Q30 and R7: feedback goes to the feedback server, with no GitHub | PD G.2, D-68, D-237 U6, PD C.2.4, F.1, D-246 |
| Token storage | Hashes only in the catalog; secrets in the keychain or Docker secrets; restore re-issues | PD G.2 |
| Secrets in the UI | A secret can be set, replaced and revoked, and is never shown again. The UI says when a removed secret is still valid at its issuer | D-245 (U4) |
| Listener | Localhost by default. Remote access is a setting. Tailscale is the supported and recommended way, and a user's own private DNS name and certificate is the other way. The product listens on the chosen private network address only when remote access is on. Setup configures and tests TLS, the Keycloak callbacks and passkey re-enrolment for that address (D-248, C9). With Tailscale, setup fetches the certificate itself. With the user's own name, the user supplies the certificate files. SP6 owns the TLS setup (D-249, H11). The isolated attachment origin is a second port on the same host name. It serves attachments only. Each link carries a short-lived signed token. The browser also sends the session cookie to that port. The attachment listener ignores it, and HttpOnly keeps script away from it. The attachment port also sends download-only, a sandbox content policy and no-sniff. The listener is part of the same SP1 service (D-250, B4-8) [D-250] | D-160, D-15, D-245 (M8), D-248 (C9), D-249 (H11), D-250 (B4-8) |
| Identity inventory | See 8.3 (Q7) | D-240 |
| Enrolment | See 8.3 (Q8, R1) | D-240, D-241 |

- With the standby add-on, the server writes off-home records to the standby endpoint with the second-machine token (D-237 U2, PD G.2, D-245 S1).
- The backup destination is private, with access control and encryption (D-245, M1).

### 6.2 G.3 threat rows (keys in `00-completeness.md`)

| Row | SP1 control | Source |
|---|---|---|
| T-01, T-02 | Deterministic paths need no LLM; secret write scan on every write | D-121 R14, [call C78] |
| T-03, T-04 | Capture needs the request id and the shown-text hash | D-121 R6, D-171 |
| T-07 | AP-FILE and AP-OPS refused from chat | D-68, D-121 R13 |
| T-08 | The M1 page takes the F.8 rendering rules | D-171 |
| T-09 | Server process stays up when the worker stalls | D-167 |
| T-10 | `connector.unknown` event; "enforcement unknown since last contact" | D-171, D-178 |
| T-12 | Non-Active claim refusals; rel-unverified-merge blocks Go | PM §6.4.2, D-189 |
| T-13 | Per-case results; unproven cases; only VE or OP verdicts count | D-134, D-141, D-171 |
| T-14 | Unapproved-tag mark blocks deploy record and next Go | D-209, [call C121] |
| T-15 | Epoch raised at restore; lower-epoch server fenced. A server with a lower epoch refuses an MCP write that carries the client's higher high-water epoch (D-252, P5) [D-252] | [call C125], D-252 (P5) |
| T-17 | Manifest binding of Go and receipts; observed only from the target | D-175, D-192, D-218 |
| T-18 | Evidence pins | D-107 |
| T-19 | Launcher on the second daemon, no server volumes | D-168, D-177, S9 |
| T-20 | Write scan; purge with tombstone; rotate first | [call C78], D-128, D-193 |
| T-22 | No LAN listener; tokens on every call. Changed by D-245 (M8): localhost by default, remote access a setting. Changed by D-248 (C9): the product listens on the chosen private network address only when remote access is on. D-252 (P1) adds one unauthenticated health read that gives the "sign-in service down" message [D-252] | D-160, D-245 (M8), D-248 (C9), D-252 (P1) |

## 7. Acceptance tests

| Test | Expected outcome | Source |
|---|---|---|
| H5-01 Authenticated queueing and verdict authority | As PD H.5 row H5-01 | D-178, D-179 |
| H5-02 Restore older than a purge and a revocation | As H5-02 | D-178, D-128 |
| H5-06 Release candidate walk-through | As H5-06. SP1 side: trusted build digest in the manifest, digest-bound artifact fetch, receipt "observed" only from the target | D-175, D-176, PD C.2.8 |
| H5-07 Diverged main at promotion | As H5-07 | D-179 |
| H5-08 Parallel merge failure | As H5-08 | D-210, [call C122] |
| H5-09 Partial promotion with a lost acknowledgment | As H5-09 | D-180, D-235 |
| H5-10 Restore between two tags with AP-GO lost | As H5-10. Negative case: a tag on another commit, or with no AP-GO pending at the backup point, reads "unapproved tag" | D-235, D-209 |
| H5-11 Home-server-loss drill | As H5-11; Gate C uses one scripted client per repo. The two-machine drill is the exit test of the standby add-on (D-245, M5). M3 repeats the one-machine restore drill with real connectors (D-248, C2) | D-182, D-234, D-236, D-248 |
| Drill record | The one-machine drill record keeps the loss, the confirmation, the lost window, the first claim and the last repo able to claim. Only the outage notice drops | D-248 (C2, G25) |
| H5-12 Worktree setup fails after the claim | As H5-12 | F.2.4 |
| H5-14 Restore after an issue in the lost window | As H5-14 | D-183 |
| H5-15 Feedback server end to end | As PD H.5 row H5-15. SP1 side: the sender and the pull, transport and state (D-248, F2) | D-248 (F6) |
| H5-16 Stalled `Verifying` claim | As H5-16. The key was H5-15 before D-248 added the feedback row | D-203, [call C109] |
| M1 exit | As PD H.2 row M1, Gate C included. Gate C is a same-machine restore into isolated staging, with the original fenced (D-245, M5). The standby add-on does not gate M1 (D-245, S2). The standby package leaves the M1 delivery list (D-248, C3) | D-99, D-191, D-248 |
| MCP tool contract tests | Both MCP revisions pass the same tool contract tests | PD G.4, S8 |
| Ingestion fixtures | Each known-bad fixture fails or reads unproven; each known-good fixture, with exit 0 and a valid report, maps to a current Pass | F.5.1, D-192 |
| Export round trip | An idle round trip gives zero diff | [call C37] |
| Isolation suite | Each G.1 wall holds against cross-token reads and ATTACH | D-32, PD G.4 |
| Evidence counterexamples | A merge with only an inspection record is refused; an operator PR check unlocks only the head it names; a CI verdict write is refused | PD G.4, D-185, D-186, D-203 |
| Upgrade, rollback, project move | Rehearsals on copies pass; rollback only on an unreadable store; a move checks counts and gate results | PD G.7, G.10, D-130 |
| Gate examples through the engine [new U35] | Every example in `design/process/examples/` gives its stated answer through the engine | D-183, D-231, D-232, D-233 |
| Prose-defined rights [new U35] | Each of the 18 E.4 rows that D-230 leaves unchecked has a conformance case | D-230 |
| Command atomicity [new U35] | A batch whose last member is stale commits no move, approval effect or journal row | PM §9, F.2.3, D-192 M13 |
| Retraction and tool exposure [new U35] | A same-project actor cannot retract another principal's record; a consumer token cannot call an engine tool | F.2.3, F.2.8, PM §9 |
| Repo link and intake [new U35] | An interrupted link resumes to one AP-PROC-approved link with test command, platform, adapter and report paths, and exactly one Chore enabler | PD C.2.9, D-187, D-218 |
| Operator verification at M1 [new U35] | An operator PR check unlocks only its head; an inspection record never unlocks a merge; a verdict keeps the operator identity | D-185, D-186, PM §6.4.3 |
| Queue admission [new U35] | Saturation gives the queue-full answer; a token revoked between enqueue and resume fails the resume; deterministic tools serve while the worker is down | D-167, D-171, D-178 |
| Revocation [new U35] | A revoked connector token holds no claim afterwards | PD G.2, [call C65] |
| Sign-in [new U35] | Setup code, expiry, throttling and lock, one-use recovery codes, CLI reset, and sign-in on a restored server. Changed by D-245 (K5, K7, K8): Keycloak's own factors with lockout on. A step-up proves a fresh sign-in. After a restore, the first access needs the local reset with OS access. Changed by D-248: the setup code is valid 15 minutes, works only from localhost and closes after use (C6). One step-up counts for 5 minutes, and a token refresh never restarts the window (C5). The cookie flags and the session lifetimes hold (G20) | PD G.2.1, G.4, D-245, D-248 |
| Offline token check | A deny that SP1 commits refuses the next call. A revoke made only in Keycloak holds until the token expires | D-245 (K1, K3) |
| Chat delegation | A chat answer with no live delegation for that machine leaves the approval waiting in the web inbox. Expiry, sign-out, revocation or a text mismatch sends the question to the web inbox (D-248, C4) | D-245 (K6), D-248 (C4) |
| One machine with no backup destination | The install runs and shows a permanent warning. A restore with no trusted ledger opens a new id namespace, keeps the old ids as aliases, and marks the content "not reconciled" | D-245 (M2) |
| Restart report | After an outage on one machine, the next start reports the last-seen time and the restart time | D-245 (M4) |
| Server fencing [new U35] | A returning lower-epoch server takes no write, claim or approval | [call C125] |
| Old runner report [new U35] | A lower-epoch runner report lands in the replay inbox and counts only after review | D-231 |
| Backup destination unreachable [new U35] | Ids come from the reserved range; a purge waits; a revocation applies at once and shows "not yet off-site", then is written after reconnection; an exhausted range refuses new items with "id reservation needs the backup destination" (D-248, C1) | D-234, D-236, D-248 |
| Restore selection and isolation [new U35] | An unverified newest manifest is skipped; with none valid, no staging copy; the purge check runs even when digests verify; a reachable former home blocks activation as U22 rules | D-234, PD G.6, G.6.1 |
| Purge reach [new U35] | A retry after one holder fails completes the purge; a queued pre-purge push never republishes purged content | PD G.8, D-171 |
| Snapshot push [new U35] | Pushes run hourly and after each write batch; a lost acknowledgment is checked on the remote before a retry | D-182, PD G.6 |
| Compatibility handshakes [new U35] | Each F.11 rule gives its stated answer; reads below the connector floor still work | F.11 |
| Lost-window merge [new U35] | The item uses its merge commit and waits in Resolved for current evidence | D-236, D-218 |
| Offline replay [new U35] | Only the facts that the connector records apply. An MCP write never enters the journal. A claim or approval never replays [D-252] | D-121 R9, D-252 (P5) |
| M1 page answers [new U35] | Web and chat compete and the first answer wins; AP-OPS needs a fresh sign-in; a change without a CSRF token is refused | D-12, D-171, PD G.2.1 |
| Weekly readiness check [new U35] | Standby add-on only (D-245, S1). The result shows on the health screen and in the brief | D-236 |
| Verifier-written flag [new U35] | A Test Case that the Verifier created or moved to Ready reads "Verifier-written", from the journal alone | PM §3.12, D-213 |
| Verification wait data [new U35] | Each PR check and post-merge run request has a journal request time and a record time. A pending request stays in the cohort | PD H.7, D-181, D-207 |
| Definition version [new U35] | Each approval, claim and job records the definition version in force | [call C127] |
| Feedback sender and pull | An identical retry returns the first receipt. Different text under the same request id is refused. A crash during the pull imports each accepted ordinary report once, and the pull never reads a security report (D-250, SP7 U5) [D-250]. A failed encryption or a refused receipt leaves a security report pending. The server sends an accepted report again until the installation confirms a durable import. A report refused for a revoked key is encrypted again under a new request id (D-250, SP7 U3, SP7 U10) [D-250]. It needs no new AP-FILE approval (D-251, J2). A refused 51st report of a day is retried with the same request id at the reset time that the server gives (D-251, J3) [D-251] | D-248 (F7, C10, C11), D-250 (SP7 U3, SP7 U10), D-251 (J2, J3) |
| Destination change | Changing or removing the backup destination first transfers the id high mark durably | D-248 (C1) |

- Case specs for these tests are step 5 [new U35].

## 8. Unresolved decisions

### 8.1 Operator's

Ruled by D-237 (2026-12-04): the operator accepted every recommendation below. The PD and PM text now carries each ruling with the tag [D-237]. The Ruling column names each row that D-245 or D-246 (2026-12-05) changes.

| Id | Item | Options | Recommendation | Ruling |
|---|---|---|---|---|
| U1 | Owner of the second-machine process: record receiver, copies, heartbeat watch, readiness check (register F10) | (a) SP1 owns the receiver, the copies and the watch; SP6 packages it; SP4 shows the state. (b) SP6 owns the second-machine service; SP1 owns the writer side only. (c) Split: watch SP4, records and copies SP1, readiness check SP6 | (a): a restore reads these records, so one owner keeps writer and reader in one contract | D-237. Changed by D-245 (S1, S2): the second-machine process is the optional standby add-on, designed in v1, not gating M1 |
| U2 | Transport and identity of the off-home records. The unreachable case per record class is settled (D-234) | (a) An authenticated endpoint on the second machine over the tailnet, with its own token in PD G.2, that answers each write synchronously. (b) A signed record file pushed by git to the snapshot repo and copied to the second machine | (a): "written before they take effect" (D-234) needs a synchronous answer when the machine is reachable | D-237. Changed by D-245 (M1, S1): the ledger goes to the backup destination. The endpoint serves the standby add-on |
| U3 | Step-2 contracts missing from PD F: lost-window claim refusal, Go lost in restore, promotion row states and events, the `deploy_record` part, id-range refusal, fenced answer, epoch on queued F.4 and F.5 records (register F14, F16, F18 to F21). An epoch on live calls is a further proposal | (a) One PD amendment adds the traced rules to F.2.4, F.4, F.5, F.6 and F.8, with no epoch on live calls. (b) As (a), plus an epoch on every live F.2 and F.4 call. (c) This design holds them and PD F cites it | (a): other sub-projects read contracts in F, and no rule asks for a live-call epoch | D-237. Changed by D-252 (P5): each MCP write carries the client's highest seen epoch. The D-252 (P5) precedence line records that this amends "requests carry no epoch" for MCP writes (D-252 apply, M1). How each host carries the high-water epoch stays open for S17, S23 and the LLD [D-252] |
| U4 | Feature list of the minimal web approval page at M1 | (a) Pending approvals with content and diff; answer and revoke; AP-OPS; operator PR check, inspection record and verdict; unapproved-tag accept; token issue and revoke; one health line. (b) Approvals and AP-OPS only; M1 uses a test-only Verifier principal | (a): the M1 exit needs operator verdicts before the SP2 Verifier exists, and a test-only principal adds a verdict path outside D-47 | D-237. Changed by D-245 (S10): the first slice of the one web app, with the Settings area |
| U5 | Owner of the F.8 REST surface and of sign-in after M4 (register F6) | (a) SP1 owns the one versioned surface, sign-in, sessions and CSRF; SP2 areas plug in behind it; SP4 owns the UI. (b) Two surfaces with separate versioned paths | (a): one version and one session check (D-171) | D-237. Changed by D-245 (K2): Keycloak holds sign-in |
| U6 | Owner of feedback filing and signal polling (register F7). Credential separation is settled (PD G.2) | (a) An SP1 component that alone reads the operator forge token files and polls; SP5 owns bundle and signal logic. (b) SP5 owns filing and polling with that token; SP1 keeps the read credentials only | (b): F.9 already lists the forge adapter under SP5, and the issues token stays away from mirror code | D-237. Reversed by D-246: no GitHub filing |
| U7 | Reservation contract and transaction owner for paid calls. The durable cost record is SP1 (PD C.2.2); budget policy is SP2 | (a) SP1 engine tools reserve and settle, one project-store transaction each; SP2 calls them before and after each call. (b) SP2 keeps a durable reservation ledger and writes settled costs to the SP1 record | (a): reservations then survive a worker restart (H5-05) with no second store | D-237 |
| U8 | Form of the import API (F.1) | (a) The API accepts an F.7 snapshot and loads it into a new or throwaway project. (b) The API takes item writes through the engine under a system actor | (a): [call K10] names F.7 as the import interchange format | D-237. Changed by D-245 (S8 follow-up): a generic import of a snapshot into a new project |
| U9 | How SP1 learns that a repo's connector switch passed or failed (register F24) | (a) The switch is an AP-PROC change of protected files (PM §4, D-132); SP1 marks it passed when the connector's drift and contract reports show the approved files. (b) SP5 reports the result through the import API after the operator confirms | (a): it reuses the approval and drift paths that already exist | D-237 |
| U10 | Mechanism for the Architect's reasoned Risk Retired proposal (D-231) | (a) A new engine tool for AR that writes a typed proposal record, which the Verifier's move cites. (b) The Architect writes the reasoning with `discussion_add`, and the Verifier's move cites that entry | (a): the Verifier's move cites one typed record that the examples can check | D-237 |
| U11 | Claim lease length and heartbeat interval: unset | (a) Lease 30 minutes, heartbeat every 5 minutes. (b) Lease 2 hours, heartbeat every 15 minutes | (a): an item frees soon after a client crash, and a server outage freezes leases anyway (D-121 R4) | D-237. D-252 (P16): a helper process per host session sends the heartbeat while no hook fires. Fallback if the helper fails: no timer, and the lease runs out during a long idle time [D-252] |
| U12 | Size of a reserved id range: unset | (a) 1000 ids per range; reserve the next at half use. (b) 100 ids per range | (a): id gaps are harmless (D-121 R2), and a large range lasts a long outage of the second machine | D-237 |
| U13 | Stall time of a Main advanced row: PM §6.5 gives no value | (a) The project stall time of [call C109], default 24 hours. (b) A separate promotion stall time, default 1 hour | (a): one setting for the operator | D-237 |
| U14 | Heartbeat watch cadence: unset | (a) Heartbeat every minute; notice after 5 misses. (b) Every 5 minutes; notice after 2 misses | (a): it fits the 10-minute budget of G.6.1 step 1 | D-237. Changed by D-245 (S1, M4): standby add-on only |
| U15 | Place of the hourly recovery manifest. It names every project's snapshot head (D-236), while D-184 keeps other projects' manifests valid after a purge | (a) A dedicated manifest branch with digests and refs only. (b) A manifest file on each project branch | (a): one manifest spans all projects, and the purge-record check (PD G.6) still guards the purged project | D-237. Changed by D-245 (X1): the catalog copy sits next to the manifest |
| U16 | Retention of raw test report files | (a) For the life of the project; the purge reaches them. (b) 90 days after the item is Closed | (a): results are records that only a purge removes (D-121 R1) | D-237 |
| U17 | Row shape of each F.7 table, which SP5 depends on if U8 (a) holds | (a) A published, versioned part of F.7 under its format version (F.11). (b) Internal to SP1 | (a) if U8 (a) is ruled | D-237 |
| U18 | PD H.6 row 2 names SP6 for D-180 (register F22: evidence both ways) | (a) Amend H.6 row 2 to SP1 and SP2. (b) Keep SP6, with the trusted build image and the deploy observation as its part. (c) Hold until U20 is ruled | (c): the SP6 part depends on who owns the build and the observation | D-237 |
| U19 | Gating of untrusted text that the Screener has not cleared (FL-25). The secret scan is settled (PM §9.2) | (a) The text is stored, marked "not screened", and kept out of briefs, prompts and consumer reads until cleared; exports and backups carry it. (b) The write waits until the Screener answers | (a): the write path stays deterministic (D-121 R14) and no consumer sees unscreened text | D-237 |
| U20 | Owners of the trusted candidate build and of the deploy observation (register F23) | (a) SP1 runs the build as a launcher job and reads the digest on the target; SP2 requests and records; SP6 ships the launcher image. (b) SP6 owns build and probe as pipeline tooling; SP1 records digests only | (a): PD C.2.8 places the trusted build in the sandbox launcher, which runs SP1 jobs | D-237 |
| U21 | Answer of a full agent queue | (a) Refuse with "agent queue full" and a retry time, in the D-121 R8 form. (b) Hold the request at the edge until a slot frees, up to a timeout | (a): it fails closed and says so | D-237 |
| U22 | Activation interlock when the old home server may still answer | (a) The AP-OPS restore request carries the operator's confirmation that the old server is off, and activation refuses without it. (b) Staging probes the old address and refuses activation while it answers. (c) Both | (c): a probe catches a confirmation given in error | D-237. Changed by D-245 (M5): Gate C fences the original |
| U23 | Purge contract to the other holders and its completion (register F25) | (a) SP1 sends one purge command per holder and the purge completes only when each confirms; a failed holder keeps it open and retried. (b) Holders act on an F.6 purge event and report | (a): the operator sees one purge state | D-237 |

Added after D-237. Ruled by D-240 (2026-12-04):

| Id | Item | Options | Recommendation | Ruling |
|---|---|---|---|---|
| U36 | Who computes the D-181 verification cohort, the release audit sample and the Verifier-written audit list with its cap of 3 (D-238 assigns D-181, D-194, D-195, D-207, D-213, D-220, D-226 to SP1 and SP4) | (a) SP1 computes them from the journal as read tools. SP4 shows them. (b) SP4 computes them from the F.8 API and F.6 events | (a): the results then come from the store alone and survive a restore | Q15 (a), D-240. Changed by D-245 (S7): the acceptance measures are one switchable feature, off by default |

### 8.2 Builder's

| Id | Item | Settled by |
|---|---|---|
| U24 | Table schemas and indexes of the catalog and the project store | Internal |
| U25 | Which file holds candidate manifests, promotion rows, the replay inbox, the epoch and the reserved ranges | Settled by D-250 (B4-10 a): project records in the project store, installation records in the catalog, one recovery manifest for both. A restore checks the snapshot digests and reconciles with the ledger before writes resume [D-250] |
| U26 | Writer task and authorizer details | S11. D-240 (B13) |
| U27 | Serving two MCP revisions | S8 |
| U28 | Second daemon form; Windows runner identities | S9. D-240 (B13) |
| U29 | Event bus mechanism and journal positions per consumer | Internal for the bus mechanism. Positions settled by D-250 (B4-13 a): SP1 keeps each consumer's position in the catalog, keyed by a stable subscription name, not by a credential. Each effect deduplicates by event id [D-250] |
| U30 | Mirror fetch timer interval | Internal |
| U31 | Job order across projects and runners | Settled by D-250 (B4-14 a): round robin across projects. A free runner takes the next project's oldest job that it can run. A job with no matching runner never holds its project's turn. The lease is atomic [D-250] |
| U32 | How the engine loads the definition and codes the prose-defined rights and predicates beside it | Internal |
| U33 | LF export and paths on Windows | S6. D-240 (B13) |
| U34 | Technology of the minimal web approval page | Internal. Settled by D-240 (Q28) |
| U35 | The new tests of section 7 join the step-5 case list | Internal. D-240 (B12) |

### 8.3 Addendum: SP1 work added by D-240 and D-241

Each row is one accepted option that adds SP1 work. The text is the ruling's own. A row id names a row of `reviews/consolidated-batch.md`. Sections 1 to 6 cite these rows and restate none. A row that D-245 or D-246 changes carries the changed text after "Changed by" or "Reversed by" in its decision cell.

| Source row | What SP1 gains | Decision id |
|---|---|---|
| Q1 (a) | The answer to the first authenticated call of a connection carries the epoch: `session_start` and `heartbeat` for a connector, the job lease for a runner. Requests still carry no epoch. This amends D-237 U3 | D-240. Changed by D-252 (P5): each MCP write carries the client's highest seen epoch, and a server with a lower epoch refuses it [D-252] |
| R1, on Q1 | The client receives the current epoch with its token at enrolment (Q8). Stated residual risk: an old server that is not powered off can serve a client that never met the new server | D-241 |
| Q2 (a) | With the standby add-on, the standby process of SP1 sends the home-server-loss notice through a second ntfy instance on the standby machine. The instance has a publisher token and a reader token in the Q7 inventory | D-240. Tokens: D-241. Changed by D-245 (S1, M4): the watch and the outage notice belong to the standby add-on. On one machine there is no outage notice |
| Q3 (a) | SP1 keeps one holder list per project: project store, catalog, raw test reports, SP2 sessions and LLM-call rows, connector local journals, runner workspaces and runner logs, the ntfy cache, preview projects, archive attachments, rehearsal copies, the snapshot repo and the off-home copies. Each purge command is idempotent, each copy has a named scrubber, and each holder confirms. A holder that was offline confirms before the server accepts its next call | D-240. Changed by D-245 (M1, S1): the ledger and the copies go to the backup destination, and the off-home copies exist with the standby add-on |
| R2, on Q3 | The operator may mark a holder "lost or destroyed" with a reason, on the web with a fresh sign-in. The server revokes that holder's token. The purge then completes and records the attested holders | D-241. Changed by D-245 (X2, K7): the fresh sign-in is a step-up by the second factor |
| Q5 (a) | SP2 writes messages, tool call names and result codes into the project store through SP1 engine tools. They stay for the life of the project. A backup carries them and a purge reaches them | D-240 |
| Q6 (a) | SP1 stores SP2 state through engine tools and catalog settings: task records, job records with their definition version, LLM-call rows, brake and pause state, routing and budget settings. SP2 owns the row shape. A2A task state moves from SP2 to SP1 storage | D-240 |
| Q7 (a) | SP1 issues, verifies and revokes every identity, from one inventory: the worker credential with its agent principals, the A2A peer token, the import token, the CI results token, the ntfy publisher and reader tokens, the second-machine token. Tests deny each role the calls of another role and of another project, and deny a verdict write to the CI token | D-240. Changed by D-245 (K1): every identity is a Keycloak identity. SP1 checks tokens offline and keeps its own deny list. Fallback if the MCP sign-in spikes fail: machine clients use server-issued tokens. Changed by D-248 (C7): only the failing host's MCP path falls back to a server-issued token. Its approval hook, the other host and the runners keep Keycloak identities. Changed by D-253 (F4): on OpenCode, never a static token. OAuth with Keycloak first, else a proved short-lived token that the connector renews, else OpenCode stays unlinked (D-253, F4) |
| Q8 (a) | The one-time code enrolment serves every client: `connect`, `connect --reauth`, the importer, a runner. The client shows a one-time code, the operator approves it on the signed-in web page, and the server hands the token to the waiting client | D-240. Changed by D-245 (K1, U3): machines use the device grant and service accounts. An "add a machine" screen shows the command and the one-time code. The importer is a separate tool (D-245, S8). Changed by D-248 (C8): each connector keeps two separate credentials, both Keycloak clients, enrolled by Keycloak's device code. The approval credential stays out of MCP. Enrolment also returns the server epoch. Changed by D-252 (X2) for connectors only: tokens come from Keycloak by its device grant, the client keeps the device code, the screen shows the user code, and the operator approves on the signed-in page. Other clients keep Q8 [D-252] |
| Q13 (c) | SP1 owns the watch. The server watches the worker heartbeat, refuses new agent work with a retry time while the worker is down, and shows the state on the health screen | D-240 |
| R5, on Q13 | The stall deadline is an installation setting, default 2 minutes | D-241 |
| Q14 (b) | SP5 sends each observed signal to SP1 through one narrow authenticated call. SP1 validates the transition and makes the move. After the move SP1 emits its normal item move event | D-240. Event: D-241. Reversed by D-246 in its GitHub parts |
| R6, on Q14 | The SP5 component has its own identity in the inventory, for the observation call only. Each observation names the filed issue and the forge event. SP1 drops duplicates and refuses an older transition | D-241. Reversed by D-246 in its GitHub parts |
| Q15 (a) | SP1 computes the D-181 verification cohort, the release audit sample and the Verifier-written audit list from the journal as read tools. SP4 shows them | D-240 |
| Q16 (a) | One PD F.8 amendment adds: the write-scan pass, the daily report and report snapshots, the restore drill record, the two audits, and a migration area. SP4 builds the views | D-240 |
| Q18 (a) | SP1's mirror classifies the reserved archive tag prefix as "archive, not a release". The zip becomes a project attachment. The write scan runs on it and it is a purge holder | D-240 |
| R8, on Q18 | Only a tag whose repo, name and target commit match a recorded archive is exempt from the unapproved-tag rule | D-241 |
| Q19 (a) | PD F.4 gains one host-spend observation with a version. SP1 records it with the cost record. The contract covers duplicates, missing values and the anchor of each amount | D-240 |
| Q29 (a) | SP1 refuses the calls of a paused agent | D-240 |
| SP2 U14 (a) | SP1 ships the scan as a shared module. The module, with its pattern version, runs in the worker | D-240 |
| SP4 U4 (a) | One PD amendment: an agent state event and new Runs and agents fields. SP1 relays consumer agent states from hooks and claims | D-240 |
| SP4 U6 (a) | The UI sends activity marks. SP1 journals active intervals | D-240 |
| SP4 U12 (a) | The D-204 definition holds every code. A code with no Arabic text fails the build | D-240 |
| R10, on Q12 | For the product's own release, the CLI sends the receipt with a local-tool token, one receipt per deployment attempt id. It lists the running digest of every required service. The release reads "observed" only when all match the manifest. Q12 amends D-237 U20 for this release | D-241. Q12: D-240 |
| R11, on Q9 | An import reserves its whole id allocation in one atomic step against a durable import id, and a retry uses it again | D-241 |
| R14, on Q25 | SP1 marks the switch passed only when the connector's report shows the tamheed plugin disabled in that repo. A test opens a new legacy session after the switch and checks that the note does not come back | D-241. Changed by D-252 (X4): claims stay blocked until a fresh session shows that the old note does not come back, and a failed switch restores the old plugin state [D-252] |
| R15, on Q20 | SP1 accepts a cost settle call only from the principal and task that made the reservation | D-241 |
| SP6 U2 (a) | SP1 writes one runner client. SP6 packages it | D-240 |
| SP6 U5 (a) | SP1 owns the weekly readiness check. SP6 packages it | D-240. Changed by D-245 (S1): the readiness check belongs to the standby add-on |
| SP6 U10 (a) | The server takes AP-OPS and copies. SP1 owns the operation and its status | D-240 |

### 8.4 Addendum: SP1 work added or changed by D-245 and D-246

Each row is one ruling line of `../11-constraints/batch.md` (section "Rulings", 2026-12-05), with the text of its accepted option where the ruling names one. The text is the ruling's own. Sections 1 to 7 cite these rows and restate none.

| Source row | What SP1 gains or changes | Decision id |
|---|---|---|
| S1 (a) | One machine is the complete default. A backup destination and a standby machine are optional. A standby machine is an optional add-on that turns on the off-home receiver, the watch, the outage notice, the restore target and the readiness check | D-245 |
| S2 (a) | The standby add-on is designed in v1. It does not gate the one-machine M1 | D-245 |
| S5 (a) | The sandbox stays core. Unfamiliar code needs an explicit trust choice at repo intake | D-245 |
| S7 (b) | The acceptance measures are one switchable feature, off by default and on for the product's own acceptance: operator minutes, the two-anchor timing, the Oracle 2 audit, the Verifier-test audit | D-245 |
| S8 (b), follow-up (a) | The tamheed importer becomes a separate tool outside the product. The product keeps a generic import of a snapshot into a new project, and the `connect` switch step. Changed by D-248 (G10): the tool loads each preview into a read-only preview project through the import API. The final import is AP-OPS through the API | D-245, D-248 |
| S9 (a) | A simple preset for a new install: one model for every agent, Flow mode, multi-repo release controls hidden for a one-repo project, A2A peers and telemetry export off. Each is one switch away. The setup checks the one-model choice against the Verifier floor | D-245 |
| S10 (a) | The M1 page is the first slice of the one web app, with the Settings area. No throwaway page and no parity test. This changes SP4 U18. Changed by D-248 (G7): SP4 builds the web UI from M1, SP1 the API | D-245, D-248 |
| M1 (a) | A private backup destination that the operator sets in the UI, with access control and encryption: any git remote, or a folder on another disk. The ledger (id high mark, purge records, revocations, epoch) goes there at each event when it is reachable. D-234 rules the unreachable case. The server waits for a durable acknowledgment before it issues ids. Changed by D-248 (C1): ids come from ranges reserved ahead, and a new range waits for the destination's acknowledgment | D-245, D-248 |
| M2 (c) | An install with no destination runs, with a permanent warning. A restore with no trusted ledger opens a new id namespace, keeps old ids as aliases, and marks the content "not reconciled" until the operator confirms the purges and revocations that came after the backup | D-245 |
| M3 (a) | No destination: no protection against machine loss. The promise follows the newest complete copy that passed a check. The 4-hour target shows only with a tested standby | D-245 |
| M4 (a) | No outage notice on one machine. The next start reports the last-seen time and the restart time. The watch and the second ntfy belong to the standby add-on | D-245 |
| M5 (a) | Gate C is a same-machine restore from the backup destination into isolated staging, with the original fenced. The two-machine drill is the exit test of the standby add-on. Changed by D-248 (C2): M3 repeats the one-machine restore drill with real connectors | D-245, D-248 |
| M6 (a) | Accept the project. The affected verification stays blocked and visible until a matching runner registers, on the same machine or another | D-245 |
| M8 (b) | Localhost by default. Remote access is a setting. Tailscale is the supported and recommended way, and a user's own private DNS name and certificate is the other way. Changed by D-248 (C9): D-160 changes. The product listens on the chosen private network address only when remote access is on | D-245, D-248 |
| N3 (c), forge | GitHub with a free account, and Forgejo as the second forge, both tested in v1. A spike tests the pull-request flow on Forgejo. Fallback if the spike fails: v1 ships with GitHub only, and the second forge moves after v1 | D-245 |
| N4 (a) | The engine works with no model. No spend by default | D-245 |
| K1 (b) | Every identity is a Keycloak identity. Machines use the device grant and service accounts. SP1 checks tokens offline and keeps its own deny list. Hooks stop when Keycloak is down for longer than the token life. Spikes test the MCP sign-in in Claude Code and OpenCode. Fallback if they fail: machine clients use server-issued tokens. Changed by D-248 (C7, C8): only the failing host's MCP path falls back. Each connector keeps two Keycloak clients, enrolled by Keycloak's device code. D-252 (P1) states what "hooks stop" means while the server is up: fail-closed after the token expires. D-252 (X1): the MCP sign-in spike is S17 [D-252]. Changed by D-253 (F4): on OpenCode, never a static token. OAuth with Keycloak first, else a proved short-lived token that the connector renews, else OpenCode stays unlinked (D-253, F4) | D-245, D-248, D-252, D-253 |
| K2 (a) | Keycloak holds sign-in, the operator role and the proof of a fresh sign-in. SP1 keeps the generated rights matrix and every process rule | D-245 |
| K3 (a) | Machine tokens live 5 minutes. A deny that SP1 commits is immediate. A revoke made only in Keycloak lasts until the token expires | D-245 |
| K4 (b), existing Keycloak | Keycloak and PostgreSQL containers in the stack. The setup creates the realm through the Admin API. v1 also accepts an existing Keycloak, only when the product gets administrator rights on its own realm there. Without them the setup refuses and says why. The backup holds the Keycloak database and configuration | D-245 |
| K5 (a) | After a restore every session ends, every machine client enrols again, recovery codes are void, and the first access needs the local reset with OS access. The operator enrols a new factor. Changed by D-248 (G13): the used-recovery-code list goes | D-245, D-248 |
| K6 (b), delegation | A chat answer also needs the operator's Keycloak delegation for that machine, bound to the exact question. The delegation lasts 12 hours. When it expires, the approval waits in the web inbox. Changed by D-248 (C4): each answer is bound to its exact request, choices and revision. D-252 (P2): the operator grants it in the web UI after a fresh sign-in, and the server keeps it [D-252] | D-245, D-248, D-252 |
| K7 (new option), passkey | A fresh sign-in is proven by the second factor only (a step-up), not by a full sign-in. With a passkey, one new passkey confirmation proves it. With a password, the TOTP code does. Fallback if Keycloak cannot step up for a factor: a full sign-in again. Changed by D-248 (C5): one step-up counts for 5 minutes | D-245, D-248 |
| K8 (b) | Keycloak's own factors, with lockout on. The phone notice on a sign-in lock stays, when push is on. Changed by D-248 (G20): Keycloak holds the lockout and the recovery codes, SP1 the session cookie and its lifetimes | D-245, D-248 |
| K9 (a) | One operator for each installation in v1 | D-245 |
| U1 (b), follow-up (a) | The product web UI holds every setting, and it also wraps the common Keycloak actions, so the operator does not open the Keycloak console. A secret shows a status, never its value. The product has screens for everything an operator of this product needs from Keycloak. The realm is set up automatically. The Keycloak console stays reachable only for settings that no product screen uses | D-245 |
| U2 (a) | `up` starts a setup wizard in the browser on localhost: data folder, administrator account, backup destination, model provider, optional features, and the Keycloak server options that its console does not hold. A single-use code from `up` creates the first administrator, and setup closes after use. A named screen later edits, restarts and rolls back the Keycloak server options. Changed by D-248 (C6): the single-use code from `up` is the only setup code | D-245, D-248 |
| U3 (a) | The central UI holds the settings of each connector and repo, and sends them at session start. An "add a machine" screen shows the command and the one-time code. A protected file changes by an approval that `connect` applies and acknowledges. A local repair screen covers a connector that cannot reach the server. Changed by D-252 (X2): for connectors the screen shows the user code of Keycloak's device grant [D-252] | D-245, D-252 |
| U4 (a) | A secret can be set, replaced and revoked, and is never shown again. The UI says when a removed secret is still valid at its issuer | D-245 |
| U5 (a) | One settings catalog classifies all 193 entries and generates the simple screens and the guide. It holds every setting with scope, default, check and screen. A fixed value stays a constant and is not a setting. Enrolment, migration, approvals and restarts stay designed flows. Changed by D-248 (G8): SP1 holds the settings catalog and its API. Changed by D-250 (N3): each number is classed as a setting, a protocol value, a measured fact or a security floor. Only settings are editable, and the others show read-only [D-250] | D-245, D-248, D-250 |
| X1 (a) | The recovery manifest holds digests and references only. The catalog copy sits next to it | D-245 |
| X2 (a) | Filing feedback (AP-FILE), the risky operations (AP-OPS) and the lost-holder attestation need a fresh sign-in | D-245 |
| X5 (a) | Worktree retention is a project setting, default 7 days | D-245 |
| X7 (b) | The LLD defines the SV actor as a derived detail. Under L2 it returns to the operator only if it adds new policy | D-245 |
| L8 (a) | FL-57: SP2. FL-58, FL-59, FL-60, FL-63: SP1 | D-245 |
| N6, to work (a) | The maintainers' installation pulls accepted reports (outbound only) and creates Inbound Feedback items in the product's project. Changed by D-248 (C10, F2): the pull is in v1, and SP1 owns the sender and the pull | D-246, D-248 |
| N6 | The custom feedback server reverses D-68, D-69 and the GitHub parts of Q14, Q30, R6, R7 and R19 (D-247), and removes spike S5 | D-246 |
| N6, owner | A new sub-project SP7 designs and builds the feedback server. The product side (the generic import API, the connect switch, pulling accepted reports) stays with the sub-projects that own those parts. Changed by D-248 (F2): SP1 owns the sender and the pull, transport and state. SP7 owns the server contract | D-246, D-248 |

- PD F.1 gives SP4 the setup wizard and the Settings screens that the settings catalog generates [D-245]. PD F.1 and F.9 give SP1 the crossing to SP7 and the pull of accepted reports [D-246]. D-248 (F2) rules that crossing. SP1 holds the settings catalog and its API (D-248, G8). SP4 builds the web UI from M1, SP1 the API (D-248, G7).

### 8.5 Addendum: SP1 work added or changed by D-248

Each row is one ruling line of `../11-constraints/batch3.md` (section "Rulings", 2026-12-05). The text is the ruling's own. Sections 1 to 7 cite these rows and restate none.

| Source row | What SP1 gains or changes | Decision id |
|---|---|---|
| C1 (a) | Ids come from ranges reserved ahead. A new range waits for the destination's acknowledgment when a destination is set. While it is unreachable the server uses the range it has, and refuses new items when that range runs out, with "id reservation needs the backup destination". With no destination, ranges are local. Changing or removing the destination first transfers the id high mark durably | D-248 |
| C2 (a) | M3 repeats the one-machine restore drill with real connectors. The two-machine drill is the standby add-on's exit test. The drill record keeps everything except the outage notice | D-248 |
| C4 (a) | PM §9.1 is amended: the delegation lasts 12 hours and lets one machine carry the operator's own answers. Each answer is bound to its exact request, choices and revision. Expiry, sign-out, revocation or a text mismatch sends the question to the web inbox. It never lets an agent approve | D-248 |
| C5 (a) | One step-up counts for 5 minutes. A token refresh never restarts the window | D-248 |
| C6 (a) | The single-use code from `up` is the only setup code: valid 15 minutes, localhost only, closed after use | D-248 |
| C7 (a) | Only the failing host's MCP path falls back to a server-issued token. Its approval hook, the other host and the runners keep Keycloak identities. Narrowed for OpenCode: never a static token; without OAuth or a proved short-lived token, OpenCode stays unlinked (D-253, F4) | D-248, D-253 |
| C8 (a) | Each connector keeps two separate credentials, both Keycloak clients, enrolled by Keycloak's device code. The approval credential stays out of MCP. A spike proves both flows per host. Enrolment also returns the server epoch | D-248 |
| C9 (a) | D-160 changes: the product listens on localhost by default, and on the chosen private network address only when remote access is on. Setup configures and tests TLS, the Keycloak callbacks and passkey re-enrolment for that address | D-248 |
| C10 (a) | The pull of accepted reports is in v1. Each accepted report is imported once by its stable report id, also after a crash. Changed by D-250 (SP7 U3): the server keeps an accepted report until the installation confirms a durable import [D-250] | D-248, D-250 |
| C11 (a) | A security report takes its own move on the encrypted route, never the ordinary filing move. AP-FILE approves the exact redacted text and the private destination before encryption. A failed encryption or a refused receipt leaves it pending | D-248 |
| F1 (a) | Keep the PM §4.23 states and add "filing pending". Filed is the server's receipt. Received, Accepted and Declined are statuses that only a maintainer role sets. Declined is a Closed disposition. Released means that a tagged release's notes name the report. The reporting installation verifies, reopens or withdraws through the server. The 14-day silence notice stays. A new Report Id field. Advisory Id stays for a real advisory. Changed by D-249 (H4) and D-250 (SP7 U11): a security report uses the same states as an ordinary report, its reporter sees them privately, and it takes its own move on the encrypted route [D-250]. An older or repeated status never undoes a newer one. SP1 makes the moves (F2). Changed by D-250 (SP7 U8): each owner-only action carries an action id and the status it expects. Changed by D-250 (SP7 U11): Report Id holds the server's id [D-250] | D-248, D-249, D-250 |
| F2 (a) | SP1 owns the sender and the pull: transport and state. SP2 builds and screens the report text. SP4 owns the screens. SP7 owns the server contract. The feedback server's Keycloak issues the installation's identity. After a restore, re-registration recovers access to earlier reports. Changed by D-250 (SP7 U4, N1b): registration starts in Settings by device grant, and recovery needs the one-time recovery code kept outside the backup [D-250] | D-248, D-250 |
| F5 (a) | Feedback sending is off until the operator turns it on and the installation registers. Turning it off stops dispatch and retries at once and shows pending reports. Sending to a changed destination needs a confirmation. Changed by D-250 (SP7 U17): a changed server address needs a new registration, and a queued report goes only to the destination and security key it was approved for [D-250]. Changed by D-251 (J1): after the new registration, the H12 confirmation approves the move of the waiting ordinary reports to the new address. A waiting security report moves only if the key fingerprint is unchanged. A report whose send to the old server had a lost reply is first checked with the old server [D-251] | D-248, D-250, D-251 |
| F7 (a) | An identical retry returns the first receipt. Different text under the same request id is refused and needs a new AP-FILE approval and a new request id. An encrypted security report retries its stored encrypted bytes. Changed by D-250 (SP7 U10): a report refused for a revoked key is encrypted again under a new request id [D-250]. Changed by D-251 (J2): the new encryption needs no new AP-FILE approval, and the report's history records the old and the new key fingerprints [D-251] | D-248, D-250, D-251 |
| G7 (a) | SP4 builds the web UI from M1, SP1 the API | D-248 |
| G8 (a) | SP1 holds the settings catalog and its API, SP4 the screens. Each setting also names the component that checks and applies it. The setup and local repair screens work while SP1 is down. Changed by D-250 (N3): only a number classed as a setting is editable. Protocol values, measured facts and security floors show read-only [D-250] | D-248, D-250 |
| G10 (a) | The tool loads each preview into a read-only preview project through the import API, with the D-240 Q17 isolation and purge rules and D-241 R12. The tool owns the phase 2 review report. The final import is AP-OPS through the API | D-248 |
| G13 (a) | The used-recovery-code list goes. K5 voids recovery codes after a restore, and Keycloak keeps its own codes | D-248 |
| G20 (c) | Split by owner. SP1 keeps its session cookie (Secure, HttpOnly, SameSite=Strict) and its lifetimes (12 hours idle, 7 days at most). Keycloak holds the lockout and the recovery codes at the old values (10 failures in one hour, a 15-minute lock, ten codes) where a spike shows that Keycloak can enforce them, else at Keycloak's documented defaults (30 failures, a wait up to 15 minutes, a reset after 12 hours, 12 codes) | D-248 |
| G24 (a) | The backup destination holds the project snapshots, the catalog copy, the recovery manifest and the id ledger. A standby machine, when present, receives copies. When they disagree, the backup destination is authoritative | D-248 |
| G25 (a) | The one-machine drill record keeps the loss, the confirmation, the lost window, the first claim and the last repo able to claim. Only the outage notice drops | D-248 |
| G29 (a) | The sign-in token profile carries `auth_time` (proved by spike S18). M3 repeats the one-machine restore | D-248 |
| G30 (a) | Captured prompt and completion text is kept 30 days by default (a setting). Shortening applies to existing captures. Expired text stays expired after a restore | D-248 |

- D-249 rules the gaps that this list named. The CLI serves the setup and local repair screens while SP1 is down (H9). SP1 runs a daily job that deletes expired captured text (H10). SP6 owns the TLS setup for the private address (H11). The confirmation for a changed feedback destination shows the old and the new address and the number of reports waiting (H12). A security report uses the same states as an ordinary report (H4). The minimum password length of 15 characters becomes a Keycloak password policy, and spike S20 checks it with the lockout values (H3).
- D-252 (X1) names the spike of C8: S17 (PD H.4, D-248) [D-252]. The move name of a security report (C11) is mechanical under D-245 (L2): the move, its actor (SV) and its approval (AP-FILE) already exist (D-250, H4). D-250 (H3) replaces the D-249 (H3) fallback: if spike S20 shows that Keycloak cannot enforce 15 characters, the row returns to the operator [D-250].
- D-251 rules the four gaps of the D-250 apply. The H12 confirmation approves the move of waiting ordinary reports to a new address (J1). A security report encrypted again after a key revocation needs no new AP-FILE approval (J2). A refused 51st report of a day is retried with the same request id at the reset time that the server gives (J3). A failed key-file check holds a security report unsent with "security key check failed" (J4) [D-251]. K1 (from the fidelity check): a report in Filing Pending can be withdrawn at any time, with sending on or off [D-251].
- D-252 leaves these SP1 points open [D-252]. Points marked "Resolved" were settled later by the apply fixes [D-252]. (1) Partly resolved by the D-252 apply (M1): the D-252 (P5) precedence line records that P5 amends D-237 U3 and D-240 Q1 "requests carry no epoch" for MCP writes. Still open: how each host carries the high-water epoch to each MCP write (S17, S23, LLD). Finding before the fix: D-237 U3 and D-240 Q1 say requests carry no epoch, and no precedence line named the P5 change. (2) P12 counts "the connector's check that its process is gone" as proof. How SP1 trusts that check is not stated. (3) Resolved by the D-252 apply (`../12-consumer/apply-gaps-5.md`, M6): quarantine is per session id; a new session that passes its checks starts clean, and missing or unverifiable proof keeps it (1.1). Finding before the fix: no ruling names the event that ends a session quarantine after a repair (P8). (4) Resolved by the D-252 apply (M6): the result comes from the trusted CLI's own check, bound to the session, not from the connector's report (1.1). Finding before the fix: P9: how SP1 learns of a package mismatch that the trusted CLI finds. (5) Resolved by the D-252 apply (M7): where the path cannot be turned off, SP1 refuses the session's tracked server operations (1.1). Finding before the fix: P13: whether SP1 enforces "read-only for tracked work" for a session with a write-capable unseen path. (6) Resolved by the D-252 apply (M2): the D-252 (P1) precedence line adds the unauthenticated health read to T-22 as its one exception. The route and contract of the health read stay with the LLD. Finding before the fix: P1: the route and contract of the unauthenticated health read, and how it meets "tokens on every call" (T-22). (7) P5: "each tool's own claim rules" are not listed per tool.

## 9. Review dispositions

An independent review returned 25 findings on revision 1. Each was checked against its cited source. All 25 are accepted. None is rejected.

| Finding | Change |
|---|---|
| 1 | Go-lost reading needs the exact tested commit and a pending AP-GO; negative case in H5-10 (PM §6.5, D-235) |
| 2 | Per-class unreachable behaviour traced to D-234; U2 narrowed to transport and identity; revocation test |
| 3 | FL-49 purge reach, queued-push invalidation (PD G.8); U23 for the holder contract; purge tests |
| 4 | F.8 rendering rules and D-19 traced for the page; U4 narrowed to its feature list |
| 5 | FL-50, FL-51 added; U20 added; U18 states evidence both ways and holds |
| 6 | Manifest selection across all candidates; no staging copy with none; independent purge check; U15 reason corrected |
| 7 | FL-46 added; operator isolation (G.6.1 step 2), SP1 interlock U22, SP6 CLI (F.10) |
| 8 | Secret scan traced as deterministic (PM §9.2); Screener gating split out as U19 |
| 9 | FL-47, FL-48 added; sign-in from M1; revocation ends claims ([call C65]); tests |
| 10 | Import API boundary kept (F.1); FL-52 and U9 for the switch result |
| 11 | Credential separation traced (PD G.2); FL-53 added; U6 narrowed |
| 12 | Admission is SP1 (PD C.2.1, C.5), execution SP2 (F.1); U21; queue tests |
| 13 | Runner token rights per F.5 message; S9 limits for both identities |
| 14 | One command, one transaction; atomicity test |
| 15 | F.5.1 predicates quoted exactly; known-good fixtures added |
| 16 | Both push triggers; remote check before retry; purge invalidation |
| 17 | Durable cost record traced to PD C.2.2; U7 narrowed to the reservation contract |
| 18 | Generated coverage stated per D-229, D-230; prose-rights test; U32 |
| 19 | Operator verification tests at M1 |
| 20 | One owner per protocol in the register; old U4 and U31 removed as settled by F.1 |
| 21 | Server fencing (FL-35) and queued-record provenance (FL-55) split; live-call epoch only a U3 option |
| 22 | FL-54 and the F.11 failure rows; reads below the floor stay open |
| 23 | Retraction and tool-exposure test |
| 24 | Repo-link test asserts AP-PROC, platform and one Chore enabler |
| 25 | D-140 replaces D-126; U10 left undecided; event and telemetry allowlists split |
