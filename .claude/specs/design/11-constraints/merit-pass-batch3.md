# Merit pass on the third batch, before the ruling

Recorded 2026-12-05. Read-only review output, kept as evidence. Row F8 was added after this pass. Nothing here is a decision.

## Codex

- C8 — A device code authorizes a client. It does not by itself approve AP-PROC repo linkage or grant two credentials. Prove both flows per host, keep the approval credential outside MCP, and return the enrolment epoch.
- G29 — auth_time establishes when authentication occurred, not which factor ran. S18 must prove the required step-up and its time. Token refresh must not restart C5’s five-minute window.
- F4 — Refusing reports alone cannot preserve ngrok’s quota. Count provider-metered outbound bytes and requests, including token calls, public reads and refusals. Test hard exhaustion and durable retry after reset.
- C12 — Public release notes naming a security report can disclose its existence. Bind ordinary report IDs to the tagged revision and use a maintainer-only association for security fixes. Editable notes alone are weak release evidence.
- C13 — Redacting the live row leaves secrets in history, logs, backups and published titles. Keep a content-free audit record, apply redactions on restore, and notify the reporter to rotate exposed credentials.
- F3 — Option (a) serves two installations reporting upstream. It cannot deliver feedback privately to a local project owner. Rule the intended recipient explicitly and show that destination before approval.
- C1 — Switching or removing a destination can strand the authoritative ID high-water mark. Require durable transfer before using a replacement and reserve a whole import atomically under its existing import ID.
- G24 — If the destination and standby disagree, “receives the same” gives no authority for issuing IDs or honoring purges. Name the authoritative acknowledgment and restore source, and specify behavior when either copy lags.
- G20 — Keep SP1 responsible for its web cookie, session expiry and CSRF. Probe Keycloak’s ability to enforce exact lockout and recovery-code counts. Preserve per-source backoff, show-once codes and expiry/throttling tests.
- C7 — Scope fallback to the failing MCP path on the affected host. Preserve five-minute expiry, revocation and Keycloak operator delegation. A failed MCP spike need not downgrade the approval hook or co-located runners.
- C4 — Separate the 12-hour machine delegation from each single-use answer. Bind capture to the exact request, choices and revision. Expiry, revocation or a text mismatch sends the question to the web inbox.
- F1 — Specify filing-pending, Declined as a Closed disposition, and who may withdraw, reopen or verify after an upgraded rerun. Ignore duplicate or older observations so a late poll cannot undo a newer decision.
- F1 — Restrict private report details to the reporting installation and authorized maintainers. Anonymous visitors can still read a maintainer-published title and status. Security reports never enter that view.
- F2 — SP1 can own the client without owning its issuer. SP7’s Keycloak issues the outside identity and SP7 validates it. Define how re-enrolment after restore recovers access to the installation’s existing reports.
- F7 — Encryption can produce different ciphertext for the same approved security report. Persist the encrypted envelope before sending and retry those bytes under the same installation-scoped request ID, without a mandatory preflight call.
- C11 — Make AP-FILE approve the exact redacted plaintext and private destination before encryption. A failed encryption or refused receipt leaves the report pending on the private route.
- C10 — D-246 requires the pull but gives no milestone. Treat v1 as a new ruling. Import each accepted report once by stable report ID, including after a crash between item creation and acknowledgment.
- C9 — A mandatory same-machine reverse proxy adds setup for private DNS users. Choose (a) for an explicitly selected private interface, or have setup configure and test (b), including TLS, OIDC callbacks and passkey re-enrolment.
- G26 — A container-only CLI may lack the host keychain, repo configuration and local restore access. Keep a host-native fallback and prove connect, up and recovery on clean macOS and Windows machines.
- G1 — Building on every pilot machine risks different artifacts and requires local signing or trust setup. Sign once on the publishing machine and verify the same bundle on each pilot host. Preserve private GHCR for images while free.
- F5 — Turning sending off needs an explicit queue rule. Stop dispatch and retries immediately, show pending reports, and require confirmation before sending them to a changed destination.
- G10 — Server-side previews need the Q17 isolation and purge rules. Preserve the current preview until both its replacement and fidelity report are ready. Loading a preview must never enable claims or snapshot pushes.
- G28 — Write expected exit cases before the LLD packet tests so the hardest trial builds have independent acceptance criteria. Keep integrated skeleton evidence after page approval and the approved skeleton plan.
- G14 — Assign the test a milestone. M3 is the first point with both real hosts. Exercise OpenCode with a local model on a clean free-runtime installation without a standby, phone or paid credential.
- G2 (Gate C, C2) — Preserve the drill record’s loss, confirmation, lost window, first claim and last repo able to claim. Only the outage notice drops from the solo drill.
- G8 — SP1 can hold the catalog and serve values, but each setting needs an owning component that validates and applies it. Test the local repair and pre-server setup screens while SP1 is unreachable.
- G30 — Specify whether shortening retention affects existing captures. Expired prompt and completion text must stay expired after restore, while ordinary project-lifetime messages retain their separate Q5 rule.
- G28 — The audit also found missing completion checks for D-243 section comments, rationale and glossary, D-244 consumer mechanics, and X7’s SV actor definition. These already have rulings.
- F6 — Make the M5 exit prove the entire registered-installation loop, including accepted-report pull, tag-derived release and daily status return. Test encrypted security reports separately for absence from the public page.

## OpenCode

- G20/C5 — Do not call all old values Keycloak settings: cookie flags and application sessions stay SP1, Keycloak gets realm policy, and fixed 10-failure/15-minute lockout plus 10 recovery codes may not map to Keycloak semantics. Restore SP1
- ownership/tests; prove configurability or use defaults; bind freshness to step-up auth_time.
- G28/F6 — Separate exit-case specification from live proof: LLD → case specs → D-243 review/approval must precede skeleton/build, or G28 puts live proof before design approval. If SP7 joins M5, give it its own end-to-end exit test rather than
- inheriting the migration exit.
- G10 — Prefer (b): tool-side preview files match S8’s separate tool and avoid keeping server preview projects, their purge/backup exceptions and attack surface. If web phase-2 review is needed, upload only the fidelity report; final import
- stays AP-OPS.
- G1 — “Built on the machine” cannot mean rebuilt on every pilot machine: that destroys one-artifact provenance and needs a toolchain everywhere. Have the maintainer build/sign one bundle once, transfer it by file share/USB, and verify digest/
- signature on each machine.
- G26 — A containerized CLI is not a usable S10 fallback until the host launcher, repo/worktree mounts, OS-keychain access, Docker-socket limits, browser flow and upgrades are specified. Verify that a folder marketplace works; otherwise use a
- local/private Git marketplace. Rewrite H.4 S10 so only CLI runtime remains open.
- C8 — One device grant does not automatically yield D-26’s two credentials. Specify two Keycloak clients/audiences/scopes, the approval token’s OS-store refresh path for five-minute tokens, and independent revocation; otherwise amend D-26 to
- one client with two scoped tokens.
- C4 — “12 hours” and “bound to the exact question” need one model: state whether a machine delegation is reusable for 12 hours across questions or covers one question, and how revocation/logout and pending answers behave. Do not let it become
- agent approval authority.
- F1/F7 — Do not turn Advisory Id into the security report id; keep it for a real advisory and use a separate Report Id. Define the security route’s separate state path and duplicate handling, regenerate PM02/YAML and remove operator-token/
- public-issue wording; identical retries return the original receipt, different text gets a conflict/no write.
- F3 — (a) does not obviously satisfy “inside one installation”: it sends local feedback to the product’s server and spends quota. Either choose (b) for a local project-owner path, or rule explicitly that “internal” means the maintainer’s own
- installation reporting upstream.
- C9 — Prefer (a): bind localhost by default and the selected private-network address only when remote access is on. (b)’s mandatory same-machine proxy is not in M8 and still exposes a network listener; if chosen, specify proxy ownership, TLS,
- UI and lifecycle.
- C13 — Redaction needs an immutable original hash, actor/reason/time and reporter-visible notice; secret rotation is still required. Ciphertext security reports cannot be redacted in the triage UI—specify offline decrypt/redact/re-encrypt or a
- separate security procedure.
- F2 — SP1 ownership is workable only with explicit boundaries: SP1 transport/state, SP2 bundle/Screener, SP4 feedback UI, SP7 server contract. The same row must clean SP4/SP5/SP6/PD07 and register F36 stale filer, forge-token, label and
- private-vulnerability instructions, or builders will follow them.
- U-9 — Not covered: M4/M5 did not remove the Gate C record fields. Calling G25 “mechanical” leaves loss, confirmation, first/last claim and lost-window evidence unruled; restore them, with notice only for standby, or obtain an explicit removal.
- D-247 — Not covered: PD07 still lacks a D-247/R20 row and current counts, SP6 U17/§6.5.1 leaves release channels/production only in an old option, and Precedence still says R18/R19 are “not yet in this log”. Also close SP7’s matrix/check
- exemption (AA-21).
- D-244 — Not covered: H.6.1 and SP1–SP6 still leave implementation details to builders and omit consumer skills, slash commands, hooks, plugins, memory, orientation, handoff, compaction and resume. Include X7’s derived SV actor instruction in
- the LLD method.
- D-243 — Not covered: H.6 and the coverage matrix still omit section comments, per-section reasoning, glossary, simple English and a check that every HLD/LLD view appears in both languages.
- D-245 U3 — Not covered: F.4 session_start still does not deliver centrally held connector/repo settings, and the Connectors UI lacks the local repair path for an unreachable central server; G8 ownership alone does not supply those contracts.
- D-241 R10 — Not covered: register FL-51 and the operative deployment rules still show only SP1 reading the target; add the CLI local-tool token, one receipt per deployment attempt, every required service digest and the observed/attested rule.
- D-240 SP4 U10 — Not covered: PM §4/§7.4 and generated YAML still put AP-OPTOUT in the brief; move the one-tap answer to the inbox and regenerate the tables.
- D-245 K1 — Not covered: FL-63 and SP6 still make SP1 the unconditional issuer of CI/standby tokens; Keycloak is the normal issuer and SP1 server-issued tokens are only the failed-spike fallback.
- X3 — Not covered: SP6 still calls the signing key “offline” instead of an operator-connected publish-only file. Pair with the S8 fix: G.2/F.8 still give the import token to the product CLI rather than the separate import tool.

## Row F8 (two Keycloak servers), asked separately

Codex:
- F8(a): two issuers isolate credentials but share CPU, memory and disk. Public sign-in traffic or a backup can stall local hooks. The 1.25 GB figure is a sizing estimate, not a measurement.
- F8(b): two realms share one process, one upgrade and one administrator. A compromise or outage on the public side can affect both.
- F8(c): signed reports leave enrolment, revocation and status access to custom code, and maintainer sign-in depends on one installation. It needs exceptions to K1 and D-246.
- F8(d): a separate maintainer host keeps both Keycloaks and removes the resource contention, but adds a host to run.
- Verdict: keep (a) for the pilot. Test public sign-in load and a backup while a local hook and an approval run, and check that ngrok reaches neither admin console. If it fails, move the feedback stack to another host before weakening identity isolation.

OpenCode:
- F8(a): about 2.5 GB before the databases is heavy for one machine, two stacks need patching, backup and restore, and the same Docker host is not full isolation.
- F8(b): a realm is neither a security boundary nor a failure boundary.
- F8(c): it breaches K1 and D-246 and rebuilds registration, revocation and replay handling.
- F8(d): a separate maintainer-controlled host is clearly better when one is available. D-246 already lets maintainers choose the host, and users still need one machine only. Keep (a) as the supported same-machine fallback.
