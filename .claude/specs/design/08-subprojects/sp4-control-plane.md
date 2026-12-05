# SP4 web control plane and observability: design

Status: DRAFT for the operator, revision 5 (revision 2 applies D-245 and D-246, revision 3 applies D-248, revision 4 applies D-250 [D-250], revision 5 applies D-251 [D-251], revision 6 applies D-252 [D-252]). Step 3 of PD H.6.
Template: `00-template.md`. Flows: `00-flow-register.md`. Coverage lists: `completeness.py` (53 decisions, H5-04 and H5-15 for SP4).
This design cites rules. It restates none. `[new Un]` marks a sentence that no source supports. Section 8 holds row Un. `(D-240, Un)`, `(D-240, Qn)` and `(D-241, Rn)` cite the ruling that settles a sentence. `(D-245, Xn)` cites row Xn of the second ruling batch (`../11-constraints/batch.md`, section "Rulings"). That batch rules the consequences of D-242, the four product-wide constraints. `(D-246)` cites the feedback server rulings (the N6 lines of that batch). `(D-248, Xn)` cites row Xn of the third ruling batch (`../11-constraints/batch3.md`, section "Rulings"). Its row ids are never rows of this design. `(D-250, Xn)` cites row Xn of the fourth ruling batch (`../11-constraints/batch4.md`, Parts A to D and section "Rulings"). Its row ids B4-n, SP7 Un, Hn and Nn are never rows of this design [D-250]. `(D-251, Jn)` cites ruling Jn of `../11-constraints/apply-gaps-4.md`, section "Rulings (operator, 2026-12-05)". Its ids J1 to J4 are never rows of this design [D-251]. `(D-252, Xn)` and `(D-252, Pn)` cite row Xn or Pn of the fifth ruling batch, the consumer agent (`../12-consumer/batch5.md`, Parts A and B and section "Rulings"). Its ids X1 to X8 and P1 to P18 are never rows of this design. Section 8.3 lists what D-252 leaves open for this design [D-252]. `(D-252, L1)` and `(D-252, L2)` cite the gap rulings L1 and L2 of D-252 (`../12-consumer/apply-gaps-5.md`, section "Rulings"), never D-245 (L1). Points marked "Resolved by the D-252 apply (Mn)" follow the Mechanical table of that file [D-252].
SP1 rows are cited as "D-237 (SP1 Un)", because SP1's U numbers differ from the U numbers of this design.
SP4 is sub-project 4 of D-99. The decision log wins over this design (PD 00). Gate A accepted every call that this design cites (D-227).

## 1. Scope

### 1.1 What SP4 builds

| Part | What SP4 does | Where the rule lives | Decisions |
|---|---|---|---|
| Web UI shell | One TypeScript single-page app, served by the server, that uses the F.8 API only. The UI ships inside the server image. Framework and kit are open [new U20]. The M1 page is the first slice of the one web app, with the Settings area. There is no throwaway page and no parity test. This changes U18 (D-245, S10). SP4 builds the web UI from M1, SP1 the API (D-248, G7) | PD C.2.10, F.8 rules, F.10 | F-09, D-33, D-245, D-248 |
| Setup wizard | `up` starts a setup wizard in the browser on localhost: data folder, administrator account, backup destination, model provider, optional features, and the Keycloak server options that its console does not hold. A single-use code from `up` creates the first administrator, and setup closes after use (D-245, U2). It is the only setup code: valid 15 minutes, localhost only (D-248, C6). PD F.1 gives the setup wizard to SP4 [D-245]. Setup warns that a second disk in the same machine does not protect against machine loss (D-248, G29). For remote access on a private network address, setup configures and tests TLS, the Keycloak callbacks and passkey re-enrolment for that address (D-248, C9). SP6 owns the TLS setup (D-249, H11). The CLI serves the setup wizard and the local repair screen as a small local page on the machine, so they work while SP1 is down. SP4 builds the screens, SP6 the CLI side (D-249, H9). | PD F.1, F.8 Setup wizard | D-245, D-248, D-249 |
| Settings | PD F.1 gives SP4 the Settings screens, the Keycloak screens, the connector settings, the add-a-machine screen, the secret screens and the feedback screens of the installation [D-245] [D-246]. Every setting is readable and editable in the product web UI. The product web UI holds every setting, and it also wraps the common Keycloak actions, so the operator does not open the Keycloak console. A secret shows a status, never its value (D-245, U1). One settings catalog classifies all 193 entries and generates the simple screens and the guide. Enrolment, migration, approvals and restarts stay designed flows (D-245, U5). The central UI holds the settings of each connector and repo. An "add a machine" screen shows the command and the one-time code (D-245, U3). For connectors the screen shows the user code of Keycloak's device grant, the client keeps the device code, and the operator approves on the signed-in page (D-252, X2) [D-252]. SP1 holds the settings catalog and its API, SP4 the screens. Each setting also names the component that checks and applies it. The setup and local repair screens work while SP1 is down (D-248, G8). The UI shows when each connector last applied its settings (D-248, G29). Captured prompt and completion text is kept 30 days by default, a setting (D-248, G30). Only a number classed as a setting is editable. Protocol values, measured facts and security floors show read-only, so every configuration stays visible. A setting with a floor cannot go below it (D-250, N3) [D-250] | 8.1 | D-245, D-248, D-250, D-252 |
| Chat delegation per machine | The operator grants the 12-hour chat delegation for one machine in the web UI after a fresh sign-in. The server keeps it. It ends at 12 hours, at sign-out in the web UI, or by a revoke on the machine's screen (D-252, P2) [D-252] | batch 5 P2 | D-245, D-248, D-252 |
| Connector upgrade approval | The operator approves one upgrade: the signed package digest and the protected-file edits in each affected repo, in the web UI or at the upgrade command (D-252, P6) [D-252]. The upgrade command is in the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240, Q22) [D-252] | batch 5 P6 | D-252 |
| Unlink, uninstall and lost-machine removal | `unlink` (one repo) and `uninstall` (the machine) are each approved in the web UI. One exception: a machine that cannot reach the web UI can still uninstall after a local confirmation, which wipes its local credentials. Its revocation stays pending until the next contact or the web UI does it (D-252, P7) [D-252]. For a machine that uninstalled offline, the revocation and the purge confirmation wait for the next contact or are done from the web UI. A lost machine is removed from the web UI: its clients are revoked there, with no claim of a local scrub (D-252, P7) [D-252] | batch 5 P7 | D-252 |
| Claim takeover and loop stop | The operator's forced takeover of an Active claim in the web UI, when a new session has no proof that the old session ended (D-252, P12). The operator stops the unattended loop by stop in the web UI or by a stop word (D-252, P17) [D-252] | batch 5 P12, P17 | D-252 |
| Keycloak screens | The product has screens for everything an operator of this product needs from Keycloak. The realm is set up automatically. The Keycloak console stays reachable only for settings that no product screen uses (D-245, U1 follow-up). A named screen edits, restarts and rolls back the Keycloak server options (D-245, U2). Keycloak holds the lockout and the recovery codes at the values of D-248 (G20). Every setting is readable in the product web UI (D-245, U1) | 8.1 | D-245, D-248 |
| Secrets | A secret can be set, replaced and revoked, and is never shown again. The UI says when a removed secret is still valid at its issuer (D-245, U4) | 8.1 | D-245 |
| Languages | English and Arabic from day one, right-to-left layout for Arabic. The server returns codes and parameters. The UI renders the text. Both languages use Western digits and Gregorian dates (D-240, U13). English is the source. A translation pass writes Arabic. A lint checks structure. The operator checks a sample each release (D-240, U17) | PD C.2.10, F.8 rules | D-19 |
| Sign-in screens | The screens of the G.2.1 sign-in: setup code, factors, recovery codes, fresh sign-in for AP-FILE and AP-OPS. Keycloak holds the sign-in mechanism, the operator role and the proof of a fresh sign-in (D-245, K2). SP1 keeps the application sessions, CSRF and the process checks (D-237 (SP1 U5), D-245, K2). Keycloak's own factors, with lockout on (D-245, K8). A fresh sign-in is proven by the second factor only: one new passkey confirmation, or the TOTP code with a password. Fallback: a full sign-in again (D-245, K7). One step-up counts for 5 minutes. A token refresh never restarts the window (D-248, C5) | PD G.2.1, F.8 rules | D-192, D-212, D-237 (SP1 U5), D-248 |
| Boards | One board per backlog level and a sprint taskboard. Columns are states with bilingual labels. Card age, target finish time, verification queue age, swimlanes, legacy badge, Product Goal | PM §11, F.8 Items and boards, Flow views, Product Goal, [call C41], [call C103], [call C106] | D-54, D-77, D-143, D-201, D-202 |
| Items | The same reads and writes as MCP under the operator's principal. The operator's own hours and estimate edits | F.8 Items and boards, PM §2.1, [call C5] | D-77, D-121 |
| Metrics | Velocity, capacity, burndown, claim debt, flow metrics, each with its population. Chart rendering is open [new U24] | PM §11, F.2.1 `metrics_read`, F.8 Items and boards | D-77, D-143 |
| Definition of Done view | A generated view per type. It adds no rule | PM §11, F.8 Definition of Done | D-203 |
| Approval inbox | Phone-friendly, over the tailnet [new U22]. SP4 owns the stable inbox address that a notice opens, an SP4 contract in FL-31 (D-250, B4-7) [D-250]. Answer, untick items of a set, revoke. Re-check result of a batch. Late answers with a revoke action. Web-only codes AP-FILE and AP-OPS. Queue rank by the Scrum Master. The M1 page is the first slice of the one web app (D-245, S10). A chat answer that cannot be captured while Keycloak is down waits here (D-252, P1). A question whose chat pre-check fails, times out or finds no live delegation or a web-only type comes here (D-252, P2). Approvals of headless loop sessions wait here (D-252, P17) [D-252] | F.8 Approvals, PM §9.1, PD H.1, C.2.7 | D-12, D-131, D-136, D-121, D-192, D-237 (SP1 U4) |
| Approval forms | Away plan (AP-AWAY), one-tap AP-OPTOUT and AP-MOVE, one-tap undo per restructuring batch, compensating Change Request, unapproved tag, Go lost in restore, promotion rows | F.8 rows of the same names, PM §4 | D-131, D-199, D-200, D-209, D-211, D-235 |
| Operator verification | PR check marked "operator-verified", inspection records, verdicts, acceptance of unverified-merge commits | F.8 Verification by the operator, PD E.3.6 | D-185, D-203 |
| Health screen | Each boundary with its last good contact. Backup and snapshot ages, catalog copy age, nightly copy age, restore drill against the 4-hour limit. Second machine: last heartbeat, copy ages, weekly readiness check, "no second machine". Enforcement per connector. Budget state. The recovery promise follows the newest complete copy that passed a check. The 4-hour target shows only with a tested standby (D-245, M3). The second-machine rows belong to the standby add-on (D-245, S1). An install with no backup destination shows a permanent warning (D-245, M2). A repo whose local journal replay is stuck shows "blocked" (D-250, B4-11). A change to connector config outside the repo shows as drift (D-250, B4-3) [D-250]. A security report held by a failed key-file check shows "security key check failed" (D-251, J4) [D-251]. While Keycloak is down, the health screen shows "sign-in service down" (D-252, P1) [D-252] | PD G.5, G.6, G.9, C.2.10, C.2.13, F.8 Health and Second machine | D-121, D-182, D-192, D-234, D-236, D-237 |
| Cost views | Cost per agent, item and sprint. Daily and monthly budget, 80% warning. Host cost, or "Tamheed Agile Factory only". The label applies only when the host exposes no spend (D-240, Q19). Host spend that fits no single item shows as "unattributed host spend" of the project (D-241, R13) | PD E.5.2, PM §11, F.8 Runs and agents | D-18, D-53, D-239 |
| Agent runs | Agent runs, LLM calls and cost, brakes, stop and resume, errors. The errors view composition is open [new U26] | F.8 Runs and agents, PD C.2.11 | D-18 |
| Live agent activity view | Every server agent and connected consumer agent with its state, the work moving between them, and a drill-down per agent. Text shows as plain text. The view also shows trusted runners and A2A peers (D-240, U1). v1 has no replay: it has the live view plus the per-agent drill-down history (D-240, U3). The activity view stays as ruled: live and animated in v1 (D-245, S6). The layout is open [new U25] | PD C.2.10 | D-219 |
| Reports | The Scrum Master's daily report, sprint and release report snapshots | PD G.5, E.2.4 | F-06 |
| Process templates | Template editing and reviewed template upgrades | PD C.2.10, F.11 | D-39 |
| Operations | Upgrade, rollback, restore, project move, purge. The purge flow lists unreachable copies and tells the operator to rotate an exposed secret first. It shows one purge state, plus the names of the holders that have not confirmed (D-240, Q27) | F.8 Operations, PD G.8, D-237 (SP1 U23) | D-128, D-193, D-237 (SP1 U23) |
| Feedback | Bundle review and AP-FILE. Changed by D-246: SP5 files nothing. The installation sends the report to the feedback server (FL-65). The feedback screens of the installation are SP4's (PD F.1). D-246 reverses D-68 and the GitHub filing: reports go to the feedback server, which SP7 designs and builds. The moderated public status page belongs to the feedback server (D-246). SP4 owns the screens. SP1 owns the sender and the pull. SP2 builds and screens the report text (D-248, F2). Feedback sending is off until the operator turns it on and the installation registers. Turning it off stops dispatch and retries at once and shows pending reports. Sending to a changed destination needs a confirmation (D-248, F5). The confirmation shows the old and the new address and the number of reports waiting (D-249, H12). A changed server address needs a new registration. A queued report goes only to the destination and security key it was approved for (D-250, SP7 U17). The operator starts registration in Settings, and the device grant signs it in. Fallback only when the registration spike (S21, PD H.4) fails: maintainers issue single-use invitation codes, and the operator enters one on the same Feedback settings screen that starts registration (D-250, SP7 U4) [D-250]. At the first registration the Feedback settings screen shows a one-time recovery code once, for the operator to save outside the backup. After a recovery the screen shows a new code (D-250, N1b). A withdrawal from Filing Pending is local at once. It can be withdrawn at any time, with sending on or off; the withdrawal cancels its queued dispatch and retries in the same step, a later status poll never reopens it, and a server refusal shows "withdrawn here; server withdrawal refused" with a way to resolve it (D-251, K1) [D-251]. When a send was tried and its reply was lost, the screen says "withdrawn here, and on the server at the next contact": at the next contact the installation checks the server by request id and withdraws the report there only if the server got it. A report that was never sent shows "withdrawn", with no server step (D-250, SP7 U8 with H5) [D-250]. A verify, reopen or withdraw that the server refuses because a maintainer changed the status first shows "status changed, reload" (D-250, SP7 U8 with H5) [D-250]. After the new registration, the H12 confirmation approves the move of the waiting ordinary reports to the new address. The confirmation says which waiting reports move: the ordinary reports, a security report only if the key fingerprint is unchanged, and a report whose send to the old server had a lost reply only after a check with the old server (D-251, J1) [D-251]. The backlog of refused 51st reports shows (D-251, J3) [D-251] | F.8 Feedback, F.9 | D-68, D-237 (SP1 U6), D-246, D-248, D-249, D-251 |
| Projects, repos, tokens | Create a project. Link a repo with approval. Settings, templates, connector floors. Issue and revoke connector, local tool and runner tokens. Every identity is a Keycloak identity (D-245, K1) | F.8 Projects and repos, Tokens | D-39, D-121, D-245 |
| OpenTelemetry export | Traces, metrics and logs for an optional external stack. GenAI conventions with prompt and completion capture off. Ids and measures only, under an attribute allowlist. Signal names are open [new U23]. No exporter runs on a consumer machine (D-252, X7) [D-252] | PD G.5, C.2.11, FL-23 | D-18, D-192 |
| Acceptance measurement | Control-plane active time per calendar week, with a breakdown per anchor and per activity. The Oracle 2 release audit is timed as its own line, with its own limit of 20 minutes per release. The audit of Verifier-written tests stays inside the weekly bar. The H.7 baseline of the dogfooding anchor is the pilot's per-story result. The pilot runs before M1, so SP4 shows that result and times nothing for it. The acceptance measures are one switchable feature, off by default (D-245, S7) | PD H.7, H.2 Pilot, PM §11 | D-181, D-194, D-195, D-207, D-226, D-238 |
| Verifier-written test audit | The operator audits each Verifier-written Test Case that a release uses when it is readied, up to the cap of 3 per release. Above the cap, known-bad checks run on the rest. This audit is part of the switchable acceptance measures, off by default (D-245, S7) | PM §11, PD H.7 False green row | D-200, D-213, D-220, D-226, D-227 |
| Docs and tests | User guides for the control plane and the telemetry export in English and Arabic. The G.4 layers for SP4 parts | PD G.4, G.10 | F-07, D-19, D-24, D-32 |

- D-121 (family rules R1 to R15) applies to every part. R6 (approvals), R8 (fail closed and say so) and R13 (risky operations on a copy) carry most of the SP4 rules.
- D-171 (rendering, streams), D-178 (H5-04), D-192 (sign-in, allowlist, re-check) and D-218 (queue-age target, process-definition version) are builder fixes that this design applies through the rows above.
- Capability rows (PD D.2): CA-13 (inbox), CA-14 (views), CA-15 (views). PD D.2.1: web control plane, observability, Product Goal, flow advice, Definition of Done view, restructuring guard.
- D-238 assigns D-219 to SP2 and SP4, and D-181, D-194, D-195, D-207, D-213, D-220 and D-226 to SP1, SP4 and, for some, SP2. PD C.2.10 and H.2 M4 place the D-219 view here.
- H.7 measures operator minutes from control-plane session events (D-181, D-194, D-207). SP4 produces those events. The UI sends activity marks to an F.8 endpoint, each with the project and the screen's activity. SP1 journals active intervals (D-240, U6).
- One PD F.8 amendment adds an area for the two audits (D-240, Q16). SP1 computes the cohort and the audit lists from the journal as read tools. SP4 shows them (D-240, Q15).
- D-225 lets real timings replace the Gate A estimates. The measurement above gives those timings.
- v1 certifies only the dashboards that the two anchors use (D-206).
- The PD does not place the session brief in SP4. The control plane has no web brief. Each brief notice that the PD names already shows on the health screen or in the inbox. AP-OPTOUT moves to the inbox (D-240, U10).

### 1.2 What SP4 does not build

| Part | Owner | Flow |
|---|---|---|
| The F.8 surface, the application sessions, CSRF tokens, stream checks | SP1 (F.8 rule, D-237). Keycloak holds sign-in (D-245, K2) | FL-20, FL-47 |
| The SP2 areas of F.8: approvals, away plan, one-tap answers, runs and agents, compensating Change Request | SP2 behind the SP1 surface (F.8 rule) | FL-21 |
| The API behind the M1 page. The M1 page is the first slice of the one web app (D-245, S10). SP4 builds the web UI from M1 (D-248, G7) | SP1 (PD H.1, C.2.10, D-248 G7) | FL-22 |
| Approval requests, sets, re-asks, ntfy notices | SP2 (PD C.2.7) | FL-29, FL-31 |
| Metric, gate and flow computation | SP1 (F.2.1, F.8 Flow views) | FL-20 |
| The session brief content | SP1 (F.2.1, F.4, CA-12) | FL-45 |
| The standby process of the optional standby add-on (D-245, S1) | SP1, packaged by SP6 (F.1, C.2.13). SP1 owns the weekly readiness check of FL-39 (D-240, SP6 U5) | FL-36 to FL-39 |
| Feedback filing and signal polling on the forge | None. D-246 replaces them with the feedback server (FL-65, FL-66) | FL-26, FL-53 |
| The feedback server and its moderated public status page: only what a maintainer publishes (a short title and the status) | SP7 (D-246) | FL-65 to FL-70 |
| Server image, optional collector container, pipeline stages | SP6 (F.10, PD C.3) | FL-43 |

## 2. Dependencies

### 2.1 Sub-projects

| Sub-project | SP4 needs | SP4 gives | Flows |
|---|---|---|---|
| SP1 | The F.8 surface and the application sessions behind the Keycloak sign-in. The Stream of F.6 events. Health, second-machine, promotion-row and operations areas. Items, boards, metrics and gate reads | Operator actions through F.8. The telemetry export contract for SP1 spans | FL-17, FL-20, FL-23, FL-32, FL-33, FL-36 to FL-39, FL-42, FL-44, FL-47, FL-48, FL-59, FL-60 |
| SP2 | The SP2 areas of F.8. Agent states and drill-down data (D-240, U4). Worker telemetry (D-240, U7) | Operator answers through F.8. The inbox that a notice opens | FL-21, FL-23, FL-29, FL-31, FL-58 |
| SP3 | Nothing direct. Connector state reaches SP4 as `connector.unknown` and health through SP1 (F.6) | None | FL-13 and FL-17 |
| SP5 | No feedback part. D-246 moves feedback out of SP5. The SP2 Screener builds the bundle (PM §10) | None for feedback | none |
| SP6 | The server image carries the UI files (F.10). The optional `otel-collector` container (PD C.3). The pipeline e2e stage (F.10) | UI files, docs, UI end-to-end tests | FL-43 |

### 2.2 Spikes

No H.4 spike gates M4.

| Spike | Effect on SP4 | Gates |
|---|---|---|
| S1 ADK pause and resume | Its fallback keeps approval records apart from the conversation. The inbox reads records only ([call K3]) | M2 |
| S2 ADK SQLite session store | Sessions are rebuildable and not backed up ([call C126]). Drill-down text lives in the project store, not in the session store (D-240, Q5) | M2 |
| S4 Chat answer capture | On a failure, chat approval is off for that host and the web inbox is the only path (D-74) | M3 |

- The G.4 phone delivery test runs before M4 (D-162). It is a test, not a spike.

## 3. Data owned

### 3.1 Owned: SP4 defines, writes and versions

| Data | Holds | Source |
|---|---|---|
| UI files | The single-page app in the server image | PD C.2.10, F.10 |
| UI text catalogs | English and Arabic text for each code and parameter the server returns | F.8 rules, D-19. The D-204 process definition holds every code with its parameters and English text. SP4 adds Arabic (D-240, U12) |
| Telemetry export contract | Signal names and the attribute allowlist | PD C.2.11, G.5, FL-23. SP4 owns one exporter module in the server process (D-240, U7). The allowlist is fixed per release (D-240, U8). The exporter is an event consumer: SP1 keeps its journal position in the catalog under a stable subscription name, and the exporter deduplicates by event id (D-250, B4-13) [D-250] |
| User guides | Control plane and telemetry export guides in English and Arabic | PD G.10, G.4. The guides ship in the one signed release bundle. SP4 owns the guides (D-240, Q23). Their build format is open [new U28] |

- SP4 keeps no server store. The UI uses the control-plane API only (PD C.2.10).
- The browser keeps the language choice [new U21].

### 3.2 Read only, through F.8

| Data | Owner | What SP4 does with it |
|---|---|---|
| Items, links, boards, metrics, gate results | SP1 | Shows boards, metrics and the Definition of Done view. Writes under the operator's principal ([call C41]) |
| Process templates and board labels | SP1 catalog | Edits through F.8 Projects and repos (D-39, D-54) |
| Approval requests and records | SP1 records, SP2 service | Shows and answers them (F.8 Approvals) |
| Runs, LLM calls, cost, budgets | SP2, SP1 durable cost record (D-237, SP1 U7) | Shows cost views and runs |
| Health, second-machine state, promotion rows, operations | SP1 | Shows them. Starts operations under AP-OPS |
| Inter-agent messages and tool calls for the drill-down | SP1 project store. SP2 writes them through SP1 engine tools (D-240, Q5) | Shows them as plain text (D-219) |
| Daily report and report snapshots | SP2 Scrum Master writes them (`report_write`, F.2.8) | Shows them. The read path comes with the PD F.8 amendment (D-240, Q16) |

## 4. Flows

| Flow | SP4 role | Note |
|---|---|---|
| FL-17 | Consumer | The browser receives F.6 events through the F.8 Stream, not from a journal position. On reconnect the UI reads its views again, then subscribes fresh. PD F.6 is amended for browser views (D-240, U19) |
| FL-20 | Consumer | SP1 owns the surface (F.8 rule, D-237). The register reads the same |
| FL-21 | Consumer | SP2 areas behind the SP1 surface (F.8 rule). Batch re-check per D-192 M13 |
| FL-22 | Builder of the UI | SP4 builds the web UI from M1, SP1 the API (D-248, G7). PD H.1 and C.2.10. The M1 feature list (D-237, SP1 U4) moves into the inbox. The M1 page is the first slice of the one web app, with the Settings area. No throwaway page and no parity test. This changes U18 (D-245, S10) |
| FL-23 | Owner | Export contract owner. SP1 and SP2 produce. SP4 owns one exporter module in the server process. The agent worker sends its spans to it (D-240, U7) |
| FL-29 | Shows | Requests and their states in the inbox. SP2 owns the orchestration (F.1) |
| FL-31 | Target | The inbox shows every pending request after a missed notice (PD C.2.7). SP2 sends approval notices. SP1 sends the sign-in lock notice. SP4 is the inbox that a notice opens (D-240, B7). SP4 owns the stable inbox address that a notice opens, an SP4 contract in FL-31 (D-250, B4-7) [D-250]. The F.6 consumers of the approval events read "SP4 inbox" (D-240, E3) |
| FL-32 | Consumer | Promotion rows and the release state (PM §6.5, D-235, D-237 SP1 U3) |
| FL-33 | Consumer | "Go lost in restore" in the inbox (PM §6.5, D-235, D-237 SP1 U3) |
| FL-36 to FL-39 | Consumer | Standby add-on only (D-245, S1). Shows the second-machine state (D-237, SP1 U1). The register reads SP1 for FL-36 to FL-38. SP1 owns the weekly readiness check of FL-39 (D-240, SP6 U5) |
| FL-40, FL-46 | UI on the staging server | The operator signs in to the staging server and approves AP-OPS there (G.6.1 step 4). The AP-OPS form carries the confirmation that the old home server is off (D-237, SP1 U22) |
| FL-42 | Producer | Risky operations under AP-OPS with a fresh sign-in (F.8, G.2.1) |
| FL-43 | Producer of UI files | SP6 ships them in the server image (F.10) |
| FL-44 | Consumer | Definition of Done view per type (F.8, D-203) |
| FL-47 | Consumer | SP4 builds the screens. Keycloak holds sign-in and the proof of a fresh sign-in (D-245, K2). SP1 owns the application sessions and CSRF (D-237) |
| FL-48 | Producer | Token issue and revoke (F.8 Tokens). Revocation ends claims ([call C65]) |
| FL-49 | Shows | One purge state, plus the names of the holders that have not confirmed (D-237, SP1 U23. D-240, Q27) |
| FL-53 | Producer | Bundle review and AP-FILE in the web UI only (D-68). SP4 owns the feedback screens (D-248, F2). D-246 replaces the SP5 filing: the installation sends the report to the feedback server (FL-65). The register reads owner SP1 surface (F.8 rule, D-237) |
| FL-58 | Consumer | Live agent activity data (D-219). One PD amendment: F.6 gains an agent state event with ids and codes only. F.8 Runs and agents gains tool calls and messages. SP2 produces for server agents. SP1 relays consumer agent states from hooks and claims (D-240, U4) |
| FL-59 | Consumer | Host cost in reports (D-53). SP3 reads it, SP1 records it with the cost record, SP4 shows it (D-240, Q19) |
| FL-60 | Producer | Operator active time for the H.7 measurement. The UI sends activity marks. SP1 journals active intervals (D-240, U6) |

- FL-58 carries the agent states and the drill-down data of the activity view. Its contract is the one PD amendment of U4 (D-240, U4).
- FL-59 carries host cost (D-53). PD F.4 gains one host-spend observation that brings it to SP1 (D-240, Q19).

## 5. Failure behaviour per boundary

| Boundary | Failure | Rule |
|---|---|---|
| Any F.8 call | The UI shows the refusal with its rule, boundary and next step, rendered from the code | D-121 R8, F.8 rules |
| Server unreachable from the browser | The UI says so and shows the last good contact | D-121 R8, PD G.10 |
| Stale revision on a write | Refused. Nothing commits | D-31, PM §9 |
| Stale or void approval answer | Recorded, never applied. For a stale answer, the main agent re-asks with a diff (PM §9.1) | D-121 R6, PM §9.1 |
| Batch answer with one failed check | No item applies. The re-ask shows a diff | D-192 M13, F.8 Approvals |
| Answer after another channel won | Late. Shown with a revoke action | D-12, PM §9.1 |
| AP-FILE or AP-OPS without a sign-in in the last 5 minutes | Fresh sign-in asked first. It is a step-up of the second factor. Fallback: a full sign-in again (D-245, K7). The lost-holder attestation needs it too (D-245, X2). One step-up counts for 5 minutes. A token refresh never restarts the window (D-248, C5) | PD G.2.1, D-68, D-212 |
| AP-FILE or AP-OPS from chat | Refused. Web only | D-68, D-121 R13 |
| Session expired | Sign-in again. The session ends after 12 hours idle, and after 7 days at most | PD G.2.1, D-248 (G20) |
| Stream subscription | Session and project checked again on each subscription | D-171, F.8 rules |
| Stream drops | On reconnect the UI reads its views again, then subscribes fresh | D-240 (U19) |
| Agent worker stall | The web UI stays up | D-167 |
| Missed ntfy notice | The tailnet inbox still shows every pending request. Push is optional (D-245, M7) | PD C.2.7 |
| Connector silent | "enforcement unknown since last contact", unless evidence shows the connector disabled | D-171, D-178, H5-04 |
| Host with no hooks at all (D-29 level 1) | "soft enforced" [D-252] | D-29, PD G.5, D-252 (L1) |
| Host build older than the floor, not in the floor table, failing its enforcement-hook checks, or rolled back to an old build | Its sessions show as quarantined, not "soft enforced". SP1 holds the quarantine (D-252, L1, P6) [D-252] | D-252 (L1, P6), PD G.5 |
| Keycloak down while the server is up | The health screen shows "sign-in service down" [D-252] | D-252 (P1) |
| Metric with no members | "no data", never 0 | D-22 |
| Target finish with fewer than 5 delivered items | "no data" | [call C106] |
| Snapshot push or catalog copy over 1 hour old | Health warns. The brief shows snapshot age (PD G.6) | D-182, D-192, [call C112] |
| Nightly copy, readiness check (standby add-on, D-245 S1) or drill out of date | Health warns when the nightly copy is over 26 hours old or the readiness check over 8 days. The drill date shows with no warning | D-240 (U14) |
| Standby add-on: second machine absent after failover | "no second machine" daily | D-234, D-245 (S1) |
| Revocation while the backup destination is unreachable | Shows "not yet off-site" until written | D-234, PM §9.2, D-245 (M1) |
| No backup destination | A permanent warning | D-245 (M2) |
| Restore with no trusted ledger | The content shows "not reconciled" until the operator confirms the purges and revocations that came after the backup | D-245 (M2) |
| Purge holder fails | The purge stays open and the server retries. The UI shows one purge state, plus the names of the holders that have not confirmed (D-240, Q27) | PD G.8, D-237 (SP1 U23) |
| Unapproved tag accept while rel-combined-e2e or rel-unverified-merge fails | Refused | [call C121], D-209 |
| Activation without the isolation confirmation, or while the old address answers | Refused | D-237 (SP1 U22) |
| UI of a returning former home server | Reads "fenced". No write, claim or approval | [call C125] |
| Corrupt store | Only that project shows offline | [call C77] |
| Disk full | Server read-only. The UI says so | [call C77] |
| Secret pattern in an operator write | Refused. The operator may pass a false positive in the web UI | PM §9.2, [call C78]. The F.8 area comes with the PD F.8 amendment (D-240, Q16) |
| Untrusted text in item fields | Sanitized HTML | D-171 |
| Untrusted text in the activity view | Plain text | D-219 |
| Text not yet screened | Shown as plain text with a "not screened" mark in operator views | D-240 (U11) |
| Telemetry collector unreachable | The batch is dropped and the drops are counted. The health screen shows "telemetry export failing". No write is blocked | D-240 (U9) |
| Code with no Arabic text | The build fails | D-240 (U12) |

## 6. Security boundary

### 6.1 Walls, tokens and identities

| Wall or token | SP4 part | Source |
|---|---|---|
| Control plane wall | Cross-project views read each store on its own through F.8 | PD G.1, D-01 |
| Operator session | SP1 owns the session. The cookie is Secure, HttpOnly and SameSite=Strict, so UI code never reads it (D-248, G20) | PD G.2.1, D-237, D-248 |
| Fresh sign-in | AP-FILE and AP-OPS ask for a sign-in in the last 5 minutes. AP-OPS covers purge. A fresh sign-in is a step-up of the second factor (D-245, K7). AP-FILE, AP-OPS and the lost-holder attestation need it (D-245, X2). One step-up counts for 5 minutes (D-248, C5). The grant of a chat delegation for a machine needs a fresh sign-in (D-252, P2) [D-252] | PD G.2.1, D-68, D-212, D-245, D-248, D-252 |
| Rendering | Sanitized HTML, a strict Content Security Policy, attachments from an isolated origin, CSRF tokens on every change | D-171, F.8 rules |
| Untrusted text | Activity messages show as plain text. A purge reaches them | D-219 |
| Telemetry wall | Ids and measures only. Only allowlisted attributes leave. Prompt and completion capture off | [call C47], D-192, PD G.5 |
| Tokens | The catalog keeps token hashes only. The server hands a new token to the waiting client. No token text shows in the browser (D-240, Q8). Changed by D-248 (C8): enrolment uses Keycloak's device grant, whose user code is the one-time code of Q8. Every identity is a Keycloak identity (D-245, K1). For connectors, tokens come from Keycloak by its device grant. Other clients keep Q8 (D-252, X2) [D-252] | PD G.2, D-252 (X2) |
| Secrets | A secret shows a status, never its value. It can be set, replaced and revoked, and is never shown again (D-245, U1, U4) | D-245 |
| Listener | The UI comes from the server listener. Localhost by default. Remote access is a setting. Tailscale is the supported and recommended way, and a user's own private DNS name and certificate is the other way (D-245, M8). The product listens on the chosen private network address only when remote access is on (D-248, C9) | D-15, D-160, D-248 |
| Purge | Lists the copies it cannot reach before approval. Tells the operator to rotate an exposed secret first | [call C99], D-193 |

- The isolated attachment origin is served by the SP1 surface (F.8 rule, D-237). It is a second port on the same host name that serves attachments only. Each link carries a short-lived signed token. The browser also sends the session cookie to that port. The attachment listener ignores it, and HttpOnly keeps script away from it. The attachment port also sends download-only, a sandbox content policy and no-sniff, as a second wall. The listener is part of the same SP1 service. The F.8 CSRF token still guards every change on the main origin (D-250, B4-8) [D-250].
- Export is off until the operator sets a target on localhost or the tailnet (D-240, U8).

### 6.2 G.3 threat rows (keys in `00-completeness.md`)

| Row | SP4 control | Source |
|---|---|---|
| T-07 | AP-FILE and AP-OPS forms exist in the web UI only, behind a fresh sign-in | D-68, D-121 R13, PD G.2.1 |
| T-08 | The F.8 rendering rules in every view. The M1 page is the first slice of the one web app (D-245, S10) | D-171 |
| T-10 | Health and the control plane show "enforcement unknown since last contact" | D-171, D-178 |
| T-20 | The false-positive pass of the write scan, and the purge flow with rotate-first | [call C78], D-128, D-193 |

## 7. Acceptance tests

| Test | Expected outcome | Source |
|---|---|---|
| H5-04 Connector silence | As PD H.5 row H5-04. SP4 side: the health screen and the connector view show "enforcement unknown since last contact" unless evidence shows the connector disabled | D-178, D-171 |
| M4 exit | As PD H.2 row M4: UI end-to-end tests pass in both languages | D-99, D-19, D-32 |
| H5-15 Feedback server end to end | As PD H.5 row H5-15. SP4 side: the feedback screens of the installation (D-248, F2) | D-248 (F6) |
| UI end-to-end, English and Arabic | Control plane flows pass in both languages with right-to-left layout | PD G.4, D-32, D-19 |
| Telemetry redaction | Marker text in items and prompts never reaches an export. Only allowlisted attributes leave | PD G.4, D-192 |
| Phone delivery | Only when push is on. The locked-iPhone test applies only when iOS delivery is claimed (D-245, M7). A locked phone off Wi-Fi receives the notice. The tailnet inbox works after a missed one. SP2 owns the one end-to-end test, and it holds SP4's inbox assertion (D-240, Q26) | PD G.4, D-162 |
| Web rendering attack | Script in item HTML does not run. An attachment loads from the isolated origin. A change without a CSRF token is refused | PD G.4 Security, D-171 |
| Web-only approvals | AP-FILE and AP-OPS need a sign-in in the last 5 minutes, proven by a step-up of the second factor (D-245, K7). A token refresh never restarts the window (D-248, C5). A chat answer to either is refused | D-68, D-121 R13, D-212, D-248 |
| Batch answer | Unticked items stay pending. A failed re-check applies no item and shows the re-ask | D-136, D-192 M13 |
| First answer wins | Web and chat compete. The first answer wins. The later one shows as Late with a revoke action | D-12, PM §9.1 |
| Minimal page parity | Removed by D-245 (S10): no throwaway page and no parity test. The M1 page is the first slice of the one web app [new U29] | PD H.1, C.2.10 |
| Boards | Columns are states with bilingual labels. Resolved reads "Claimed" and Closed "Verified". The Verified column counts independently verified items only. Legacy items carry the badge | PM §11, D-54, [call C41] |
| Flow views | Age, target finish time and "no data" below 5 items. Queue age against its target | D-202, [call C106], D-218 |
| Product Goal | The backlog board and each sprint plan show the Objective, or "no Product Goal" | D-201, [call C103] |
| Metric populations | Every metric shows its population. No members reads "no data" | D-22, D-77, D-143 |
| Health screen | Each boundary shows its last good contact. Snapshot push and catalog copy over 1 hour warn. Second-machine rows show heartbeat, copy ages, readiness check and "no second machine", with the standby add-on (D-245, S1). With no backup destination, a permanent warning shows (D-245, M2) | D-182, D-192, D-234, D-236, D-237 |
| Cost views | Cost per agent, item and sprint. 80% warning. Host cost, or "Tamheed Agile Factory only" | D-43, D-53 |
| Activity view | Each agent shows its state. The drill-down shows runs, tool calls and messages as plain text. After a purge the purged text is gone | D-219 |
| Purge flow | Unreachable copies listed before approval. Rotate-first notice. The purge reads complete only when every holder confirms | [call C99], D-193, D-237 |
| Unapproved tag | Accept refused while rel-combined-e2e or rel-unverified-merge fails. Rollback reads "rolled back, not deployed" | D-209, [call C121] |
| Go lost in restore | The inbox asks AP-GO again for the same manifest | D-235 |
| One-tap answers | AP-OPTOUT and AP-MOVE answer in one tap. An undo refuses each inverse move that now fails | D-199, D-200, [call C104], [call C105] |
| Compensating Change Request | Approved or rejected with AP-CR | D-211, [call C123] |
| Operator verification | A PR check reads "operator-verified". An inspection record never unlocks a merge | D-185, D-203 |
| Restore on staging | AP-OPS on the staging server needs the isolation confirmation | D-237 (SP1 U22) |
| Operator minutes | With the acceptance measures on (D-245, S7). Control-plane active time with an idle cut after 2 minutes reaches the H.7 measure, with its anchor and activity. The Oracle 2 audit time shows as its own line [new U29] | PD H.7, D-194, D-207, D-226 |
| Pilot baseline | The acceptance view shows the pilot's per-story answers and minutes as the dogfooding baseline [new U29] | PD H.7, D-195 |
| Verifier-written test audit | Each such case is offered for audit when it is readied, up to 3 per release. Above the cap, the rest show known-bad check results [new U29] | D-213, D-220, D-226 |
| Docs | English guides pass the STE lint. Arabic guides keep the same structure | PD G.4, D-19, F-07 |
| Accessibility | WCAG 2.2 AA, checked in the UI end-to-end tests in both languages | D-240 (U16) |
| Settings screens | Every setting of the catalog is readable and editable in the web UI. No setting needs a file or a CLI flag only. The setup and local repair screens work while SP1 is down (D-248, G8). The CLI serves them as a small local page on the machine. SP4 builds the screens (D-249, H9). The UI shows when each connector last applied its settings (D-248, G29) | D-249 (H9), D-245 (U1, U5), D-248 (G8, G29) |
| Secrets | A secret is never shown again after it is set. A removed secret that is still valid at its issuer shows that state | D-245 (U4) |
| Keycloak screens | The operator does each common Keycloak action in the product UI, with no visit to the Keycloak console | D-245 (U1) |

- The new tests above join the step-5 case list [new U29]. Case specs are step 5.

## 8. Unresolved decisions

### 8.1 Operator's

Ruled by D-240 (2026-12-04) and D-241 (2026-12-05). The Ruling column holds the accepted option of each row. The options and recommendations stay as the record of what was asked. A row id Qn, Bn or Rn names a row of `reviews/consolidated-batch.md`. An option letter after Qn is the letter of that batch row, not of the row in this table. "Changed by D-245 (row)" marks a row that the second ruling batch (2026-12-05) changes.

| Id | Item | Options | Recommendation | Ruling |
|---|---|---|---|---|
| U1 | Which actors the activity view shows. D-219 names every server agent and every connected consumer agent | (a) Those two only. (b) Also trusted runners and A2A peers. (c) Also the operator | (b): runners carry the verification wait that D-181 measures | (b), D-240 |
| U2 | Drill-down depth, retention and store of inter-agent text (D-219). The store becomes a purge holder (PD G.8) | (a) Messages between agents, plus tool call names and result codes. Kept for the life of the project, written by SP2 through SP1 engine tools into the project store. A purge reaches them. (b) As (a), plus full tool arguments and results. (c) Messages kept 30 days in the SP2 session store, then ids and measures only | (a): it follows D-121 R1 and D-237 (SP1 U16), and sessions are not backed up ([call C126]) | Q5 (a), D-240 |
| U3 | Replay of a past period in the activity view (D-219) | (a) No replay in v1. Live view plus the per-agent drill-down history. (b) Replay any past window from journal positions | (a): the drill-down already shows the past, and v1 certifies only the dashboards the anchors use (D-206) | (a), D-240 |
| U4 | Contract for agent states and drill-down data. F.6 has `agent.paused` only. F.8 Runs and agents names no messages or tool calls | (a) One PD amendment: F.6 gains an agent state event with ids and codes only. F.8 Runs and agents gains tool calls and messages. SP2 produces for server agents. SP1 relays consumer agent states from hooks and claims, as it relays other F.6 events. (b) The view derives states from `claim.changed`, `agent.paused` and run records, with no new event | (a): the view is live, and the Stream already carries F.6 | (a), D-240. SP1 work |
| U5 | F.8 has no area for: the write-scan false-positive pass (PM §9.2), the daily report and report snapshots, the restore drill record (G.6.1 step 9), the Verifier-written test audit and the Oracle 2 release audit (D-213, D-226) | (a) One PD amendment adds them to F.8, with SP1 as owner of the scan pass, drill record and audit records, and SP2 of the reports. (b) SP4 derives them from Items reads and the Stream | (a): other sub-projects read contracts in F, as D-237 (SP1 U3) ruled | Q15 (a) for the audit part, Q16 (a) for the area part, D-240 |
| U6 | How control-plane active time reaches the H.7 measure (idle cut after 2 minutes), and how each minute gets its anchor and activity (D-194) | (a) The UI sends activity marks to an F.8 endpoint, each with the project and the screen's activity. SP1 journals active intervals. (b) The server derives active time and activity from API request times and paths | (a): reading time counts, because every operator minute counts (D-194) | (a), D-240. SP1 work. Changed by D-245 (S7): the acceptance measures are one switchable feature, off by default |
| U7 | Place and owner of the telemetry exporter. PD C.5 puts it in the server. FL-23 makes SP4 the owner | (a) SP4 owns one exporter module in the server process. The agent worker sends its spans to it. (b) SP1 owns the exporter. SP4 owns the allowlist and the views. (c) Server and worker each export, with one shared allowlist | (a): one owner of the allowlist and of the code that applies it keeps the redaction test whole | (a), D-240. The worker sends its spans to the one exporter |
| U8 | Allowlist content, change control, default state and export targets | (a) A fixed allowlist per release. Export off until the operator sets a target on localhost or the tailnet. (b) The operator edits the allowlist within a fixed superset. Any target | (a): the redaction test then proves the shipped list, and no data leaves by default | (a), D-240 |
| U9 | Telemetry export failure | (a) Drop the batch, count the drops, show "telemetry export failing" on the health screen. Never block a write. (b) Buffer to disk up to a size limit, then drop | (a): telemetry is optional (D-18), and R8 asks to say so | (a), D-240 |
| U10 | The session brief in the web. The task scope names "the brief". The PD places its content in SP1 (F.2.1, F.4, CA-12) | (a) The web shows a project brief page from `brief_read`, with one-tap answers inline. (b) No web brief. Each brief notice that the PD names already shows on the health screen or in the inbox | (b): it adds no view, and every named notice has a home | (b), D-240. AP-OPTOUT moves to the inbox. PD F.8 and D-200 are amended |
| U11 | Text that the Screener has not cleared, in operator views. D-237 (SP1 U19) keeps it from briefs, prompts and consumer reads | (a) Show it as plain text with a "not screened" mark. (b) Hide it behind a reveal action | (a): the operator must see what it approves, and plain text cannot run script | (a), D-240 |
| U12 | Owner of the code list that the UI translates, and a code with no Arabic text | (a) The D-204 process definition holds every code with its parameters and English text. SP4 adds Arabic. A code with no Arabic text fails the build. (b) Each producer ships its own list. SP4 merges. A missing text falls back to English | (a): one source, and the D-19 rule holds at build time | (a), D-240. SP1 work |
| U13 | Digits and dates in Arabic | (a) Western digits and Gregorian dates in both languages. (b) Arabic-Indic digits in Arabic | (a): ids, hours and versions read the same in both languages and in exports | (a), D-240 |
| U14 | Health warnings the PD does not set: nightly copy age, weekly readiness check age, last restore drill age | (a) Warn when the nightly copy is over 26 hours old or the readiness check over 8 days. Show the drill date with no warning. (b) Show the ages only | (a): a missed nightly copy or weekly check is otherwise a silent date | (a), D-240. Changed by D-245 (S1): the readiness check belongs to the standby add-on |
| U15 | Producer of phone notices. F.6 says "SP4 inbox and push". PD C.2.7 gives ntfy to SP2. The register lists both | (a) SP2 sends every notice. SP4 is the inbox that a notice opens. (b) SP4 sends notices from approval events | (a): PD C.2.7 holds the ntfy rules, and one sender avoids duplicates (H5-13) | B7, D-240: the FL-31 split |
| U16 | Accessibility target. No source sets one | (a) WCAG 2.2 AA, checked in the UI end-to-end tests in both languages. (b) No stated target | (a): the operator answers on a phone, and a stated target is testable | (a), D-240 |
| U17 | How the Arabic UI text and guides are made and checked | (a) English is the source. A translation pass writes Arabic. A lint checks structure. The operator checks a sample each release. (b) The operator reviews every Arabic string | (a): it fits the 30-minute week (D-181) | (a), D-240 |
| U18 | The minimal page after M4. PD H.1 says SP4 replaces it | (a) Retire it at M4, after the parity test passes. (b) Keep it as a fallback when the app fails to load | (a): one approval UI and one rendering surface to test (T-08) | (a), D-240. Changed by D-245 (S10): the M1 page is the first slice of the one web app, with the Settings area. No throwaway page and no parity test. Changed by D-248 (G7): SP4 builds the web UI from M1, SP1 the API |
| U19 | Stream reconnect. F.8 states no resume | (a) On reconnect the UI reads its views again, then subscribes fresh. (b) The Stream takes a last event id and replays from that journal position | (a): no new contract, and each view reads current state | (a), D-240. PD F.6 is amended for browser views |
| U30 | The purge view. D-237 (SP1 U23) gives the operator one purge state. No source asks for a state per holder | (a) One purge state, plus the names of the holders that have not confirmed. (b) One state only | (a): the operator can then see which machine to switch on | Q27 (a), D-240 |

### 8.2 Builder's

| Id | Item | Settled by |
|---|---|---|
| U20 | App framework, router, state and component kit. D-33 sets TypeScript only | Internal |
| U21 | Right-to-left layout, mixed-direction text, and the language choice kept in the browser | Internal. Stays Builder's. Confirmed by D-250 (B4-23) [D-250] |
| U22 | Phone-friendly layout, and the stable inbox address that a notice opens. SP2 sets the notice contract (FL-31) | Internal for the phone-friendly layout. The address settled by D-250 (B4-7, corrected to the D-240 B7 split): SP2 sends approval notices, SP1 the sign-in lock notice, and SP4 owns the stable inbox address that a notice opens, an SP4 contract in FL-31 [D-250] |
| U23 | Signal and metric names under the GenAI conventions | Internal. Stays Builder's. Confirmed by D-250 (B4-19): names follow the OpenTelemetry GenAI conventions [D-250] |
| U24 | Chart and metric rendering | Internal |
| U25 | Activity view layout and animation | Internal |
| U26 | Errors view: which Health and Runs entries it lists (D-18) | Internal |
| U27 | Form of the isolated attachment origin (SP1 serves it), and how the UI hands over a new token secret | Internal, with SP1. Settled by D-240 (Q8) for the token handoff of clients other than connectors. For connectors D-252 (X2) narrows Q8: Keycloak issues the tokens by its device grant, the screen shows the user code, and SP1 completes the enrolment and returns the epoch (D-252 apply, M9) [D-252]. The origin settled by D-250 (B4-8 a): a second port on the same host name with short-lived signed links, plus download-only, sandbox and no-sniff headers [D-250] |
| U28 | Format and place of the user guides and their screenshots per language | Internal. Settled by D-240 (Q23). Settled by D-250 (B4-9): the guides are in the signed bundle in English and Arabic. SP4 owns the guides, SP6 the manifest [D-250] |
| U29 | The new tests of section 7 join the step-5 case list | Internal. D-240 (B12) |

### 8.3 Open after D-252

These points are not settled by the D-252 rulings for this design [D-252]. Points marked "Resolved" were settled later by L1 or the apply fixes [D-252].

1. P8 (the quarantine reason) and P13 ("not watched", read-only for tracked work) name only the brief. This design has no web brief (U10). No ruling says whether the health screen or the connector view shows them.
2. P11: "the screen shows the repair" does not name the screen.
3. Resolved by the D-252 apply (`../12-consumer/apply-gaps-5.md`, M4): the upgrade command is in the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240, Q22). Finding before the fix: P6: "the upgrade command" is not named as a CLI command of SP6 or a command of the connector.
4. P2: "the machine's screen" for a revoke is not named among the screens of 1.1.
5. Resolved by D-252 (L1): a host build older than the floor, or not in the floor table, is quarantined, not "soft enforced" (section 5). Finding before the ruling: P6 quarantines the sessions of a host version that is not in the floor table. "Weak host" in section 5 still reads "soft enforced". No precedence line says which holds.

## Conflicts with SP1 or the register

| Finding | Evidence | This design |
|---|---|---|
| R1. FL-20, FL-21 and FL-47 read owner "unclear (F6)" in register revision 2 | PD F.1 and the F.8 rule now say SP1 owns the one surface and sign-in (D-237, SP1 U5) | Resolved by register revision 3 (FL-20, FL-21, FL-47). Each owner cell reads SP1 (F.8 rule, D-237). Follows F.8 |
| R2. FL-36 to FL-39 read owner "unclear (F10)" in register revision 2 | PD F.1 and C.2.13: SP1 owns the process, SP6 packages it, SP4 shows it (D-237) | Resolved by register revision 3 (FL-36, FL-37, FL-38): owner SP1. The FL-39 owner is resolved by D-240 (SP6 U5). Shows the state only |
| R3. FL-53 read owner "unclear (F7)" in register revision 2 | PD F.1: SP5 owns filing and polling (D-237) | Resolved by register revision 3 (FL-53): owner SP5 (F.1, D-237). Builds the review and AP-FILE only |
| R4. FL-31 listed SP4 as producer in register revision 2 | PD C.2.7 places notices in SP2. F.6 names "SP4 inbox and push" as consumers of the approval events | The register part is resolved by register revision 3 (FL-31): the producers are SP2 and SP1. Resolved by D-240 (B7, E3) |
| R5. FL-58 carries agent states and drill-down text for D-219. Its owner is open, and no section names the carrier | F.6 carries no text ([call C47]). F.8 Runs and agents names no messages or tool calls | Resolved by D-240 (SP4 U4) |
| R6. FL-59 carries host cost (D-53). Its owner is open, and no F message carries it | F.4 `post_tool` carries active hours only. PD E.5.2 needs host spend when the connector reads it | Resolved by D-240 (Q19) |
| R7. FL-60 carries control-plane active time to H.7. Its owner is open | PD H.7 names control-plane session events. F.8 has no such area | Resolved by D-240 (SP4 U6) |
| R8. The task scope names "the brief" for SP4 | F.2.1 `brief_read`, F.4 `session_start`, CA-12 and FL-45 place the brief in SP1 | Resolved by D-240 (SP4 U10) |
| R9. `00-completeness.md` lists 43 SP4 decisions | `completeness.py` now assigns 45. The matrix added D-239 and D-240 | This design cites each. Resolved: the list now agrees with `completeness.py` |
| R10. The G.4 phone delivery test has no owner | PD G.4 says "Before M4". Delivery is SP2 (C.2.7). The inbox is SP4 | Resolved by D-240 (Q26). Section 7 names it |
| R11. D-238 gives D-219 to SP2 and SP4. U2 (a) and U4 (a) also need SP1 work: the store and the event relay | Store and events are SP1 surfaces (PD C.2.2, F.6) | Resolved by D-240 (Q5, SP4 U4) |
