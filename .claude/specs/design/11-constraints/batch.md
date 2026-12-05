# Second ruling batch: the consequences of D-242 and the method for D-244

Recorded 2026-12-05. Status: PROPOSED. A merit pass by Codex and OpenCode ran before the ruling (`merit-pass.md`), and its points are in the rows as "Merit pass:". Nothing here is a decision. Nothing here enters a spec before the operator rules.

- D-242 gives four constraints: (1) no paid component, except an LLM that is not local; (2) open source for anybody, one machine is enough; (3) every configuration has a UI; (4) Keycloak does authentication and authorization. The operator added: Tailscale is part of the solution, and "do not overcomplicate".
- D-244 asks for the full low-level design (LLD) before the build. D-243 asks for a C4 page with sequence diagrams.
- Evidence in this folder: `sweep-codex.md`, `sweep-opencode.md` (blind sweeps), `facts.md` (looked-up facts), `inv-second-machine.md` (54 functions), `inv-identities.md` (38 identities), `inv-dependencies.md` (79 outside components), `inv-settings.md` (193 settings, 153 with no web UI place), `lld-method-views.md`.
- Who wrote a recommendation: [C] Codex, [O] OpenCode, [both], or [mine] the consolidating agent. A row marked [mine] has no reviewer behind it. The operator rules each row on its own. No row closes by silence.
- Order: Part S first. Each feature that stays costs a full LLD.

## Part S. Scope and cuts (each option (b) or (a) that cuts reverses a ruled decision)

| Id | Decision | Options | Recommendation |
|---|---|---|---|
| S1 | Install profiles. 54 functions need a second machine, a private network or a phone today | (a) One machine is the complete default. An independent backup destination is optional. A standby machine is an optional add-on that turns on the off-home receiver, the watch, the outage notice, the restore target and the readiness check. (b) One machine only in v1. No standby add-on. (c) No change | (a) [both] Merit pass: the standby observer needs its own narrow credential that works while the home server is down. |
| S2 | If S1 (a): when the standby add-on is designed | (a) In v1, with its LLD. (b) After v1. The operator's own install then has no outage notice and no 4-hour target until then | (a) [mine]: D-182 and the outage notice hold only with it, and the operator ruled them this week. (b) is the smaller design Merit pass: OpenCode chooses (b): the standby LLD is a large parallel surface. If (a) stays, the standby must not gate the one-machine M1. |
| S3 | The install mode with no Docker (`--standalone`). It still needs the second Docker daemon for trusted runs, and Keycloak needs Java and a database | (a) Drop it. Docker Compose on a free runtime is the one install mode. Spike S10 for the server goes. The CLI keeps its bundled Python. (b) Keep it. The user supplies Keycloak | (a) [mine]. It changes D-13, D-33 and D-154 Merit pass: it holds only if N1 and S9 pass on Colima and WSL2. Spike S10 stays for the CLI's bundled Python. |
| S4 | The agent worker: its own container, a watchdog, a heartbeat (D-167, Q13, R5) | (a) As ruled. (b) The worker runs inside the server process, with one restart policy | (a) [mine]. (b) is OpenCode's cut. D-167 keeps hooks and approvals alive when an agent is stuck |
| S5 | Trusted runs: the second daemon, the launcher, the runner VM | (a) As ruled: the sandbox is core. The runner VM is installed only for a project whose tests need Docker inside a job. (b) The sandbox is an optional package. The default runs local tests with the label "operator-attested" | (a) [mine]. (b) is OpenCode's cut. It removes the trusted run behind "Closed" Merit pass: unfamiliar code needs an explicit trust choice at repo intake. Keep the R17 fallback when no runner VM is available. |
| S6 | The activity view (D-219, Q5, R18) | (a) As ruled: live and animated, messages for the life of the project. (b) v1 shows state, current work, errors and a run history with a retention setting. The animation comes later | (b) [both, changed from my (a)]. Merit pass: both reviewers choose (b). Message text gets its own retention rule, apart from gate evidence. |
| S7 | Acceptance measures: operator minutes, the two-anchor timing, the Oracle 2 audit, the Verifier-test audit | (a) Core for every user. (b) One switchable feature, off by default, on for the product's own acceptance | (b) [both] |
| S8 | The tamheed importer, previews and archive | (a) An optional feature of the product, hidden until the operator turns it on. (b) A separate tool outside the product | (a) [C] |
| S9 | Defaults for a new install | (a) A simple preset: one model for every agent, Flow mode, multi-repo release controls hidden for a one-repo project, A2A peers and telemetry export off. Each is one switch away. (b) No preset | (a) [C] Merit pass: the setup checks the one-model preset against the project's Verifier floor, or verification waits forever. |
| S10 | The M1 approval page (D-237 U4, Q28, SP4 U18) | (a) It is the first slice of the one web app, with the Settings area. No throwaway page and no parity test. (b) As ruled: a minimal page, retired at M4 | (a) [C] |
| S11 | Package channels at M6 (F-14: brew, choco, a Linux path) | (a) All, as F-14 says. (b) One public channel first | (a) [mine]. (b) is Codex's cut Merit pass: Codex chooses (b) for the first public release: one signed bundle for each supported OS. |
| S12 | A new exit test for constraint 2 | (a) A new one-machine install on the free path (free container runtime, OpenCode with a local model, no phone, no second machine) takes one story from claim to Closed. (b) No such test | (a) [O] |

## Part M. One machine (constraint 2)

| Id | Decision | Options | Recommendation |
|---|---|---|---|
| M1 | What replaces "the second machine" for the off-home records and copies | (a) An independent backup destination that the operator sets in the UI: any git remote, or a folder on another disk. The ledger (id high mark, purge records, revocations, epoch) goes there at each event when it is reachable. D-234 rules the unreachable case. (b) These records exist only with a standby machine | (a) [mine] Merit pass: the destination must be private, with access control and encryption. A second disk in the same machine does not protect against machine loss. The server waits for a durable acknowledgment before it issues ids. |
| M2 | An install with no backup destination | (a) Records are local and take effect at once. Ids have no range limit. A purge completes. The UI shows a permanent warning. After a restore, ids start one range above the highest id of the backup, pending approvals are asked again, and the restore report says that purges after the backup are unknown. (b) The server refuses to run with no destination (c) With no trusted ledger, a restore opens as a new id namespace and keeps the old ids as aliases. The restored content stays marked "not reconciled" until the operator confirms the purges and revocations that came after the backup. | (c) [both, changed from my (a)]. Merit pass: both reviewers call (a) unsafe: skipping one range can still reuse ids, and a warning does not stop purged text from coming back. |
| M3 | The recovery promise that the UI shows | (a) No destination: no protection against machine loss. With a destination: lose at most 1 hour. The 4-hour target: only with a tested standby | (a) [both] Merit pass: show the age of the newest complete copy that passed a check. Claim "1 hour" only while that copy meets it. |
| M4 | The outage notice on one machine | (a) None during the outage. At the next start the server reports "down from X to Y". The watch and the second ntfy belong to the standby add-on | (a) [C] Merit pass: a restarted server knows the last-seen time and the restart time, not an exact outage. |
| M5 | Gate C at M1 (D-191) | (a) Gate C is a restore on the same machine from the backup destination into clean volumes. The two-machine loss drill is the exit test of the standby add-on. (b) As ruled | (a) [both] Merit pass: restore into an isolated staging copy, and fence the original before activation. Repeat at M3 with a real connector. |
| M6 | A repo needs a platform that the machine cannot run | (a) Accept the project. The affected verification stays blocked and visible until a matching runner registers. (b) Refuse the requirement at intake | (a) [C] Merit pass: a runner or VM on the same machine, with a platform label, also counts. |
| M7 | Phone, push and away mode | (a) The web inbox is enough on one machine. Push, remote access and away mode are optional features. The phone delivery test applies only when push is on | (a) [both] Merit pass: the locked-iPhone test applies only when iOS delivery is claimed. |
| M8 | The network (D-15, D-160) | (a) Localhost by default. "Remote access" is a setting, and Tailscale is the one tested way: it gives a name and a certificate, which passkeys need. (b) As (a), and the product also supports another private network with the user's own DNS name and certificate | (b) [both, changed from my (a)]. Merit pass: the free Tailscale plan is non-commercial, so a commercial user needs another supported way. Localhost stays the complete install with no network. The design must say how a passkey made on localhost moves when remote access is turned on. |
| M9 | Normative text that names the operator's own machines (60 places) | (a) Use roles: home server, standby machine, consumer machine, private network | (a) [both] |

## Part N. No paid component (constraint 1)

| Id | Decision | Options | Recommendation |
|---|---|---|---|
| N1 | The container runtime. Docker Desktop needs a paid plan for larger companies | (a) A spike certifies free runtimes: Docker Engine on Linux, Colima on macOS, Docker Engine in WSL2 on Windows. Docker Desktop works where its licence allows. (b) Only Linux is certified | (a) [C] |
| N2 | Channels before the product is public (D-161, SP6 U7). A private npm scope needs a paid account | (a) The pilot installs from a signed bundle built on the machine. No hosted private channel. Public channels start at the first public release. (b) Go public now. (c) Private GHCR, which is "currently free" | (a) [mine]. It changes SP6 U7 Merit pass: a clean CLI needs a way to trust the pilot signing key that does not come from the bundle itself. |
| N3 | The git forge | (a) GitHub with a free account is the one tested forge, and the pull-request flow needs it. (b) Also a mode with no forge. (c) Also a self-hosted free forge | (a) [mine]: it is free, and (b) or (c) is a large design |
| N4 | The model at first start | (a) The engine works with no model. The setup asks for a remote provider key, with a cost warning, or for a local endpoint. A Claude preset is offered | (a) [both] |
| N5 | The free path | (a) OpenCode with a local model passes the same M3 exit test. The Claude Code path counts under the LLM exception | (a) [C] Merit pass: the specs do not say which login the real-host test uses. Name it, and keep the provider key in the paid stage only. |
| N6 | Feedback filing and polling | (a) An optional feature, off by default | (a) [both] |

## Part U. A UI for every configuration (constraint 3)

| Id | Decision | Options | Recommendation |
|---|---|---|---|
| U1 | What the constraint means | (a) Every setting is readable and editable in the product web UI at its scope. A file or a CLI flag is never the only way. Keycloak's own console counts for identity administration, and the product links to it. (b) As (a), and the product UI also wraps the common Keycloak actions | (a) [mine] |
| U2 | Setup before the server and Keycloak run | (a) `up` starts a setup wizard in the browser on localhost: data folder, administrator account, backup destination, model provider, optional features, and the Keycloak server options that its console does not hold | (a) [C] Merit pass: the first administrator is created only with a single-use proof from `up`, and setup closes after use. Name the path that later edits, restarts and rolls back the Keycloak server options. |
| U3 | Settings of a consumer machine and a repo | (a) The central UI holds them per connector and sends them at session start. An "add a machine" screen shows the command and the one-time code. A protected file changes by an approval that `connect` applies and acknowledges. (b) A local UI on each consumer machine | (a) [C] Merit pass: a connector cannot fetch a corrected server address from a server that it cannot reach: it needs a local repair path. The UI shows when each connector last applied its settings. |
| U4 | Secrets in the UI | (a) Set, replace and revoke. Never read back | (a) [C] Merit pass: removing a stored forge or provider secret does not revoke it at its issuer. The UI shows that open action. |
| U5 | The settings catalog | (a) One machine-readable catalog holds every setting with scope, default, check and screen. It generates the Settings screens and the guide. Each of the 61 settings with no stated place gets one in the LLD. A fixed value stays a constant and is not a setting | (a) [both] Merit pass: classify all 193 entries, not only the 61. Generate metadata, guide text and simple controls. Enrolment, migration, approvals and restarts are designed workflows. A secret shows a status or a fingerprint, never its value. |

## Part K. Keycloak (constraint 4)

| Id | Decision | Options | Recommendation |
|---|---|---|---|
| K1 | Who gets a Keycloak identity. Facts: a token checked offline works until it expires, also after a revocation. The MCP features that the current specification needs are "Experimental" in Keycloak | (a) People only. Connectors, runners, the worker and the other machine clients keep server-issued tokens. Hooks never depend on Keycloak, and a revocation bites on the next call. This narrows constraint 4. (b) Every identity. Machines use the device grant and service accounts. SP1 checks tokens offline and keeps its own deny list. Hooks stop when Keycloak is down for longer than the token life. It needs spikes for MCP sign-in in each host. (c) Every identity, and SP1 asks Keycloak on each call. A revocation is immediate, and hooks stop when Keycloak is down | (a) [mine]: it is the smallest design. (b) is the plain reading of the constraint Merit pass: Codex chooses (b). OpenCode: option (a) then needs a full machine-credential contract, and the shared worker credential must not let a caller claim to be the Verifier. |
| K2 | What "authorization" Keycloak owns | (a) Sign-in, the operator role and the proof of a fresh sign-in. SP1 keeps the generated rights matrix and every process rule. (b) Roles and scopes are generated from the process definition into Keycloak. SP1 checks state. (c) Keycloak Authorization Services hold the tool permissions | (a) [mine], and both reviewers list it first. The matrix has 165 examples and 94 mutants, and a gate must not wait for another service Merit pass: Codex chooses (b): tool scopes generated from the rights matrix, with SP1 still checking state on every call. |
| K3 | Only if K1 (b): token life | (a) 5 minutes. (b) 60 minutes. In both, the SP1 deny list makes a revocation immediate | (a) [mine] Merit pass: a revoke made in the Keycloak console is not immediate: it lasts until the token expires, unless SP1 polls Keycloak. Only a deny that SP1 commits is immediate. |
| K4 | How Keycloak runs | (a) A Keycloak container and a PostgreSQL container in the stack. The setup creates the realm through the Admin API. An existing Keycloak is a later option. (b) As (a), and v1 also accepts an existing Keycloak | (a) [mine]. Facts: the embedded database is "not suitable for production" Merit pass: the backup holds the Keycloak database, configuration and themes, and a restore reconciles the realm with the restored catalog. |
| K5 | Sign-in after a restore | (a) Every session ends. Every machine credential enrols again. Recovery codes are void. The first sign-in needs a passkey, or a local reset command that needs OS access | (a) [mine], from Codex's point on stale identity state Merit pass: a passkey that was revoked after the backup works again after a restore. So the first access after a restore needs the local reset with OS access, and the operator enrols a new factor. |
| K6 | Chat approvals | (a) No change: the hook's credential sends the answer, with the same-OS trust limit of D-34. (b) A chat answer also needs a Keycloak delegation of the operator for that machine, with an expiry | (a) [mine]. (b) is Codex's question B16 Merit pass: Codex chooses (b), bound to the operator, the connector and the exact question. An expired delegation leaves the approval pending for the web inbox. |
| K7 | The fresh sign-in for AP-FILE, AP-OPS and the lost-holder attestation | (a) Keycloak authenticates again (`max_age` 300). SP1 checks `auth_time`. A token refresh never renews it | (a) [both] Merit pass: a lightweight token carries no `auth_time`. Pin a token profile that carries it, and refuse when the claim is missing. |
| K8 | Sign-in factors | (a) Keycloak's own: a passkey first, or a password with TOTP, recovery codes, and lockout turned on. The lock notice by ntfy is dropped, and the health screen shows failed sign-ins. (b) As (a), and the lock notice stays | (a) [mine] |
| K9 | Users in v1 | (a) One operator for each installation. (b) Several users with roles | (a) [mine] |

## Part L. The LLD method (D-244)

| Id | Decision | Options | Recommendation |
|---|---|---|---|
| L1 | Spikes and the LLD. 17 Builder's rows wait for spikes S1 to S11. S12 to S14 and the new probes add more | (a) Write the LLD now. Each spike-dependent part is provisional, with its fallback written. It freezes after its spike. (b) Run the spikes first. (c) Write only the parts with no spike now | (a) [both] Merit pass: every provisional part freezes before the D-243 page. A failed probe that changes a ruling returns to the operator first. |
| L2 | How the operator approves LLD details | (a) A detail that follows from a PM field, a PD message or a ruled row is derivation. Any other detail carries a "new" mark and is asked on the D-243 page. A short technology batch (about 10 choices, with looked-up facts) is ruled before the LLD starts | (a) [mine] Merit pass: ask the operator only about new policy, trust or cost. Names and indexes are mechanical and are not asked. The technology batch covers server, UI, migration, test and build tools. |
| L3 | Code depth | (a) Each C4 component lists its files, exported functions with inputs, outputs and errors, its transactions and its tests. No function bodies. Plan step 6 becomes ordered task lists that cite the LLD. (b) A module list only | (a) [both] |
| L4 | The "cheap model" that the LLD targets. The tamheed field records hold no run with a cheap model | (a) A Haiku-class cloud model. (b) A local open-weight model. (c) A Sonnet-class model | (a) [mine] Merit pass: pin one named model, its context limit and a cost ceiling. Choose it by a trial on real packets. |
| L5 | The done-check before code | (a) The target model gets one component packet and answers set questions. Answers are scored against answers written apart. A question or an invented rule reopens the packet | (a) [both] Merit pass: also test pairs of producer and consumer against withheld cases of denial, duplicate delivery and crash, and scratch-build the hardest modules. |
| L6 | Sources | (a) One source for each kind: SQL for the schema, one interface catalog, one settings catalog, one bilingual C4 model. Diagrams, tables and the page are generated from them and checked against the process definition | (a) [both] Merit pass: add the sequence diagrams, the glossary, the reasoning of each section, and feedback records bound to the revision of the section. Stable ids link SQL, interfaces, settings and components. |
| L7 | R18, the stored prompt and completion text | (a) Stored as sent, so masked for a cloud provider. Only the operator reads it. A purge drops it. Kept for the life of the project. (b) As (a), with a retention setting, default 30 days (c) Text capture is a setting, off by default. When it is on, both directions are scanned before storage, and it has an expiry. | (b) [mine]. Q5 (a) left out full tool results, and a prompt holds them Merit pass: both reviewers advise (c): a prompt to a local model can hold raw secrets and full tool results. The operator ruled R18 with text on, so this row asks again with that risk stated. |
| L8 | One owner for each open flow | (a) FL-57: SP2. FL-58, FL-59, FL-60, FL-63: SP1 | (a) [mine], by the register's own rule |

## Part X. Contradictions in the specs (found by the inventories)

| Id | Contradiction | Options | Recommendation |
|---|---|---|---|
| X1 | The recovery manifest "holds the catalog copy" (D-236) and holds "digests and refs only" (D-237 U15) | (a) Digests and refs only. The catalog copy sits next to it | (a) [mine]: the later row |
| X2 | D-212 limits the fresh sign-in to purge-type operations. PD G.2.1 also asks it for AP-FILE | (a) AP-FILE and AP-OPS both need it. (b) Purge-type only | (a) [mine] |
| X3 | The signing key is "offline" (SP6 U8) and a Docker secret on the home server (SP6 U13) | (a) A key file that the operator connects only to publish. (b) A Docker secret on the home server | (a) [mine] |
| X4 | Later hosts: Cursor (F-03) or Grok Build (D-29) | (a) Neither is in v1. Both are listed as later | (a) [mine] |
| X5 | Worktree retention: a fixed 7 days, or a project setting | (a) A project setting, default 7 days | (a) [mine] |
| X6 | Pipeline credentials: four in PD C.2.14 (with the provider key), three in SP6 section 6.1 | (a) Four: signing key, registry push, real-host test login, provider key. Each has a UI entry and a rotation path | (a) [O] |
| X7 | The SV actor (the server rule) makes moves, but no source defines its principal, its authority or how the journal names it | (a) SV is a principal inside the server with no login. It makes only the moves that the process definition gives to SV, and the journal names the rule that fired | (a) [mine], from OpenCode's point |

## Rulings (operator, 2026-12-05, not yet applied to any spec)

| Row | Ruling |
|---|---|
| S1 | (a) One machine is the complete default. A backup destination and a standby machine are optional |
| S2 | (a) The standby add-on is designed in v1. It does not gate the one-machine M1 |
| S3 | (a) Drop the install mode with no Docker, on condition that the free runtimes pass their spike. Spike S10 stays for the CLI |
| S4 | (a) The agent worker stays as ruled |
| S5 | (a) The sandbox stays core. Unfamiliar code needs an explicit trust choice at repo intake |
| S6 | (a) The activity view stays as ruled: live and animated in v1. The operator did not take the reviewers' cut |
| S7 | (b) The acceptance measures are one switchable feature, off by default |
| S8 | (b) The tamheed importer becomes a separate tool outside the product. The SP5 migration design is reworked around it |
| S9 | (a) A simple preset for a new install. The setup checks the one-model choice against the Verifier floor |
| S10 | (a) The M1 page is the first slice of the one web app, with the Settings area. This changes SP4 U18 |
| S11 | (a) All three package channels at M6, as F-14 |
| S12 | (a) Add the one-machine, free-path exit test |
| S3, clarified | The operator, 2026-12-05, in the operator's words: "we canceled the standalone arch. we will use docker for all". So no fallback may bring back an install mode with no Docker. The fallback for the test sandbox is the one that D-227 already rules: its own small Linux VM, used only if spike S9 fails. The spike now also runs on the free runtimes (row N1, not yet ruled) |
| M1 | (a) A private backup destination that the operator sets in the UI, with access control and encryption. The server waits for a durable acknowledgment before it issues ids |
| M2 | (c) An install with no destination runs, with a permanent warning. A restore with no trusted ledger opens a new id namespace, keeps old ids as aliases, and marks the content "not reconciled" until the operator confirms |
| M3 | (a) The promise follows the newest complete copy that passed a check. The 4-hour target shows only with a tested standby |
| M4 | (a) No outage notice on one machine. The next start reports the last-seen time and the restart time |
| M5 | (a) Gate C is a same-machine restore into isolated staging, with the original fenced. The two-machine drill is the exit test of the standby add-on |
| M6 | (a) Accept the project. The affected verification stays blocked and visible until a matching runner registers, on the same machine or another |
| M7 | (a) Push, remote access and away mode are optional. The locked-iPhone test applies only when iOS delivery is claimed |
| M8 | (b) Localhost by default. Remote access is a setting. Tailscale is the supported and recommended way, and a user's own private DNS name and certificate is the other way |
| M9 | (a) Normative text uses roles. The operator's machines are named only as the pilot setup |
| N1 | (a) The spike tests Docker Engine on Linux, and on macOS and Windows both Docker Desktop and one free program (Colima, Docker Engine in WSL2). The D-227 VM fallback applies to the sandbox |
| N2 | (c) Private container images on GHCR only. The private npm scope goes. Open: how the tap, the Chocolatey package and the OpenCode package reach the pilot machines with no paid channel |
| N3 | (c) GitHub with a free account, and also one self-hosted free forge, both tested in v1. Open: which self-hosted forge, to rule after its facts are looked up |
| N4 | (a) The engine works with no model. The setup asks for a remote provider key, with a cost warning, or for a local endpoint. No spend by default. This changes SP2 U16 |
| N5 | New option, chosen by the operator: both hosts must pass the M3 exit test, and the OpenCode connector is built first, then Claude Code. This changes the connector order (Claude Code first) |
| N6 | NOT ruled. The operator proposed instead, in the operator's words: "we can build a server feedbak component hosted on the server, and exposed through tailscale or ngrok, part of the setup for the consumer agents and the server, no github needed". Under analysis with the advisor and the agents |
| U1 | (b) The product web UI holds every setting, and it also wraps the common Keycloak actions, so the operator does not open the Keycloak console. A secret shows a status, never its value |
| U2 | (a) `up` starts a setup wizard in the browser on localhost. A single-use code from `up` creates the first administrator, and setup closes after use. A named screen later edits, restarts and rolls back the Keycloak server options |
| U3 | (a) The central UI holds the settings of each connector and repo. An "add a machine" screen shows the command and the one-time code. A local repair screen covers a connector that cannot reach the server |
| U4 | (a) A secret can be set, replaced and revoked, and is never shown again. The UI says when a removed secret is still valid at its issuer |
| U5 | (a) One settings catalog classifies all 193 entries and generates the simple screens and the guide. Enrolment, migration, approvals and restarts stay designed flows |
| N6, intent | The operator means both: feedback inside one installation, and feedback from other people's installations to the maintainers' server. The options are not ruled yet |
| N3, forge | Forgejo is the second forge in v1. A spike tests the pull-request flow on it. Fallback if the spike fails: v1 ships with GitHub only, and the second forge moves after v1 |
| K1 | (b) Every identity is a Keycloak identity. SP1 checks tokens offline and keeps its own deny list. Spikes test the MCP sign-in in Claude Code and OpenCode. Fallback if they fail: machine clients use server-issued tokens |
| K2 | (a) Keycloak holds sign-in, the operator role and the proof of a fresh sign-in. SP1 keeps the generated rights matrix and every process rule |
| K4 | (b) Keycloak and PostgreSQL containers in the stack, and v1 also accepts an existing Keycloak. The backup holds the Keycloak database and configuration |
| K3 | (a) Machine tokens live 5 minutes. A deny that SP1 commits is immediate. A revoke made only in Keycloak lasts until the token expires |
| K5 | (a) After a restore every session ends, every machine client enrols again, recovery codes are void, and the first access needs the local reset with OS access. The operator enrols a new factor |
| K6 | (b) A chat answer also needs the operator's Keycloak delegation for that machine, bound to the exact question. When it expires, the approval waits in the web inbox. Open: how long a delegation lasts |
| K6, delegation | The operator's delegation for one machine lasts 12 hours |
| K7 | (b) New option, chosen by the operator: a fresh sign-in is proven by the second factor only (a step-up), not by a full sign-in. Open: the fallback when Keycloak cannot step up for a factor |
| K8 | (b) Keycloak's own factors, with lockout on. The phone notice on a sign-in lock stays, when push is on |
| K9 | (a) One operator for each installation in v1 |
| N6, direction | The operator, 2026-12-05, in the operator's words: "for the feedback I think we must have separete server hooked to the repo not to the instance". Under analysis with the advisor, Codex, OpenCode and the tamheed agent. Not ruled |
| N6 | The operator chose a custom feedback server with its own triage: a purpose-built server, separate from every installation, that belongs to the product repo. It holds the reports, the triage and the status itself, and reads "released" from the repo's tags. Both reviewers had chosen the repo's Forgejo tracker. This reverses D-68, D-69 and the GitHub parts of Q14, Q30, R6, R7, R19, and removes spike S5. Open, each to rule with facts and a fallback: where it runs and how it is reached, who may report and how a reporter is identified (K1 says every identity is a Keycloak identity), what the public can see (D-67 asks for a public component), the path of a security report, its limits, who owns its design, and how the product's own project receives the triaged reports |
| K7, passkey | With a passkey, one new passkey confirmation proves a fresh sign-in. With a password, the TOTP code does. Fallback if Keycloak cannot step up for a factor: a full sign-in again |
| K4, existing Keycloak | The product accepts an existing Keycloak only when it gets administrator rights on its own realm there. Without them the setup refuses and says why |
| L1 | (b) The spikes run first. The LLD is then written on proven ground, with no provisional part. Both reviewers had chosen (a) |
| L2 | (a) A derived detail and a mechanical choice are not asked. New policy, trust or cost is marked "new" and resolved with the operator before the page is published. A technology batch is ruled before the LLD starts |
| L3 | (a) Each C4 component lists its files, exported functions, transactions and tests. No function bodies |
| L4 | The operator named the builder target: Opus 5.5 at medium effort. The packet check of L5 uses that model |
| L5 | (a) A blind packet test with the builder model, pairs of sender and receiver tested together, and a throwaway trial build of the hardest modules. A question or an invented rule reopens the packet |
| L6 | (a) One source per kind, and the diagrams, tables and page are generated from them |
| L7 | (c) Text capture is a setting, off by default. When on: both directions are scanned before storage, only the operator reads it, it expires, and a purge drops it. This narrows R18 |
| L8 | (a) FL-57: SP2. FL-58, FL-59, FL-60, FL-63: SP1 |
| X3 | (a) The signing key is a file that the operator connects only to publish a release |
| X6 | (a) Four pipeline credentials: signing key, registry push, real-host test login, provider key. Each has a UI entry and a rotation path |
| X7 | (b) The LLD defines the SV actor as a derived detail. Under L2 it returns to the operator only if it adds new policy |
| X1 | (a) The recovery manifest holds digests and references only. The catalog copy sits next to it |
| X2 | (a) Filing feedback (AP-FILE), the risky operations (AP-OPS) and the lost-holder attestation need a fresh sign-in |
| X4 | (a) Neither Cursor nor Grok Build is in v1. Both are listed as possible later hosts |
| X5 | (a) Worktree retention is a project setting, default 7 days |
| N6, hosting | (c) The design requires only an always-on Docker host with a public HTTPS name, and leaves the place to the maintainers. Open: which host the operator's own setup uses (Funnel or ngrok, each with its facts) |
| N6, identity | (a) The feedback server runs its own Keycloak and PostgreSQL. An installation registers once after its operator approves and gets its own client identity. Maintainers sign in to the triage UI through that Keycloak. Registration is limited and revocable |
| N6, public view | (a) A moderated public status page: only what a maintainer publishes (a short title and the status). Report text, reporter identity and security reports are never public. D-67 holds |
| N6, security | (a) The installation encrypts a security report to a maintainer public key that ships in the product repo, and sends it on a separate route. The private key never lives on the feedback server |
| N6, limits | (b) 256 KB per report and 50 reports per installation per day. Closed reports are kept for good. Each limit is a setting in the feedback server's UI |
| N6, to work | (a) The maintainers' installation pulls accepted reports (outbound only) and creates Inbound Feedback items in the product's project. The feedback server reads the repo's release tags and marks a report "released in version X" when a release names it |
| S8, follow-up | (a) The product keeps a generic import of a snapshot into a new project, and the `connect` switch step. The separate tool reads tamheed, builds the snapshot and the fidelity report, and handles previews and the archive |
| U1, follow-up | (a) The product has screens for everything an operator of this product needs from Keycloak. The realm is set up automatically. The Keycloak console stays reachable only for settings that no product screen uses |
| N2, fallback | (a) If GHCR private images stop being free, the pilot installs from a signed bundle built on the machine |
| N6, own host | The operator's own feedback server runs on the operator's machine, reached through ngrok's free plan. Facts to carry into the design: 20,000 requests and 1 GB a month, one assigned stable domain, a revocable licence. Status checks must be spaced so that the quota lasts |
| N6, own host, confirmed | The operator keeps ngrok after being told the facts: browser visitors to the public status page and the Keycloak sign-in see ngrok's warning page first, and page views count against the 20,000 requests and 1 GB a month. Installations sending reports are not affected |
| N6, owner | A new sub-project SP7 designs and builds the feedback server. SP5 keeps the separate tamheed import tool. The product side (the generic import API, the connect switch, pulling accepted reports) stays with the sub-projects that own those parts |
| N6, quota guard | (a) The per-installation limits stay. The feedback server also has a total monthly budget, a setting set below the quota of its public address, counting reports, status checks, page views and sign-ins. Near the budget it refuses new reports with "feedback server full, retry after <date>". An installation keeps a refused report and retries, so nothing is lost. Status checks are daily. The spike measures what ngrok does at its quota |
