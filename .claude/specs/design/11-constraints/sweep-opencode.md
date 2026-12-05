# Blind sweep by OpenCode for D-242 (the four product-wide constraints)

Recorded 2026-12-05. Read-only review output, kept as evidence. The reviewer got the four constraints and no list of conflicts. Its answer was limited to one screen. Nothing here is a decision.

## A

- D-182, D-191, D-196, D-234, D-236; PD G.6.1; PD H.2 Gate C/M3; PM §9.2 — 2 — Second-machine restore gates M1 and defines recovery. Development therefore needs two machines; local backup/restore must be the baseline and fleet DR optional.
- D-234, D-236, D-237 U1/U2/U12/U14/U23, D-240 Q2/Q3/Q7/Q9/Q27, D-241 R2/R4; PD C.2.11/C.2.13/G.8; PM §9.2 — 2 — Id reservations, off-home records, purge completion, heartbeat notice and second ntfy assume another machine; each needs local-only behaviour.
- D-05, D-13, D-14, D-15, D-160, D-162; PD C.1/C.3/G.2.1/H.3.3 — 1, 2 — Always-on M2, tailnet addressing and ntfy/iOS assumptions must yield to localhost/offline operation without Tailscale, Apple hardware, a phone or another machine.
- F-15, D-13, D-17, D-33, D-154, D-168; PD B.5/C.3; SP6 S10 — 1, 2 — Docker is mandatory for the default install and standalone trusted runs; Docker Desktop can require payment, so core use needs a no-Docker mode or free/open runtime.
- D-02, D-20, D-127, D-155, D-161, D-184, D-237 U15; PD B.5/C.2.3/C.2.14; SP6 U7 — 1, 2 — Publish-later/private channels and mandatory private GitHub snapshot/manifest remotes exclude users without those accounts; ship public artifacts and allow
- local or generic Git backup.
- D-56, D-67 to D-69, D-237 U6, D-240 Q14/Q30, D-241 R6/R7; SP5 §§2/6 — 1, 2 — Mirror, feedback and security handoff assume a hosted forge, GitHub tokens/private reporting and an always-on SP5 process; local-only, manual and generic-forge modes
- must not block core work.
- D-151, D-168, D-177, D-227, D-241 R16/R17; PD C.2.8; SP6 U14; PD H.4 S9/S13 — 2 — Non-native tests require a fleet machine or VM runner, and the no-Docker fallback covers only the product repo; rule a same-machine evidence path.
- D-192, D-212, D-237 U4/U5; PD G.2.1/F.8; SP1 §1.1; SP4 §1.1 — 4 — SP1-owned bootstrap, passkeys/password/TOTP, recovery codes, sessions and fresh-sign-in rules must become Keycloak OIDC login and step-up; pages remain clients only.
- D-26, D-48, D-140, D-151, D-237 U5, D-240 Q1/Q7/Q8/Q30, D-241 R1/R4/R6/R7/R10; PD G.2/F.8 Tokens; SP1 §6.1 — 4 — SP1-issued connector, approval, worker, peer, import, CI, runner, ntfy and local-tool credentials/enrolment must move to Keycloak
- or receive an explicit machine-credential exemption.
- D-153, D-171, D-204, D-229, D-230, D-240 Q7/Q20/Q29, D-241 R15; PD E.2-E.4/F.2.8/C.2.2; PM §4/§9; process-definition.yaml — 4 — Actor rights, tenant/task checks and the SQLite role authorizer are SP1 authorization; map roles/permissions to
- Keycloak or narrow constraint 4.
- D-13, D-33, D-154, D-168; PD C.3; SP6 U3/U9/S10 — 3, 4 — Neither Compose nor bundled standalone installs provision Keycloak, a realm, clients or admin recovery; both need automated, UI-visible identity setup.
- D-154, D-241 R5; SP2 U7/U22; SP3 U8/U9; SP4 U8/U14; SP5 U18/U19/U30; SP6 U4/U8/U13 — 3 — Stall, brake, report-time, unreachable-level, path, telemetry, health-threshold, polling, machine-role and key/registry settings lack a complete web-UI
- contract; CLI/files cannot be the only path.
- D-181, D-190, D-194, D-195, D-197, D-205 to D-207, D-217, D-220, D-222, D-225, D-226, D-238; PD H.2/H.7 — 1, 2 — Acceptance uses fleet anchors, specific repos, audits and paid-model costs, with no solo/offline/local-model gate; replace it or
- add one.
- D-131, D-162, D-240 Q2/Q26, D-241 R4; PD C.2.7/G.4; SP2 U17; SP4 R10 — 1, 2 — Phone/ntfy delivery and its test are baseline infrastructure, including second ntfy; the web inbox must stand alone and push channels be optional.

## B

- B1 (D-05/D-182) — 2 — Which deployment profiles ship? (a) Solo default plus optional Fleet/DR profile; (b) solo only in v1, multi-machine later; (c) one profile where every machine-dependent feature degrades locally.
- B2 (D-182/D-234) — 2 — What replaces mandatory 1-hour/4-hour recovery for solo users? (a) Local snapshots/manual export, no machine-loss guarantee; (b) optional user-provided Git/SSH/external-disk target with configurable RPO; (c) retain those
- objectives only with an optional second machine.
- B3 (D-56/D-67/D-160) — 1, 2 — Which hosted services may be hard dependencies? (a) None: offline local Git and web UI; (b) GitHub/Tailscale only as optional adapters; (c) a named free hosted account is acceptable for selected features.
- B4 (D-28/D-156/D-158/SP2 U16) — 1, 3 — What is the no-payment default? (a) Deterministic engine works with no LLM, agents wait for configuration; (b) a local provider is preconfigured/bundled; (c) nonlocal API is an explicit first-run opt-in
- with cost warning.
- B5 (D-240 Q7) — 4 — Who receives Keycloak credentials? (a) Humans only, with an express exemption for SP1 machine tokens; (b) every identity, validated locally as short-lived JWTs; (c) every identity, introspected online. C2-C4 give the
- outage/revocation consequences.
- B6 (D-153/D-204) — 4 — What authorization does Keycloak own? (a) Authentication, coarse roles/tenants; SP1 keeps item/process rules; (b) tool/action permissions too, SP1 keeps domain invariants; (c) authentication only, requiring narrower D-
- 242 wording.
- B7 (D-242 constraint 3) — 3, 4 — Does every setting need the product web UI? (a) Yes, including Keycloak realm/client settings through its Admin API; (b) Keycloak’s console counts for identity, product UI for the rest; (c) install-only CLI/TUI
- is acceptable, runtime settings stay web.
- B8 (D-151/D-241 R16) — 2 — What counts as trusted evidence on one machine? (a) Same-machine container/VM runner, platform-labelled; (b) local test command marked operator-attested with lower gate weight; (c) remote runner optional, platform-
- mismatched items stay unverified.

## C

- C1 — 4 — During a Keycloak outage, hook checks, claims/heartbeats, gates, rule T, approval capture/first-answer-wins and application under existing sessions must continue from SP1 state; new login, enrolment, role changes and fresh step-up
- wait or fail closed.
- C2 (B5a: human-only Keycloak) — 4 — Machine paths continue unchanged; SP1 machine revocation stops the next call. Operator web revocation stops at local logout/session expiry unless SP1 also checks Keycloak revocation; set that lifetime.
- C3 (B5b: all-Keycloak, local JWT/JWKS) — 4 — Cached keys/tokens keep hooks, gates and approvals working until expiry; revocation takes effect within the access-token TTL, so set it (five minutes is a candidate), or push a denylist for faster
- revocation.
- C4 (B5c: online introspection) — 4 — Revocation is near-immediate, but without a grace cache a Keycloak outage stops hooks and approvals; with grace, continued operation and revocation are both bounded by the grace TTL, which must be ruled.

## D

- D-182/D-191/D-234/D-236/D-237 U1/U2/U14/D-240 Q2/Q3/Q27 — Make the second-machine service, second ntfy, off-home holder checks and weekly readiness an optional Fleet add-on; solo default keeps local snapshots and simple file backup.
- F-15/D-168/D-177/D-227/D-241 R16/R17; PD H.4 S9/S12/S13 — Make the second daemon, launcher, daemonless builder and VM runner one optional trusted-runner package; solo default runs local tests with an explicit evidence label.
- D-167/D-240 Q13/D-241 R5; PD C.3 — Replace the separate worker container, watchdog, heartbeat protocol and stall setting with an in-process worker or one OS/Docker restart policy where isolation is unnecessary.
- D-192/D-237 U5/D-240 Q7/Q8; PD G.2.1 — Delete the custom bootstrap, passkey/TOTP, recovery-code, session and enrolment stack when Keycloak lands; do not operate two identity systems.
- D-219/D-240 Q5; PD C.2.10 — Replace the animated workflow and lifetime message store with a simple run/tool history and configurable retention; live graph and replay can be optional.
- D-181/D-194/D-207/D-213/D-220/D-226/D-238; PD H.7 — Move two-anchor timing, Oracle 2 and Verifier-test audit machinery out of the core runtime into a development-only acceptance profile; users get a simple release checklist.
