# Inventory of the outside dependencies of Tamheed Agile Factory

Date: 2026-12-05

Inventory of facts for the D-242 ruling batch. It proposes nothing.

## How to read this file

- The file lists each outside component, service, tool, runtime, registry, package channel, hosted account, device and network that the design uses or needs.
- Sources: `decisions-log.md`, `design/06-product-design/`, `design/01-process-model/`, the six designs and the flow register in `design/08-subprojects/`, and `design/process/process-definition.yaml` for names.
- Citation forms: F-nn and D-nnn are rows of the decisions log. "PD C.2.8" is a section of the product design. "PM §6.7" is a section of the process model. "SP3 §5" is a section of a sub-project design, and "SP3 U8" is a row of its section 8. "S9" is a spike of PD H.4. "[call]" marks a design call that Gate A accepted (D-227).
- Column 4 starts with one of these words: `required`, `optional`, `not stated`, `not used`. A scope in brackets follows `required` where the spec limits the need. The text after that gives the words of the spec.
- Column 5 starts with one of these words: `third party`, `self-hosted`, `local`, `not stated`. "Third party" means that a party outside the installation runs the service. "Self-hosted" means that the installation runs the service. "Local" means software, a credential or a device on the operator's own machines.
- "Not stated" means that the read files give no answer. This file fills no gap with a guess.
- This file states no price and no cost of a service.
- D-242 says that earlier rows and spec text can conflict with it until the second batch is ruled.

Row groups:

- X1 to X10: Containers and runtime.
- X11 to X21: Languages, libraries and protocols.
- X22 to X28: Hosts and frameworks.
- X29 to X31: LLM providers.
- X32 to X44: Git forge.
- X45 to X53: Registries and package channels.
- X54 to X58: Notifications and phone.
- X59 to X62: Network.
- X63: Observability.
- X64 to X67: Sign-in.
- X68 to X72: Machines and devices.
- X73 to X76: Tests.
- X77 to X79: Other.

## Table 1. Outside components and services

| Id | Component or service | What the design uses it for | Required or optional as the spec states it | Hosted by a third party, self-hosted, or local, as the design names it | Where the spec states it |
|---|---|---|---|---|---|
| X1 | Docker engine (the server's own daemon) | Runs the default install as containers and runs the build pipeline. | required (Docker mode, which is the default). PD B.5 says: "Needs Docker". | local | F-15, D-13, D-17, D-154; PD B.5, C.3, C.2.14 |
| X2 | Docker Compose | `tamheed-agile-factory up` starts the server as a Compose stack. | required (Docker mode) | local | D-154, D-167; PD C.3, F.10; SP6 §1.1 |
| X3 | Second Docker daemon (`test-docker`) | Runs the trusted test runs, apart from the server's own Docker, rootless in a non-privileged container of the stack. | required (both install modes). PD C.3 says: "Standalone also needs it". | self-hosted (a container of the stack on the home server) | D-134, D-168, D-177, D-192 (M6); PD B.5, C.2.8, C.3; SP6 §1.1; PD H.4 S9 |
| X4 | Container runtime that allows nested Docker without privileged mode | Lets the second daemon run in a non-privileged container. | required (for the second daemon as designed; spike S9 checks it). The spec names no product. | not stated | PD C.2.8 [D-192] [call]; PD H.4 S9 |
| X5 | Docker on macOS and Windows (Docker Desktop or another container runtime) | The home server is a Mac, and the install targets macOS, Windows and Linux. | not stated. The spec names no Docker distribution and no container runtime for macOS or Windows. | not stated | F-14, D-13, D-191; PD B.5, B.6 |
| X6 | Linux VM for the second daemon (fallback) | Holds a rootless daemon in its own small Linux VM, outside the Compose stack. | optional (fallback only: D-227 allows it only if spike S9 shows that a rootless daemon cannot run in a non-privileged container). The spec names no VM tool. | not stated | D-227; PD C.2.8, C.3; PD H.4 S9; SP6 §5 |
| X7 | Runner VM (one disposable Linux VM per job, with a private Docker daemon) | Runs the Docker-dependent stages and the combined end-to-end run of the product's own repo as trusted runs. | required (the product's own release, by D-241). A fallback applies if spike S13 fails. The spec names no VM tool. | not stated. Spike S13 decides where the VM runs: the home server first, else a fleet runner machine. | D-241 (R16, R17); SP6 §1.1, U14; PD C.2.8, C.3, F.5; PD H.4 S13 |
| X8 | Daemonless image builder | Builds the product's own release images as a trusted build under the sandbox limits. | optional (probe S12 decides; the fallback is a pipeline build marked "operator-attested"). The spec names no product. | not stated | D-240 (Q11); PD C.2.8; PD H.4 S12; SP6 U16 |
| X9 | Docker secrets | Hold the server secrets in Docker mode and the pipeline credentials on the home server. | required (Docker mode) | local | PD C.3, C.2.14, G.2; SP6 §1.1, §6.1; D-240 (SP6 U13) |
| X10 | OS keychain or OS credential store | Holds the secrets in standalone mode and the approval token on each consumer machine. | required. The spec names no keychain product per operating system. | local | PD C.3, G.2; SP3 §3.1, §6.1; SP6 §6.1; D-240 (B4) |
| X11 | Python | Language of the server and the agents. | required | local | D-33; PD B.2, C.2.1 |
| X12 | Bundled Python runtime | Ships in the brew and choco packages, so that one CLI serves macOS, Windows and Linux. | required (for the CLI; spike S10 checks it; a Docker-only fallback goes to the operator) | local | D-33, D-154, D-170; PD F.10, B.5; SP6 §1.1, U9; PD H.4 S10 |
| X13 | SQLite | The store: one file per project and one catalog file. | required. Spike S11 probes each runtime. The fallback pins an own SQLite build. | local (embedded in the server) | D-25; PD B.3, C.2.2, G.1; PD H.4 S11 |
| X14 | Google ADK, Python edition | The agent engine: the main agent is an ADK agent, and the sub-agents are agent tools of it. | required | local (a library in the server image) | D-27, D-167; PD B.1, E.1 |
| X15 | ADK SQLite session store | Holds agent conversation state per project. | optional (used only if spike S2 passes; the fallback is an own store on the D-25 schema) | local | D-35; PD B.1, E.1, C.3; PD H.4 S2 |
| X16 | LiteLLM adapter of ADK | The model router reaches the LLM providers through it, behind an own level table. | required (as PD E.5.1 states it; the row is a [call]) | local (a library) | PD C.2.6, E.5.1, K9 [call K9] |
| X17 | MCP and the official MCP SDK | The consumer channel for deterministic operations, in the current MCP revision and the older `initialize`-based one. | required | local (a protocol and a library) | F-03, D-07, D-27, D-87; PD F.2, F.11; PD H.4 S8, S14 |
| X18 | A2A 1.0 and the Python A2A SDK | The channel for requests that need judgment. | required (a failed spike S7 goes to the operator, D-170). Spike S7 runs a conformance kit on the SDK. | local (a protocol and a library) | F-03, D-07, D-37, D-170; PD F.3, F.11; PD H.4 S7; SP2 U30 |
| X19 | TypeScript and the web UI tool chain | The web control plane is a TypeScript single-page app that the server serves. | required (TypeScript, by D-33). The app framework, router, state, component kit and chart rendering are open items. The spec names no build tool and no package manager for the UI. | local (the UI files ship inside the server image) | D-33, D-240 (Q28); PD C.2.10, F.8; SP4 §1.1, U20, U24 |
| X20 | Git | Branches, worktrees, tags, the read-only mirror, the snapshot repo, and git flow for the product's own releases. | required | local | F-16, D-56, D-78, D-101, D-104; PM §6.4.3, §6.7 |
| X21 | uv | The spec runs the process-definition generator with `uv run procdef.py`. | not stated (a tool of the design files; the spec names it for no product part) | local | PM §4 (head of `02-transitions.md`); D-229 |
| X22 | Claude Code (host) | First supported host: its connector is the plugin `taf`, which uses the SessionStart, PreToolUse and PostToolUse hooks. | required (v1 builds this connector first: F-03, PD H.2 M3). The spec does not state the account or sign-in that the host needs. | local (on each consumer machine) | F-03, D-29, D-59, D-74; PD C.2.9, F.10; SP3 §1.1 |
| X23 | OpenCode (host) | Second supported host: its connector is an npm plugin package. | required (v1 builds this connector: F-03, PD H.2 M3). Hard block rests on spike S3. Chat capture rests on spike S4. | local (on each consumer machine) | F-03, D-29; PD C.2.9, F.10; SP3 §1.1; PD H.4 S3, S4 |
| X24 | Later hosts (Codex, Cursor, Grok Build) | Later connectors at enforcement level 1, shown as "soft enforced". | optional (not in v1). F-03 names Codex and Cursor. D-29, PD A.4 and SP3 §1.1 name Codex and Grok Build. | local | F-03, D-29; PD A.4, H.2; SP3 §1.1, §1.2 |
| X25 | Claude Code plugin marketplace `tamheed-agile-factory` | Delivers the plugin `taf` and its MCP server `taf` from the product repo, and from a private repo before going public. | required (for the Claude Code connector) | third party (it lives in the product repo, and D-55 names that repo as a GitHub repo) | D-55, D-239, D-240 (Q24, SP6 U7); PD C.2.9, F.10, D.3.6 |
| X26 | Superpowers (framework) | An adapter maps its specs to intake sources and its plans to Tasks. | optional (the product works beside it) | local | F-13, D-59, D-98; PD C.1, C.2.9; SP3 §1.1 |
| X27 | ECC (framework) | An adapter maps its test and review output to evidence, its saved sessions to handoffs and its learned skills to Lesson candidates. | optional (the product works beside it). Its GitHub-issue epic commands are not used in connected repos. | local | F-13, D-58, D-59; PD C.1, C.2.9; SP3 §1.1 |
| X28 | Original tamheed (plugin and store at package version 4.0.0) | Source of the migration: both run until each repo migrates. | optional (only for a repo that migrates) | local (in the consumer repo) | F-12, D-04, D-40, D-208, D-240 (SP5 U23, Q25); PD F.9, H.3 |
| X29 | Cloud LLM provider (Claude through an API key or a cloud provider) | Model calls of the agents. | optional (D-28 allows "all local, all Claude, or mixed"). The default level table holds Claude models at all three levels until the operator adds a local provider. The spec names Claude and no cloud provider. | third party | F-10, D-08, D-28, D-43, D-240 (SP2 U16), D-242; PD B.7, C.2.6, E.5.1 |
| X30 | Local model provider | Runs local models: at 100% of a budget only local models run, and the local-only switch routes repo content to them. | optional. The spec names no local provider. | local | F-10, D-08, D-28, D-43, D-158; PD E.5.1 |
| X31 | LLM provider keys | Credentials of the model router. | required (for a cloud provider) | local (held in the OS keychain or in Docker secrets; the provider issues them) | D-28; PD G.2, C.3; SP2 §3.2 |
| X32 | Git forge for the code repos (GitHub) | Holds the consumer code repos: agents push branches and open pull requests there, and the server fetches its mirrors from the git remotes. | required | third party (D-17 says: "Code stays on GitHub". Most spec text says "the forge".) | D-17, D-56, D-103, D-105; PD C.2.4, C.4, C.6; PM §6.7 |
| X33 | Forge API (pull request state and git events) | The server reads pull request state with a read-only token per repo, and a forge API error fails closed. | required | third party | PM §6.7 [call C71]; PD G.2; SP1 §3.2, §5 |
| X34 | Forge read token (read-only, per repo) | Credential for the forge API. | required | local (held on the server; the forge issues it) | PD G.2 [call C71]; PM §6.7 |
| X35 | Deploy key (read-only) | The mirror reads one private repo with it. | required (private repos) | local (held on the server; registered at the forge) | D-56; PD C.2.4, G.2 |
| X36 | Private snapshot repo | Receives the JSONL snapshots, with one branch per project and one manifest branch, at least hourly and after each write batch. | required (the 1-hour loss limit of D-182 rests on these pushes) | third party (D-155 says: "one private GitHub repo". PM §9.2 says: "one private remote repo".) | D-03, D-38, D-127, D-155, D-182, D-184, D-237 (U15); PD C.2.3, G.6; PM §9.2 |
| X37 | Snapshot repo credential (read and push) | The server pushes the snapshots with it, and the second fleet machine fetches them at a restore. | required | local (held on the home server and on the second fleet machine) | PD G.2 (D-240, SP6 U6) |
| X38 | Issues and the issue form of the product's public code repo | Every operator files feedback there, after web approval of the exact text. | required (the feedback channel is an operator rule, D-67). D-67 says: "GitHub, for example". D-69 names the product's code repo. | third party | D-67, D-68, D-69; PD C.2.12, C.8, F.9; PM §10 |
| X39 | Operator forge token (issues scope, per machine) | The SP5 filing component files the issues and polls the signals with it. | required (for feedback filing) | local (held per machine; the forge issues it) | D-68, D-240 (Q30), D-241 (R7); PD G.2 |
| X40 | Issue labels on the forge | Maintainer-only signals: labels for received, accepted and declined. | required (feedback status). Spike S5 checks label retention through the API. Its fallback matches the form fields only. | third party | D-67, D-240 (SP5 U17); PD F.9; PD H.4 S5 |
| X41 | Published releases on the forge | A published release that names the issue gives the Released signal. | required (feedback status Released) | third party | D-240 (SP5 U17); PD F.9, C.8; PM §4.23 |
| X42 | Private vulnerability reporting of the product repo | Security reports go there by a manual handoff. | required (security reports). If it is not available, the item waits. There is no public fallback. | third party | D-69, D-192; PD F.9, G.3 |
| X43 | Forge support | Clears cached commits after a purge, when needed. | optional | third party | D-193; PD G.8; PM §9.2 |
| X44 | The product's public code repo | Holds the code, the issue form, the marketplace and the published releases. | required | third party (D-55 names a GitHub repo) | D-55, D-69, D-239; PD F.10 |
| X45 | GHCR (container registry) | Release channel for the images, and private GHCR before going public. | required (release channel, D-20) | third party | D-20, D-161, D-240 (SP6 U7); PD F.10, C.2.14 |
| X46 | Local registry | A channel for images and packages before going public. | optional (D-161 allows "local registry or private GHCR"). D-240 (SP6 U7) rules private GHCR and does not choose the local registry. | self-hosted (on the home server, as SP6 U7 option (b) words it) | D-161; SP6 U7 |
| X47 | Homebrew tap | Install channel for macOS, and a private tap repo before going public. | required (release channel, F-14) | not stated (the spec does not say where the tap repo lives) | F-14, D-20, D-154, D-161, D-240 (SP6 U7); PD F.10 |
| X48 | Chocolatey package and feed | Install channel for Windows, and a private Chocolatey feed before going public. | required (release channel, F-14) | not stated | F-14, D-20, D-161, D-240 (SP6 U7); PD F.10 |
| X49 | npm package and npm scope | Carries the OpenCode connector as an npm plugin package with an exact version, in a private npm scope before going public. | required (for the OpenCode connector) | not stated (the spec names no registry host) | D-239, D-240 (SP6 U7); PD F.10, C.2.9 |
| X50 | Linux install script | Installs the Linux path: the images and the CLI. | required (Linux path, F-14). Native Linux packages come later (D-20). | not stated (the spec does not say where the script is served) | F-14, D-20, D-240 (SP6 U9); PD F.10 |
| X51 | PyPI | No use as a channel is stated: D-239 says only that the package name is free on PyPI. | not stated | not stated | D-239 |
| X52 | Registry push credential | Pipeline credential of the publish stage. | required (publish stage) | local (a Docker secret on the home server) | PD C.2.14; SP6 §6.1; D-240 (SP6 U13) |
| X53 | Signing key (one offline ed25519 key) | Signs the checksum list of each release, which the CLI checks with the public key at install, `up` and `upgrade`. | required | local. PD F.10 calls the key "offline". PD C.2.14 lists "the signing key" among the Docker secrets on the home server. | D-218, D-240 (SP6 U8, U13); PD F.10, C.2.14, G.3 |
| X54 | ntfy server (first instance) | Sends the approval notices and the sign-in lock notice to the operator's phone. | required (a service of the Compose stack, not marked optional). The spec does not state it for standalone mode. | self-hosted (in the Docker stack, reached over the tailnet) | D-131, D-162; PD C.2.7, C.3, G.2.1; SP6 §1.1 |
| X55 | Upstream ntfy poll server | Gives instant delivery on iOS: it receives a message id and a hashed topic URL, and the phone then fetches the content over the tailnet. | required (iOS instant delivery). PD C.2.7 says: "On iOS, instant delivery needs the upstream ntfy poll server." | third party (the spec says "upstream" and names no operator) | PD C.2.7, C.3, C.4 [D-162] [call]; SP2 §6.1 |
| X56 | Phone push service behind the poll server | The spec names no push service and no relay beyond the upstream ntfy poll server. | not stated | not stated | PD C.2.7 |
| X57 | Second ntfy instance | Sends the home-server-loss notice, on a path that does not use the home server. | required (the loss notice, D-240) | self-hosted (on the second fleet machine) | D-218, D-240 (Q2), D-241 (R4); PD C.2.11, C.3, G.5, G.6.1 |
| X58 | Operator's phone with an ntfy subscription | Receives the notices from both ntfy instances and opens the approval inbox over the tailnet. | required (phone approvals and away mode, D-131). The spec names no phone app. One test says: "A locked iPhone off Wi-Fi receives the notice." | local (the operator's own device) | D-131, D-162; PD C.2.7, C.2.11, G.2, G.4 |
| X59 | Tailnet (private network) | Carries each connection to the server from other machines, the phone and the second fleet machine. | required (for each machine other than the home server, and for the phone). The server listens on localhost and the tailnet interface only. The spec names no tailnet product and no coordination service. | not stated | D-05, D-15, D-131, D-160, D-162, D-191; PD C.3, G.3, H.3.3 |
| X60 | Stable tailnet name of the control plane | The control plane uses it: a passkey binds to that name, and a restore on the second fleet machine takes the same name. | required (PD G.2.1; the row is a [call]) | not stated (the spec does not say what gives the name) | PD G.2.1, G.6.1 step 6 |
| X61 | TLS certificates and HTTPS | The spec names no TLS, no HTTPS and no certificate. | not stated. PD G.2.1 says that the session cookie is "Secure". | not stated | PD G.2.1 |
| X62 | LAN | No use: the server has no LAN listener. | not used (D-160: "No LAN listener."). D-15 says: "the private tailnet/LAN interface". | local | D-15, D-160; PD C.3 |
| X63 | OpenTelemetry export, the `otel-collector` container and an external telemetry stack | Exports traces, metrics and logs with ids and measures only. | optional | not stated (the spec names no stack product). The export target is on localhost or the tailnet (D-240). | D-18, D-192, D-240 (SP4 U8); PD C.2.11, C.3, G.5; SP4 §1.1 |
| X64 | Passkey | First-choice sign-in factor of the operator. | optional (one of two factor choices in PD G.2.1; each mechanism there is a [call]) | local (the operator's own device; the spec names no authenticator) | D-192; PD G.2.1 |
| X65 | TOTP second factor | Used with a password of at least 15 characters. | optional (the other factor choice in PD G.2.1) | local (the spec names no authenticator app) | D-192; PD G.2.1 |
| X66 | Argon2id | Hashes the passwords. | required (when a password is used) | local (a library) | PD G.2.1 |
| X67 | Keycloak | Authentication and authorization, by D-242. | required (by D-242, constraint 4: "Keycloak does authentication and authorization."). The row states no consequence. No design section describes Keycloak. PD G.2.1 describes a sign-in that SP1 owns. | not stated | D-242; PD G.2.1 |
| X68 | Home server (the always-on Mac Studio M2) | Home of every project: it runs the stack, the sandbox and the pipeline. | required | local | D-05, D-13; PD C.1, C.3 |
| X69 | Second fleet machine (the MacBook Pro M1) | Receives the nightly copies, the hourly catalog copy and the off-home records, is the restore target, and runs the heartbeat watch and the weekly readiness check. | required (D-155, D-182, D-191, D-234). With no second machine and a used-up id range, the server refuses new items (D-236). D-242 says that the product never depends on a user who has more than one machine. | local (the operator's own machine) | D-127, D-155, D-182, D-191, D-234, D-236, D-237 (U1, U2, U14), D-242; PD C.2.13, G.6, G.6.1; PM §9.2 |
| X70 | Fleet machine of another platform (the Windows PC) with a trusted runner | Runs the trusted tests that need another platform, under a dedicated low-privilege account on Windows. | optional (only for a repo whose tests need that platform) | local (the operator's own machine) | D-151, D-168, D-177; PD C.2.8, F.5 |
| X71 | Consumer machines | Run the hosts and the connectors, each machine with its own tokens. | required | local | D-05, D-48, D-59; PD C.4; SP3 §1.1 |
| X72 | Web browser | Shows the control plane on a computer and on the phone, and keeps the language choice. | required | local | F-09, D-131; PD C.2.10; SP4 §3.1, U21 |
| X73 | Test report formats and frameworks of consumer repos | A result adapter turns framework reports into the result manifest: JUnit XML comes first, for pytest, Jest with a JUnit reporter, Maven Surefire and Go through a converter. | required (a repo with no declared adapter cannot close work items). Other adapters "follow on demand". | local (the tests run in the sandbox) | D-192 (B1), D-203; PD F.5.1 |
| X74 | Test tools of the product's own suite | Layers: unit, property, integration, isolation, per-host contract, real-host end-to-end, UI end-to-end, load and security. | required (the layers, D-32). The spec names no test tool. The coverage tool, the spend meter and the lint mutation set are internal items (SP6 U30). | local (the Docker pipeline) | D-24, D-32, D-159; PD G.4; SP6 U30 |
| X75 | STE lint | English docs pass it. | required (a PD G.4 rule). The spec names no lint tool. D-19 names the STE100 skill. | not stated | D-19; PD G.4 |
| X76 | Real-host test login | Pipeline credential of the real-host end-to-end runs. | required (real-host stage). The spec does not say what it signs in to. | local (a Docker secret on the home server) | D-32, D-157, D-240 (SP6 U13); PD C.2.14; SP6 §6.1 |
| X77 | Deployment targets of consumer projects | The server reads the running digest on the target for an "observed" deploy receipt. | optional (with no read on the target, the receipt reads "operator-attested") | not stated (the flow register calls it "external") | D-175, D-192 (M23), D-218; PD C.2.8; PM §6.5.1; flow register FL-51 |
| X78 | Review tools of the design process (Codex, OpenCode) | Design reviews and a prune pass by Codex and OpenCode, and blind reads by Codex, in the design process only. | not stated (design process only) | not stated | D-171, D-178, D-192, D-214, D-231, D-240, D-241 |
| X79 | Identities that the server issues (not outside components) | Tokens and credentials that SP1 issues from one inventory: MCP, approval, local tool, runner, peer, second-machine, worker, import, CI results, ntfy and SP5 observation. | required | local | PD G.2; D-240 (Q7, Q8) |

## Counts and filters

- Rows in table 1: 79.
- Rows that start with `required` and `third party`: 11. They are X25, X32, X33, X36, X38, X40, X41, X42, X44, X45, X55.
- Rows that start with `required` and whose host is `not stated`: 10. They are X4, X7, X47, X48, X49, X50, X59, X60, X67, X75.
- Rows whose host is `not stated`: 19.
- The two filters are mechanical. They read the first word of columns 4 and 5.

## Sources that disagree

Kinds: `conflict` means that two texts in force differ. `later ruling` means that a later row or cell changed the value, and an older text still shows the old one. `wording` means two wordings of one thing. `unclear` means that the spec does not say how the two statements fit. `D-242` means that the new constraint row differs from earlier text.

| Rows | Kind | Statement 1 | Statement 2 |
|---|---|---|---|
| X24 | conflict | F-03 names "Codex and Cursor" as later hosts | D-29, PD A.4 and SP3 §1.1 name Codex and Grok Build |
| X45, X46 | later ruling | D-161 allows "local registry or private GHCR" before going public | D-240 (SP6 U7) rules private GHCR, a private tap repo, a private Chocolatey feed, a private npm scope and a private marketplace repo |
| X53 | unclear | PD F.10 and PD C.2.14 say: "One offline ed25519 key signs the list." | PD C.2.14 lists "the signing key" among the pipeline credentials that are Docker secrets on the home server |
| X31, X52, X53, X76 | conflict | PD C.2.14 lists four pipeline credentials: the signing key, the registry push, the real-host test login and the provider key | SP6 §6.1 lists three: the signing key, the registry push and the real-host test login |
| X62 | later ruling | D-15 says "localhost and the private tailnet/LAN interface" | D-160 says "Localhost and the tailnet interface only. No LAN listener." |
| X32, X36 | wording | D-17 and D-155 name GitHub | PM §6.7, PM §9.2 and most of the product design say "the forge" and "one private remote repo" |
| X29, X76 | unclear | D-28 says of Claude: "A subscription-login mode was offered and not chosen" | PD C.2.14 lists "the real-host test login" as a pipeline credential. The spec does not say what it signs in to |
| X64, X65, X67 | D-242 | PD G.2.1 describes the operator sign-in: a passkey, or a password plus TOTP, owned by SP1 (D-237 U5) | D-242 says: "Keycloak does authentication and authorization." |
| X69 | D-242 | D-155, D-182, D-191, D-234 and D-236 give the second fleet machine the copies, the off-home records and the restore | D-242 says that the product "never depends on a user who has more than one machine" |

## Named in the spec and not used

| Thing | What the spec says | Source |
|---|---|---|
| Azure DevOps account or sync | "A model only." "No ADO account or sync." | D-21; PD D.4 (N2) |
| GitHub CI | "No GitHub CI." PD B.6 says of GitHub Actions: "Banned by the first brief". | F-15; PD B.6, D.4 (N3) |
| PostgreSQL, Dolt, a graph database | Not chosen as the store | D-25; PD B.3, D.4 (N7) |
| Redis | Named only as a need of the LangGraph Agent Server, which the spec rejects | PD B.1 |
| Mastra, LangGraph, ADK Go | Researched and not chosen | D-27; PD B.1, D.4 (N22) |
| Claude subscription login | "Offered and not chosen" | D-28; PD B.7, D.4 (N9) |
| OAuth 2.1 | Not chosen for tokens | PD B.4 |
| Forge write token | "No forge write token" | D-56, D-189, D-209 |
| Provider usage API | An option for a lost paid call that the ruling did not choose | SP2 U10; D-240 |
| Key-pair image signer in the registry | An option for signing that the ruling did not choose | SP6 U8; D-240 |

## Standards and formats that the spec cites

- A2A 1.0 (D-37) and two MCP revisions (D-87).
- JUnit XML as the first result adapter (PD F.5.1).
- OpenTelemetry, with the GenAI semantic conventions (D-18; PD G.5).
- SLSA terms for the builder provenance of a candidate (PD E.2.9).
- WCAG 2.2 AA as the accessibility target (D-240, SP4 U16).
- Semver for releases (D-52; PD F.11) and git flow (F-16, D-78).
- Canonical JSON in JSONL files for the export (D-38; PD F.7).
- Controlled English through the STE100 skill (D-19).
- The Apache-2.0 licence (D-239).
- The Azure DevOps Agile process, as a model only (F-04, D-21).
