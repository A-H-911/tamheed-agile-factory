# Size of v1

Date: 2026-12-05.

Size estimate of v1 for the operator. It decides nothing.

## Sources

- `../../decisions-log.md`: the Precedence section, and rows D-237 to D-247.
- `batch.md` and `batch3.md`, section "Rulings". The batch3 rulings are ruled but not applied. This file shows them as an overlay and never as file text.
- `../06-product-design/`: 00-overview, C.3, F.1 to F.10, G.2, H.2, H.4, H.5, H.6.
- `../08-subprojects/sp1-server-core.md` to `sp7-feedback-server.md`, and `../08-subprojects/00-flow-register.md`.
- `feedback-channel-views.md`, round 2: the reviewers' Forgejo-tracker proposal (feature 1 only).

## Counting rules

| Item | Rule |
|---|---|
| Container | One row of PD C.3, plus the standby role of the server image on the standby machine (PD F.10 standby package). The feedback server counts as three containers (server, its Keycloak, its PostgreSQL), because PD C.3 and F.9 name all three. A sub-project "runs" a container when its code is the main program in it. SP6 packages every image (PD F.10) |
| Process | A program outside the stack that a sub-project builds: the CLI, the connector command, the loop driver, the separate import tool |
| Interface | One MCP tool (F.2.1 to F.2.7), one engine tool (F.2.8), one A2A task type (F.3), one hook message (F.4), one runner message (F.5), one event (F.6), the export format (F.7), one F.8 area, one distinct F.9 row name, one F.10 artifact row. F.9 has 26 rows under 23 names (SP5 side 16 rows, 13 names; SP7 side 10). The per-sub-project interface counts overlap: the 3 F.9 rows of SP1 are also in the SP5 and SP7 counts, so they do not sum to the total |
| Flow | One row of the flow register. "Owner" is the owner cell of the register. "Takes part" counts the distinct flow ids that section 4 of the design names |
| Operator's row | One row of section 8.1. "Open" means the file has no ruling for it |
| Builder's row | One row of section 8.2. "Open" means the row is not marked settled, replaced or removed. A row settled in part counts as open. The row that adds the new tests to the step-5 case list counts as open |
| Spike | One row of PD H.4. A probe that a ruling or a design names outside H.4 is listed apart, not in the total |
| Exit test | One H.5 row (H5-01 to H5-16, in table order) or one H.2 milestone exit test. "Section 7 rows" counts every row of the design's test table |
| Screens | The specs give no screen count. This file names the areas and screens and writes "not stated" |

## Sub-project tables

### SP1 server core

| Measure | Count | Items |
|---|---|---|
| Containers and processes | Main program of 1 container. 1 add-on process. 1 shared client in 2 containers | `server` (engine, MCP, A2A edge, hook API, F.8 surface, mirror, exporter, approval records). The standby process (server image, standby role, add-on only). The runner client in `sandbox-launcher` and `runner`. The scan module also runs in `agent-worker` |
| Interfaces owned | 28 MCP tools, 30 engine tools, 12 hook messages, 5 runner messages, 16 events, 1 export format, 33 F.8 areas (surface), 3 F.9 rows | F.2.1 to F.2.7. F.2.8. F.4. F.5 and F.5.1. F.6. F.7. F.8: SP1 owns the surface, SP2 serves 5 areas behind it, SP4 builds the UI. F.9: Import API, Import ids, Accepted reports (the pull). F.11 |
| Register flows | Owner of 54. Takes part in 69 of 73 | FL-69 (the pull) reads "owner open". Batch3 F2 gives it to SP1 |
| Operator's rows (8.1) | 24. Open: 0 | D-237 U1 to U23, D-240 U36. Section 8.4 names two missing owners (the settings catalog, the M1 slice). Batch3 G7 and G8 rule both |
| Builder's rows (8.2) | 12. Open: 11 | U24 to U35. U34 settled by D-240 Q28. U35 is the step-5 case list |
| Spikes | 8 in section 2.2 | S1, S2, S6, S8, S9, S11, S16 (Forgejo), S17 (Keycloak MCP sign-in). The body also depends on S14 (MCP headers, F.2) and S18 (step-up, G.2.1) |
| Exit tests | 11 H.5 rows. M1 exit with Gate C. 45 section 7 rows | H5-01, 02, 06, 07, 08, 09, 10, 11, 12, 14, 15 |

### SP2 agents

| Measure | Count | Items |
|---|---|---|
| Containers and processes | Main program of 1 container. 1 module in `server` | `agent-worker` (worker, router, budget guard; the watchdog is its main process, D-241 R5). The approval service runs in `server`. Notices go to the optional `ntfy` |
| Interfaces owned | 4 A2A task types. 5 F.8 areas behind the SP1 surface | F.3 (`converse`, `intake`, `plan`, `explain`). Approvals, Away plan, One-tap answers, Runs and agents, Compensating Change Request. Producer of the agent state event (F.6). Caller of the 30 engine tools |
| Register flows | Owner of 6. Takes part in 22 | FL-06, 08, 25, 29, 31, 57 |
| Operator's rows (8.1) | 23. Open: 0 | U1 to U22, U33, ruled by D-240 and D-241 |
| Builder's rows (8.2) | 10. Open: 9 | U23 to U32. U25 settled. U32 is the step-5 case list |
| Spikes | 4 | S1, S2, S4, S7 |
| Exit tests | 8 H.5 rows. M2. 37 section 7 rows | H5-01, 05, 06, 07, 09, 10, 13, 15 |

### SP3 connectors

| Measure | Count | Items |
|---|---|---|
| Containers and processes | 0 containers. 2 processes per consumer machine. 1 module in the CLI. 2 packages | The local connector command (one run per hook), the loop driver. `connect` and `connect --reauth` (SP6 ships them). The Claude Code plugin `taf` and the OpenCode npm plugin |
| Interfaces owned | No PD F section | Producer of the 12 F.4 messages and of the MCP calls. Owns the host-floor table (D-240 Q23), the connector packages and the committed pointer |
| Register flows | Owner of 0. Takes part in 23 | |
| Operator's rows (8.1) | 15. Open: 0 | U1 to U14, U31 |
| Builder's rows (8.2) | 16. Open: 15 | U15 to U30. U21 settled. U24 and U26 settled in part. U30 is the step-5 case list |
| Spikes | 5 in section 2.2 | S3, S4, S6, S8, S17. Section 6.1 also depends on S14 |
| Exit tests | 6 H.5 rows. M3 on both hosts. 29 section 7 rows | H5-04, 07, 08, 11 (again at M3), 12, 15 |

### SP4 web control plane and observability

| Measure | Count | Items |
|---|---|---|
| Containers and processes | 0 containers of its own | UI files in the server image. One telemetry exporter module in the `server` process. The optional `otel-collector` receives its export |
| Interfaces owned | 1 export contract. 1 F.8 area as owner. UI of 33 F.8 areas | Telemetry export (FL-23, no F section). Setup wizard (FL-71). Screens: boards, inbox, health, cost, agent runs, the live activity view, Settings, Keycloak screens, connector settings, add-a-machine, secrets, the feedback screens of the installation. Screen count not stated |
| Register flows | Owner of 2. Takes part in 26 | FL-23, FL-71 |
| Operator's rows (8.1) | 20. Open: 0 | U1 to U19, U30 |
| Builder's rows (8.2) | 10. Open: 9 | U20 to U29. U28 settled. U27 settled in part. U29 is the step-5 case list |
| Spikes | 0 gate M4. 3 read | S1, S2, S4 |
| Exit tests | 1 H.5 row. M4. 32 section 7 rows (1 marked removed) | H5-04. Removed: minimal page parity (D-245 S10) |

Batch3 overlay: G7 gives SP4 the web UI from M1. G8 gives SP4 the settings screens and SP1 the catalog and its API.

### SP5 tamheed import tool

| Measure | Count | Items |
|---|---|---|
| Containers and processes | 0 containers. 1 process outside the product | The separate import tool on the consumer machine (D-245 S8). Batch3 G9 has SP6 package it |
| Interfaces owned | 13 F.9 rows (tool side) | `import_preview`, Fidelity report, `import_final`, Re-import, Import API, Import ids (2 rows), Importer, Import source, Pinned schema, Preview project (2 rows), Archive (2 rows), Switch commit, Mapping. SP1 implements the load. Producer of F.7 snapshots for the import |
| Register flows | Owner of 2. 14 named in section 4, 6 with a live role | FL-24, FL-64. Live roles: FL-18, 20, 24, 25, 52, 64. The others read "none", "replaced" or "leaves SP5" |
| Operator's rows (8.1) | 27. Open: 0 | U1 to U25, U34, U35 |
| Builder's rows (8.2) | 8. Open: 6 | U26 to U33. U30 replaced and U31 removed by D-246. U33 is the step-5 case list |
| Spikes | 1 | S6. S5 removed by D-246 |
| Exit tests | 1 H.5 row. M5. 27 section 7 rows, 7 marked replaced or "leaves SP5" | H5-03 |

### SP6 distribution

| Measure | Count | Items |
|---|---|---|
| Containers and processes | 2 images built. 8 stack services composed (6 required, 2 optional). 1 standby package. 1 runner package. 1 runner VM role. The CLI | Server image, launcher image. `server`, `agent-worker`, `keycloak`, `postgresql`, `test-docker`, `sandbox-launcher`; optional `ntfy`, `otel-collector`. Standby package: standby role and second `ntfy`. brew, choco and the Linux script carry the CLI |
| Interfaces owned | 16 F.10 rows | Server image, launcher image, runner package, brew and choco, Linux path, two connectors, pipeline, checksums, standby package, release bundle, private channels, M1 slice, `upgrade` and `backup`, pipeline credentials, real-store copies |
| Register flows | Owner of 1. Takes part in 19 | FL-43 |
| Operator's rows (8.1) | 19. Open: 0 | U1 to U19 |
| Builder's rows (8.2) | 13. Open: 12 | U20 to U32. U32 settled. U31 is the step-5 case list |
| Spikes | 7 in section 2.2. 2 more in the body | S3, S4, S6, S9, S10, S11, S15 (free runtimes). Body: S12 (daemonless builder), S13 (runner VM) |
| Exit tests | 5 H.5 rows. M6. 24 section 7 rows (1 marked removed) | H5-02, 06, 10, 11, 14. Removed: standalone mode (D-245 S3) |

Batch3 overlay: G14 gives SP6 the one-machine free-path exit test (D-245 S12) at M3. C3 moves the standby package out of the M1 delivery list. G9 gives SP6 the import tool package.

### SP7 feedback server

| Measure | Count | Items |
|---|---|---|
| Containers and processes | 3 containers on a separate host | Feedback server, its Keycloak, its PostgreSQL. On the pilot host, an ngrok agent forwards to it. Each Keycloak needs about 1.25 GB of memory (batch3 F8) |
| Interfaces owned | 10 F.9 rows. 1 contract not yet written | Feedback server, Registration, Report, Security report, Public status page, Limits, Quota guard, Accepted reports, Released, Hosting. U3 proposes a new PD F section. Section 4.2 describes 11 cross-project flows with no ids. Screens: triage UI, public status page, settings and admin screens. Screen count not stated (U20) |
| Register flows | Owner of 5. Takes part in 13 | Owner: FL-65, 66, 67, 68, 70. Server side of FL-69. Touches FL-07, 20, 25, 43, 53 |
| Operator's rows (8.1) | 24. Open: 24 | U1 to U17, U19 to U24, U27 |
| Builder's rows (8.2) | 3. Open: 3 | U18, U25, U26 |
| Spikes | 1 in H.4. 1 probe outside it | S19 (ngrok quota). U25: a second Keycloak and PostgreSQL on one machine |
| Exit tests | 0 H.5 rows. 21 section 7 rows | The file reads "SP7 exit test: open" (U21). Batch3 F6 rules an exit test at M5 |

Batch3 overlay on the 24 open rows (judgment on "in part"):

| Bin | Count | Rows | Batch3 rulings |
|---|---|---|---|
| Settled | 5 | U1, U2, U12, U19, U27 | F2, C10, C11, C13, F3 |
| Settled in part | 10 | U3, U6, U7, U8, U11, U13, U15, U17, U21, U23 | F7, F1, F1, F1, F1 and C13, C12, F4, F5, F6, F8 |
| Not touched | 9 | U4, U5, U9, U10, U14, U16, U20, U22, U24 | none |

- F1 rules that the reporting installation verifies, reopens or withdraws "through the server". It does not say "owner-only" (U8).
- F1 keeps Advisory Id for a real advisory and adds a Report Id. U11 (a) put the server report id in Advisory Id.
- Batch3 says that the SP7 rows it does not settle come after it, with an SP7 cross-design review.

## Totals of v1

| Measure | Count | Notes |
|---|---|---|
| Containers and roles | 15 | Installation stack: 6 required, 2 optional. Standby add-on: 2. Runner roles: 2 (`runner`, runner VM). Feedback server: 3. PD C.3 has 12 rows |
| Processes outside the stack | 4 kinds | The CLI, the connector command, the loop driver, the separate import tool |
| Interfaces | 168 | 28 MCP tools, 30 engine tools, 4 A2A task types, 12 hook messages, 5 runner messages, 16 events, 1 export format, 33 F.8 areas, 23 F.9 rows (13 SP5, 10 SP7), 16 F.10 rows |
| Register flows | 73. 71 live | FL-26 and FL-56 reversed by D-246. FL-69 owner open (batch3 F2: SP1). Owners: SP1 54, SP2 6, SP3 0, SP4 2, SP5 2, SP6 1, SP7 5 |
| Spikes | 18 in PD H.4 | S1 to S4, S6 to S19 (S5 removed). Outside H.4: the C8 device-code check per host, the G20 Keycloak lockout check, the SP7 U25 second-Keycloak probe |
| Operator's rows | 152 in all. 24 open, all SP7 | SP1 24, SP2 23, SP3 15, SP4 20, SP5 27, SP6 19 are ruled. With the batch3 overlay: 9 untouched, 10 in part. Part F of the first batch (bin changes) is not ruled (D-240). Its row count is not in the files read |
| Builder's rows | 72. Open: 65 | Rows: SP1 12, SP2 10, SP3 16, SP4 10, SP5 8, SP6 13, SP7 3. Open: SP1 11, SP2 9, SP3 15, SP4 9, SP5 6, SP6 12, SP7 3 |
| Exit tests | 15 H.5 rows. 9 H.2 milestone rows | Also: the free-path exit test (D-245 S12, at M3 by G14). The two-machine drill (H5-11) is the exit test of the standby add-on. SP7's own exit test (batch3 F6) |
| Section 7 rows | 215 | SP1 45, SP2 37, SP3 29, SP4 32, SP5 27, SP6 24, SP7 21. 9 of them are marked removed, replaced or "leaves SP5" |

## The eight features of 2026-12-05

"Adds" is the difference against the option that the operator did not take. That option is named first in each row, as "batch row X, option (y), not taken". It is a baseline, not a ruling. Each size label is a judgment. Its counts follow it.

| Feature | Adds | Relative size | Saved if deferred | Rulings it would touch |
|---|---|---|---|---|
| 1. The custom feedback server (SP7) with its own Keycloak, PostgreSQL, triage screens, public page, encrypted security route and quota guard | Against: the product repo's Forgejo tracker, which both reviewers chose (`feedback-channel-views.md`, round 2). Under the tracker: Forgejo in its own Compose project (its database not stated), filing and polling by a forge adapter on the shape of FL-26 and FL-56, spike S5 again on Forgejo, a manual encrypted security handoff. Forgejo gives accounts, moderation, search and public issues. Codex calls Forgejo smaller to build and operate "if it already hosts the product repo". OpenCode calls it smaller to build, and the running cost about a tie on one machine. SP7 adds: 3 containers on a separate host (about 1.25 GB for the second Keycloak). 10 F.9 rows and 1 server contract (U3). Flows FL-65 to FL-70. Triage UI, public status page, settings and admin screens in English and Arabic (count not stated). Security route with a key file and rotation (U10). Quota guard on requests and bytes (F4). Its own backups (U14). Spike S19 and probe U25. 21 section 7 rows and its own exit test at M5 (F6). 24 open Operator's rows. On the installation (SP1 by F2): registration, sender, security encryption, daily status check, the pull | Large (judgment). 1 of 7 sub-projects. 24 of 24 open Operator's rows. 3 of 15 containers. 6 of 73 flows. 10 of 23 F.9 rows. 1 of 18 H.4 spikes | The SP7 design, LLD and build. 3 containers and the second Keycloak's memory. FL-65 to FL-70. S19 and U25. The SP7 exit test. 24 open rows. D-246 reversed D-68 and D-69, so a deferral with no other carrier leaves no feedback path in v1. A switch to the tracker keeps a feedback path and adds a forge adapter, S5 on Forgejo and a Forgejo host (judgment) | D-246: N6 and its lines hosting, identity, public view, security, limits, to work, own host, own host confirmed, owner, quota guard. Batch3 C10 to C13 and F1 to F8. D-67 (held through the public page). D-63 (the governed channel). PD H.2 M5 (F6). A switch to the tracker would also lean on D-245 N3 (Forgejo) (judgment) |
| 2. Forgejo as a second supported git host beside GitHub | Against: batch row N3, option (a), not taken: GitHub with a free account as the one tested forge. Adds: spike S16 (Forgejo pull-request flow). A Forgejo variant of FL-27 (mirror fetch, pins, pull-request state, git events). A second forge test set, "both tested in v1" (count not stated). SP7 U13 reads release tags on either forge. A Forgejo instance for the tests (judgment). No container in the stack, no F section, no flow id, no H.5 row, no Operator's row | Small (judgment). 1 of 18 H.4 spikes. 1 of 73 flows widened. 0 containers. 0 interfaces | S16. The second forge adapter and its tests. The test Forgejo instance. Fact: the ruled fallback already ships v1 with GitHub only if S16 fails (D-245 "N3, forge") | D-245 N3 (c) and "N3, forge". PD B.6 git forge row. Batch3 C12 and SP7 U13 (which forge the release reader reads) |
| 3. The second-machine standby add-on designed in v1 | Against: batch row S2, option (b), not taken: the add-on after v1, with the ruled S1 (a) still standing (one machine, optional backup destination). Adds: 2 processes on a standby machine (standby role of the server image, second `ntfy`). The standby package with the weekly readiness check (F.10). 3 identities (standby token, second ntfy publisher and reader tokens, PD G.2). The synchronous standby endpoint (D-237 U2). 2 standby-only flows (FL-36, FL-39) and standby branches in FL-35, FL-37, FL-38, FL-40, FL-49. The standby fields of the F.8 "Backup and standby" area. The G.6.1 standby runbook (nine steps, estimated 3 h 10 min). Exit test H5-11 (the two-machine drill) and its M3 run. 4 section 7 rows (SP1 readiness check, SP2 home-loss notice part, SP6 package, SP6 home-loss notice). No spike | Medium (judgment). 2 processes. 2 of 17 G.2 rows, holding 3 identities. 2 of 73 flows, plus branches in 5. 1 of 15 H.5 rows. 0 spikes. The OpenCode merit note calls the standby LLD "a large parallel surface" (batch S2) | The standby LLD. 2 processes, 1 package, 3 identities. FL-36, FL-39 and the standby branches. The two-machine drill. Not saved: the backup destination, the ledger and the same-machine Gate C (S1, M1 to M5 stay) | D-245 S2 (a). S1 (the add-on stays an option with no design). D-182: the 4-hour target shows only with a tested standby (M3), so v1 shows none. D-237 U1, U2, U14. D-240 Q2. D-241 R4. D-236 (7). D-234 (the standby runbook). Batch3 C2, C3, G24. PD H.2 M3 row. H5-11 |
| 4. Accepting an existing Keycloak, plus product screens that wrap Keycloak | Against: batch row K4, option (a), not taken: Keycloak and PostgreSQL in the stack only; plus batch row U1, option (a), not taken: the Keycloak console counts and the product links to it. Keycloak in the stack is in both options. Adds: a second Keycloak mode at setup: check administrator rights on its own realm, refuse and say why (FL-71 failure rule, SP1 and SP6 failure rows). How the backup holds the database of an existing Keycloak: not stated. The F.8 Identity area: "screens for everything an operator of this product needs from Keycloak" (count not stated). The named screen that edits, restarts and rolls back the Keycloak server options (U2). SP4 test "Keycloak screens". SP7 U20 asks the same wrap for maintainers | Small (judgment). 1 of 33 F.8 areas and 1 named screen. 2 deployment modes for 1 of 6 required containers. 0 spikes. 0 new flows. The screen count is not stated | The existing-Keycloak branch and its tests. The Identity area. The Keycloak server options screen | D-245 K4 (b), "K4, existing Keycloak", U1 (b), "U1, follow-up (a)", U2 (the Keycloak options screen). D-242 (3) as U1 (b) reads it. SP7 U20 (open) |
| 5. Both Claude Code and OpenCode passing M3, with OpenCode built first | Against: batch row N5, option (a), not taken: OpenCode with a local model passes M3 and the Claude Code path counts under the LLM exception. F-03 already puts both hosts in v1. D-245 S12 with batch3 G14 needs OpenCode at M3 in any case. Adds: a full M3 exit run on Claude Code too. The order change: the OpenCode connector first, then Claude Code. Per-host runs already exist for S4, S14 and S17 and for the C8 check (judgment). Real-host runs under the $5 cap on both hosts (count not stated). No new container, interface, flow or spike | Small over N5 (a). Medium if one host leaves v1 (judgment). 0 containers. 0 interfaces. 0 flows. 0 spikes. 1 more host on 1 milestone exit test. One host is 1 of 2 connector packages | Over N5 (a): one M3 exit run. If one host leaves v1: 1 of 2 connector packages, its per-host runs of S4, S14 and S17 (and S3 for OpenCode), its contract tests and floor rows, one M3 run. If OpenCode leaves, the free-path exit test has no host | D-245 N5. F-03. D-245 S12 and batch3 G14 (OpenCode). PD H.7 coverage rule ("both hosts"). D-29. D-74. D-240 Q24 (the Claude Code names). D-245 K1 (spikes in each host) |
| 6. Every identity in Keycloak (K1 (b)) with two Keycloak clients per connector (C8) and the per-machine delegation (K6, C4) | Against: batch row K1, option (a), not taken: people only, machines keep server-issued tokens and hooks never depend on Keycloak, plus batch row K6, option (a), not taken: the hook credential sends the chat answer. The two tokens of D-26 exist in both. Adds: Keycloak clients for 9 machine identity kinds of PD G.2 (MCP and approval per connector, local tool, runner, peer, worker, import, CI results, standby). Instance count not stated. The inventory lists 38 identities (batch.md). Device-code enrolment that also approves AP-PROC and returns the epoch (C8, D-241 R1). Offline check, SP1 deny list, 5-minute tokens (K3). Hooks stop when Keycloak is down for longer than the token life. A per-host MCP fallback to server-issued tokens (C7). The 12-hour delegation bound to the exact question, and the PM §9.1 amendment (C4). 2 new flows (FL-72, FL-73). Spike S17 per host and the C8 check outside H.4. Section 7 rows: SP1 offline token check and chat delegation, SP3 chat delegation | Medium (judgment). 2 of 73 flows. 1 of 18 H.4 spikes, run on 2 hosts, plus 1 probe outside H.4. 9 of 17 G.2 rows change issuer. 0 containers. It reaches SP1, SP2, SP3, SP5 and SP6 | FL-72, FL-73. S17 and the C8 check. The delegation. The hook dependency on Keycloak. The C7 second token path. Not saved: the OpenCode merit note says K1 (a) needs a full machine-credential contract of its own (batch K1) | D-245 K1 (b), K3, K6 (b), "K6, delegation". Batch3 C4, C7, C8. D-242 (4): the batch K1 row says option (a) "narrows constraint 4". D-240 Q7, Q8 as changed. D-241 R1. PD G.2 rule rows. D-34 as K6 narrows it |
| 7. The live animated activity view kept as ruled (S6) | Against: batch row S6, option (b), not taken, which both reviewers chose: state, current work, errors and run history with a retention setting, animation later. FL-58, the Q5 data, states and run history serve both options. Adds: the live animated view of work between agents, and its layout (SP4 Builder's row U25). Message text kept for the life of the project (D-240 Q5) instead of its own retention rule (S6 merit note). Whether the F.6 agent state event stays under (b): not stated | Small (judgment). 1 view of SP4. 1 Builder's row. 0 containers. 0 spikes. 0 new flows. 0 Operator's rows | The animation and the live layout (U25). The life-of-project retention of message text, if (b) brings a retention setting | D-245 S6 (a). D-219. D-240 SP4 U1, U3. D-240 Q5 (retention). PD H.2 M4 row. D-238 (D-219 to SP2 and SP4) |
| 8. A UI for every setting, the settings catalog and the setup wizard | Against: no batch option. The baseline is the inventory: 193 settings, 153 with no web UI place, of which 61 have no stated place at all (`batch.md`, intro and row U5). Those stay as a file or a CLI flag. The setup path with no wizard: not stated. 153 is an upper bound: U5 keeps a fixed value as a constant, not a setting. Adds: one catalog of 193 entries, each with scope, default, check, screen and the component that checks and applies it (U5, G8). Generated Settings screens and guide for up to 153 settings (count of screens not stated). 4 F.8 areas: Settings, Setup wizard, Connectors, Secrets. FL-71. The wizard steps: data folder, administrator, backup destination, model provider, optional features, Keycloak server options. The single-use code (C6). Connector settings sent at `session_start`, the add-a-machine screen, a local repair screen that works while SP1 is down (U3, G8). Protected-file changes that `connect` applies and acknowledges. "Last applied" per connector (G29). Secret screens (U4). A UI entry and rotation for 4 pipeline credentials (X6). The feedback server's limit and budget settings. Section 7 rows: SP4 Settings screens and Secrets, SP3 Local repair, SP2 preset check | Large (judgment). 193 catalog entries. Up to 153 new UI places. 4 of 33 F.8 areas. 1 of 73 flows. Each sub-project names the checker of its settings (G8). 0 containers. 0 spikes | The catalog generator and the screens of up to 153 settings. The wizard. The local repair screen. The connector settings push. The secret screens | D-242 (3), the operator's instruction "every configuration of the system must have UI". D-245 U1 (b), "U1, follow-up", U2, U3, U4, U5, S9, N4, M1, M8, X6. Batch3 C6, G8, G29. D-246 "N6, limits" and "N6, quota guard" |

## Order by size (judgment)

1. Feature 1, the feedback server: large.
2. Feature 8, a UI for every setting: large.
3. Feature 6, every identity in Keycloak: medium.
4. Feature 3, the standby add-on: medium.
5. Feature 5, both hosts at M3: small over N5 (a), medium if one host leaves v1.
6. Feature 4, existing Keycloak and wrap screens: small, screen count not stated.
7. Feature 2, Forgejo: small.
8. Feature 7, the animated activity view: small.

## Operator decision (2026-12-05)

Shown this estimate, the operator chose to keep v1 as ruled: no feature is deferred or changed before the spikes.
