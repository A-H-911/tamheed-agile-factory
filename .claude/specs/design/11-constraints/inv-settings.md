# Inventory of the settings of Tamheed Agile Factory

Date: 2026-12-05

Inventory of facts for the D-242 ruling batch. It proposes nothing.

## How to read this file

- The file lists each configurable value that the read files name: a setting, a default, a threshold, a cap, a limit, a list, a schedule, a mode switch, a choice per project or per repo, a credential entry, a file that configures behaviour, a CLI command or flag that sets something, and an install-time choice.
- Sources: `decisions-log.md`, `design/06-product-design/`, `design/01-process-model/`, the six designs and the flow register in `design/08-subprojects/`, and `design/process/process-definition.yaml` for names.
- Citation forms: F-nn and D-nnn are rows of the decisions log. "PD F.8" is a section of the product design. "PM §6.4.1" is a section of the process model. "SP3 §5" is a section of a sub-project design, and "SP3 U8" is a row of its section 8. "[call]" marks a design call that Gate A accepted (D-227).
- Scope words: installation, project, repo, connector, machine, agent, release, user. "Per sprint" and "per item" narrow a project scope.
- "Not stated" means that the read files give no answer. This file fills no gap with a guess. "Not applicable" marks a command or an act that has no default.
- Column 5 starts with the place: `web UI`, `CLI`, `file` (also "committed file", "per-machine file", "per-machine store"), `approval`, `agent tool`, `server setting`, `set by the system`, `release content`, `open item`, `fixed value` or `not stated`.
- PD F.8 names "settings" as one word in its area "Projects and repos". SP4 §1.1 names "Settings" in its part "Projects, repos, tokens". Neither text lists the settings. This file counts a setting as `web UI` only when a spec sentence names the web UI, a web page or a screen for that setting.
- Where a setting is a work item, or a field of a work item, that the operator can write, this file marks the row `web UI` "by two sentences": PD F.8 "Items and boards" gives the operator "The same reads and writes as MCP, under the operator's principal". The same mark stands for a setting that the spec places at project creation or in the process template.
- A "fixed value" is a number or a rule that the spec states with no word about a setting. This file does not judge whether such a value is configurable.
- Plan and acceptance thresholds (D-181, D-195, D-205, D-207, D-220, D-226) are in the table. Their rows say "plan threshold".
- Rule for column 6 where a row gives no code: PD E.4 has one row "Process, budget, settings". It gives the right to the operator, and to the main agent only with a live operator approval. The row gives it to no other actor. PM §4 defines AP-PROC as "Any process change, which includes a repo link to the project, a change to protected connector files and a Flow or Sprint mode switch". The spec does not say whether a change of a project setting is a process change.
- D-242 says that earlier rows and spec text can conflict with it until the second batch is ruled.

## Table 1. Settings

| Id | Setting | Scope | Default if the spec gives one | Where it is set today as the spec states it | Who may change it and under which approval code, if stated | Source |
|---|---|---|---|---|---|---|
| C1 | Install: install mode (Docker Compose stack or standalone) | installation | Docker Compose stack | CLI: `tamheed-agile-factory up` or `up --standalone` | not stated | D-13, D-154; PD C.3, F.10; SP6 §1.1 |
| C2 | Install: machine role (home server, second machine, runner) | machine | not stated | CLI machine config. It holds "The role of the machine and the installed version". The second-machine package is "installed with a second-machine role". | not stated | D-240 (SP6 U4, U9); SP6 §3.1; PD F.10 |
| C3 | Install: listener bind address | installation | localhost and the tailnet interface only. No LAN listener. | file: the Compose file holds the "listener bindings". The mechanism is an internal item (SP6 U22). | not stated. D-15 says "the private tailnet/LAN interface". D-160 says "No LAN listener". | D-15, D-160; PD C.3; SP6 §3.1, §6.1 |
| C4 | Install: host name of the control plane (one stable tailnet name) | installation | not stated | not stated | not stated | PD G.2.1 [call]; PD G.6.1 step 6 |
| C5 | Install: storage paths (the `data/` layout: catalog, project stores, mirrors, quarantine, backups) | installation | the `data/` layout of PD C.3 [call] | not stated. The Compose file holds the volumes. | not stated | PD C.3; SP6 §3.1, §3.2 |
| C6 | Install: secret store (OS keychain in standalone mode, Docker secrets in Docker mode) | installation | follows the install mode | not stated (the spec does not say how the operator enters a secret) | not stated | PD C.3, G.2; SP6 §6.1 |
| C7 | Install: stall deadline of the agent worker | installation | 2 minutes with no heartbeat, "set again after the pilot" | server setting ("an installation setting"), no place named | not stated | D-240 (Q13), D-241 (R5); PD C.3; SP2 §1.1 |
| C8 | Install: bound of the agent queue | installation | not stated | not stated | not stated | D-167; PD C.2.1, F.3; D-237 (U21) |
| C9 | Install: environment variables with the prefix `TAF_` | installation or machine | not stated | not stated (environment variables: the spec gives the prefix and lists no variable) | not stated | D-239 |
| C10 | Install: optional `otel-collector` container | installation | not stated ("optional") | not stated | not stated | D-18; PD C.3; SP6 §1.1 |
| C11 | Sign-in: bootstrap setup code | installation | valid for 15 minutes, works only from localhost | CLI: the CLI on the home server prints the code at first start | not stated | D-192; PD G.2.1 [call]; SP6 §1.1 |
| C12 | Sign-in: factors (a passkey, or a password plus TOTP) | user | a passkey is the first choice | web UI: sign-in screens (factors) | the operator, after the bootstrap code | D-192; PD G.2.1; SP4 §1.1 |
| C13 | Sign-in: minimum password length | installation | 15 characters | fixed value in the spec, no setting named | not stated | PD G.2.1 [call] |
| C14 | Sign-in: idle expiry of a session | installation | 12 hours | fixed value in the spec, no setting named | not stated | PD G.2.1 [call] |
| C15 | Sign-in: absolute expiry of a session | installation | 7 days | fixed value in the spec, no setting named | not stated | PD G.2.1 [call] |
| C16 | Sign-in: fresh sign-in window for AP-FILE and AP-OPS | installation | a sign-in in the last 5 minutes | fixed value in the spec, no setting named | not stated | D-68, D-192, D-212; PD G.2.1 |
| C17 | Sign-in: throttle and lock | installation | after 10 failures in one hour, sign-in locks for 15 minutes | fixed value in the spec, no setting named | not stated | PD G.2.1 [call] |
| C18 | Sign-in: recovery codes | user | ten one-time codes at bootstrap, shown once | web UI: sign-in screens (recovery codes) | the operator | D-192, D-218; PD G.2.1; SP4 §1.1 |
| C19 | Sign-in: local reset | installation | not applicable | CLI: a local reset on the home server | a person with OS access to the home server ("it needs OS access") | PD G.2.1; SP6 §1.1 |
| C20 | Sign-in: provider of authentication and authorization | installation | PD G.2.1 describes a sign-in that SP1 owns. D-242 says: "Keycloak does authentication and authorization." | not stated | not stated. D-242 states no consequence. | D-242; PD G.2.1; D-237 (U5) |
| C21 | Sign-in: number of operator accounts | installation | one operator per server in v1 | fixed value in the spec, no setting named | not stated | D-02; PD A.2, A.4 [call]; PM §2.2 |
| C22 | Tokens: connector tokens of a machine (MCP token and approval token) | connector or machine | none | CLI: `connect` shows a one-time code. web UI: the operator approves the code on the signed-in web page (Tokens). web UI: Tokens revokes. | the operator | D-15, D-26, D-48, D-240 (Q7, Q8, B5); PD F.8 Tokens, G.2; SP4 §1.1 |
| C23 | Tokens: place of the MCP token | connector or machine | not applicable | per-machine file: the MCP configuration of the host | not stated | PD G.2; SP3 §6.1 |
| C24 | Tokens: place of the approval token | connector or machine | not applicable | per-machine store: the OS credential store, read by the connector command | not stated | D-26, D-240 (B4); PD G.2; SP3 §3.1 |
| C25 | Tokens: re-issue after a restore | connector or machine | not applicable | CLI: `connect --reauth` on each consumer machine and runner. web UI: the operator approves the one-time code on the signed-in web page. | the operator | D-234, D-240 (Q8, Q22); PD G.6.1 step 6, F.10 |
| C26 | Tokens: local tool token, with the types and fields that the tool writes | project | none | web UI: Tokens (issue and revoke). The place where the operator names the types and fields is not stated. | the operator | D-140; PD E.3.3, G.2; SP4 §1.1 |
| C27 | Tokens: runner token | machine | none | web UI: Tokens. Enrolment uses the one-time code, and `connect --reauth` re-issues. | the operator | D-151, D-240 (Q8, SP6 U9); PD F.8, F.10 |
| C28 | Tokens: A2A peer token | project | none | web UI: Tokens. PD F.8 says that SP1 issues "every identity". SP4 §1.1 lists connector, local tool and runner tokens only. | the operator | D-240 (Q7); PD F.3, F.8, G.2; SP4 §1.1 |
| C29 | Tokens: import token | machine | none | CLI: the import command shows a one-time code. web UI: the operator approves it on the signed-in web page. | the operator | D-240 (Q7, Q8, SP5 U1); PD F.9, G.2 |
| C30 | Tokens: CI results token (one project) | project | none | not stated (SP1 issues it from the one inventory) | not stated | D-240 (Q7, SP6 U15); PD G.2, E.3.5 |
| C31 | Tokens: ntfy publisher token and ntfy reader token | installation, and the operator's phone | none | not stated | not stated | D-240 (SP2 U17, Q7); PD G.2 |
| C32 | Tokens: publisher and reader tokens of the second ntfy instance | machine | none | CLI: the second-machine install creates them | not stated | D-240 (Q2), D-241 (R4); PD G.2, G.5 |
| C33 | Tokens: second-machine token | installation | none | not stated | not stated | D-237 (U2), D-240 (Q7, SP6 U6); PD G.2 |
| C34 | Credentials: deploy key of a private repo (read-only) | repo | none | not stated. The health screen shows the state of credentials. | not stated | D-56; PD G.2, F.8 Health |
| C35 | Credentials: forge read token (read-only, per repo) | repo | none | not stated | not stated | PM §6.7 [call C71]; PD G.2 |
| C36 | Credentials: operator forge token (issues scope) | machine | none | not stated ("stored per machine"). After a restore: "The operator adds the operator forge token after activation". | the operator | D-68, D-240 (Q30, SP6 U6), D-241 (R7); PD G.2, G.6.1 |
| C37 | Credentials: LLM provider keys | installation | none | not stated (held in the OS keychain or in Docker secrets) | not stated | D-28; PD G.2, C.3 |
| C38 | Credentials: snapshot repo credential (read and push) | installation | none | not stated | not stated | PD G.2 (D-240, SP6 U6) |
| C39 | Credentials: pipeline credentials | installation | PD C.2.14 lists four: the signing key, the registry push, the real-host test login and the provider key. SP6 §6.1 lists the first three. | per-machine store: Docker secrets on the home server | not stated | D-240 (SP6 U13); PD C.2.14; SP6 §6.1 |
| C40 | Credentials: the set held on the second fleet machine | machine | snapshot repo read and push, deploy keys, the forge read token, the second-machine token and provider keys | not stated | not stated | D-191, D-240 (SP6 U6); PD G.2, G.6.1 |
| C41 | Connector: enforcement level (1: the server refuses and hooks nudge. 2: hooks hard-block) | connector | level 2 on a host with fail-closed hooks. Level 1 on other hosts. | server setting, no place named. D-10 says "configured per consumer". The `session_start` answer carries it. | not stated | D-10, D-29; PD B.8, F.4, G.5 |
| C42 | Connector: unreachable level (1: queue facts and replay. 2: block tracked work) | connector | level 2, block | server setting, no place named: "a server setting per connector actor". The `session_start` answer carries it, and the machine caches it. | not stated | D-11, D-14, D-240 (SP3 U8); PD F.4; SP3 §5 |
| C43 | Connector: minimum connector version of a project (connector floor) | project | not stated | web UI: Projects and repos ("connector floors") | "Each project sets a minimum connector version." The approval code is not stated. | D-121 R8; PD F.8, F.11, G.7; SP4 §1.1 |
| C44 | Connector: host version floor per host | release | spikes S3 and S4 and the per-host contract tests set it | release content: the versioned host-floor table of the release bundle | not an operator setting. SP3 owns the table. | D-192 (M16), D-240 (Q23); PD C.2.9, G.4 |
| C45 | Connector: chat approval on or off per host version | connector | on while the contract check passes | set by the system: a failed contract check turns it off. The spec names no manual switch. | not stated | D-74; PD F.4, F.11, C.7 |
| C46 | Connector: pointer section (3 to 5 marked lines in CLAUDE.md or AGENTS.md) | repo | `connect` writes it | committed file | an active work item unlocks an edit (D-132) | D-30, D-132; PD C.2.9; SP3 §1.1 |
| C47 | Connector: plugin enablement (plugin `taf`, marketplace `tamheed-agile-factory`) | repo | none | committed file: the plugin enable. D-70 names `.claude/settings*.json`. A user-scope install is refused. | the operator approves a change (AP-PROC) | D-59, D-70, D-132, D-240 (Q24); PD D.3.5; PM §4, §9.2 |
| C48 | Connector: protected connector files (hook scripts, connector settings, MCP files such as `.mcp.json`) | repo | none | committed files | the operator approves each change (AP-PROC). A drift hash reports each change. The OpenCode file list is open (SP3 U23). | D-57, D-70, D-132; PM §4, §6.4.3; SP3 §1.1 |
| C49 | Connector: interval of the drift report timer | connector | not stated | open item in the design (SP3 U23, internal) | not stated | PD F.4; SP3 U23 |
| C50 | Connector: hook timeouts per host | connector | not stated | open item in the design (SP3 U17, spike S3) | not stated | SP3 §5, U17 |
| C51 | Claims: lease length of an Active claim | installation | 30 minutes | fixed value in the spec, no setting named | not stated. D-237 ruled the value. | D-102, D-237 (U11); PD C.2.1; SP3 §1.1 |
| C52 | Claims: heartbeat interval | installation | every 5 minutes | fixed value in the spec, no setting named | not stated. D-237 ruled the value. | D-237 (U11); PD C.2.1 |
| C53 | Claims: cap of one gap in the agent-hour count | installation | 5 minutes for each gap between the hook events of a session | fixed value in the spec, no setting named | not stated | D-71, D-240 (SP3 U10); PD F.4 |
| C54 | Claims: worktree retention period | project | 7 days after the item is Closed. PD C.2.9 says "proposed 7 days". | server setting, no place named: "The project can change the period." | not stated | D-192 (m2); PM §6.4.3, Appendix C (C101); PD C.2.9; SP3 §1.1 |
| C55 | Connector: worktree location on disk | machine | not stated | open item in the design (SP3 U20, internal) | not stated | SP3 U20 |
| C56 | Connector: per-machine connector config (server address, tokens, repo-to-project map) | machine | none | per-machine file that `connect` writes. Its location and format are open (SP3 U15). | not stated | D-59; PD D.3.3 (P-07), D.3.5 (P-24), C.2.9; SP3 §3.1 |
| C57 | Connector: local journal (format, location, retention) | machine | not stated | open item in the design (SP3 U16, internal) | not stated | SP3 §3.1, U16 |
| C58 | Repo: link of a repo to a project | repo | none | CLI: `connect` submits the link. web UI: Projects and repos ("link a repo with approval"). | the operator, AP-PROC | D-59, D-98, D-240 (Q8); PD C.2.9, F.8; PM §4 |
| C59 | Repo: onboarding entry path (greenfield, adopt, tamheed import, extra repo, second machine) | repo | none | CLI: chosen at `connect` | not stated | D-59; PD D.3.1 (M-02); SP3 §1.1 |
| C60 | Connector: stop words of the unattended loop | connector | not stated | not stated | not stated | D-41; PD H.2; SP3 §1.1, U12 |
| C61 | Connector: language of the deny texts and notices that hooks show | installation | English, in controlled English, with rule codes | fixed value in the spec, no setting named (the option "English or Arabic per project" was not chosen) | not stated | D-240 (SP3 U14) |
| C62 | Connector: number of skills that the connector ships | release | three at most | release content | not an operator setting | PD D.3.5 (P-12); SP3 §3.1, U27 |
| C63 | Connector: triggers and detection of the framework adapters | connector | not stated | open item in the design (SP3 U25, internal) | not stated | D-59; SP3 U25 |
| C64 | Process: process template of a project (a copy of a server-wide template) | project | the template "Tamheed Agile Factory process" | web UI: Projects and repos ("templates") and Process templates | the operator. A process change needs AP-PROC. | D-39, D-55, D-83; PD C.2.10, F.8; PM §3.1 |
| C65 | Process: template content (types, fields, states, transitions, link types) | project | the process v1 | web UI: Process templates ("template editing") | the operator, AP-PROC ("Any process change") | D-25, D-39, D-83, D-121 R12; PD C.2.1, C.2.10; PM §4, §9.2 |
| C66 | Process: custom fields (single values or lists) | project | none | web UI: Process templates (custom fields are template content) | the operator, AP-PROC | D-25, D-82; PM §3.1 |
| C67 | Process: project-defined register types | project | states Proposed, Approved, Closed. Related links only. | web UI by two sentences: a register type is a type of the project's process template, and the web UI edits the template. PM §3.24 says: "Creating or changing a register type is a process change and needs the approval." | the operator, AP-PROC | D-83; PM §3.24 [call C19] |
| C68 | Process: reviewed template upgrade | project | not applicable | web UI: Process templates ("reviewed template upgrades") | the operator | D-39; PD C.2.10, F.11 |
| C69 | Process: fields that each approval code covers | project | "Each code lists its covered fields in the process template." | web UI: Process templates (the list is template content) | not stated | PM §9.1 [call C72] |
| C70 | Process: gates and advisories that run | project | 6 gates, 5 blocking rules and the execution-gate check. No opt-in advisory runs. | fixed value in the spec, no setting named. D-22 made 29 advisories opt-in per process template. D-227 removed them. | not stated | D-22, D-227, D-228; PM §8 |
| C71 | Boards: column labels in English and Arabic | project | Resolved shows as "Claimed". Closed shows as "Verified". | web UI: Projects and repos (SP4 §3.2: "Edits through F.8 Projects and repos") | not stated | D-54; PM §11; SP4 §3.2 |
| C72 | Boards: column WIP limits | project | advisory. The server enforces one active code claim per session. | not stated | not stated | D-49, D-202; PM §6.4.1, §11 |
| C73 | Project: creation of a project | project | not applicable | web UI: Projects and repos ("Create a project") | the operator | PD F.8; SP4 §1.1; PM §6.9 |
| C74 | Project: iteration mode (Flow or Sprint) | project | the operator picks it at project creation. An imported project starts in Flow. | web UI by two sentences: PM §6.9 step 1 sets it at project creation, and SP4 §1.1 creates the project in the web UI. A switch is a process change. | the operator. A switch needs AP-PROC. | D-73; PM §6.1, §6.9; PD H.3.1 |
| C75 | Project: sprint length | project | not stated. PM §6.1 says: "One fixed sprint length per project." | not stated | not stated | D-76; PM §6.1 |
| C76 | Project: time zone | project | not stated | not stated | not stated | PM §6.1 [call C29]; PD E.1 |
| C77 | Project: seal level (S1 Strict, S2 By reason, S3 Change control) | project | S1 | approval: "AP-SEAL also covers seal-level changes". The spec names no screen. | the operator, AP-SEAL | D-72, D-142; PM §4, §6.3 |
| C78 | Project: Definition of Ready | project | source fields set, one Ready Acceptance Criterion for a requirement story, an Original Estimate in hours | not stated (the spec calls it "default") | not stated | PM §6.2 [call C48] |
| C79 | Sprint: capacity (hours per member per day) | project, per sprint | the Planner proposes it from past actual hours | agent tool: the Planner sets it with `sprint_create`. The operator edits it (PM §6.2). The spec names no screen. | the operator. An edit after the seal needs no approval. | D-51, D-116; PM §2.1, §6.2, §6.9; PD F.2.8 |
| C80 | Sprint: days off per member and per project | project | not stated | not stated | not stated | PM §6.2 [call C67] |
| C81 | Sprint: dates and Sprint Goal | project, per sprint | not applicable | agent tool: the Planner sets them with `sprint_create`. AP-SEAL approves the goal with the members. The dates of a sealed sprint never change. | the Planner proposes. The operator approves with AP-SEAL. | D-76, D-192 (M19), D-227; PM §6.2; PD F.2.8 |
| C82 | Items: estimates (Original Estimate) | project, per item | per-kind defaults until 3 actuals of a kind exist, then from actuals. The default values are not stated. | agent tool: the Planner sets them with `estimate_set`. web UI: Items (the operator's "estimate edits"). | the Planner and the operator. No approval. | D-116, D-138; PM §2.1; PD F.2.8; SP4 §1.1 |
| C83 | Items: the operator's own hours | user | not applicable | web UI: Items ("The operator enters own hours in the web UI.") | the operator | D-71; PM §2.1 [call C5]; SP4 §1.1 |
| C84 | Project: Product Goal (a flag on one live Epic) | project | none. The board then reads "no Product Goal". | web UI: Product Goal | the operator only. No approval. | D-201; PM §3.2 [call C103]; PD F.8 |
| C85 | Project: daily cap of restructuring moves | project | 10 moves | server setting, no place named: a cap "which the project can change" | not stated. A move above the cap needs AP-MOVE. | D-199; PM §6.8, Appendix C (C104); PD F.2.8 |
| C86 | Project: target of the verification queue age | project | 45 minutes. PM Appendix C (C106) says 1 hour, and its Status cell records the change to 45 minutes. | server setting, no place named: "The project can change it." | not stated | D-202, D-218; PM §6.4.1, Appendix C (C106, C119); PD F.2.2 |
| C87 | Project: stall time (a stalled `Verifying` claim, and a promotion row in Main advanced) | project | 24 hours | server setting, no place named: "the project stall time" | not stated | D-203, D-235, D-237 (U13); PM §6.4.1, §6.5, Appendix C (C109) |
| C88 | Project: time of the daily report | project | 07:00 project time | server setting ("a project setting"), no place named | not stated | D-240 (SP2 U22); PD E.1; SP2 §1.1 |
| C89 | Budget: daily and monthly LLM budget | project | $5 per day and $60 per month, provisional | not stated. The cost views show the budget. | the operator ("until the operator raises the budget"). PD E.4, row "Process, budget, settings": the main agent has this right only with a live operator approval. The approval code is not stated. | D-43, D-156, D-174; PD E.5.2, E.3.6, E.4, G.9; SP4 §1.1 |
| C90 | Budget: warning and stop thresholds | project | a warning at 80%. Paid models stop at 100%. | fixed value in the spec, no setting named | not stated | D-43; PD E.5.2 |
| C91 | Budget: Verifier reserve slice | project | "proposed 30%" | not stated | not stated | D-174; PD C.2.6, E.5.2, G.9 |
| C92 | Models: Verifier floor (minimum model level of the Verifier) | project | L3 | server setting, no place named: "Each project sets a Verifier floor." | not stated | D-133; PD E.5.1; PM §9.2 |
| C93 | Models: local-only switch | project | off | server setting, no place named. PD E.5.1 calls it a per-project switch. | not stated | D-158; PD E.5.1 |
| C94 | Agents: brake thresholds per sub-agent | project | 30 writes, 10 refusals and $1 per sub-agent per hour, "reset after the pilot" | server setting ("project settings"), no place named | not stated | D-147, D-240 (SP2 U7); PD E.5.2; SP2 §5 |
| C95 | Agents: brake rule for repeated loops | project | not stated | open item in the design (SP2 U31, internal) | not stated | D-147; SP2 §1.1, U31 |
| C96 | Agents: stop, pause and resume of a sub-agent | agent, or every agent of a project | not applicable | web UI: Runs and agents ("brakes, stop and resume") | the operator | D-147; PD F.8, E.3.6; PM §9.2 |
| C97 | Project: stakeholder records (name, role, interest) | project | none | not stated (project metadata that the Requested By field cites) | not stated | D-63; PM §3.4 [call C53] |
| C98 | Release: environments of a project, with one marked as production | project | not stated | not stated ("The project lists its environments and marks one as production.") | not stated | D-145; PM §6.5.1 |
| C99 | Repo: name of the integration branch | project | `develop`, or `main` for a tag-only repo | not stated ("named per project") | not stated | D-114; PM §6.4.3 |
| C100 | Repo: branching mode (git flow or tag-only) | repo | git flow first | not stated | not stated | D-78; PM §6.5 |
| C101 | Claims: branch name prefixes | installation | `feature/`, `bugfix/`, `hotfix/`, `chore/`, `release/X.Y.Z` and `rescue/` | fixed value in the spec, no setting named | not stated | D-101, D-172; PM §6.4.2, §6.4.3 [call C49] [call C91] |
| C102 | Claims: Stacking Allowed | project, per item | not stated | web UI by two sentences: it is an operator-only field of an item, and PD F.8 "Items and boards" gives the operator the item writes in the web UI. The spec names no screen for it. | the operator only | D-106; PM §6.4.1 [call C51] |
| C103 | Project: away plan (a ranked batch and up to N sprints sealed ahead) | project | none | web UI: Away plan. The chat also takes it. | the operator, AP-AWAY | D-131, D-198; PM §6.2.1; PD F.8 |
| C104 | Release: waiver of one check (rule, release, justification, expiry) | release | none | web UI by two sentences: the operator can create the Waiver item (PM §4.19), and PD F.8 "Items and boards" gives the operator the item writes. The approval comes in the inbox or the chat. | the operator, AP-WV | D-96; PM §3.19, §8 |
| C105 | Project: Execution Gates (kind, scope, Human Required) | project | a new gate starts at Hold | web UI by two sentences: the operator can create the gate item (PM §4.22), and PD F.8 "Items and boards" gives the operator the item writes. A Human Required outcome is AP-GATE. | the operator, AP-GATE | D-63, D-110, D-144; PM §3.22, §4.22 |
| C106 | Tests: regression opt-out of a reproducing Test Case | project, per item | Regression is true | web UI: inbox (one-tap answer, PD F.8). PM §4 says "in the brief". | the operator, AP-OPTOUT | D-91, D-200, D-240 (SP4 U10); PD F.8; PM §4, §7.4 |
| C107 | Brief: line budget of the session brief | not stated | not stated | not stated | not stated | D-30; PD F.2.1 |
| C108 | Brief: number of metric lines | installation | three at most | fixed value in the spec, no setting named | not stated | PM §11 [call C47] |
| C109 | Sprint: carry rule at the close | installation | Carried when the item has fewer than 3 carries and is still high on the backlog | fixed value in the spec, no setting named | not stated | D-120; PM §6.3 |
| C110 | Board: constants of the flow advice | installation | the 85th percentile cycle time of the last 20 delivered items. Below 5 items it reads "no data". | fixed value in the spec, no setting named | not stated | D-202; PM §11 [call C106]; PD F.8 |
| C111 | Claims: wait of the loop picker before it takes an Expired claim | installation | one more lease | fixed value in the spec, no setting named | not stated | PM §6.4.1 [call C65] |
| C112 | Release: version proposal rule | release | a Breaking Change gives major, a requirement story gives minor, else patch. Hotfix and Patch are patch. | approval: the operator confirms or overrides the version at Go | the operator, AP-GO | D-52; PM §6.5 [call C32] |
| C113 | Release: definition of a release (dates, goal, kind, and the scope list in Flow mode) | release | not applicable | agent tool: the Release Manager creates it with `release_create`. PM §6.5 also names the operator. The spec names no screen. | the Release Manager and the operator | D-145, D-164, D-192 (M11); PM §6.5; PD F.2.8 |
| C114 | Release: non-bug feature work on a release branch | release | not allowed | approval | the operator, AP-SEAL | D-109, D-149; PM §4, §6.5 |
| C115 | Repo: test command | repo | none. A repo with no test command cannot close work items. | CLI: `connect` proposes detected values. web UI: Projects and repos (the repo link captures it). | the operator. The link needs AP-PROC. The place of a later change is not stated. | D-134, D-203; PD C.2.9, F.5.1, F.8; PM §6.9; SP3 §1.1, U29 |
| C116 | Repo: test platform | repo | the Docker sandbox on the home server | CLI: `connect` proposes detected values. web UI: Projects and repos (the repo link captures it). | the operator. The link needs AP-PROC. | D-151; PD C.2.9, F.8; PM §7.3 |
| C117 | Repo: result adapter | repo | none. JUnit XML is the first adapter. | CLI: `connect` proposes detected values. web UI: Projects and repos (the repo link captures it). | the operator. The link needs AP-PROC. | D-192 (B1), D-203; PD F.5.1, F.8 |
| C118 | Repo: report paths | repo | none | CLI: `connect` proposes detected values. web UI: Projects and repos (the repo link captures them). | the operator. The link needs AP-PROC. | D-203; PD F.5.1, F.8 |
| C119 | Repo: test image | repo | not stated | not stated. PM Appendix C (C127) says that the repo declares it. The repo intake list does not hold it. | not stated | D-218; PM Appendix C (C127); PD F.5, F.5.1 |
| C120 | Repo: network allowlist of the trusted runs | repo | no network | not stated ("a per-repo allowlist the operator sets") | the operator | D-152; PD C.2.8; PM §7.3 |
| C121 | Repo: CPU, memory, time and disk limits of the sandbox | not stated | not stated | not stated | not stated | D-152, D-177; PD C.2.8 |
| C122 | Repo: source path lists (the paths that count as source for the hard block, and as tracked work when the server is unreachable) | repo | "a default" (the spec does not list it). Docs, specs and plans stay free. | not stated. PD C.2.9 says: "Repo intake also captures per-repo path lists." The repo link row of PD F.8 does not list them. | changed under AP-PROC | D-57, D-240 (SP3 U9); PD C.2.9; SP3 §5 |
| C123 | Repo: bot allowlist | repo | not stated | not stated ("an operator-set allowlist") | the operator | D-146, D-232; PM §6.6, §6.7 |
| C124 | Repo: commit map after a history rewrite | repo | not applicable | not stated ("The operator may import a commit map") | the operator | PM §6.7 [call C71] |
| C125 | Models: model level per agent | agent | main agent L2, Verifier L3, Architect L3, Analyst L2, Release Manager L2, Planner L1, Scrum Master L1, Curator L2, Screener L1 | not stated ("configurable per agent and per request class"). SP1 stores the routing settings as catalog settings. | not stated | D-08, D-28, D-240 (Q6); PD E.5.1; SP2 §3.1 |
| C126 | Models: models at each level (the level table) | not stated | Claude models at all three levels "until the operator adds a local provider" | not stated | the operator | D-240 (SP2 U16); PD E.5.1; SP2 §3.1 |
| C127 | Models: LLM providers (cloud and local) | installation | Claude | not stated | the operator ("until the operator adds a local provider") | F-10, D-08, D-28; PD E.5.1 |
| C128 | Models: request classes for routing | installation | the four task types of PD F.3 for the main agent. Sub-agents route per agent. | fixed value in the spec, no setting named | not stated | D-240 (SP2 U15); PD E.5.1 |
| C129 | Models: model order within a level, and back-off timing | installation | not stated | open item in the design (SP2 U27, internal) | not stated | SP2 §1.1, U27 |
| C130 | Models: price table and reservation estimate | installation | not stated | open item in the design (SP2 U26, internal) | not stated | SP2 §1.1, U26 |
| C131 | Agents: instructions of each agent | release | one instruction set per agent | release content: shipped in the server image | not an operator setting | SP2 §3.1, U23 |
| C132 | Audit: cap of the audit of Verifier-written tests | release | 3 per release. D-220 gave a default of 10. | fixed value in the spec, no setting named (plan threshold, set at Gate A) | the operator set it at Gate A | D-220, D-226, D-227; PM §7.4, §11; PD H.7 |
| C133 | Audit: limits of the release audit | release | at most 20 operator minutes per release. At least 20% of the Closed stories. All of them when fewer than five. | fixed value in the spec, no setting named (plan threshold) | not stated | D-207, D-226; PD H.7 |
| C134 | Acceptance: v1 acceptance bar | installation | at most 30 operator minutes in each week. A verification wait of more than 1 hour for more than half of the cohort fails. One false green fails. | fixed value in the spec, no setting named (plan threshold) | not stated | D-181, D-194, D-207; PD H.2, H.7; PM §11 |
| C135 | Acceptance: pilot budget | installation | 5 operator minutes and about 2 to 3 answers per story. Up to 50% over passes with a review. | fixed value in the spec, no setting named (plan threshold, set at Gate A) | the operator set it at Gate A | D-195, D-205, D-227; PD H.2 |
| C136 | Acceptance: measurement constants | installation | an idle cut after 2 minutes. A self-report gap over 20% is investigated. A window of at least 4 weeks. | fixed value in the spec, no setting named (plan threshold) | not stated | PD H.7 [call]; SP4 §7 |
| C137 | Pipeline: coverage gate | installation | 80% line coverage on the server code | file: the pipeline definition. The coverage tool is an internal item (SP6 U30). | not stated | D-159; PD G.4; SP6 §3.1, §5 |
| C138 | Pipeline: spend cap of the real-host end-to-end run | installation | $5 per pipeline run | file: the pipeline definition. The spend meter is an internal item (SP6 U30). | not stated | D-157; PD G.4, G.9; SP6 §5 |
| C139 | Pipeline: triggers and stage order | installation | git hooks or by hand | file: the pipeline definition (SP6 U23, internal) | not stated | D-17; PD C.2.14; SP6 §3.1, U23 |
| C140 | Pipeline: machine that publishes | installation | only the home server publishes | fixed value in the spec, no setting named | not stated | D-240 (SP6 U13); PD C.2.14 |
| C141 | Backup: remote of the snapshot repo | installation | one private repo, with one branch per project and one manifest branch | not stated | not stated | D-127, D-155, D-184, D-237 (U15); PD G.6 |
| C142 | Backup: schedule of the snapshot push | installation | at least hourly and after each write batch | fixed value in the spec, no setting named | not stated | D-182; PD C.2.3, G.6 |
| C143 | Backup: commit rate of the snapshot export | project | at most one commit per minute per project | fixed value in the spec, no setting named | not stated | D-38; PD C.2.3; PM §9 |
| C144 | Backup: nightly copy of the store files and the mirror pins | installation | every night. The spec states no time. | fixed value in the spec, no setting named | not stated | D-127, D-155; PD G.6 |
| C145 | Backup: schedule of the catalog copy and the recovery manifest | installation | at least hourly | fixed value in the spec, no setting named | not stated | D-203, D-236; PM §9.2, Appendix C (C112); PD G.6 |
| C146 | Backup: second fleet machine (copy destination and restore target) | installation | the MacBook Pro M1 | CLI: an install with the second-machine role. After a failover the notice stays "until the operator names one", and the spec names no place for that. | the operator | D-155, D-191, D-234, D-240 (SP6 U4); PD G.6 |
| C147 | Backup: heartbeat of the home server and outage notice | installation | a heartbeat every minute. A notice after 5 missed heartbeats. | fixed value in the spec, no setting named | not stated. D-237 ruled the values. | D-237 (U14); PD G.5 |
| C148 | Backup: weekly readiness check on the second fleet machine | installation | once a week | fixed value in the spec, no setting named | not stated | D-191, D-236; PD G.6 |
| C149 | Health: ages that raise a warning | installation | a snapshot push over 1 hour old. A catalog copy over 1 hour old. A nightly copy over 26 hours old. A readiness check over 8 days old. | fixed value in the spec, no setting named | not stated | D-192 (M7), D-240 (SP4 U14); PM Appendix C (C112); PD G.6 |
| C150 | Backup: recovery objectives | installation | at most 1 hour of recorded work lost. Every linked repo can claim again within 4 hours of the operator's confirmation. | fixed value in the spec, no setting named | not stated | D-182, D-234; PD G.6 |
| C151 | Store: size of a reserved id range | installation | 1000 ids. The server reserves the next range at half use. | fixed value in the spec, no setting named | not stated. D-237 ruled the value. | D-237 (U12); PD C.2.13 |
| C152 | Store: retention of raw test reports | project | the life of the project | fixed value in the spec, no setting named | not stated | D-237 (U16); PD G.8 |
| C153 | Store: retention of inter-agent messages, tool call names and result codes | project | the life of the project. No replay of a past period in v1. | fixed value in the spec, no setting named | not stated | D-219, D-240 (Q5, SP4 U3); PD C.2.10 |
| C154 | Store: threshold for a derived graph or analytics index | project | "about 1M links" | fixed value in the spec, no setting named | not stated | D-25; PD A.4 |
| C155 | Mirror: interval of the fetch timer | installation | not stated | open item in the design (SP1 U30, internal) | not stated | PM §6.7 [call C71]; SP1 §1.1, U30 |
| C156 | Operations: immediate backup | installation | not applicable | CLI: `backup` | not stated | D-154, D-240 (SP6 U10); PD F.10, G.6 |
| C157 | Operations: upgrade, and the upgrade window | installation | a direct upgrade works from each release of the current and the previous major | CLI: `upgrade`. web UI: Operations (the server takes AP-OPS). | the operator, AP-OPS, web only, with a fresh sign-in | F-17, D-121 R13, D-130, D-240 (SP6 U10, U11); PD F.8, F.10, G.7 |
| C158 | Operations: restore | installation | not applicable | CLI: `restore prepare` on the second fleet machine. web UI on the staging server: the operator approves AP-OPS. | the operator, AP-OPS | D-234, D-237 (U22); PD G.6.1 |
| C159 | Operations: rollback, project move and purge | installation or project | not applicable | web UI: Operations | the operator, AP-OPS, web only, with a fresh sign-in | D-121 R13, D-128; PD F.8, G.8 |
| C160 | Operations: mark a purge holder "lost or destroyed" | project | not applicable | web UI: Purge state, with a fresh sign-in | the operator | D-241 (R2); PD F.8, G.8 |
| C161 | Notifications: endpoint of the first ntfy instance | installation | the ntfy service of the stack | not stated | not stated | D-162; PD C.2.7, C.3 |
| C162 | Notifications: phone subscription to both ntfy instances | user | not applicable | not stated (the spec says only that the phone subscribes) | not stated | PD C.2.11, G.2 |
| C163 | Notifications: use of the upstream ntfy poll server for iOS | installation | not stated | not stated | not stated | PD C.2.7, C.3 |
| C164 | Telemetry: export target | installation | export is off | server setting, no place named: "until the operator sets a target on localhost or the tailnet" | the operator | D-18, D-240 (SP4 U8); PD C.2.11, G.5; SP4 §6.1 |
| C165 | Telemetry: attribute allowlist | release | fixed per release | release content. The ruling did not choose the option of an allowlist that the operator edits. | not an operator setting | D-192, D-240 (SP4 U8); PD G.5 |
| C166 | Telemetry: prompt and completion capture | installation | off | fixed value in the spec, no setting named | not stated | D-192; PD G.5 |
| C167 | Telemetry: signal names | release | not stated | open item in the design (SP4 U23, internal) | not stated | SP4 §1.1, U23 |
| C168 | Language: UI language (English or Arabic) | user | not stated | web UI: "The browser keeps the language choice." | the user | D-19; SP4 §3.1, U21 |
| C169 | Language: digits and dates | installation | Western digits and Gregorian dates in both languages | fixed value in the spec, no setting named | not stated | D-240 (SP4 U13); PD C.2.10 |
| C170 | Language: languages of docs, guides and release notes | installation | English and Arabic, both required | fixed value in the spec, no setting named | not stated | D-19, D-81; PD G.10 |
| C171 | Feedback: maintainer list | installation | not stated | server setting, no place named: "The operator sets the maintainer list in server settings." | the operator | D-240 (SP5 U19); PD F.9; SP5 §6.1 |
| C172 | Feedback: silence period before the one notice | installation | 14 days | fixed value in the spec, no setting named | not stated | D-240 (SP5 U18); PD F.9; PM §4.23 |
| C173 | Feedback: poll interval for maintainer signals | installation | not stated | open item in the design (SP5 U30, internal) | not stated | SP5 U30 |
| C174 | Feedback: target repo of feedback | installation | the product's public code repo, through its issue form | fixed value in the spec, no setting named | not stated | D-69; PD C.2.12 |
| C175 | Feedback: filing of one feedback item | project, per item | not applicable | web UI: Feedback (bundle review and AP-FILE) | the operator, AP-FILE, web only, with a fresh sign-in | D-68; PD F.8, C.8 |
| C176 | Migration: import source (the source commit, and the production tag or none) | repo | none | not stated ("The operator names" them). The import command runs on the consumer machine. PD F.8 has a Migration area. | the operator | D-240 (SP5 U1, U4); PD F.9 |
| C177 | Migration: pinned tamheed package version | installation | 4.0.0 | fixed value in the spec, no setting named | not stated | D-240 (SP5 U23); PD F.9 |
| C178 | Migration: final import | repo | not applicable | web UI: Operations ("final import") and Migration | the operator, AP-OPS, web only, with a fresh sign-in | D-40, D-208, D-240 (SP5 U2); PD F.8, F.9 |
| C179 | Migration: connector switch from tamheed | repo | not applicable | CLI: the `connect` switch mode makes every edit as one AP-PROC change | the operator, AP-PROC | D-208, D-240 (Q10), D-241 (R14); PD C.2.9, H.3.1 |
| C180 | Migration: order in which the repos migrate | installation | the operator's choice | not stated | the operator | D-04; PD H.3.3 |
| C181 | Migration: prefix of the archive tag | installation | "a reserved prefix" (the spec gives no value) | not stated | not stated | D-240 (Q18), D-241 (R8); PD F.9 |
| C182 | Store: pass of a write-scan hit | project, per item | the scan refuses the write | web UI: Write-scan pass ("The operator may pass a false positive in the web UI.") | the operator | PM §9.2 [call C78]; D-240 (Q16, SP5 U14); PD F.8 |
| C183 | Store: secret patterns of the write scan | release | not stated | release content: SP1 ships the scan as a shared module "with its pattern version" | not an operator setting | PM §9.2 [call C78]; D-240 (SP2 U14); PD E.5.1 |
| C184 | Distribution: release channels and their visibility | release | private until one full release cycle of self-use: private GHCR, a private tap repo, a private Chocolatey feed, a private npm scope, and the marketplace in a private repo. D-161 also allows a local registry. | not stated | not stated | D-20, D-161, D-240 (SP6 U7); PD F.10 |
| C185 | Distribution: signing key of the release artifacts | release | one offline ed25519 key. The CLI carries the public key. | fixed value in the spec, no setting named | not stated | D-218, D-240 (SP6 U8); PD F.10 |
| C186 | Runners: minimum runner version (runner floor) | installation | not stated | not stated | not stated | PD F.11 |
| C187 | Runners: registration data (platform, labels, version) | machine | not applicable | not stated (the runner sends them in `runner_register`) | not stated | D-151; PD F.5 |
| C188 | Runners: Windows service identity and low-privilege account | machine | not stated | open item in the design (SP6 U27, spike S9) | not stated | D-168, D-177; PD C.2.8; SP6 U27 |
| C189 | Protocols: version windows | installation | two MCP revisions. The hook path and the export readers serve the current and the previous major. | fixed value in the spec, no setting named | not stated | D-87; PD F.11 |
| C190 | Names: fixed names | installation | CLI, package and image id `tamheed-agile-factory`. Plugin `taf`. MCP server `taf`. Custom field prefix `TAF.`. | fixed value in the spec, no setting named | not stated | D-239, D-240 (Q24) |
| C191 | Approvals: channel of each approval code | installation | the web UI and the chat for each code, except AP-FILE and AP-OPS, which take the web UI only | fixed value in the spec, no setting named | not stated | D-12, D-34, D-68, D-121 R13, D-212; PM §4, §9.1 |
| C192 | Approvals: daily set of S1 changes | project | one approval set per day | fixed value in the spec, no setting named | not stated | D-142; PM §6.3 |
| C193 | Screening: text that goes to the Screener | installation | regex-flagged text, all imported text and all inbound feedback text | fixed value in the spec, no setting named | not stated | D-240 (SP2 U12); PD G.3 |

## Table 2. Settings with no web UI screen today

These are the rows of table 1 whose column 5 names no web UI screen. The class is the first word of column 5.

| Class | Meaning | Rows | Ids |
|---|---|---|---|
| CLI | A CLI command or flag only | 9 | C1, C2, C11, C19, C32, C59, C146, C156, C179 |
| FILE | A committed file, a per-machine file or a per-machine store only | 11 | C3, C23, C24, C39, C46 to C48, C56, C137 to C139 |
| APPR | An approval answer only (inbox or chat). The spec names no settings screen | 3 | C77, C112, C114 |
| TOOL | An agent tool only. The spec names no screen for the operator | 3 | C79, C81, C113 |
| SRV | The spec calls it a setting and names no place | 13 | C7, C41, C42, C54, C85 to C88, C92 to C94, C164, C171 |
| AUTO | The system sets it. The spec names no switch | 1 | C45 |
| REL | Release content. Not an operator setting | 5 | C44, C62, C131, C165, C183 |
| OPEN | An open or internal item of a sub-project design | 12 | C49, C50, C55, C57, C63, C95, C129, C130, C155, C167, C173, C188 |
| FIXED | A fixed value in the spec. The spec names no setting | 48 | C13 to C17, C21, C51 to C53, C61, C70, C90, C101, C108 to C111, C128, C132 to C136, C140, C142 to C145, C147 to C154, C166, C169, C170, C172, C174, C177, C185, C189 to C193 |
| NS | Not stated | 48 | C4 to C6, C8 to C10, C20, C30, C31, C33 to C38, C40, C60, C72, C75, C76, C78, C80, C89, C91, C97 to C100, C107, C119 to C127, C141, C161 to C163, C176, C180, C181, C184, C186, C187 |

## Counts

- Rows in table 1: 193.
- Rows with a web UI screen: 40. A spec sentence names the screen for 33 of them (C12, C18, C22, C25 to C29, C43, C58, C64, C65, C68, C71, C73, C82 to C84, C96, C103, C106, C115 to C118, C157 to C160, C168, C175, C178, C182). Two spec sentences together give the screen for 7 of them (C66, C67, C69, C74, C102, C104, C105).
- Rows with no web UI screen: 153. Table 2 lists them in 10 classes.
- Of these, 20 live only in a file, a per-machine store or a CLI command. 61 are a setting or a choice with no stated place. 48 are fixed values.

## Sources that disagree

Kinds: `conflict` means that two texts in force differ. `later ruling` means that a later row or cell changed the value, and an older text still shows the old one. `wording` means two wordings of one thing. `unclear` means that the spec does not say how the two statements fit. `D-242` means that the new constraint row differs from earlier text.

| Rows | Kind | Statement 1 | Statement 2 |
|---|---|---|---|
| C3 | later ruling | D-15 says "localhost and the private tailnet/LAN interface" | D-160 says "No LAN listener" |
| C12, C20 | D-242 | PD G.2.1 describes a sign-in that SP1 owns: a passkey, or a password plus TOTP | D-242 says: "Keycloak does authentication and authorization." |
| C28 | conflict | PD F.8 Tokens: SP1 "issues, verifies and revokes every identity" of the inventory | SP4 §1.1: "Issue and revoke connector, local tool and runner tokens" |
| C39 | conflict | PD C.2.14 lists four pipeline credentials | SP6 §6.1 lists three. It omits the provider key |
| C54 | conflict | PD C.2.9 says "a retention period has passed, proposed 7 days". SP3 §1.1 says "Cleanup after Closed plus 7 days" | PM Appendix C (C101), accepted at Gate A, says: "7 days after its item is Closed. The project can change the period." |
| C70 | later ruling | D-22: "The 29 advisories are opt-in per process template." | D-227: "no opt-in advisory runs". The Precedence section of the log names this override |
| C79 | wording | PM §6.2: "The Planner proposes capacity from past actual hours, and the operator edits it" | PM §6.9 step 4: "The operator sets capacity in hours per member per day." |
| C86 | later ruling | PM Appendix C (C106): "The target defaults to 1 hour" | PM Appendix C (C119), PM §6.4.1 and PD F.2.2: 45 minutes. The Status cell of C106 records the change |
| C106 | later ruling | PM §4 puts the AP-OPTOUT answer "in the brief". PM §7.4 says "which the brief shows" | PD F.8 shows it "in the inbox", and PD C.2.10 says "The web has no brief page" (D-240 amends D-200) |
| C132 | later ruling | D-220: "a per-release cap (default 10, a call)" | D-226 and D-227: "cap 3 per release" |
| C184 | later ruling | D-161: "private (local registry or private GHCR)" | D-240 (SP6 U7): private GHCR and four other private channels. The local registry option was not chosen |
| C185, C39 | unclear | PD F.10: "One offline ed25519 key signs the list." | PD C.2.14 lists "the signing key" among the Docker secrets on the home server |
