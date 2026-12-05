# Batch 4: bin changes, open SP7 rows and leftovers

Date: 2026-12-05

Status: RULED on 2026-12-05 (D-250). See the Rulings section.

## Sources

- `batch4-binchanges.md`: the 23 bin-change rows B4-1 to B4-23 of Part F.
- `design/08-subprojects/sp7-feedback-server.md` section 8.1: the 15 open rows U3, U4, U5, U8, U9, U10, U11, U14, U15, U16, U17, U20, U22, U23, U24.
- `apply-gaps-3.md`, "Left after the D-249 apply": H5, H8, H7, H3, H4, H9.
- `merit-pass-batch4.md`: the merit pass by Codex and OpenCode, run before this batch was written.
- `facts.md` section F: the facts for U10.

Checked before writing: `process-definition.yaml` already holds the security move (Proposed to Filed on the encrypted route, actor SV, approval AP-FILE) and the withdrawal from Filing Pending (actor OP, no approval, only while sending is off). D-246 already leaves the feedback server's host to the maintainers (N6, hosting c).

## How the merit pass changed the rows

| Row | Change |
|---|---|
| B4-7 | "SP2 sends every notice" was wrong. D-240 (B7): SP2 sends approval notices, SP1 sends the sign-in lock notice, SP4 owns the inbox address that a notice opens |
| B4-12 | Not settled: the pull confirm is open. Merged into U3 |
| B4-22 | The text left out the D-241 (R17) fallback, and a trigger that reaches signing or publish credentials is not mechanical |
| B4-8 | Reviewers split. Both positions are in the question |
| B4-11 | Recommendation changed from one order per machine to one order per repo (Codex) |
| B4-16 | Reviewers split. A middle option adds the result hash |
| B4-20 | Rewritten. A copy of a live PostgreSQL folder is not a safe backup, and PostgreSQL has no HTTP health endpoint |
| U8 | Option (b) is dead under D-248 (F1). H5 merged in |
| U11 | Option (a) broke D-249 (H6) and D-248 (F1). Corrected and moved to the confirmations |
| U15 | Both options counted requests only. D-248 (F4) also meters outbound bytes |
| U16 | Its limits part merged into U4, its rendering part into U24 |
| U23 | A tunnel container cannot reach another container's loopback. Reworded around an entry network |
| U3, U17, U20, U22, U9, U24 | Forced by earlier rulings. Moved to the confirmations |
| H4 | The move exists in the YAML. Only its name is open (mechanical). SP7 U12 "still open" is stale |
| New | N1 continuity after a restore, N2 redaction of an encrypted report, N3 settings and fixed values (Codex) |

Not taken: Codex proposed to drop the repeat votes on settled rows. That breaks "no row closes by silence", so each settled row is in a grouped confirmation instead. OpenCode proposed a new row for the exit from ngrok. D-246 (hosting c) and SP7 U17 (the address that the product repo publishes) already cover it, so it is in confirmation A4.

## Part A: confirmations

### A1. Settled by a later ruling (7 rows)

| Id | Confirm |
|---|---|
| B4-1 | D-240 (Q13 c) and D-241 (R5): the watchdog is the main process of the worker container. The stall deadline is an installation setting, default 2 minutes with no heartbeat |
| B4-2 | D-240 (SP3 U6 a): the repeatable worktree acknowledgment gives the connector the claim id |
| B4-4 | D-240 (Q23 a): the host-floor table is in the signed release bundle, owned by SP3. Spikes S3 and S4 prove version detection |
| B4-5 | D-240 (Q19 a) and D-241 (R13): the host-spend observation and "unattributed host spend" |
| B4-9 | D-240 (Q23 a): the guides are in the signed bundle in English and Arabic. SP4 owns the guides, SP6 the manifest |
| B4-17 | D-240 (SP5 U23 a, U4 a), D-245 (S8), D-248 (G10): the separate import tool owns the pinned schema and the census |
| B4-21 | D-248 (C9) and D-249 (H11): localhost by default, the chosen private address only when remote access is on. Added: a negative test for each published port shows that no other interface and no IPv6 wildcard answers. SP7's public entry is tested apart |

### A2. Corrected rows

| Id | Confirm |
|---|---|
| B4-7 | D-240 (B7): SP2 sends approval notices, SP1 sends the sign-in lock notice, SP4 owns the stable inbox address that a notice opens (an SP4 contract in FL-31) |
| B4-22 | Settled as written in `batch4-binchanges.md`, plus: the D-241 (R17) fallback stays. Only the ruled publish path on the home server ever receives signing or publish credentials, and a test shows that no other trigger reaches them. Triggers, caching and the branch-to-stage map stay Builder's |

### A3. Mechanical rows and leftovers

| Id | Confirm |
|---|---|
| B4-19 | Telemetry names follow the OpenTelemetry GenAI conventions. Builder's |
| B4-23 | Model order, back-off, idle heartbeat timer, right-to-left layout. Builder's |
| H3 | S20 records the effective Keycloak password policy. If Keycloak cannot enforce 15 characters, the row comes back to the operator. A lower default is never taken silently |
| H4 | The name of the security move is mechanical (D-245 L2). The move, its actor (SV) and approval (AP-FILE) already exist. SP7 U12 is marked ruled |
| H8 | The feedback server image is in the pilot bundle during the pilot and in the release bundle from the first public release. A consumer installation does not start it |
| H9 | FL-71, FL-43 and the matrix count (267) are fixed through the generator and the checks |

### A4. SP7 rows that earlier rulings force

| Id | Confirm |
|---|---|
| U3 (+ B4-12) | The server contract is one versioned contract in the one interface catalog (D-245 L6). PD F points to it. The LLD fixes routes, refusals, request ids and the pull confirm. The server keeps an accepted report available until the installation confirms a durable import, and sends it again until then |
| U9 | (a) A publish action per report with a title that the maintainer writes, unpublish at any time. The server refuses to publish a security report. Unpublish cannot recall copies that someone already saw |
| U11 | Corrected: the server keeps the ciphertext, its size, time and installation only. A security maintainer decrypts away from the server. The reporter sees the ordinary states, privately (D-249 H4, H6). Report Id holds the server's id. Advisory Id stays for a real advisory |
| U17 | D-248 (F5) and D-249 (H12) as ruled. Added: a changed server address needs a new registration, and a queued report goes only to the destination and security key it was approved for |
| U20 | (a) The triage UI holds every setting and wraps the Keycloak actions, in English and Arabic. The LLD derives the screen list from the settings inventory |
| U22 | (a) 5-minute tokens checked offline, SP7's own deny list. While SP7's Keycloak is down: unexpired, non-denied tokens with a known signing key pass. New sign-ins wait. Revoke in the triage UI always writes the deny list. The deny list is in the backup |
| U24 | (a) Plain text, no live links, no report body in any log. U16's rendering rule joins here. A test sends a marked report through normal and error paths and checks that it is in no log or trace |
| Host exit | D-246 (hosting c): maintainers may move the server to any Docker host with a public HTTPS name, for example Tailscale Funnel when ngrok stops. Installations use the address that the product repo publishes (U17). Reports wait on the installation while the server is unreachable |

## Part B: bin changes that need a ruling

### B-group. Amended (a), both reviewers agree

| Id | Ruling proposed |
|---|---|
| B4-6 | (a) Each host session start runs the contract test. Added: a failed or unclear result turns chat approval off for that host in that session, even if an earlier session passed. Web approval stays |
| B4-10 | (a) Project records in the project store, installation records in the catalog, one recovery manifest. Added: a restore checks the snapshot digests and reconciles with the ledger before writes resume. A purge also removes the purged project's records from the replay inbox |
| B4-13 | (a) SP1 keeps each consumer's position in the catalog. Added: the position is keyed by a stable subscription name, not by a credential, so a key rotation keeps it. Each effect deduplicates by event id, so a crash between the effect and the position save repeats nothing |
| B4-14 | (a) Round robin across projects. Added: the next project's oldest job that a free runner can run. A job with no matching runner never holds its project's turn. The lease is atomic |
| B4-15 | (a) Upper bound from a price table. Added: it counts every billable unit (system text, tools, cached input), every call sets a maximum output, the price is fixed on the reservation, and a paid call whose cost cannot be bounded is refused. The real usage settles it after the call |
| B4-18 | (a) The product keeps the baseline and the comparisons in the project. Added: as generic import evidence keyed by an import id, not a tamheed-specific API. The tool reads it only with an explicit read permission |

### B4-3. OpenCode protected files

- (a) [mine, amended] The list of `batch4-binchanges.md` (a): every `opencode.json` and `opencode.jsonc` at any depth, the same files under each `.opencode/`, every `.opencode/plugins/` directory, and each local plugin directory that one of those files names. Added: spike S3 lists OpenCode's real load paths, including files a plugin imports and symbolic links, and the list follows S3. Config outside the repo cannot be protected: a change there shows as drift in the brief and on the health screen. Fallback if S3 shows that the connector cannot block a change on OpenCode: the drift hash catches it at session start and before a commit, and tracked work stops until the operator approves.
- (b) As (a), and the whole `.opencode/` tree needs approval.
- (c) Only the root config files and the root `.opencode/plugins/`.

### B4-8. Attachment origin (reviewers split)

- (a) [mine, OpenCode agrees] A second port on the same host name serves attachments only. Each link carries a short-lived signed token. The browser also sends the session cookie to that port. The attachment listener ignores it, and HttpOnly keeps script away from it. Added: the attachment port also sends download-only, a sandbox content policy and no-sniff, as a second wall. The listener is part of the same SP1 service.
- (b) [Codex] A second host name for attachments, with a session cookie that only the main name receives. It needs a second name and a second certificate. With Tailscale one machine has one name, so it needs a spike.
- (c) No separate origin: the main origin serves each attachment as download-only with a sandbox content policy. This amends the F.8 rule "attachments from an isolated origin".

Codex's reason against (a): a compromised attachment listener would receive the session cookie. My answer: the listener is in the same SP1 process, so a compromise of it is a compromise of SP1 anyway.

### B4-11. Local journal order

- (a) One order per machine (the first recommendation).
- (b) [mine, changed after Codex] One order per repo. Each repo's records replay in local write order. A refused or stuck record stops only its repo, which shows "blocked" in the brief and on the health screen. Caps: an age cap (default 7 days) and a size cap (default set in the LLD from a measurement), both settings. At either cap no new tracked work starts on that machine. An unacknowledged record is never deleted, except by a purge or the operator's recorded discard.
- (c) As (b), and acknowledged records stay for the cap period for local audit.

### B4-16. Repeated-loop trigger (reviewers split)

- (a) [OpenCode agrees] The same tool with the same argument hash, 5 times in the one-hour window, pauses the sub-agent.
- (b) [mine] As (a), but the result hash must also be the same. A poll whose answer changes does not count. The pause is a notice with one-click resume. This answers Codex's point that polling is legitimate.
- (c) [Codex] Count cycles with no progress per task, reset on progress. The LLD must then define "progress".

### B4-20. Compose data, backup and health (rewritten)

- (a) [mine] Each stateful service keeps its data in its own subfolder of the data folder chosen in setup, mounted only on that service. Backups never copy a live database folder: each PostgreSQL is dumped (pg_dump) and Keycloak's configuration exported. Each service has a Compose health check with its native check (pg_isready, Keycloak's health endpoint). SP1 reads the health of the services it already calls. The launcher reports the health of what it runs. SP1 gets no new path into an isolated part.
- (b) As (a), but the data lives in Docker named volumes, which Docker places.

## Part C: SP7 rows that need a ruling

### C-group. Amended, both reviewers agree

| Id | Ruling proposed |
|---|---|
| U5 | (a) "maintainer" and "security maintainer" roles. Added: the ordinary pull reads ordinary reports only, never security reports. The first maintainer comes from a one-time setup code on the server's local setup page, closed after use. Two security maintainers are recommended. Loss of the last one is recovered by a setup command on the host |
| U14 | (a) Nightly backup to a private, encrypted destination set in the UI. Added: both databases and the Keycloak configuration are dumped together as one set and restored together. Revocations and redactions are also written to the destination at once, and a restore applies them before it serves. The time is a setting. With no destination, the triage UI shows "no backup" |
| U23 | Reworded: SP7 is its own Compose project. The tunnel agent runs as a container on a separate entry network that holds only the SP7 web service and Keycloak's public sign-in paths, never an admin console. No shared volume, network, credential or Docker socket with the installation. Fallback as ruled (D-248 F8, D-249 H13): move the server if the load test fails |
| H7 | Public repo: release notes are read with no credential. Private or rate-limited host: an optional read-only token set in the triage UI. Host down: retry with back-off, show "release status stale since", never mark Released from notes it could not read, and after recovery read every release since the last one processed |

### U4 (+ U16 limits). Registration

- (a) [mine] The installation's operator starts registration in Settings. The device grant signs it in. SP7 creates one client per installation. New registrations per day have a cap (a setting). At the cap new registrations wait, and registered installations are not affected. A spike proves the per-installation client creation. Fallback if it fails: maintainers issue single-use invitation codes in the triage UI. Never a shared client.
- (b) Each registration waits for a maintainer's approval.
- (c) Invitation codes only.

### U8 (+ H5). Reporter actions and withdrawal

Both: verify, reopen and withdraw go through owner-only routes on the server (D-248 F1). Each action carries an action id and the status it expects. If a maintainer changed the status first, the action is refused with "status changed, reload". The open part is a withdrawal from Filing Pending when a send was tried and its reply was lost.

- (a) The installation first asks the server by request id. If the server has the report, the withdrawal goes through the server. While the server cannot answer, the report shows "withdrawal waiting".
- (b) [mine] The withdrawal is local at once. If a later check finds that the server got the report, the installation sends the withdrawal at the next contact. The screen says "withdrawn here, and on the server at the next contact".

### U10. Encryption of security reports

Facts (`facts.md` F): age is BSD-3, with Rust and Python libraries. OpenPGP has Sequoia (LGPL) and GnuPG (GPL). All are free.

- (a) [mine] age. A versioned key file in the product repo lists the current security public keys: two or more, held by different security maintainers, so one lost key loses no report. Each release pins the file's fingerprint. Each report is encrypted to every listed key and names the key file version. Normal rotation: a new key in a new release, and the server accepts the old version for a set period (a setting). Compromise: a security maintainer revokes the old version in the triage UI, the server refuses it at once, and installations keep their reports until the release with the new key is installed. A report refused for a revoked key is encrypted again under a new request id (D-248 F7: one request id always sends the same bytes).
- (b) OpenPGP with the same rules.

### U15. Quota budget

- (a) [mine] Two limits, each 80% of what the public address meters: requests and outbound bytes. The defaults come from the maintainers' plan (for ngrok free: 16,000 requests and 800 MB a month). Spike S19 measures real use. Both are settings. Near either limit, SP7 refuses new reports with "server busy, try after <date>". The installation keeps them and retries after that date. If the provider cuts the address first, installations see "unreachable" and keep the reports. No paid upgrade.
- (b) As (a), at 90%.

### U16. Abuse

- (a) [mine] Revoke stops new reports and actions at once. Earlier reports stay visible to maintainers, marked "from a revoked installation", for an explicit dismiss or keep. Revoke is recorded and can be undone. Security reports stay with the security maintainers.
- (b) Revoke hides the installation's open reports (the first text).
- (c) As (a), plus a proof-of-work challenge at registration, with no outside service.

## Part D: new rows from the merit pass

### N1. Continuity after a restore (Codex)

D-248 (F2): after a restore, re-registration recovers access to earlier reports. Nothing says what proves it is the same installation.

- (a) [mine] At its first registration the installation gets a recovery secret, kept in its own backup. SP7 keeps only its hash. After a restore, the new registration presents it. SP7 links the earlier reports to the new client, revokes the old client and shows the event to maintainers.
- (b) A maintainer links the reports by hand on request.
- (c) Leave it to the LLD.

### N2. Redaction of an encrypted security report (Codex)

D-248 (C13): an encrypted security report follows its own offline procedure. No ruling names it.

- (a) [mine] A security maintainer decrypts offline, redacts, encrypts the redacted text to the security keys and uploads it. The server replaces the ciphertext and keeps a no-content record (hash, actor, reason, time), as C13 does. The record goes to the backup destination at once, so a restore applies it. The reporter is told to rotate the secret.
- (b) The server deletes the ciphertext and keeps only the no-content record.
- (c) Leave it to the LLD.

### N3. Settings and fixed values (Codex)

Every number in these rows is called "a setting". Some are protocol values or security floors.

- (a) [mine] Before the settings catalog is built, each number is classed: a setting (the operator can change it, with a default), a protocol value (fixed by a contract), a measured fact, or a security floor. Only settings are editable. Protocol values and floors show read-only in the UI, so every configuration stays visible (D-242 constraint 3). A setting with a floor cannot go below it.
- (b) Every number is an editable setting.
- (c) Leave the classing to the LLD.

### N1b. A copied backup can take over (follow-up to N1, after the ruling)

A side agent noted, and Codex had asked: under N1 (a) anyone holding a readable copy of the backup holds the recovery secret, so they can take the report history (with private and security status) and lock out the real installation. A short merit pass ran before this row (Codex and OpenCode): both reject "keep as ruled". OpenCode adds: make recovery single-use and rotate the secret, keep the claimant's new reports apart until recovery completes, rate-limit attempts, and never treat silence as consent for private or security history.

- (a) [mine, Codex] A one-time recovery code kept outside the backup. At first registration the Feedback settings screen shows a recovery code once, for the operator to save outside the backup (as Keycloak recovery codes). It replaces the secret in the backup. Recovery needs the code. On success the code is used up, a new code is shown, the old client is revoked, and maintainers see the event. Attempts are rate-limited. Lost code: the installation registers as new, with no earlier history; the earlier reports stay with the old record and maintainers still see them.
- (b) [OpenCode] The old client signs the transfer when it is still there. Otherwise a contest window plus a maintainer approval for private and security history.
- (c) Keep N1 (a) as ruled and accept the risk.

## Carried to the LLD and the tests (no ruling)

B4-2 lost-reply test for the acknowledgment. B4-4 table format. B4-5 a test of each host with and without spend data. B4-6 test timeout and cost at session start. B4-8 tests of link expiry, cookie refusal, and referrer and log leaks. B4-14 runner label ties, and unmatched jobs shown in the UI. B4-16 a review of false pauses before any stricter value. B4-19 versioned telemetry names. B4-21 callback and passkey tests again after an address change. U9 role checks, publish audit, unpublish tests. U17 the unreachable and unregistered states. U23 negative tests for the Docker socket, networks, volumes and credentials. H8 digest and architecture checks, and the state when the image cannot be loaded.

## Rulings

Operator answers, 2026-12-05:

- A1: confirmed, all 7 rows as written.
- A2: confirmed, both corrected rows as written.
- A3: confirmed, all 6 rows as written.
- A4: confirmed, all 8 points as written.
- B-group: accepted, all 6 rows as amended (a).
- B4-3: (a), as amended.
- B4-8: (a), second port with the extra headers.
- B4-11: (b), one order per repo.
- B4-16: (b), same call and same result.
- B4-20: (a), subfolders of the chosen data folder.
- C-group: accepted, all 4 rows as amended.
- U4: (a), self-registration with a daily cap, invitation codes as the fallback.
- U8 (+ H5): (b), withdraw locally at once, and on the server at the next contact.
- U10: (a), age.
- U15: (a), 80% of each metered quota.
- U16: (a), stop and mark, keep the reports.
- N1: (a), recovery secret.
- N2: (a), replace with a redacted copy.
- N3: (a), class each number.
- N1b: (a), a one-time recovery code kept outside the backup. It replaces the secret of N1 (a). Asked after the other rulings, on a side agent's note, with its own short merit pass.

Every row of this batch is ruled. Each answer took the marked recommendation. Recorded as D-250 in `decisions-log.md`.
