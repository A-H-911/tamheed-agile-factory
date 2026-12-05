# Tamheed Agile Factory process v1: feedback, boards and metrics

Part of the process model. Read `00-index.md` first for status, precedence and tags.
Update 2026-12-03: Gate A cuts applied in this part (D-227): M-13a. The pilot minute budget of D-227 is in §11.
Update 2026-12-05: §10 now uses the feedback server (D-246). Each changed place carries [D-245] or [D-246].
Update 2026-12-05: the third ruling batch (D-248) is applied to §10. Each changed place carries [D-248].
Update 2026-12-05: the gap rulings of D-249 are applied to §10. Each changed place carries [D-249].
Update 2026-12-05: the batch 4 rulings of D-250 are applied to §10. Each changed place carries [D-250].
Update 2026-12-05: the gap rulings of D-251 are applied to §10. Each changed place carries [D-251].

## 10. Feedback channel

- Feedback is a governed channel. Each feedback the operator accepts as the product owner ships in a release. [D-63] [D-201] [D-227]
- Reports reach the product through the feedback server: a purpose-built server, separate from every installation, that belongs to the product repo. It holds the reports, the triage and the status itself. No report goes to the forge. [D-246]
- An Outbound Feedback item lives in the server catalog, not in a tenant store. An optional Project Ref names the project that raised it. [call C18]
- The Screener builds the bundle (§3.23) and redacts tenant data, paths, tokens and personal data. Work item content never leaves. [D-67] [call C18]
- The operator approves the exact text in the web UI with a fresh sign-in (AP-FILE). A chat approval is not enough. The installation then sends the report to the feedback server with its own client identity. [D-68] [D-245] [D-246]
- An installation registers once at the feedback server after its operator approves. Registration is limited and revocable. [D-246]
- The feedback server's Keycloak issues the installation's identity. After a restore, re-registration recovers access to earlier reports. [D-248] This needs the one-time recovery code. A lost code means a new registration with no earlier history. [D-250]
- The operator starts registration in Settings, and the device grant signs it in. The feedback server creates one client per installation. New registrations per day have a cap. [D-250]
- At first registration the Feedback settings screen shows a one-time recovery code once. The operator keeps it outside the backup. After a restore the code proves that the new registration is the same installation. Recovery uses the code up and shows a new one. It revokes the old client, and maintainers see the event. Attempts are rate-limited. A lost code means a new registration with no earlier history. [D-250]
- Feedback sending is off until the operator turns it on and the installation registers. Turning it off stops dispatch and retries at once and shows pending reports. Sending to a changed destination needs a confirmation [D-248]. The confirmation shows the old and the new address and the number of reports waiting. [D-249]
- A changed server address needs a new registration. A queued report goes only to the destination and security key it was approved for. [D-250]
- After the new registration, the H12 confirmation approves the move of the waiting ordinary reports to the new address. A waiting security report moves only if the key fingerprint is unchanged. A report whose send to the old server had a lost reply is first checked with the old server, so its history does not split. The approved key of a queued report is the approved key file of the release. [D-251]
- A report in Filing Pending can be withdrawn at any time, with sending on or off [D-249] [D-251]. The withdrawal cancels its queued dispatch and retries in the same step. A later status poll never reopens it. If the server refuses the withdrawal, the screen shows "withdrawn here; server withdrawal refused" with a way to resolve it. The withdrawal is local at once. A report that was never sent never leaves the installation. Only when a send was tried and its reply was lost does the installation check the server by request id at the next contact, and only if the server got the report does it also withdraw it there; the screen then says "withdrawn here, and on the server at the next contact". A report that was never sent shows "withdrawn", with no server step. [D-250]
- One mechanism: the maintainers' own installation reports upstream like every other installation. Feedback about a project's own code is ordinary work in that project. [D-248]
- A security report never becomes public. The installation encrypts it to the security public keys that ship in the product repo [D-250], and sends it on a separate route. The private keys never live on the feedback server. [D-69] [D-246]
- A security report takes its own move on the encrypted route, never the ordinary filing move. AP-FILE approves the exact redacted text and the private destination before encryption. A failed encryption or a refused receipt leaves it pending. A retry sends the stored encrypted bytes. [D-248]
- A security report uses the same states as an ordinary report, with its own move on the encrypted route. Only maintainers with the security role see it. Released is set through the maintainer-only record, never through public release notes. [D-249]
- A security report is encrypted in the age format to every key of a versioned key file in the product repo, with two or more security keys. Each release pins the file's fingerprint. The feedback server keeps the ciphertext, its size, time and installation only. The reporting installation sees the ordinary states, privately. [D-250]
- A report refused for a revoked key stays on the installation until the release with the new key is installed. It is then encrypted again under a new request id. [D-250]
- Encrypting it again needs no new AP-FILE approval. It uses only a verified pinned key file. The report's history records the old and the new key fingerprints. Never plaintext, never the old key. [D-251]
- When the key-file check fails, the security report stays unsent with "security key check failed", shown on the health screen. A damaged key file is repaired from the signed bundle. A bad or revoked release key needs a new release. A report is never sent with an untrusted key, and there is no manual export. [D-251]
- A moderated public status page shows only what a maintainer publishes: a short title and the status. Report text, reporter identity and security reports are never public. [D-67] [D-246]
- Only the reporting installation and the maintainers read a private report and its full status. Anyone reads a published title and status. [D-249]
- The feedback server refuses to publish a security report. Unpublish cannot recall copies that someone already saw. [D-250]
- Limits: 256 KB per report and 50 reports per installation per day. Closed reports are kept for good. A total monthly budget, set below the quota of the server's public address, counts what that address meters: requests and outbound bytes, including token calls, public page reads and refusals [D-248]. Near either limit the server refuses new reports with `server busy, try after <date>`. [D-246] [D-248]
- A test exhausts the quota and checks the retry after the reset. [D-248]
- The budget has two limits, each 80% of what the public address meters: requests and outbound bytes. Both are settings. [D-250]
- An installation keeps a refused report and retries, so nothing is lost. Status checks are daily. [D-246]
- The installation keeps a refused 51st report of a day and retries with the same request id at the reset time that the server gives, not at local midnight. The backlog shows. No retry when sending is off or the report is withdrawn. [D-251]
- The notes of a tagged release list the ordinary report ids it fixes. The feedback server reads them and marks each report "released in version X". A security fix is never named publicly. A maintainer-only record links it. [D-246] [D-248]
- The feedback server reads release notes from the product repo's host that the maintainers configure (GitHub or Forgejo), through that host's release API. [D-249]
- While that host is down, the feedback server shows "release status stale since". It never marks Released from notes it could not read. After recovery it reads every release since the last one processed. [D-250]
- The feedback server's statuses map to the Feedback states of §4.23. Filing Pending holds a report that AP-FILE approved and that has no receipt yet. Filed = the server's receipt. Received, Accepted and Declined are statuses that only a maintainer role sets. Declined is a Closed disposition. Released = a tagged release's notes name the report. The reporting installation verifies, reopens or withdraws through the server. The 14-day silence notice stays. An older or repeated status never undoes a newer one. [D-248]
- Verify, reopen and withdraw go through owner-only routes on the feedback server. Each action carries an action id and the status it expects. If a maintainer changed the status first, the action is refused with "status changed, reload". [D-250]
- A revoked installation can send no new report or action. Its earlier reports stay visible to maintainers, marked "from a revoked installation". [D-250]
- Report Id holds the feedback server's stable report id. Advisory Id stays for a real advisory. [D-248]
- A released fix that nobody can re-run stays Released until the operator or a Verifier checks it again. No automatic close. [D-66]
- A Local tool item is never filed. The operator accepts it, and it closes as Retired. A local tool writes only through the server's tools (§3.23). [call C18] [D-140]
- The write scan (§9.2) also runs on the bundle, and the approval screen marks its hits. After sending, the installation cannot recall the report. The brief then tells the operator to rotate the secret. [call C78] [D-246]
- Sending carries a request id. A retry uses the same request id, and the write is idempotent. [D-121 R15] [D-246]
- An identical retry returns the first receipt. Different text under the same request id is refused and needs a new AP-FILE approval and a new request id. [D-248]
- A maintainer can redact a kept report. A record with no content stays: the hash, the actor, the reason and the time. The reporter is notified and told to rotate the secret. Backups and restores apply the redaction. An encrypted security report follows its own offline procedure. [D-248]
- In that procedure a security maintainer decrypts offline, redacts, encrypts the redacted text to the security keys and uploads it. The feedback server replaces the ciphertext and keeps the no-content record. The record goes to the backup destination at once, so a restore applies it. [D-250]
- Product side: the maintainers' installation pulls accepted reports, outbound only, and creates Inbound Feedback items in Proposed in the product's own project. [call C39] [D-246]
- The pull of accepted reports is in v1. Each accepted report is imported once by its stable report id, also after a crash. [D-248]
- The pull reads ordinary reports only, never security reports. The feedback server keeps an accepted report available until the installation confirms a durable import, and sends it again until then. [D-250]
- Inbound text is untrusted. Only a read-only triage agent reads it. The brief shows counts only. [D-121 R14] [D-246]
- Triage converts accepted feedback. Defect becomes a Production Bug. Docs or Friction becomes a Task or Bug. Feature request becomes a requirement story. The new item Derives From the Feedback, which closes as Converted. [call C39]
- Routine accepted feedback ships in the next scheduled release, which the Release Manager prepares. [D-164] [D-227]
- Severity 1 ships in a Hotfix at once. A feature request ships in a normal Release. [D-65] [D-145] [call C32]

## 11. Boards and metrics

- One board per backlog level plus a sprint taskboard. Columns are states, with editable labels in English and Arabic. [D-54] [D-19]
- Resolved shows as "Claimed" and Closed as "Verified". On the taskboard a Task's Closed shows as "Done". [D-54] [call C41]
- Terminal means Closed. Delivered means Closed with a delivery Disposition (Completed or Fixed). Independently verified means delivered, with the Verifier or the operator setting Closed on trusted evidence. [call C41] [D-47]
- The Verified column, verified hours, throughput and release scope count independently verified items only. Other Closed cards show their Disposition. [D-54] [D-143] [call C41]
- Off-backlog types have no board in v1. Closed items are off every board except in the Verified column. A legacy-settled item (§6.5) shows a legacy badge wherever it shows. It is never in the Verified column, verified hours or throughput. Production Bug Triaged sits in the Ready column. [call C41]
- Column WIP limits are advisory. The server enforces one active code claim per session. A `Verifying` claim does not count. [D-49] [D-192 M2] [D-202]
- Each card shows its age: the time since the item entered a state of category In Progress (§3.1). It also shows a target finish time from history. That time is its start plus the 85th percentile cycle time of the last 20 delivered items of its type. With fewer than 5 such items it reads "no data". [D-202] [call C106]
- The board shows the verification queue age against its target, 45 minutes by default (§6.4.1). Over the target, `whats_next` advises waiting or helping, and claims stay allowed. [D-202] [call C106]
- The backlog board and each sprint plan show the current Product Goal (§3.2). [D-201] [call C103]
- A Definition of Done view is generated per type. It lists the Closed rules that already exist: rule T (§7.3), the criteria evidence (§7.3) and the merge verification (§4.3, §6.4.3). It adds no rule. [D-203]
- Swimlanes are derived: Expedite (Severity 1 Bug or Production Bug, unplanned urgent), then one lane per repo. [call C41]
- The web control plane has a phone-friendly approval inbox, reachable through remote access when it is on. Push notifications are optional. [D-131] [D-245]
- A health screen shows mirrors, credentials, forge access, CI, providers, backups, connector enforcement ("soft enforced"), untracked work and the approval queue. [D-121 R8] [call C77] Connector enforcement shows "soft enforced" only for a host with no hooks at all (D-29 level 1), and a quarantined session for an unsupported, older or unlisted host build, or one that fails its enforcement-hook checks (D-252, L1). [D-252]

| Metric | Definition | Tag |
|---|---|---|
| Velocity | verified hours (§2.1), split into new work and rework | [D-77] [D-143] |
| Capacity | hours per member per day, times working days, per sprint | [D-51] |
| Burndown | Remaining Work hours against the baseline, with the capacity line | [D-77] [call C47] |
| Claim debt | Original Estimate hours of members in Resolved at sprint end | [D-77] [call C47] |
| Flow metrics | scope drift, carry-over, cumulative flow, cycle time, lead time from creation, claim-to-verified time, verification failure rate, approval wait, throughput | [call C47] |
| Cost | per agent, item and sprint. Daily and monthly budget per project. Warning at 80%. At 100% paid models stop and local models run until the operator raises it | [D-43] |
| Host cost | included when the connector can read it. The rest is marked "Tamheed Agile Factory only" | [D-53] |

- v1 acceptance runs on two anchors: Tamheed Agile Factory's own next release, and one real tamheed consumer after migration. It fails if operator effort exceeds 30 minutes in any week of the acceptance window, the verification wait fails (below), or any gate passes wrongly. [D-170] [D-181] [D-207]
- Every operator minute counts toward the 30-minute week, except the release audit. The release audit is the operator's check, after each release, of every passed release check and a sample of Closed stories (D-181). It is acceptance instrumentation: it is timed and reported as its own line, with its own limit of 20 minutes per release. [D-194] [D-181] [D-226]
- A release with fewer than five Closed stories audits all of its Closed stories. A bug-only release audits zero stories. Every passed release check is still audited. [D-207]
- Every Verifier-written Test Case that the release uses is audited by the operator when it is readied, besides the sample (§7.4). This audit counts toward the 30-minute week. [D-213] [D-226] [call C120]
- The audit of Verifier-written tests has a per-release cap of 3, set at Gate A on estimates. Above the cap, known-bad checks run on the rest. The first real release times the audit, and the cap comes back to the operator if the real minutes move the week over 30. [D-220] [D-225] [D-226]
- Minutes are counted once per calendar week across both anchors, with a breakdown per anchor and per activity. Every week of the acceptance window must stay at or under 30 minutes. The minute formula is fixed at Gate A, before any measurement. [D-194] [D-207]
- The verification wait uses a fixed cohort of verification requests. It fails when more than half of the cohort already waited more than 1 hour. It reads "insufficient evidence" while requests still pending could change the result. Pending requests stay in the cohort and are never dropped. [D-207] [D-194] [call C120]
- Before the full build, a walking-skeleton pilot runs one story from claim to Closed on Tamheed Agile Factory's own repo. It uses the hooks, the Verifier and the sandbox. [D-190] [D-195]
- The skeleton is real code and is kept. Its own implementation plan is written and approved first. Then it is built, then the pilot runs, then the other implementation plans are written. [D-196]
- The pilot passes when the story needs no more operator answers and minutes than week trace 2 predicts per story. That is about 2 to 3 answers and 5 operator minutes per story. Gate A set that minute budget. The verification wait must be under 1 hour, and nothing may pass wrongly. [D-195] [D-227]
- The trace budget is an estimate from a paper trace. Up to 50% over the budget passes with a review, and the measured numbers reset the budget. More than 50% over, or any wrong pass, stops the full build. [D-205]
- The full build continues only if the pilot passes. The pilot also measures calls and cost per closed story per agent (§2.2). [D-190] [D-195] [D-197]
- The pilot reports each agent it never called as "unexercised", not as zero cost. The cost and quality of such an agent are measured at its first real release, sprint close, retrospective or feedback case. [D-217]
- Every metric shows its population. No members reads "no data", never 0. [D-22]
- The session brief carries at most three metric lines. [D-30] [call C47]
- Control-plane views plus an OpenTelemetry export without titles or text. [D-18] [call C47]
