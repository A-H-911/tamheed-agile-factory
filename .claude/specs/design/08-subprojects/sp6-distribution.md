# SP6 distribution: design

Status: DRAFT for the operator, revision 6 (revision 2 applies D-245 and D-246, revision 3 applies D-248, revision 4 applies D-250 [D-250], revision 5 applies D-252 [D-252], revision 6 applies D-253 [D-253]). Step 3 of PD H.6.
Template: `00-template.md`. Flows: `00-flow-register.md`. Coverage lists: `00-completeness.md`. Contracts with SP1: `sp1-server-core.md` as ruled by D-237.
This design cites rules. It restates none. `[new Un]` marks a sentence that no source supports. Section 8 holds row Un. `(D-240, Un)`, `(D-240, Qn)` and `(D-241, Rn)` cite the ruling that settles a sentence. `(D-245, Xn)` cites row Xn of the second ruling batch (`../11-constraints/batch.md`, section "Rulings"). That batch rules the consequences of D-242, the four product-wide constraints. `(D-246)` cites the feedback server rulings (the N6 lines of that batch). `(D-248, Xn)` cites row Xn of the third ruling batch (`../11-constraints/batch3.md`, section "Rulings"). Its row ids C1 to C13 are never the conflict rows C1 to C7 of this design. `(D-249, Hn)` cites row Hn of the gap rulings in `../11-constraints/apply-gaps-3.md`. `(D-250, Xn)` cites row Xn of the fourth ruling batch (`../11-constraints/batch4.md`, Parts A to D and section "Rulings"). Its row ids B4-n, SP7 Un, Hn and Nn are never rows of this design [D-250]. `(D-252, Xn)` and `(D-252, Pn)` cite row Xn or Pn of the fifth ruling batch, the consumer agent (`../12-consumer/batch5.md`, Parts A and B and section "Rulings"). Its ids X1 to X8 and P1 to P18 are never rows of this design. Section 8.3 lists what D-252 leaves open for this design [D-252]. `(D-252, L1)` and `(D-252, L2)` cite the gap rulings L1 and L2 of D-252 (`../12-consumer/apply-gaps-5.md`, section "Rulings"), never D-245 (L1). Points marked "Resolved by the D-252 apply (Mn)" follow the Mechanical table of that file [D-252]. `(D-253, Fn)` cites row Fn of the spike-plan batch (`../13-spikes/batch6.md`, section "Rulings"). Its ids F1 to F7 are never rows of this design, nor D-248 rows [D-253]. "D-237 Un" names a row of the SP1 design that the D-237 ruling settled. Those ids never refer to rows of this design.
SP6 is sub-project 6 of D-99. The decision log wins over this design (PD 00). Machines appear by role only: the home server, the second fleet machine, a fleet machine of another platform. Normative text uses roles. The operator's machines are named only as the pilot setup (D-245, M9). The second fleet machine is the standby machine of the optional standby add-on. One machine is the complete default (D-245, S1).

## 1. Scope

### 1.1 What SP6 builds

| Part | What SP6 does | Where the rule lives | Decisions |
|---|---|---|---|
| Server image | One image with the server, the agent worker and the UI files. Pinned dependencies in the image build. UI and API versions match because the UI ships in the image | PD F.10, C.3, F.8 rules, D.3.5 (P-05) | D-20, D-13, D-33, D-167 |
| Compose stack | The C.3 services: `server`, `agent-worker`, `test-docker`, `sandbox-launcher`, `ntfy`, optional `otel-collector`. Only the server's own subfolder of the data folder mounts on `server` (D-250, B4-20) [D-250]. Secrets come from Docker secrets. A Keycloak container and a PostgreSQL container are in the stack. v1 also accepts an existing Keycloak. The backup holds the Keycloak database and configuration (D-245, K4). Docker runs every server part: there is no install mode with no Docker (D-245, S3). Each stateful service keeps its data in its own subfolder of the data folder chosen in setup, mounted only on that service. Backups never copy a live database folder: each PostgreSQL is dumped (pg_dump), and Keycloak's configuration is exported. Each service has a Compose health check with its native check (pg_isready, Keycloak's health endpoint). SP1 reads the health of the services it already calls. The launcher reports the health of what it runs. SP1 gets no new path into an isolated part (D-250, B4-20) [D-250] | PD C.3, C.5, G.2 | D-13, D-154, D-162, D-167, D-168, D-192, D-245 |
| Second Docker daemon in the stack | Rootless, in a non-privileged container, never privileged. The VM fallback applies only on the D-227 condition | PD C.2.8, C.3, S9 | D-168, D-177, D-192, D-227 |
| Sandbox launcher image | The image only. SP1 runs the jobs and the trusted candidate build in it (D-237 U20). This image is SP6's part of D-180 (D-237 U18) | PD F.10, H.6 row 2, `sp1-server-core.md` §8.1 (D-237 U18, U20) | D-134, D-168, D-177, D-180, D-237 |
| Standalone mode | Removed by D-245 (S3). The install mode with no Docker is dropped. The first ruling made this depend on the free runtimes passing their spike; the operator then cancelled the standalone mode outright ("Docker for all"), and D-253 (F3) states that a failed runtime never brings it back [D-253]. No fallback may bring back an install mode with no Docker. The fallback for the test sandbox is the one that D-227 already rules: its own small Linux VM, used only if spike S9 fails. Spike S10 stays for the CLI (D-245, S3). Revision 1 text: `tamheed-agile-factory up --standalone` runs the server on a bundled Python | PD C.3, B.5, S10 | D-13, D-33, D-154, D-245 |
| `tamheed-agile-factory` CLI | `up`, `upgrade`, `backup`, `connect`, `restore prepare`, `connect --reauth`. `up --standalone` is removed (D-245, S3). It gives the local sign-in reset. The single-use code from `up` is the only setup code: valid 15 minutes, localhost only, closed after use (D-248, C6). `up` starts a setup wizard in the browser on localhost. A single-use code from `up` creates the first administrator, and setup closes after use (D-245, U2). After a restore, the first access needs the local reset with OS access (D-245, K5). The CLI serves the setup wizard and the local repair screen as a small local page on the machine, so they work while SP1 is down. SP4 builds the screens, SP6 the CLI side (D-249, H9). Setup configures TLS for the chosen private address. With Tailscale it fetches the certificate itself. With the user's own name the user supplies the certificate files. SP6 owns it (D-249, H11). The trusted CLI, the product CLI (D-252 apply, M4), checks the separate signed connector package against the signed list of the installed release, from signed data kept outside the package (the pilot bundle when offline). It checks at install, upgrade and `connect`, and at each session start when the start hook runs it. The connector's own report is only a second check (D-252, P9) [D-252]. The connector command has `unlink` (one repo) and `uninstall` (the machine), each approved in the web UI. They first drain the journal or record the operator's discard. They remove only the entries the connector manages, and keep user settings and committed history. Uninstall also disables the plugin and revokes the machine's Keycloak clients. A machine that cannot reach the web UI can still uninstall after a local confirmation: it wipes its credentials, and the revocation and the purge confirmation wait for the next contact or are done from the web UI (D-252, P7) [D-252]. The connector command is this CLI: the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240, Q22; D-252 apply, M4; 8.3 item 1) [D-252] | PD F.10, G.2.1, G.6.1 steps 3 and 6 | D-154, D-234, D-239, D-249, D-252 |
| Release channels | GHCR images, a Homebrew tap, a Chocolatey package, a Linux install script. Private until one full release cycle of self-use. Before the first public release, the only private channel is private container images on GHCR. There is no private npm scope (D-245, N2). The tap and the Chocolatey package stay. The maintainer builds and signs one bundle once. It reaches each pilot machine by file copy, and each machine checks its digest and signature. Public channels start at the first public release (D-248, G1). Fallback if GHCR private images stop being free (D-245, N2): the one signed bundle that the maintainer builds once and copies to each pilot machine (D-249, H2). All three package channels at M6, as F-14 (D-245, S11). Revision 1 text, changed by D-245 (N2): private GHCR, a private tap repo, a private Chocolatey feed, a private npm scope and the marketplace in a private repo (D-240, U7). | PD F.10, C.2.14, H.2 | F-14, D-20, D-161, D-245 |
| Connector packages | Publishes the SP3 connectors: the Claude Code plugin marketplace in the product repo and the OpenCode npm package with an exact version. The plugin is `taf` and the marketplace is `tamheed-agile-factory` (D-240, Q24). During the pilot the marketplace is a local folder or a private git repo, tested first (D-248, G26). Floating auto-update is off. Versions are pinned. The operator approves one upgrade: the signed package digest and the protected-file edits in each affected repo, in the web UI or at the upgrade command. On a failure the connector restores the last compatible signed version and reports it (D-252, P6) [D-252]. The protected-file edits include the per-host rules file (D-252, L2). The upgrade command, the connector command and the trusted CLI are one program: the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240, Q22) [D-252] | PD F.10, C.2.9, D.3.6 (CA-23) | F-03, D-248, D-252 |
| Runner package | The trusted runner for other platforms. The Windows identity split of D-177. The runner is a CLI role (D-240, U9) | PD F.10, C.2.8 | D-151, D-168, D-177 |
| Second-machine package | The standby add-on package. A standby machine is an optional add-on. The standby add-on is designed in v1. It does not gate the one-machine M1 (D-245, S1, S2). Packages the second-machine process that SP1 owns (D-237 U1). SP4 shows its state. The package is the same CLI and server image, installed with a second-machine role (D-240, U4). SP6 also packages the second ntfy instance on the second fleet machine (D-240, Q2). The standby package leaves the M1 delivery list and ships with the standby add-on (D-248, C3) | `sp1-server-core.md` §8.1 (D-237 U1), PD C.2.13 | D-127, D-155, D-203, D-237, D-248 |
| Separate import tool package | SP6 packages the separate import tool beside the CLI (D-248, G9) | `sp5-migration-feedback.md` | D-245, D-248 |
| Release integrity | A checksum for every F.10 artifact and a signed checksum list. The signing key is a file that the operator connects only to publish a release (D-245, X3). The trusted CLI checks the resolved connector package against the signed list of the installed release, from signed data kept outside the package (the pilot bundle when offline) (D-252, P9) [D-252]. On OpenCode, which has no start hook, the session-start check runs in the P10 initialization of each session, which calls the trusted CLI for every session, read-only ones included (D-252, P9, P10) [D-252] | PD F.10, G.3 (T-16) | D-218, D-245, D-252 |
| Docker pipeline | The F.10 stages and the G.4 layers. Triggered by git hooks or by hand. The same pipeline on the home server and any dev machine. No GitHub CI. Gate mechanisms [new U30] | PD F.10, C.2.14, G.4, B.6, D.3.5 (Q-12) | F-15, D-17, D-24, D-32, D-74, D-157, D-159, D-171, D-192 |
| Release management of Tamheed Agile Factory itself | Git flow, release iterations, the version rule and the release notes of PM §6.5 applied to the product repo. One semver for server, connectors and images. The bullets below this table hold the trusted runs (D-241, U14) and the build of the release artifacts (D-240, Q11) | PD C.2.14, PM §6.5, §6.4.3, F.11 | F-16, D-78, D-52, D-81, D-164, D-175, D-239 |
| Upgrade and backward compatibility | The CLI side of upgrade. Upgrade rehearsals on copies in the pipeline. Fix forward | PD F.11, G.7, D.3.5 (Q-21, P-03) | F-17, D-130, D-121 |
| Restore drills in the pipeline | Drills on copies, and the CLI commands of the G.6.1 runbook. The drill harness [new U28]. M3 repeats the one-machine restore drill with real connectors. The two-machine drill is the standby add-on's exit test (D-248, C2) | PD G.6, G.6.1, H.6 row 2 | D-182, D-184, D-191, D-234, D-236 |
| Docs per release | Docs, diagrams and user guides ship with each release in English and Arabic. English passes the STE lint. The docs ship in the one signed release bundle (D-240, Q23). Build format [new U32]. The guide states the limit of the package check: plugin code that the host loaded before the check has already run (D-252, P9) [D-252] | PD G.10, G.4, D.3.5 (P-32) | F-07, D-19 |
| v1 publication | v1 publishes the tested set of model routes, dashboards and result adapters that the two anchors use | PD H.2 v1 acceptance | D-206 |

- Capability rows (PD D.2): CA-21 (upgrades, with SP1), CA-25 (the pipeline). Tests also live in every sub-project.
- Exit test: PD H.2 M6, "install on macOS, Windows and Linux from the release channels".
- D-121 applies to every part. This design uses R8 (fail closed and say so), R13 (risky operations on a copy) and R15 (idempotent outbound writes).
- Some SP6 parts must exist before M6. Milestone M1 needs "home sandbox runs" (PD H.2), so it needs the launcher image and the second daemon. The Docker test stage exists from M1 (PD H.1 call). Gate C at M1 runs G.6.1, whose steps 3 and 6 name CLI commands. The M1 slice holds the server image, the Compose stack with the second daemon, the launcher image, `up`, the setup code (D-248, C6), `restore prepare`, `connect --reauth`, the second-machine package and the Docker test stage. Changed by D-248 (C3): the standby package leaves the M1 delivery list and ships with the standby add-on. M6 adds brew, choco, the Linux script, the runner package, publish and signing (D-240, U3). The standby add-on does not gate the one-machine M1 (D-245, S2). Gate C is a same-machine restore into isolated staging, with the original fenced (D-245, M5).
- The one-machine free-path exit test (D-245, S12) runs at M3, owned by SP6, with every sub-project contributing (D-248, G14).
- The Docker-dependent stages and the combined end-to-end run of the product's own repo execute on a runner VM as trusted runs (D-241, U14). The runner VM is a new runner role: each such job runs in a disposable Linux VM with its own private Docker daemon. The job never gets the server's or the sandbox's daemon. This amends D-177 for this one role. A new spike in the step-4 plan proves it and decides where the VM runs: the home server first, else a fleet runner machine. The spike reports to the operator (D-241, R16).
- Fallback if that spike fails: for the product's own repo only, the combined trusted run is the set of layers that run in the sandbox with no Docker. Docker stages stay marked pipeline evidence, and the release notes say so. D-173 and D-176 stay as they are (D-241, R17).
- The release channels are the environments of the product's own project. Production is the home server that runs the release (D-247, R20). The CLI on the home server reads the running digest as SP1's probe (D-240, Q12, D-241, R10).
- A probe for a daemonless builder under the sandbox limits joins the step-4 spike plan. If it passes, the launcher builds the release images as a trusted build. If it fails, the pipeline builds the images and the manifest marks the build "operator-attested". Pipeline-only results carry a mark and never pass a trusted-run gate (D-240, Q11).

### 1.2 What SP6 does not build

| Part | Owner | Flow |
|---|---|---|
| Restore mechanics, epoch, manifest selection, activation | SP1 (PM §9.2, PD G.6) | FL-40 |
| Runner protocol and its server side | SP1 (F.5) | FL-15, FL-16 |
| Trusted candidate build and the deployed-digest read | SP1 (D-237 U20) | FL-50, FL-51 |
| Second-machine process logic: receiver, copies, heartbeat watch | SP1 (D-237 U1) | FL-36 to FL-38 |
| Sessions and token checks on the server | SP1 (D-237 U5). Keycloak holds sign-in (D-245, K2) | FL-47, FL-48 |
| Connector code and the per-host contract tests | SP3 (F.1, PD G.4) | FL-11, FL-13 |
| The `connect` behaviour and onboarding | SP3 (F.1). SP3 builds `connect --reauth` too. SP6 ships it in the CLI (D-240, Q22) | FL-28, FL-41 |
| Agent worker code | SP2 (F.1) | FL-09 |
| Second-machine state on screen, health views | SP4 (D-237 U1) | FL-20 |

## 2. Dependencies

### 2.1 Sub-projects

| Sub-project | SP6 needs | SP6 gives | Flows |
|---|---|---|---|
| SP1 | The server program, the restore entry point for `restore prepare`, the server side of `connect --reauth`, the setup code and reset, the upgrade operation under AP-OPS. The runner protocol and its versions | Server image, Compose stack, launcher image, second-machine package, CLI commands, pipeline stages for SP1 tests | FL-15, FL-16, FL-36 to FL-40, FL-42, FL-43, FL-47, FL-50, FL-54, FL-55, FL-61, FL-62 |
| SP2 | The agent worker program and a liveness signal for supervision (D-240, Q13) | Worker container in the stack, restart on a stall (D-167) | FL-43 |
| SP3 | Connector builds, `connect`, per-host contract tests, host version floors (PD C.2.9). A version that fails the contract test is left out of the floor table (D-252, X3) [D-252] | Plugin marketplace and npm publication, contract-test stage per host version (D-74), the CLI that ships `connect` and `connect --reauth` (D-240, Q22) | FL-41, FL-43 |
| SP4 | UI files for the server image | Image packaging. The UI and API versions match (F.8 rules) | FL-43 |
| SP5 | Importer code for the CLI: the import command runs on the consumer machine (D-240, SP5 U1). Changed by D-245 (S8): the importer is a separate tool outside the product. SP6 packages the separate import tool beside the CLI (D-248, G9) | Migration-test stage (PD G.4). The package of the separate import tool (D-248, G9) | FL-43 |
| SP7 | The feedback server image belongs to SP7, which designs and builds the feedback server (D-246). When the operator hosts the feedback server on the same machine, two separate Keycloak servers stay for the pilot. If the machine cannot carry it, the feedback stack moves to another host, never to a weaker identity setup (D-248, F8). The feedback server image ships in the same signed bundle (D-249, H8). It is in the pilot bundle during the pilot, and in the release bundle from the first public release. A consumer installation does not start it (D-250, H8) [D-250] | A test that runs public sign-ins and a backup while a local hook and an approval run, and checks that ngrok reaches neither admin console (D-248, F8). SP7 owns that load test of two Keycloak servers on one machine, with SP6 (D-249, H13) | none |

- SP1 writes one runner client. SP6 packages it in the launcher image and the runner package (D-240, U2).
- The weekly readiness check (FL-39) runs on the second fleet machine, with the standby add-on (D-245, S1). SP1 owns it, as part of the second-machine process of D-237 U1. SP6 packages it (D-240, U5).

### 2.2 Spikes

| Spike | What it settles in SP6 | Gates |
|---|---|---|
| S9 Sandbox trust limit | The spike also runs on the free runtimes (D-245, S3 clarified). How the second daemon runs in the stack. The VM fallback, if needed, changes the stack (D-227). Windows runner identities [new U24] [new U27] | M1 |
| S10 Bundled Python for brew and choco | The bundled runtime in the packages [new U25]. Spike S10 stays for the CLI (D-245, S3). If S10 fails, the CLI installs with a host-native Python through the package manager, proved on clean macOS and Windows machines (D-248, G26) | M6 |
| S15 Free container runtimes | Docker Engine on Linux, and on macOS and Windows both Docker Desktop and one free program (Colima, Docker Engine in WSL2) (D-245, N1). If a runtime fails, another free Compose runtime on that system is tried. If none passes, that platform is not certified and returns to the operator. Never a paid Docker Desktop, never a mode with no Docker. S15 has no VM fallback: the D-227 sandbox VM needs the S9 result only (D-253, F3). The install mode with no Docker is dropped on condition that the free runtimes pass this spike (D-245, S3) | Before the LLD (D-245, L1) |
| S11 SQLite runtime probe | The SQLite version per runtime: the image and the bundled Python on macOS and Windows. The fallback pins an own SQLite build in both [new U26] | M1 |
| S6 Windows worktrees and line endings | The runner package on a Windows fleet machine, a fallback of S6 [new U27] | M0, M3 |
| S3, S4 Host fail-closed and chat capture | The first host version floors that each connector release publishes (PD C.2.9). The pipeline runs their contract tests (D-74) | M3 |

## 3. Data owned

### 3.1 Owned: SP6 defines, writes and versions

| Data | Holds | Source |
|---|---|---|
| Image definitions | Server image and launcher image builds with pinned versions | PD F.10, D.3.5 (P-05). Layout [new U20] |
| Compose file | The C.3 services, volumes, secrets and listener bindings | PD C.3. Layout [new U21]. Data subfolders per stateful service and native health checks. Only the server's own subfolder mounts on `server`, and each other stateful service's subfolder mounts only on that service (D-250, B4-20) [D-250] |
| Package definitions | Tap formula, Chocolatey package, Linux script, runner package | PD F.10. One CLI with the bundled Python on all three operating systems. The runner is a CLI role (D-240, U9). Scripts [new U29] |
| Pipeline definition | The F.10 stages and the G.4 layers, with triggers | PD F.10, G.4. Triggers and order [new U23] |
| Pipeline results | Test reports, coverage, drill records of pipeline drills. These are CI results, never verdicts | PD E.3.5, D-47, D-203 |
| Release artifacts | Images, packages, connector packages, docs, in the release channels | PD F.10, G.10 |
| Checksum list and signature | One checksum per artifact, one signature over the list | PD F.10, D-218. One offline ed25519 key signs the list. The CLI carries the public key (D-240, U8). The signing key is a file that the operator connects only to publish a release (D-245, X3) |
| Release publication bundle | Docs, host version floors (PD C.2.9), the v1 tested set (D-206) | One signed bundle in English and Arabic. SP3 owns the versioned host-floor table. SP4 owns the guides. SP6 owns the one manifest and the packaging (D-240, Q23). A host version that fails its contract test is left out of the floor table (D-252, X3) [D-252] |
| CLI machine config | The role of the machine and the installed version | D-240 (U4) |

### 3.2 Read only or held for others

| Data | Owner | What SP6 does with it |
|---|---|---|
| `data/` volume and its layout | SP1 (PD C.3) | Mounts it on `server` only. Never on `agent-worker` or `sandbox-launcher` (PD C.5) |
| Per-machine tokens and server address | SP3 `connect` (D-59) | The CLI hosts the command. The tokens go to the keychain or Docker secrets (PD G.2) |
| Candidate manifest | SP1 (PM §6.5) | The publish stage reads the artifact digests from it (D-175) |
| Snapshot repo, one branch per project | SP1 (D-184) | Only the pipeline on the home server reads real-store copies, in a throwaway volume deleted after the stage (D-240, U12) |
| Recovery records on the second fleet machine (standby add-on, D-245 S1) | SP1 (D-237 U1, U2) | The second-machine package holds the process that stores them |

## 4. Flows

| Flow | SP6 role | Note |
|---|---|---|
| FL-15, FL-16 | Packager of the producer | The launcher image and the runner package carry the runner client. SP1 writes the one client. SP6 packages it (D-240, U2) |
| FL-36, FL-37, FL-38 | Packager | Standby add-on (D-245, S1). SP1 owns the process (D-237 U1). The register reads SP1 (F.1, D-237) |
| FL-39 | Packager | Standby add-on (D-245, S1). SP1 owns the readiness check. SP6 packages it (D-240, U5) |
| FL-40 | Producer | `restore prepare` starts the SP1 restore on the second fleet machine (PD G.6.1 step 3). Gate C restores on the same machine into isolated staging, with the original fenced (D-245, M5). The second fleet machine holds only the credentials that the G.6.1 runbook needs (D-240, U6) |
| FL-41 | Shipper of the client | `connect --reauth` per consumer machine and runner (D-234). SP3 builds the client. SP6 ships it in the CLI (D-240, Q22) |
| FL-42 | Producer | `upgrade` on the CLI. The CLI gets and checks the artifacts. The server takes AP-OPS and makes the copy. The CLI swaps the containers (D-240, U10) |
| FL-43 | Owner | Distribution artifacts with signed checksums (D-218). Keycloak and PostgreSQL images in the stack (D-245, K4) |
| FL-71 | Producer | `up` starts the setup wizard in the browser on localhost (D-245, U2) |
| FL-47 | Producer | Setup code and local reset on the CLI (PD G.2.1). The single-use code from `up` is the only setup code (D-248, C6). Keycloak holds sign-in (D-245, K2). SP1 owns the application sessions (D-237 U5) |
| FL-50 | Packager | Launcher image. SP1 owns the trusted build (D-237 U20) |
| FL-51 | Producer for the product's own release | The CLI on the home server reads the running digest from the daemon and sends the receipt, as SP1's probe. This amends D-237 U20 for the product's own release (D-240, Q12). The CLI sends the receipt with a local-tool token, one receipt per deployment attempt id. It lists the running digest of every required service. The release reads "observed" only when all match the manifest (D-241, R10) |
| FL-54 | Shipper of versions | Artifacts carry the F.11 versions. Every F.10 artifact carries the one release semver (D-240, U9) |
| FL-55 | Packager of the producer | Queued runner records carry the epoch (PM §9.2, D-231, PD G.6). SP1 writes that client (D-240, U2) |
| FL-61 | Producer | CLI `backup` to the server (D-154). The CLI asks the server for an immediate snapshot push and consistent copy. SP1 owns the server operation and its durable status. SP6 owns the command (D-240, U10) |
| FL-62 | Producer | CLI `upgrade` to the server (FL-42). SP1 owns the server operation and its durable status. SP6 owns the command (D-240, U10) |
| FL-79 to FL-81 | Shipper of the CLI | Connector upgrade, `unlink` and `uninstall` run in the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240, Q22). Owner SP3 (D-252, P6, P7) [D-252] |

- The register holds the CLI `backup` verb toward the server as FL-61, and pipeline results toward the server as FL-63 (PD E.3.5). D-240 settles both (U10, U15). See Conflicts.

## 5. Failure behaviour per boundary

| Boundary | Failure | Rule |
|---|---|---|
| Install or upgrade: checksum or signature mismatch | The CLI checks the signed list at install, `up` and `upgrade`, and pins images by digest. The refusal follows D-121 R8 | D-218, D-240 (U8) |
| Registry or channel unreachable at upgrade | Nothing changes. The CLI refuses and says so | D-121 R8 |
| Connector package does not match the signed list, or the signed data is missing | The session is quarantined (P8) until a repair [D-252] | D-252 (P9) |
| Connector upgrade fails | The connector restores the last compatible signed version and reports it [D-252] | D-252 (P6) |
| Uninstall while the web UI cannot be reached | Uninstall after a local confirmation. The machine wipes its credentials. The revocation and the purge confirmation wait for the next contact or are done from the web UI [D-252] | D-252 (P7) |
| Upgrade | Runs on a copy, then swaps. Web approval only | D-121 R13, PD G.7 |
| Bad upgrade | Fix forward with a patch release. Roll back only on an unreadable store. Newer files go to quarantine | D-130, PD G.7 |
| Store file newer than the server image | Refused. An older image never opens it | F.11, PD G.7 |
| Upgrade from a version outside the window | Direct upgrade runs from any release of the current and the previous major. Older ones step through | D-240 (U11) |
| Interrupted upgrade or `backup` on the CLI | Both resume from an operation id | D-240 (U10) |
| `restore prepare` finds no complete, verified manifest | No staging copy | D-234, PM §9.2 |
| `restore prepare` misses a part | The restore report names it | PD G.6.1 step 3 |
| Restored server: old home server still answers | Activation refuses without confirmation and probe | D-237 U22 |
| Runner below the runner floor | Receives no jobs | F.11 |
| Runner sees a lower-epoch server | Refuses it | PM §9.2, PD G.6, [call C125] |
| Agent worker stall | The watchdog ends a worker whose heartbeat stops. Docker restart policy starts the container again. There is no standalone mode (D-245, S3). Engine, hooks, approvals and the web UI stay up | D-167, D-240 (Q13), D-241 (R5) |
| Second daemon cannot run rootless in a non-privileged container | VM fallback, else no trusted runs | D-227, PD H.4 S9 |
| Bundled Python fails S10 | The CLI installs with a host-native Python through the package manager, proved on clean macOS and Windows machines (D-248, G26). Spike S10 stays for the CLI (D-245, S3) | D-170, PD H.4 S10, D-248 (G26) |
| A free container runtime fails its spike | Another free Compose runtime on that system is tried. If none passes, that platform is not certified and returns to the operator. Never a paid Docker Desktop, never a mode with no Docker. No VM fallback for S15: the D-227 sandbox VM needs the S9 result only (D-253, F3) | D-245 (S3, N1), D-253 (F3) |
| Real-host end-to-end spend reaches $5 | The run stops and reports what it skipped. A skipped host check is missing evidence | D-157, D-171 |
| Host contract test fails for a host version | The pipeline fails loudly. Chat approval is off for that host | D-74 |
| Coverage below 80% on the server code | The pipeline fails | D-159 |
| A lint passes on a mutated copy | The lint is defective. The pipeline fails | PD G.4 rule |
| Known-bad ingestion fixture reads Pass | The pipeline fails | PD G.4, F.5.1, D-192 |
| Publish to one channel fails after another succeeded | Retry with the same request id and the same digests. Never rebuild | D-121 R15, D-175 |
| Second fleet machine missing after a failover (standby add-on) | "no second machine" daily | D-234, D-245 (S1) |
| Readiness check fails (standby add-on) | Health screen and brief | D-236, D-245 (S1) |
| Existing Keycloak without administrator rights on its own realm | The setup refuses and says why | D-245 (K4) |

## 6. Security boundary

### 6.1 Walls, tokens and identities

| Wall or token | SP6 enforces | Source |
|---|---|---|
| Listener | The stack publishes ports on localhost and the tailnet interface only. No LAN listener. Mechanism [new U22]. Changed by D-245 (M8): localhost by default. Remote access is a setting. Tailscale is the supported and recommended way, and a user's own private DNS name and certificate is the other way (D-245, M8). Changed by D-248 (C9): the product listens on localhost by default, and on the chosen private network address only when remote access is on | D-15, D-160, PD C.3, D-248 |
| Store and data walls | Only the server's own subfolder of the data folder mounts on `server`. Each other stateful service's subfolder mounts only on that service (D-250, B4-20) [D-250]. Agents and the launcher never mount the server's subfolder or any other service's subfolder [D-250] | PD G.1, C.5, D-168 |
| Sandbox | Second daemon apart from the server's. Launcher without the server's daemon socket or volumes | PD G.1 Mirrors row, D-168, D-177 |
| Agent worker | Separate supervised container with bounded queues | D-167, PD G.1 |
| Secrets | Docker secrets in Docker mode, the OS keychain in standalone mode. There is no standalone mode (D-245, S3). Never in an image layer or a package [new U20]. A secret can be set, replaced and revoked, and is never shown again (D-245, U4) | PD G.2, C.3 |
| Runner token | Held by the runner service identity, apart from the test process on Windows | PD G.2, D-151, D-177 |
| Second-machine token | Standby add-on (D-245, S1). One of the credentials that the G.6.1 runbook needs (D-240, U6). It is a Keycloak identity. SP1 checks it offline and keeps it in the one inventory. Fallback if the MCP sign-in spikes fail: machine clients use server-issued tokens (D-245, K1). Changed by D-248 (C7): only the failing host's MCP path falls back. On OpenCode, never a static token (D-253, F4) | `sp1-server-core.md` §8.1 (D-237 U2) |
| Credentials on the second fleet machine | Standby add-on (D-245, S1). Snapshot repo, deploy keys, forge read token for restore | D-191 assumes them ready. Only what the G.6.1 runbook needs: snapshot repo read and push, deploy keys, forge read token, second-machine token, provider keys (D-240, U6). D-246 removes the operator forge token: feedback goes to the feedback server |
| Pipeline credentials | Four pipeline credentials: signing key, registry push, real-host test login, provider key. Each has a UI entry and a rotation path (D-245, X6) | Registry push, real-host test login and provider key are Docker secrets on the home server. The signing key is not a Docker secret: it is a file that the operator connects only to publish a release (D-245, X3). Only the home server publishes (D-240, U13). Only the ruled publish path on the home server ever receives signing or publish credentials. The D-241 (R17) fallback stays (D-250, B4-22) [D-250] |
| Second ntfy tokens | Standby add-on (D-245, S1, M4). The second ntfy checks its own publisher and reader tokens locally. They are created at the second-machine install and listed in the inventory | D-240 (Q2), D-241 (R4) |
| CI result writes | The pipeline writes results only (PD E.3.5). A CI token for one project writes test results only (D-240, U15). It is a Keycloak identity. SP1 checks it offline and keeps it in the one inventory. Fallback if the MCP sign-in spikes fail: machine clients use server-issued tokens (D-245, K1). Changed by D-248 (C7): only the failing host's MCP path falls back. On OpenCode, never a static token (D-253, F4) | PD E.3.5 |
| Real-store copies | Copies used by rehearsals and drills. Only the home-server pipeline holds them. The copy is a holder in the Q3 list | D-240 (U12, Q3) |

### 6.2 G.3 threat rows (keys in `00-completeness.md`)

| Row | SP6 control | Source |
|---|---|---|
| T-05 | A contract test per supported host version in the pipeline. Failure fails loudly | D-74, PD G.4 |
| T-09 | The worker is a separate supervised container. The stack keeps `server` up | D-167 |
| T-16 | A signed checksum list per release. The CLI checks it at install, `up` and `upgrade` (D-240, U8). The trusted CLI checks the connector package from signed data outside it at install, upgrade, `connect` and each session start (D-252, P9) [D-252] | D-218, D-252 (P9) |
| T-19 | Rootless second daemon, non-privileged. Launcher with no server volumes or sockets. Windows identity split | D-152, D-168, D-177, D-192, S9 |
| T-22 | Localhost and tailnet bindings only. Tokens on every call. Changed by D-245 (M8): localhost by default, remote access a setting. Changed by D-248 (C9): the chosen private network address only when remote access is on. Changed by D-252 (P1): one unauthenticated call, the health read that gives a session the "sign-in service down" message (D-252 apply, M2) [D-252] | D-15, D-160, D-248, D-252 |
| T-25 | Pinned versions in the image build. SDK pin lint in the pipeline. Connector versions are pinned, with no floating auto-update (D-252, P6) [D-252] | PD G.3, D.3.5 (P-05), D-252 (P6) |

## 7. Acceptance tests

| Test | Expected outcome | Source |
|---|---|---|
| H5-02 Restore older than a purge and a revocation | As PD H.5 row H5-02. SP6 part: the pipeline runs it on copies with `restore prepare` | D-178, D-128, PD G.6 |
| H5-06 Release candidate walk-through | As H5-06. SP6 part: the launcher image runs the trusted build, and the published digests equal the manifest digests | D-175, D-176, D-218, D-237 |
| H5-10 Restore between two tags with AP-GO lost | As H5-10. SP6 part: the drill uses `restore prepare` | D-235, D-178 |
| H5-11 Home-server-loss drill | As H5-11, by the G.6.1 runbook with the CLI commands of steps 3 and 6. Gate C uses one scripted client per linked repo (D-236). The two-machine drill is the exit test of the standby add-on (D-245, M5). M3 repeats the one-machine restore drill with real connectors (D-248, C2) | D-182, D-191, D-234, D-236, D-248 |
| One-machine free-path exit test | Runs at M3, owned by SP6, with every sub-project contributing. A new one-machine install on the free path takes one story from claim to Closed | D-245 (S12), D-248 (G14) |
| Pilot bundle | Each pilot machine checks the digest and signature of the one signed bundle that reaches it by file copy | D-248 (G1) |
| Security key file | The signed bundle carries the pinned security key file of SP7 U10. A damaged key file on an installation is repaired from the signed bundle. A bad or revoked release key needs a new release [D-251] | D-250 (SP7 U10), D-251 (J4) |
| Marketplace | During the pilot the marketplace is a local folder or a private git repo, tested first | D-248 (G26) |
| H5-14 Restore after an issue in the lost window | As H5-14, run in the pipeline on copies | D-183 |
| M6 exit | As PD H.2 row M6: install on macOS, Windows and Linux from the release channels. All three package channels at M6, as F-14 (D-245, S11) | F-14, D-20 |
| S9, S10, S11 | Each passes its PD H.4 criteria, or the operator records its fallback (D-170) | PD H.4 |
| Tampered artifact [new U31] | The CLI refuses a changed image or package at install, `up` and `upgrade` (D-240, U8) | D-218 |
| Publish binds the candidate [new U31] | Each published artifact's digest equals its entry in the candidate manifest [D-250]. A rerun of publish adds nothing | D-175, D-121 R15, D-250 (B4-22) |
| Upgrade rehearsal [new U31] | An upgrade from each supported older version on store copies passes. The server refuses a newer store file | PD G.7, F.11, D-130 |
| Restore drill in the pipeline [new U31] | A drill on copies builds a staging copy from the newest valid manifest and reaches claims | PD G.6 |
| Listener [new U31] | No stack port answers on a LAN interface. Changed by D-248 (C9): the stack listens on localhost by default, and on the chosen private network address only when remote access is on | D-160, D-248 |
| Negative listener test per port | For each published port, including the attachment port (D-250, B4-8), no other interface and no IPv6 wildcard answers. SP7's public entry is tested apart [D-250] | D-250 (B4-21) |
| Publish credentials | Only the ruled publish path on the home server ever receives signing or publish credentials. A test shows that no other trigger reaches them [D-250] | D-250 (B4-22) |
| Stack isolation [new U31] | The launcher and the worker cannot read any service's subfolder of the data folder (D-250, B4-20) [D-250]. The launcher cannot reach the server's daemon | D-168, PD C.5 |
| Worker stall [new U31] | A hung worker restarts. The hook API and approvals answer during the stall | D-167 |
| Pipeline gates [new U31] | Below 80% coverage fails. Spend stops before $5 and lists skips. A mutated copy fails each lint | D-159, D-157, PD G.4 |
| Standalone mode [new U31] | Removed by D-245 (S3): there is no standalone mode | D-154, S10 |
| Free runtimes | The stack runs on Docker Engine on Linux, and on macOS and Windows on both Docker Desktop and one free program | D-245 (N1) |
| Keycloak in the backup | The backup holds the Keycloak database and configuration. The database comes from a pg_dump and the configuration from an export, never from a copy of a live database folder (D-250, B4-20) [D-250] | D-245 (K4), D-250 (B4-20) |
| `connect --reauth` [new U31] | A consumer machine and a runner get new tokens, and the server address stays | PD G.6.1 step 6, D-234 |
| Second-machine package [new U31] | Standby add-on (D-245, S1). The weekly readiness check builds a staging copy and runs one sandbox job | D-236 |
| Docs [new U31] | Each release ships docs in English and Arabic. English passes the STE lint | G.10, D-19 |
| Upgrade and backup retry | The tests retry on one operation id and refuse a bad staging copy | D-240 (U10) |
| Home-loss notice | Standby add-on (D-245, S1, M4). The test of the second ntfy instance runs with the whole home stack down | D-240 (Q2) |
| Frozen worker | Test: the worker is alive, its event loop is frozen, and the engine still serves. The watchdog ends the worker and the container starts again | D-240 (Q13), D-241 (R5) |

- Case specs for these tests are step 5 [new U31].

## 8. Unresolved decisions

### 8.1 Operator's

Ruled by D-240 (2026-12-04) and D-241 (2026-12-05). The Ruling column holds the accepted option of each row. The options and recommendations stay as the record of what was asked. A row id Qn, Bn or Rn names a row of `reviews/consolidated-batch.md`. An option letter after Qn is the letter of that batch row, not of the row in this table. "Changed by D-245 (row)" marks a row that the second ruling batch (2026-12-05) changes.

| Id | Item | Options | Recommendation | Ruling |
|---|---|---|---|---|
| U1 | Owner of `connect --reauth` (register F11). F.10 puts it in the SP6 CLI. F.1 gives `connect` to SP3 | (a) SP3 owns `connect` and `connect --reauth` behaviour. The SP6 CLI hosts the command and packages it. (b) SP6 owns `connect --reauth` | (a): F.1 gives `connect` to SP3, and one code path serves the first link and the re-issue | Q22 (a), D-240 |
| U2 | Author of the runner client program in the launcher image and the runner package | (a) SP1 writes one client. SP6 packages it in both. (b) SP6 writes the client against F.5 | (a): F.5 says the launcher speaks the same protocol as runners, so the protocol owner keeps the epoch and report rules (D-231) in one place | (a), D-240 |
| U3 | SP6 deliveries before M6 | (a) Milestone M1 slice: server image, Compose stack with the second daemon, launcher image, `up`, bootstrap code, `restore prepare`, `connect --reauth`, second-machine package, Docker test stage. M6 adds brew, choco, the Linux script, the runner package, publish and signing. (b) M1 runs from a source checkout with scripts. SP6 builds everything at M6 | (a): Gate C at M1 runs G.6.1, whose steps 3 and 6 name the CLI commands, and M1 needs home sandbox runs (PD H.2) | (a), D-240. Changed by D-245 (S2, M5): the standby add-on does not gate M1. Gate C is a same-machine restore. Changed by D-248 (C3): the standby package leaves the M1 delivery list and ships with the standby add-on |
| U4 | Form of the second-machine package | (a) The same CLI and server image, installed with a second-machine role. (b) A separate small package for the receiver and the watch | (a): after a failover the second machine is the home server (PM §9.2). The readiness check needs a staging copy and a sandbox job (D-236) | (a), D-240. Changed by D-245 (S1): the second-machine package is the standby add-on package |
| U5 | Owner of the weekly readiness check (FL-39) | (a) SP1, as part of the second-machine process of D-237 U1. SP6 packages it. (b) SP6, because it reuses `restore prepare` | (a): its result goes to SP1 health and the brief (D-236), and it runs the SP1 restore steps | (a), D-240. Changed by D-245 (S1): the readiness check belongs to the standby add-on |
| U6 | Credentials on the second fleet machine. D-191 assumes them ready. Secrets never travel in a backup (PD G.2) | (a) A copy of every home-server credential, stored at install. (b) Only what the G.6.1 runbook needs: snapshot repo read and push, deploy keys, forge read token, second-machine token, provider keys. Step 7 runs the Scrum Master and Planner. The operator adds the operator forge token after activation. (c) The operator enters all of them at restore step 3 | (b): no G.6.1 step uses the operator forge token, which stays issues-only on one machine (PD G.2) | (b), D-240. Inside the inventory of Q7. Changed by D-245 (S1): the standby add-on only. D-246 removes the operator forge token |
| U7 | Private channels before going public. D-161 allows a local registry or private GHCR. The Claude Code marketplace lives in the product repo (PD C.2.9) | (a) Private GHCR for images, a private tap repo, a private Chocolatey feed, a private npm scope, and the marketplace in a private repo. (b) A local registry on the home server for all | (a): a restore on the second machine must pull images while the home server is lost (PD G.6.1) | (a), D-240. Changed by D-245 (N2): private container images on GHCR only. The private npm scope goes. Changed by D-248 (G1, G26): one signed bundle reaches each pilot machine by file copy. The marketplace is a local folder or a private git repo |
| U8 | Signing method of the checksum list (F.10 call) and the point where the CLI or the operator checks the signature | (a) One offline ed25519 key signs the list. The CLI carries the public key and checks the list at install, `up` and `upgrade`, and pins images by digest. (b) As (a) with a key-pair image signer that also signs image digests in the registry. (c) The operator checks by hand | (a): F.10 asks for a signed list only, and an automatic check closes T-16 at the install point | (a), D-240. Changed by D-245 (X3): the signing key is a file that the operator connects only to publish |
| U9 | CLI and runner packaging and versions | (a) One CLI with the bundled Python on all three OSes (the Linux script installs it too). The runner is a CLI role, so its tokens use `connect --reauth` (D-234). Every F.10 artifact carries the one release semver. (b) Linux gets Docker mode only. The runner is a separate package with its own version | (a): G.6.1 needs the CLI on every machine role, D-234 re-issues runner tokens with the same command, and F.11 sets one semver per release | (a), D-240 |
| U10 | Split between CLI and server for `upgrade` and `backup` (D-154). The register has no `backup` flow | (a) `upgrade`: the CLI gets and checks the artifacts. The server takes AP-OPS and makes the copy. The CLI swaps the containers. The new server migrates at open. `backup`: the CLI asks the server for an immediate snapshot push and consistent copy. Both resume from an operation id. (b) A server-side updater with access to the Docker socket | (a): it keeps daemon access out of the networked server process (T-22), and D-218 resumes cross-file operations by operation id | (a), D-240. SP1 owns the operation and its status |
| U11 | Upgrade window for older versions (F-17) | (a) Direct upgrade from any release of the current and the previous major. Older ones step through. (b) Direct upgrade from any release ever | (a): it matches the two-major window of F.11 for hooks and exports, and bounds the rehearsal set | (a), D-240 |
| U12 | Real-store copies for pipeline rehearsals and drills (PD G.7, G.6) | (a) Only the pipeline on the home server uses them, in a throwaway volume deleted after the stage. Dev machines use fixture stores. (b) Any machine, from the snapshot repo | (a): a copy on a dev machine becomes a purge holder that D-237 U23 does not list | (a), D-240. The copy is a holder in the Q3 list |
| U13 | Pipeline credentials: signing key, registry push, real-host test login and provider key | (a) Docker secrets on the home server. Only the home server publishes. Dev machines run every stage except publish. (b) OS keychain on any dev machine that publishes | (a): one machine holds the publishing keys, which narrows the T-16 residual risk | (a), D-240. Changed by D-245 (X6, X3): four credentials, each with a UI entry and a rotation path |
| U14 | Test command of Tamheed Agile Factory's own repo for trusted runs. Jobs get no daemon socket (D-177), so Docker stages cannot run in the sandbox | (a) The declared command runs the unit, property, integration and isolation layers in the test image. Docker-dependent stages stay pipeline results, evidence only (PD E.3.5). (b) Run those stages on a runner VM | (a): D-177 bans daemon sockets in jobs | (b), D-241. First ruled (a) in D-240. R16 and R17, D-241 |
| U15 | Identity for pipeline result writes. PD E.3.5 lets CI write results, and PD G.2 names no CI token | (a) A CI token for one project that writes test results only. (b) Pipeline results stay local logs | (a): E.3.5 grants the write, and every call carries a token (D-15) | (a), D-240. Inside the inventory of Q7 |
| U16 | Build of Tamheed Agile Factory's own release artifacts | (a) The launcher builds them as a trusted build with a daemonless image builder. Spike S12 of PD H.4 covers that builder [D-253]. The pipeline publishes those digests. (b) The pipeline builds them, and the manifest marks the build "operator-attested" | (a): only a trusted build counts as tested bytes (PD C.2.8, D-192), and (b) stays the fallback | Q11 (a), D-240 |
| U17 | Environments of Tamheed Agile Factory's own project (PM §6.5.1) | (a) The release channels are environments, and production is the home server running the release, where the server reads its own running digest. (b) Channels only. Receipts read "operator-attested" | (a): an observed receipt needs a read on the target (D-218), and the home server is a target the server can read | Q12 (a), D-240. It amends D-237 U20 for the product's own release. R10, D-241. R20, D-247: the release channels are the environments, and production is the home server that runs the release |
| U18 | Supervision of the agent worker (D-167) | (a) Docker restart policy with a health check on an SP2 liveness signal. In standalone mode the CLI runs the same check. (b) The server process supervises the worker | (a): C.3 runs the worker as its own container, and the server holds no daemon access | Q13 (c), D-240. R5, D-241. Changed by D-245 (S3): there is no standalone mode |
| U19 | Form of the release publication bundle: docs (PD G.10), host version floors (PD C.2.9), the v1 tested set (D-206) | (a) One bundle in English and Arabic beside the release notes, listed in the checksum list. (b) Separate files per item | (a): one signed list covers it, and D-81 already requires both languages at Go | Q23 (a), D-240 |

### 8.2 Builder's

| Id | Item | Settled by |
|---|---|---|
| U20 | Dockerfiles, base images, image architectures for the three OSes | Internal |
| U21 | Compose layout, networks, health checks, volumes | Internal for layout and networks. Volumes, backup and health settled by D-250 (B4-20 a): one subfolder per stateful service in the chosen data folder, PostgreSQL dumps, native health checks, no new SP1 path into an isolated part [D-250] |
| U22 | How the stack binds to localhost and the tailnet interface only | Internal, with the listener test. Changed by D-245 (M8): localhost by default, remote access a setting. Settled by D-250 (B4-21), from D-248 (C9) and D-249 (H11): localhost by default, the chosen private address only when remote access is on. A negative test for each published port shows that no other interface and no IPv6 wildcard answers. The binding mechanism stays internal [D-250] |
| U23 | Pipeline triggers, stage order, caching, which git flow branch runs which stages | Settled by D-250 (B4-22), from D-240 (Q11, SP6 U13), D-241 (R16, R17, SP6 U14) and D-247 (R20): only the home server publishes, and each published artifact's digest equals its entry in the candidate manifest [D-250]. The D-241 (R17) fallback stays. Only the ruled publish path on the home server receives signing or publish credentials, and a test shows that no other trigger reaches them. Triggers, caching and the branch-to-stage map stay Builder's. Confirmed by D-250 (B4-22) [D-250] |
| U24 | Form of the second daemon in the stack | S9. D-240 (B13) |
| U25 | Bundled Python runtime in brew and choco | S10 |
| U26 | SQLite build per runtime | S11. D-240 (B13) |
| U27 | Windows runner service identity, paths and line endings | S9, S6. D-240 (B13) |
| U28 | Pipeline drill harness and its scripted clients | Internal |
| U29 | Tap formula, Chocolatey scripts, Linux script steps | Internal |
| U30 | Coverage tool, spend meter of the real-host run, lint mutation set | Internal |
| U31 | The new tests of section 7 join the step-5 case list | Internal. D-240 (B12) |
| U32 | Docs build and packaging format | Internal. Settled by D-240 (Q23). Settled by D-250 (B4-9): the guides are in the signed bundle in English and Arabic. SP4 owns the guides, SP6 the manifest [D-250] |

### 8.3 Open after D-252

These points are not settled by the D-252 rulings for this design [D-252]. Points marked "Resolved" were settled later by the apply fixes [D-252].

1. Resolved by the D-252 apply (`../12-consumer/apply-gaps-5.md`, M4, M11): one program, the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240, Q22). Register rows FL-79 to FL-81 hold the exchanges, owner SP3. Finding before the fix: P7 and P11 say "the connector command", P6 "the upgrade command", P9 "the trusted CLI, a separate signed program". No ruling says that `unlink`, `uninstall` and the connector upgrade are commands of the `tamheed-agile-factory` CLI, or who builds them. D-240 (Q22) puts `connect` in this CLI, built by SP3.
2. Resolved by the D-252 apply (M5): on OpenCode the check runs in the P10 initialization of each session (1.1 Release integrity). Finding before the fix: P9 checks the package at each session start "when the start hook runs it". OpenCode has no session-start hook (P10).
3. P6: no ruling names where the last compatible signed version is kept for the rollback.
4. P9: no ruling names the form of the signed data kept outside the package beyond "the signed list of the installed release" and "the pilot bundle when offline".

## Conflicts with SP1 or the register

| Id | Finding | Evidence |
|---|---|---|
| C1 | Resolved by D-240 (SP6 U5, Q22) for FL-39 and FL-41. Finding before the ruling: Resolved by register revision 3 for the owners that D-237 settled: FL-20, FL-21, FL-47, FL-30, FL-36 to FL-38, FL-50 to FL-52 (SP1), and FL-26, FL-53 (SP5). The FL-39 owner stays open (register F10, U5). The FL-41 client owner stays open (register F11, U1) | D-237, `sp1-server-core.md` §8.1 (D-237 U1, U5, U6, U7, U9, U20) |
| C2 | Resolved by D-240 (SP6 U10, SP6 U15). Finding before the ruling: The register now holds the CLI `backup` verb (D-154) as FL-61 and pipeline results to the server (PD E.3.5) as FL-63. Both owners are open. No section gives `backup` a server contract (register F31). No section names how pipeline results reach the server (register F32) | Register F31, F32. U10, U15 |
| C3 | Resolved by D-240 (SP6 U2). Finding before the ruling: No SP1 or SP6 text names the author of the runner client. SP1 §1.1 lists the launcher under SP1 trusted-run jobs, SP1 §1.2 lists the runner package under SP6 | SP1 §1.1, §1.2, F.1. Register F33 (FL-15). U2 |
| C4 | Changed by D-245 (S1, M4): the second ntfy belongs to the standby add-on. Resolved by D-240 (Q2). Finding before the ruling: The outage notice from the second fleet machine avoids the home server (PD C.2.11), and `ntfy` runs in the home stack (PD C.3). The SP1 design names no notice channel. SP6 cannot package it until SP1 names one | PD C.2.11, G.5, SP1 §8 (D-237 U14 sets cadence only). Register F26 (FL-36) |
| C5 | Changed by D-245 (N2). Resolved by D-240 (SP6 U7). Finding before the ruling: The Claude Code marketplace lives in the product repo (PD C.2.9, D.3.6 CA-23), while packages stay private until a full release cycle (D-161) | U7 |
| C6 | Resolved by D-240 (SP6 U10). Finding before the ruling: SP1 §2.1 lists from SP6 the CLI commands `restore prepare`, `connect --reauth` and the bootstrap code, but no server contract for `upgrade` or `backup` | SP1 §2.1, F.10. Register F31 (FL-61, FL-62). U10 |
| C7 | Resolved by D-240 (Q11). Finding before the ruling: A trusted build of Tamheed Agile Factory's own images needs an image build inside a launcher job. D-177 bans daemon sockets in jobs, and the S9 criteria name no daemonless builder. SP1 owns the trusted build (D-237 U20) | PD H.4 S9, D-177. U16 |
