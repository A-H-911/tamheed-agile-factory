# Views on a feedback channel with no GitHub (row N6)

Recorded 2026-12-05. Read-only answers, kept as evidence. Nothing here is a decision.

## Codex

• Explored
└ Search D-6[789] \||R19|second.*forge in decisions-log.md
  Search security report|private reporting|feedback|maintainer in 04-interfaces.md
  Search security report|private reporting|maintainer label|private security|4.23 in 01-process-model
  + Show details
• 1. Channels without GitHub
All four keep agents proposal-only. The operator approves the exact redacted text and destination in the web UI. Work-item content stays local. Intake treats text as untrusted, limits size and rate, and exposes only IDs and counts in briefs. Only read-only triage sees the text.
Same-server, cross-project. Only users sharing the maintainer’s installation can report. The maintainer enables local intake for the product project. Keycloak identifies the reporter, quotas limit abuse, and a catalog receipt returns status without granting cross-project read access.
Security reports use a security-maintainer-only inbox.
Private server-to-server. Invited installations send outbound requests to a maintainer-run intake endpoint over Tailscale. The maintainer grants each reporter a scoped identity and quota. Clients poll their own receipts. A separate restricted route handles security reports. Tailnet
membership alone confers no filing or triage rights.
Public server-to-server. Any installation whose operator registers with the maintainer’s Keycloak can report. The maintainer exposes only intake and receipt routes over HTTPS, directly or through a tunnel. Apply quotas before triage and moderate before publication. Clients poll per-report
status. Security reports need a confidential route whose proxy and logs exclude report bodies.
Supported self-hosted forge. Anyone with a reporter account on the maintainer’s forge can file. The maintainer exposes the product tracker and uses its account, moderation and rate controls. SP5 polls authorized maintainer events and named releases. Security reports go by hand to a
verified private channel, with an advisory ID recorded locally. If unavailable, the report waits.
2. What changes in the ruled design
Same-server. Ordinary reports are private to the installation. Drop the external filing process, forge token and S5 label test. Keep project isolation and author-only verification, reopening and withdrawal.
Private network. Invitation-only intake changes D-67’s public-channel rule. Replace the forge token with a scoped intake credential held by SP5. Keep the filing process for credential isolation. Replace S5 with a receipt, retry and status-ordering test.
Public endpoint. Public submission alone gives nobody a public issue to find or follow. Rule whether moderated ordinary reports are published. The SP5 credential and S5 changes match private intake.
Self-hosted forge. Keep public ordinary issues, the separate SP5 process and its exclusive reporter token. Replace GitHub-specific S5 with a non-maintainer filing probe on the chosen forge, including form-field detection if a label is lost.
Across channels, retry with the same request ID after a lost acknowledgment. A receipt proves filing. Only an authenticated maintainer signal advances triage, and only a published release naming the fix establishes Released. SP1 rejects stale or duplicate observations. Keep the single 14-
day silence notice and author verification after upgrade.
3. My v1 choice
Use the supported self-hosted forge for the product’s public tracker. It meets the no-GitHub request while preserving public discovery, moderation, release links and reporter ownership. Only the maintainer hosts it. A reporting installation needs one machine and outbound access.
Keep feedback optional. Put the destination, maintainer list and credential controls in the UI. Before enabling filing, test author attribution, maintainer-only transitions, retry after a lost reply, and confidential security handoff on that forge.
Defer custom intake, public tunnels and automatic product-side import. Same-server intake is worth adding only if shared-installation users need it.
4. Three objections to the proposal as stated
1. “On the server” leaves ownership unclear. A component on the user’s server cannot deliver anything until it knows the maintainer’s destination. Exposing every consumer creates inbound access with no delivery benefit.
2. Tailscale membership restricts who can report. A public tunnel admits unsolicited traffic and introduces a third party on the disclosure path. Neither establishes reporter identity, confidential handling or a durable no-fee service.
3. A tunnel delivers bytes. A custom intake still has to implement author ownership, duplicate suppression, moderation, release-linked status and private disclosure. Those obligations remain even with one endpoint.

## OpenCode

1.1) Designs—all transports: AP-FILE approves the exact redacted bundle; the receiver still treats every field as hostile: schema/size/request-id checks, write scan/Screener, quarantine and read-only triage; unscreened or inbound text gets no
agent, approval, process or settings rights.
1.2) Same-server: reporters are operators/projects on the maintainer’s installation; the maintainer runs only the existing server and creates Inbound Feedback by an internal command, with local Keycloak identity and per-project quotas; no new
listener or external spam path.
1.3) Same-server return/security: status returns through linked Outbound/Inbound items and normal journal events; Security feedback goes to a restricted security project/queue, never a public board.
1.4) Private server-to-server: invited installations/operators report through tailnet/Headscale-only HTTPS and ACLs; the maintainer runs intake on the existing server, while consumers need no inbound listener; use per-install Keycloak clients
or mTLS.
1.5) Private return/security: use short-lived audience-scoped tokens, allowlists, replay/idempotency and rate/size limits; consumers poll only their own Request Refs, and security reports use a separate restricted, end-to-end encrypted
endpoint/key, with no public fallback.
1.6) Public server-to-server/tunnel: any enrolled installation can report; anonymous reports, if allowed, enter only a separate moderated quarantine; the maintainer runs intake, tunnel/reverse proxy, public TLS/DNS, monitoring and provider-
account management; consumers stay poll-only.
1.7) Public return/security: no direct anonymous writes: require per-install OIDC credentials, quotas, bot/spam controls and replay protection; status uses authenticated polling of own refs, and security uses a separate encrypted/authenticated
intake or PGP/manual handoff.
1.8) Self-hosted forge: reporters are users granted forge accounts, with public registration only under moderation; the maintainer runs Forgejo/Gitea/GitLab, its DB/backups/TLS and account controls, tailnet-only or public-read; use Keycloak
OIDC and issue-scoped per-user forge tokens.
1.9) Forge return/security: labels/releases return through the existing poller; use a private security repo/issue for the security team, or an encrypted advisory handoff if the forge lacks private vulnerability reporting.
1.10) Manual/other: signed redacted JSON/zip or PGP email lets anyone with the maintainer contact report, with no always-on API; the operator exports after approval, the maintainer screens/imports, status returns by signed receipt/manual
update, and security travels by PGP/private form.
2.1) Kept/lost—same-server/manual: keeps AP-FILE, redaction, idempotency and audit; loses public visibility, the network filer and forge token; S5 becomes N/A, and manual also loses automatic status/release tracking.
2.2) Private/public S2S: keeps the separate SP5 filer/poller, narrow feedback.signal, state machine and retries; the forge token becomes a scoped intake credential, public issue visibility needs a separate page, and S5 becomes API contract
tests.
2.3) Self-hosted forge: keeps most of the ruled design: separate filer/poller, per-user forge token, optional public read, label/release signals and maintainer roles; rerun S5 on the chosen forge and replace GitHub private vulnerability
reporting.
3.1) Build for v1: a generic forge adapter for GitHub plus a Keycloak-OIDC self-hosted Forgejo/Gitea-compatible target, with a same-server shortcut if cheap; it serves remote users, preserves optional public read and reuses the ruled
machinery.
3.2) Defer: custom ngrok/Funnel automation, anonymous Internet intake and a public status site; start tailnet-only or with controlled public read, and keep manual encrypted export as the universal fallback.
4.1) Objection—exposure: only the maintainer should run intake; making every consumer expose a server is unnecessary. Tailscale and ngrok are not equivalent: invited-only/private versus a public hostile endpoint and provider/plan limits.
4.2) Objection—missing contract: enrolment/revocation, spam, status return and private security are not designed; a builder would have to invent them, contrary to D-244.
4.3) Objection—scope: a custom protocol, tunnels, accounts, monitoring and upgrades are more machinery than a forge adapter and put prompt-injection/spam handling on the critical path.

## The tamheed agent

Read only, nothing changed.
(1) How an FB- row reaches the maintainers
- The agent drafts a feedback row in the consumer's package. It starts as Proposed and does not leave the package. The
  operator confirms it with operator_confirm, which makes it Confirmed
  (plugins/tamheed/references/governance.md:183-192).
- Only a confirmed row leaves, through entity_export("feedback.json") into the package's exports/ folder. Exports can
  stay untracked, and the Field project B export folder is never committed (governance.md:191-192; [memory] v6.5.0 round).
- From there a person carries it: the operator works on both sides and hands the export or the field's findings to the
  tamheed session. There is no server call, issue or commit that carries it ([reasoning];
  plans/256-field-round-6.9.0.md:18-25).
- The consumer then marks the row Reported on a commit, for example "Reported on f0d6f636"
  (plans/briefs/field-b-6.9.0.md:135).
  (2) How status gets back to the consumer
- Tamheed records each row as a ruling in a round plan (for example plans/256-*.md:35-47) and ships it in a release.
- A per-field brief (plans/briefs/<field>-<ver>.md) then tells the field agent to set each row to Resolved, with
  resolved_in set to the release version and upstream_ref linking that round plan, on the operator's word
  (field-b-6.9.0.md:133-140).
- Unanswered rows are listed by handoff_emit and by the feedback-unanswered advisory (governance.md:202-205).
  (3) What went wrong with the channel
- Late: Field project B held seven rows at Confirmed that it had not yet exported (plans/256-*.md:21). Every round has needed a
  fresh export pulled first ([memory] v6.6.0 and v6.7.0 rounds, "Step 0 Field project B export").
- Never filed: some problems were only in the field's defects and decisions, not in feedback.jsonl, for example the
  review-page scan cost in DEF-224 and ADR-0052 (plans/165-169-batch-fb026-fb027.md:26). [memory] lessons from v4.13.0
  and v5.8.0: read the field's tables and journal, not only its feedback.
- Before v4.11: feedback came as prose findings files (findings_13 to findings_39 in plans/), and the FB- family replaced
  them.
- Lost or duplicated: no evidence of either. How often: no measured count.
  (4) Server-to-server channel or tenant bridge
- Never built or planned: there is no bridge, tenant or server-to-server match in plans/, docs/ or references/.
- The nearest items:
  - GitHub issue templates, left out of scope as "the operator's call" (plans/015-b9-community-extensibility.md:71);
  - an opt-in GitHub-issues source for adopt, which is not a feedback channel and is not scanned by default
    (plans/048-docs-drift-sweep.md:121-124).
- I found no record of why it was never planned.

# Second round: the separate feedback server (operator direction of 2026-12-05)

The reviewers were given the consolidating agent's reading (a mailbox server), so their agreement counts for less than their objections.

## Codex, round 2

1. Objections to the mailbox
Using one route works for the maintainer reporting on the product from their own installation. It leaves out feedback meant only for a local project owner. The approval screen must name the recipient before anything leaves.
Pulling protects the maintainer’s installation from inbound connections. The mailbox is still public infrastructure. On one machine, give it separate storage and credentials, with no access to repo writes, installation volumes or the Docker socket.
A registration key proves possession. It does not establish authorship, prevent mass signup or recover a reporter’s history after key loss. Those are identity and operating decisions.
A mailbox receipt proves durable filing. A maintainer decision proves acceptance. A published release naming the report proves release. Collapsing those signals gives reporters false progress.
2. Git as the store
Worse. A public branch distributes unreviewed text into clones and makes withdrawal ineffective. A private branch still needs per-reporter access, retry handling and status lookup. Use repo metadata for discovery and release references, and keep report bodies out of Git.
3. Mailbox versus Forgejo on one machine
Forgejo is smaller to build and operate if it already hosts the product repo. It supplies accounts, moderation, issue history and public search. A mailbox has a narrower exposed API but adds software the maintainer must patch, back up and defend.
Forgejo better serves reporters looking for known issues or following fixes. A mailbox better serves reporters who want private ordinary correspondence. Neither forge support nor a tunnel establishes a confidential advisory workflow by itself.
4. Smallest safe mailbox contract
The repo publishes the canonical HTTPS endpoint and security contact. The UI shows the destination and obtains AP-FILE step-up for the exact redacted bundle. Agents may propose. Local-only feedback stays local.
POST /reports stores an opaque ID, reporter subject, request ID, payload digest, approved body and filing time before returning a receipt. Same reporter, request ID and digest returns the original receipt. Changed content returns a conflict.
GET /reports/{id} returns status only to its owner. POST /reports/{id}/actions accepts owner-only withdrawal, verified-after-rerun or reopen, subject to the current state.
GET /intake?after=cursor is maintainer-only. Import by unique mailbox report ID, then advance the cursor after durable commit. A crash and redelivery must create just one Inbound Feedback item.
POST /reports/{id}/events accepts only the maintainer publisher. Record event ID, sequence, transition and release reference. Reject stale transitions, deduplicate retries and retain the existing one-time 14-day silence notice.
Start with plain text, no attachments, a 64 KiB body cap, per-subject and per-IP submission limits, global storage limits and polling backoff. Exclude bodies from logs. Quarantine intake for read-only triage. Expose limits and retention in the settings UI.
For Security, use a separate manual encrypted handoff to named maintainers. Publish a versioned key fingerprint, expiry and rotation procedure. Record only the advisory reference locally. If the key cannot be verified, hold the report.
The public sees the reporting instructions and release references. Report bodies, reporter identities and private statuses stay restricted. Public summaries require a separate publication decision.
5. K1 and D-67
Use the maintainer’s Keycloak issuer for outside reporters. Enrol through its browser flow and bind reports to a stable subject across credential rotation. Give the importer and status publisher scoped service identities. Reject tokens minted by arbitrary reporting installations.
Use five-minute audience-bound machine tokens. A Keycloak-only revoke can take the remaining lifetime. An immediate mailbox deny must be enforced at the mailbox itself. Apply signup limits before issuing credentials.
D-67 requires a public component. A publicly reachable reporting service with open enrolment can satisfy that reading. Owner-only reports change the public-issue visibility of D-68/D-69. Rule that change explicitly. Invitation-only tailnet access cannot serve every reporter.
6. V1 choice
Use the product repo’s Forgejo tracker as the separate feedback server, with outbound-only filing and polling from every installation, including the maintainer’s. Keep the private security handoff. This meets repo ownership without building a second issue system or requiring a second
machine.
If the operator specifically wants ordinary reports private between author and maintainer, choose the mailbox instead. Make that visibility ruling before choosing a tunnel.

## OpenCode, round 2

1.1) Objections: The “mailbox” still needs comments/follow-up, dedupe/search, author verify/reopen/withdraw and notifications; omitting them regresses D-66/D-68/PM §4.23, while a no-triage UI still needs admin/config UI.
1.2) Pull→create→ack→status has no crash/order contract; backup/restore, retention, schema versions, replay and lost acknowledgements can lose or duplicate reports, and “belongs to the repo” names no hosting or on-call owner.
1.3) A reusable registration key invites Sybil/spam and leaves rotation/revocation open; it is not a K1(b) identity, and a separate mailbox needs its own Keycloak/PostgreSQL or difficult federation with every reporter’s realm.
1.4) Funnel/ngrok do not make a public service free or private: Funnel has unsettable bandwidth caps and non-commercial Personal terms; ngrok has account/quota/TOS limits; the mailbox host remains exposed even though Tamheed’s API does not.
1.5) Only the maintainer public encryption key may ship in the repo; private-key custody/rotation, security-status, metadata and log redaction are unspecified, and ordinary plaintext is available to the mailbox and possibly the tunnel
provider.
1.6) The proposal gives the public nothing to search or follow, so it loses D-67’s public-issue behavior and invites duplicates; publication and moderation rules are undecided.
2.1) Git-as-store: worse for raw intake: public history makes redaction, spam removal and purge a history rewrite across clones; private history still needs the same API and gives no public tracker. Its auditability and offline mirror are its
only clear gains.
2.2) It adds serialized pushes, repository bloat, broad write credentials and code-supply-chain risk, with no per-report ACL. Use SQLite/object storage; commit only moderated accepted reports as an optional export.
3.1) Versus Forgejo: Forgejo is smaller to build: accounts, issues, comments, labels, releases, search and permissions already exist. Running is roughly a tie on one machine; the mailbox adds custom admin, backup, key and sync operations,
while Forgejo memory still needs its spike.
3.2) Forgejo has the larger patch surface but mature ACL/moderation and no custom crypto/auth; a minimal mailbox has less code but more bespoke failure modes. Forgejo serves public reporters better; the mailbox is better only when reports must
stay private.
4.1) Smallest mailbox routes: POST /v1/registrations (approved enrolment), POST /v1/reports, GET /v1/reports/{id}, GET /v1/reports?cursor, POST /v1/reports/{id}/events (verify|reopen|withdraw), POST /v1/security-reports; maintainer-only GET /
v1/maintainer/reports?after=seq, POST /v1/maintainer/reports/{id}/ack, POST /v1/maintainer/reports/{id}/status; GET /healthz.
4.2) Records/retry: UNIQUE(reporter_id,request_ref) plus payload hash gives same-body replay/different-body 409; store report sequence/kind/body-or-ciphertext/hash/state/retention and monotonic status events. Pull never deletes; ack after
durable Inbound commit, and SP1 dedupes.
4.3) Limits: 256 KiB JSON, no attachments in v1, default 10 reports/install/day, 60 requests/min/IP, per-install storage quotas, 413/429 with Retry-After, and 30-day post-terminal retention; configure in the existing maintainer UI and encrypt
store/backups.
4.4) Security reports: standard age/PGP ciphertext to a versioned, repo-pinned maintainer public key on a separate route/scope/queue; the private key never lives on the mailbox or in the repo; no public status or body logs, minimal metadata,
security-maintainer-only handling and rotation.
4.5) Public/admin: the public gets docs/schema/keys and, only if D-67 visibility is retained, a moderator-approved redacted ordinary-report/status page; never security, reporter identity, raw payloads or admin. The existing maintainer UI
handles approvals, revocation, quotas, retention, tunnel and key rotation.
5.1) K1(b): use one central feedback Keycloak realm, existing or mailbox-hosted, with an approved client per installation; the one-time key only bootstraps credentials. The mailbox validates issuer/audience/signature and five-minute tokens
offline and keeps a deny list; a Keycloak-only revoke waits ≤5 minutes. Defer federation to every reporter realm.
5.2) D-67: a public endpoint with private reports changes the old public-issue rule. The operator must either accept that narrowing or require the moderated public page; no GitHub is easy, public visibility is not automatic.
6.1) V1 choice: use Forgejo itself as the separate repo-side service in its own Compose project, not a custom mailbox or git store; expose only Forgejo, while the maintainers’ installation pulls issues and pushes labels/releases outbound.
6.2) Our own installation is simply another reporter. Keep the manual encrypted security handoff because Forgejo has no vulnerability API; defer the mailbox until private feedback is explicitly required and its protocol is justified.

## The tamheed agent, round 2

Read only, nothing changed.
(1) What the export holds, and what the maintainers used
- exports/feedback.json has an envelope tamheed_export with: version, package, tool, args, digest, memory_matches_disk,
  count, total, partial. It then holds result.rows (evals/sample-results/lab-tracker/package/exports/feedback.json).
- Each row holds: id, kind, title, detail, workaround, tool_path, tool_or_rule, plugin_version, lifecycle_status,
  confirmed_by, confirmed_at, resolved_in, upstream_ref, recorded_at, custom_attributes and last_referenced
  (db/schema.sql plus the migrations).
- The round plans used id, kind (to set local-tool rows aside as context), and title and detail, paraphrased into rulings
  (plans/256-field-round-6.9.0.md:18-25, :35-47). The plans do not cite workaround, tool_or_rule or plugin_version (no
  evidence of use).
  (2) Context the row did not carry
- The field's own defects and decisions, for example DEF-224, ADR-0052 and DEC-242
  (plans/165-169-batch-fb026-fb027.md:26).
- The field's journal, for which brief classes held (PE-1547, same file :29).
- The field's actual rows, to size a fix, for example "In Field project B: RISK-013 only" (plans/256-*.md:46).
- The client version the field really ran, which differed from the version it reported (FB-026, plans/165-*.md:20).
- Measurements of the field package's size and shape ([memory] v6.6.0 round, "Field project A size measurement").
  (3) Would automatic sending after confirm have helped?
- Yes for the late case: it closes the gap between Confirmed and the export, where Field project B held seven rows
  (plans/256-*.md:21).
- It still misses rows left at Proposed, because the operator's word is the gate (governance.md:188-190).
- It also misses problems that were never filed as feedback, like DEF-224, and side scripts that only show up as
  local-tool rows. Field project B had 19 of those, held as context (plans/256-*.md:24).
- Possible triggers [reasoning]:
  - offer a draft FB row when a DEF, ADR or DEC row names a tamheed tool or skill;
  - offer one when the same tool refusal repeats in a session;
  - offer one when a local-tool row is created.
  - The existing feedback-unanswered advisory only covers rows already filed.
    (4) Volume and size
- Rows per field per round: 6.9.0 had Field project A 4 and Field project B 7 (plans/256-*.md:18-24). 6.5.0 had Field project A 3 and Field project B 11, 6.7.0 had
  Field project B 6, and 5.8.0 had Field project A 2 ([memory] round records). That is roughly 2 to 11 actionable rows, plus up to about 20
  local-tool rows.
- Row size: the lab sample rows are 466 and 1,115 bytes (evals/sample-results/lab-tracker/package/data/feedback.jsonl).
  There is no field row-size evidence in this repo.
- A quick search found no length cap on detail.
