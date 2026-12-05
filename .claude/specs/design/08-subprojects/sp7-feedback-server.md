# SP7 feedback server: design

Status: DRAFT for the operator, revision 2. Revision 2 applies D-248. Step 3 of PD H.6.
Template: `00-template.md`. Flows: `00-flow-register.md`. Coverage lists: `00-completeness.md`.
This design cites rules. It restates none. `[new Un]` marks a sentence that no source supports. Section 8 holds row Un of this design.
SP7 is the sub-project that the operator added on 2026-12-05 (D-246, N6 owner). The decision log wins over this design (PD 00).

## Sources and citation form

| Short form | Source |
|---|---|
| (D-246, N6) | The Rulings line "N6" of `../11-constraints/batch.md` that chose the custom feedback server. It is not the earlier "N6" line that reads "NOT ruled" |
| (D-246, N6 x) | The Rulings line "N6, x" of `../11-constraints/batch.md`, for example "N6, identity" or "N6, quota guard" |
| (D-245, Kn), (D-245, Ln), (D-245, Mn), (D-245, Nn), (D-245, Sn), (D-245, Un), (D-245, Xn) | A Rulings line of the same file, for the rest of that batch. (D-245, U2) is batch row U2, never row U2 of this design |
| Qn, Rn of D-240 and D-241 | Rows of `reviews/consolidated-batch.md`, ruled by D-240 and D-241 |
| (D-248, Xn) | Row Xn of the Rulings section of `../11-constraints/batch3.md` (operator, 2026-12-05). Its ids C1 to C13, F1 to F8 and G1 to G30 are never rows of this design |
| Facts E | `../11-constraints/facts.md` section E |
| Views | `../11-constraints/feedback-channel-views.md`. Evidence only, never a rule |

- `../../decisions-log.md` holds rows D-245 and D-246. The batch file holds the ruled text of each line.
- A bare Un, or `[new Un]`, is a row of section 8 of this design.
- PD C.8 steps already carry D-246. This design cites them by step number.
- Every other citation form follows `00-template.md`.
- The earlier filing design is `sp5-migration-feedback.md` (FL-26, FL-53, FL-56). (D-246, N6) replaces its forge parts. FL-65 and FL-66 replace FL-26 and FL-56. This design reads it only for what the rulings keep.

## 1. Scope

### 1.1 What SP7 builds

| Part | What SP7 does | Where the rule lives | Decisions |
|---|---|---|---|
| Feedback server | A purpose-built server, separate from every installation, that belongs to the product repo. It holds the reports, the triage and the status | (D-246, N6) | D-246 |
| Report intake | Takes an ordinary report from a registered installation. SP7 owns the server contract (D-248, F2). An identical retry returns the first receipt. Different text under the same request id is refused and needs a new AP-FILE approval and a new request id (D-248, F7). The routes and the records are open [new U3] | (D-246, N6), PM §4.23 | D-246, D-121 R15, D-248 |
| Security intake | Takes a security report on a separate route, as ciphertext to the maintainer public key that ships in the product repo. The private key never lives on the feedback server. A security report takes its own move on the encrypted route on the installation, never the ordinary filing move (D-248, C11). An encrypted security report retries its stored encrypted bytes (D-248, F7) | (D-246, N6 security) | D-246, D-248 |
| Identity | Its own Keycloak and its own PostgreSQL. An installation registers once after its operator approves, and gets its own client identity. Maintainers sign in to the triage UI through that Keycloak. Registration is limited and revocable. The feedback server's Keycloak issues the installation's identity. After a restore, re-registration recovers access to earlier reports (D-248, F2). When the operator hosts it on the same machine, two separate Keycloak servers stay for the pilot (D-248, F8) | (D-246, N6 identity), (D-245, K1) | D-246, D-245, D-248 |
| Triage UI | Maintainers triage reports and set their status. Received, Accepted and Declined are statuses that only a maintainer role sets. Declined is a Closed disposition (D-248, F1). The roles are open [new U5] | (D-246, N6), (D-246, N6 identity) | D-246, D-248 |
| Status | The server holds the status of each report. An installation checks the status of its own reports daily. The states are the PM §4.23 states plus "filing pending". Filed is the server's receipt. Released means that a tagged release's notes name the report. The reporting installation verifies, reopens or withdraws through the server. An older or repeated status never undoes a newer one (D-248, F1). A security report uses the same states as an ordinary report, with its own move on the encrypted route. Only maintainers with the security role see it. Released is set through the maintainer-only record, never through public release notes (D-249, H4). Only the reporting installation and the maintainers read a private report and its full status. Anyone reads a published title and status (D-249, H6) | (D-246, N6), (D-246, N6 quota guard) | D-246, D-248 |
| Public status page | A moderated page. It shows only what a maintainer publishes: a short title and the status. Report text, reporter identity and security reports are never public. D-67 holds | (D-246, N6 public view) | D-246, D-67 |
| Release reader | Reads the product repo's release tags. Marks a report "released in version X" when a release names it. The notes of a tagged release list the ordinary report ids it fixes, and the feedback server reads them. A security fix is never named publicly: a maintainer-only record links it (D-248, C12). The feedback server reads release notes from the product repo's host that the maintainers configure (GitHub or Forgejo), through that host's release API (D-249, H7) | (D-246, N6), (D-246, N6 to work) | D-246, D-245 (N3), D-248 |
| Pull route | Gives accepted reports to the maintainers' installation, which pulls them outbound only. The pull is in v1. Each accepted report is imported once by its stable report id, also after a crash (D-248, C10) | (D-246, N6 to work) | D-246, D-248 |
| Limits | 256 KB per report. 50 reports per installation per day. Closed reports are kept for good. Each limit is a setting in the feedback server's UI | (D-246, N6 limits) | D-246, D-242 (constraint 3) |
| Quota guard | A total monthly budget below the quota of the public address. It counts reports, status checks, page views and sign-ins. Near the budget the server refuses new reports with a retry date. The budget counts what the public address meters: requests and outbound bytes, including token calls, public page reads and refusals. It refuses new reports near either limit (D-248, F4). The exact number is open [new U15] | (D-246, N6 quota guard) | D-246, D-248 |
| Hosting contract | The design needs only an always-on Docker host with a public HTTPS name. The maintainers choose the place | (D-246, N6 hosting) | D-246 |
| The operator's own host | The operator's machine, reached through ngrok's free plan (Facts E). Browser visitors see ngrok's warning page first. Page views count against the quota. The warning page does not affect report sending. The quota guard still refuses new reports near the monthly budget (D-246, N6 quota guard) | (D-246, N6 own host), (D-246, N6 own host confirmed) | D-246 |
| Settings and admin screens | The limits and the monthly budget are settings in the feedback server's UI. The screens are in English and Arabic (D-19). They wrap the Keycloak actions that a maintainer needs, so that the maintainer does not open the Keycloak console (D-245, U1). The feedback-specific screen inventory is open [new U20] | (D-246, N6 limits), (D-246, N6 quota guard) | D-246 |
| Redaction | A maintainer can redact a kept report. A record with no content stays (hash, actor, reason, time). The reporter is notified and told to rotate the secret. Backups and restores apply the redaction. An encrypted security report follows its own offline procedure | (D-248, C13) | D-248 |
| Backups | Backups of the server's store and its Keycloak are open [new U14]. Backups and restores apply a redaction (D-248, C13) | (D-248, C13) | D-248 |
| Docs and tests | Guides for maintainers who host a feedback server, in English and Arabic (D-19) | D-19 | D-19 |

### 1.2 What SP7 does not build

| Part | Owner | Flow or source |
|---|---|---|
| Outbound Feedback items, `feedback_propose`, AP-FILE records, the moves of PM §4.23 | SP1 | FL-07, FL-66, PM §4.23, §9.1 |
| The bundle and its redaction | SP2 Screener | FL-25, PM §10 |
| The installation-side filing component: filing, security encryption, status checks, reporter actions, its credential | SP1 owns the sender: transport and state. SP2 builds and screens the report text. SP4 owns the screens. The feedback server's Keycloak issues the installation's identity (D-248, F2) | FL-53, FL-65 to FL-68 |
| The installation's Feedback settings screen and AP-FILE review | SP4 UI behind the SP1 surface. The screen content is open [new U17] | FL-20, FL-53 |
| Creating Inbound Feedback items in the product's own project from pulled reports | SP1 owns the pull, in v1 (D-248, F2, C10) | (D-246, N6 to work), PM §10 |
| Triage of Inbound items inside the product's project, and their conversion | SP2 read-only triage agent, SP1 moves | PM §10 ([call C39]), D-121 R14 |
| Release notes | SP2 Release Manager (PD C.8 step 14). The notes of a tagged release list the ordinary report ids it fixes. A security fix is never named publicly (D-248, C12) | PM §10, PD C.8 |
| The tamheed import tool | SP5, as a separate tool | (D-245, S8), (D-246, N6 owner) |
| Feedback inside one installation, to its own project owner | None. "Inside one installation" means the maintainers' own installation reports upstream like every other. One mechanism. Feedback about a project's own code is ordinary work in that project (D-248, F3) | batch.md line "N6, intent" |
| The container image and its signed release | SP6 builds the release bundle. The feedback server image ships in the same signed bundle (D-249, H8) | FL-43 |

## 2. Dependencies

### 2.1 Sub-projects

| Sub-project | SP7 needs | SP7 gives | Flows |
|---|---|---|---|
| SP1 | Outbound items with the exact AP-FILE text and its request id. The move logic of PM §4.23 on each observed status (D-240 Q14). The sender and the pull: transport and state (D-248, F2). The pull in v1, one import per stable report id (D-248, C10) | Status observations that the installation reads through FL-66. The server contract (D-248, F2) | FL-07, FL-65 to FL-69 |
| SP2 | The redacted bundle. SP2 builds and screens the report text (D-248, F2). The Screener and the read-only triage agent on Inbound text in the maintainers' installation | Report text, as untrusted input (D-121 R14) | FL-25 |
| SP4 | The installation's Feedback settings and the AP-FILE screen. SP4 owns the screens (D-248, F2). The screen content is open [new U17] | The registration, limit and refusal messages to show [new U3] | FL-20, FL-53 |
| SP1, the owner of U1 (D-248, F2) | The installation-side sender and pull | The server contract [new U3] | FL-53, FL-65 to FL-69 |
| SP6 | The maintainer public key in the product repo, and the pinned key fingerprint in each release [new U10]. The feedback server image, which ships in the same signed bundle (D-249, H8) | The image and its deploy guide | FL-43 |
| External: the product repo and its forge | Release notes, read through the release API of the host that the maintainers configure (GitHub or Forgejo) (D-249, H7) | none | none |
| External: the public address (for the operator: ngrok) | A public HTTPS name (D-246, N6 hosting) | none | none |

### 2.2 Spikes

| Spike | What it settles in SP7 | Gates |
|---|---|---|
| S5 GitHub issue label retention | Removed by (D-246, N6). SP7 has no labels | none |
| The quota spike: what ngrok does at its monthly quota | Ruled by (D-246, N6 quota guard). It is spike S19 of PD H.4. Facts E lists it as "needs a hands-on test". The quota guard is always on. It is not the spike's fallback. A test exhausts the quota and checks the retry after the reset (D-248, F4). S19 runs with the other spikes, before the LLD (D-249, H8) | Before the LLD (D-249, H8) |
| A probe of a second Keycloak and PostgreSQL on the operator's one machine | Memory and start time beside the installation's own Keycloak. Facts A gives about 1250 MB base for each Keycloak instance [new U25]. Two separate Keycloak servers stay for the pilot. A test runs public sign-ins and a backup while a local hook and an approval run, and checks that ngrok reaches neither admin console. If the machine cannot carry it, the feedback stack moves to another host, never to a weaker identity setup (D-248, F8). SP7 owns this load test of two Keycloak servers on one machine, with SP6 (D-249, H13) | Open [new U25] |

- (D-245, L1) runs the spikes before the LLD. SP7's LLD waits for the quota spike.

## 3. Data owned

### 3.1 Owned: SP7 defines, writes and versions

| Data | Holds | Source |
|---|---|---|
| Report record | The approved redacted text, the request id, the installation identity, the filing time, the status. A Report Id (D-248, F1). Up to 256 KB. A closed report is kept for good. The field list is open | (D-246, N6), (D-246, N6 limits), D-121 R15. Fields [new U3] |
| Security report record | Ciphertext only, on its own route. The metadata it keeps is open | (D-246, N6 security). Metadata [new U11] |
| Status history | Each status change, its actor and time, and "released in version X". An older or repeated status never undoes a newer one (D-248, F1) | (D-246, N6), (D-246, N6 to work), (D-248, F1) |
| Triage records | Maintainer decisions on each report: Received, Accepted, Declined | (D-246, N6), (D-248, F1) |
| Public status entries | A short title and the status, only when a maintainer publishes them | (D-246, N6 public view). Publication [new U9] |
| Registrations | One client identity per installation, with its revocation state | (D-246, N6 identity). Method and cap [new U4] |
| Maintainer accounts and roles | In the server's own Keycloak | (D-246, N6 identity). Roles [new U5] |
| Settings | The two limits and the monthly budget | (D-246, N6 limits), (D-246, N6 quota guard). Budget number [new U15] |
| Counters | Reports per installation per day. Monthly use against the budget: requests and outbound bytes (D-248, F4) | (D-246, N6 limits), (D-246, N6 quota guard) |
| Pull position of the maintainers' installation | What it has taken and confirmed | (D-246, N6 to work). Form [new U3] |

| Release observations | The tag or release read, and the reports it named | (D-246, N6 to work). Read through the host's release API (D-249, H7) |
| Redaction records | A record with no content for each redaction: hash, actor, reason, time | (D-248, C13) |
| Security fix links | A maintainer-only record that links a security fix | (D-248, C12) |

- The server language, the framework and the store schema are open [new U26].

### 3.2 Read only or held for others

| Data | Owner | What SP7 does with it |
|---|---|---|
| Release tags and release notes of the product repo | External forge | Reads them through the release API of the host that the maintainers configure, to mark "released in version X" (D-246, N6 to work), (D-249, H7) |
| The maintainer public key | The product repo | Publishes nothing. The installation reads it (D-246, N6 security). Rotation [new U10] |
| Outbound Feedback items, AP-FILE records, the request id | SP1 on each installation | Receives only the approved text and the request id [new U3] |
| The installation's client credential | The installation. Where it is stored is open | Verifies the tokens that its own Keycloak issued [new U22] |

## 4. Flows

### 4.1 Register flows that SP7 touches

Register revision 5 gives SP7 FL-65 to FL-70. It reverses FL-26 and FL-56 (D-246). FL-53 has the SP1 surface as owner, and SP4 builds its screens. The rows below record what changed in the flows that SP7 touches.

| Flow | What changes | Source |
|---|---|---|
| FL-07 | No change. An Outbound item starts each report | PM §10, F.2.7 |
| FL-20 | The installation's Feedback area gains the registration and the feedback server settings | [new U17] |
| FL-43 | The feedback server image ships in the same signed bundle | (D-249, H8) |
| FL-26 | Reversed by D-246. FL-65 (report) and FL-66 (status check) replace it. No operator forge token. The installation files with its client identity. SP1 owns the installation side (D-248, F2) | (D-246, N6), (D-246, N6 identity), (D-248, F2) |
| FL-53 | The security handoff is no longer manual. The installation encrypts and sends on a separate route (FL-68). A security report takes its own move on the encrypted route, never the ordinary filing move. AP-FILE approves the exact redacted text and the private destination before encryption | (D-246, N6 security), (D-248, C11) |
| FL-56 | Reversed by D-246. FL-66 replaces it: a signal is a status that the feedback server reports, not a forge label or comment. SP1 still validates and moves (D-240 Q14). Only a maintainer role sets Received, Accepted and Declined (D-248, F1) | (D-246, N6), (D-248, F1) |
| FL-25 | Pulled Inbound text reaches the Screener in the maintainers' installation | PM §10, D-121 R14, PD G.3 (D-240) |

### 4.2 New cross-project flows (descriptions, no ids)

| Flow | Producer | Consumer | Description | Source |
|---|---|---|---|---|
| Registration | Installation | SP7 | The installation's operator approves. The installation registers once and gets its own client identity. A maintainer can revoke it | (D-246, N6 identity). Method and cap [new U4] |
| Report filing | Installation sender (SP1, D-248 F2) | SP7 report route | Sends the exact text that AP-FILE approved, with its request id. A retry with the same id gives one report. An identical retry returns the first receipt (D-248, F7) | (D-246, N6), (D-245, X2), PM §9.1, D-121 R15. Contract [new U3] |
| Refusal and retry | SP7 | Installation | Near the budget the server refuses with a retry date. The installation keeps the report and retries | (D-246, N6 quota guard) |
| Security report | Installation | SP7 security route | Ciphertext to the maintainer public key, on a separate route. The security report takes its own move, never the ordinary filing move (D-248, C11) | (D-246, N6 security), (D-248, C11). Format [new U10] |
| Status check | Installation | SP7 | Daily. The installation passes each new status to SP1 as an observation. An older or repeated status never undoes a newer one (D-248, F1) | (D-246, N6 quota guard), D-240 Q14, (D-248, F1). Read access (D-249, H6) |
| Reporter actions | Installation | SP7 | Withdraw, verified after a re-run, reopen. The reporting installation does them through the server (D-248, F1) | PM §4.23, (D-248, F1). Server side [new U8] |
| Triage | Maintainers in a browser | SP7 | Sign-in through SP7's Keycloak. Status changes. Through ngrok, the browser sees the warning page first | (D-246, N6 identity), (D-246, N6 own host confirmed), (D-248, F1). Only a maintainer role sets Received, Accepted and Declined |
| Pull of accepted reports | Maintainers' installation (SP1, D-248 F2) | SP7 pull route | Outbound only. Creates Inbound Feedback items in the product's project. In v1. Each accepted report is imported once by its stable report id, also after a crash | (D-246, N6 to work), (D-248, C10). Contract [new U3] |
| Release read | SP7 | External forge | Reads the notes of a tagged release, which list the ordinary report ids it fixes. Marks reports "released in version X" | (D-246, N6 to work), (D-248, C12). Method [new U13] |
| Public page | SP7 | Public browsers | Shows the published title and status only | (D-246, N6 public view). Publication [new U9] |
| Security report retrieval | SP7 | Maintainers | Ciphertext leaves for decryption away from the server | (D-246, N6 security). Method [new U11] |

## 5. Failure behaviour per boundary

| Boundary | Failure | Rule |
|---|---|---|
| Any SP7 boundary | Refuse with the rule, the boundary and a next step | D-121 R8 is the product's refusal rule. Its reach to SP7 is open [new U3] |
| Report route | A body over 256 KB | Refused (D-246, N6 limits). Form [new U3] |
| Report route | The 51st report of an installation in one day | Refused (D-246, N6 limits). Whether the installation keeps and retries it is open [new U3] |
| Report route | Use near the monthly budget | Refused with "feedback server full, retry after <date>". The installation keeps the report and retries (D-246, N6 quota guard) |
| Report route | Lost response | The installation retries with the same request id. One report results (D-121 R15). An identical retry returns the first receipt (D-248, F7). The item stays Proposed (filing pending) (PM §4.23, D-248 F1) |
| Report route | Same request id with different text | Refused. The new text needs a new AP-FILE approval and a new request id (D-248, F7) |
| Report route | An unregistered or revoked installation | Refused (D-246, N6 identity). Form [new U3] |
| Server or public address unreachable | Filing or status check fails | The report waits in Proposed (filing pending) (PM §4.23). The installation's health screen shows it [new U17] |
| Public address quota | Quota used up | The quota spike measures the behaviour (D-246, N6 quota guard). The budget refuses new reports near either the request limit or the byte limit. A test exhausts the quota and checks the retry after the reset (D-248, F4) |
| SP7 Keycloak | Down | Registration, token requests and maintainer sign-in fail. Report handling then is open [new U22] |
| Status check | No status change | After 14 days the operator is told once (PM §4.23, D-240 (SP5 U18)). The 14-day silence notice stays (D-248, F1) |
| Status check | A status from anyone but a signed-in maintainer | Only a maintainer role sets Received, Accepted and Declined (D-248, F1) |
| Reporter action | From an installation that did not file the report | The reporting installation acts through the server (D-248, F1). The refusal of another installation is open [new U8] |
| Security route | The installation cannot verify the key | Open [new U11] |
| Security route | The report reaches the ordinary route | Never: a separate route (D-246, N6 security). A security report never takes the ordinary filing move (D-248, C11). The check is open [new U11] |
| Security route | Encryption fails on the installation, or the server refuses the receipt | The report stays pending. A retry sends the stored encrypted bytes (D-248, C11, F7) |
| Pull route | Crash after the Inbound item is created and before the confirm | Each accepted report is imported once by its stable report id (D-248, C10). The confirm form is open [new U3] |
| Release reader | Forge unreachable or tag unreadable | Open [new U13] |
| Stored report | Holds a secret or personal data | Closed reports are kept for good (D-246, N6 limits). A maintainer can redact a kept report. A record with no content stays. The reporter is notified and told to rotate the secret. An encrypted security report follows its own offline procedure (D-248, C13) |
| Store or Keycloak loss | Disk or host loss | Open [new U14] |

## 6. Security boundary

### 6.1 Walls, tokens and identities

| Wall or identity | SP7 enforces | Source |
|---|---|---|
| Separation from installations | The feedback server belongs to no installation. Two separate Keycloak servers stay for the pilot. ngrok reaches neither admin console (D-248, F8) | (D-246, N6), (D-248, F8). Separation on a shared machine [new U23] |
| Installation client identity | One per installation, from SP7's Keycloak, limited and revocable. SP1 holds the client on the installation (D-248, F2) | (D-246, N6 identity), (D-245, K1), (D-248, F2). Token life and revocation [new U22] |
| Maintainer sign-in | Through SP7's Keycloak | (D-246, N6 identity). Factors and roles [new U5] |
| Maintainers' installation pull identity | Open | [new U5] |
| Release reader credential | Open | [new U13] |
| Public view | Only maintainer-published titles and statuses | (D-246, N6 public view) |
| Security reports | Ciphertext only. The private key never lives on the server | (D-246, N6 security) |
| Limits and budget | Per installation, per day, per month | (D-246, N6 limits), (D-246, N6 quota guard) |
| AP-FILE on the installation | The exact text, with a fresh sign-in by step-up | (D-245, X2), (D-245, K7), PM §9.1 |
| Feedback wall | Work item content never leaves in a bundle | PD G.1, D-67, [call C18] |
| Report text in SP7 and in the maintainers' installation | Untrusted. Only a read-only triage agent reads it on the installation | D-121 R14, PM §10, PD G.3 (D-240). Rendering in the triage UI [new U24] |
| Logs | Report bodies stay out of logs | [new U24] |
| Upgrade path | "Released in version X" names a version only. The upgrade comes through the release channels, never from a link in a report | PD C.8 step 19, [call C18] |

### 6.2 G.3 threat rows

| Row | SP7 control | Source |
|---|---|---|
| T-21 Spoofed feedback status | As PD G.3: the feedback server reads "released" from the repo's release tags. Only maintainers sign in to the triage UI, through the feedback server's Keycloak. Only a maintainer role sets Received, Accepted and Declined. An older or repeated status never undoes a newer one (D-248, F1). The release notes list the ordinary report ids (D-248, C12) | PD G.3, (D-246, N6), (D-246, N6 identity), (D-248, F1, C12) |
| T-01 Untrusted text steers an agent | Report text gets no rights on either side | D-121 R14 |
| T-22 Network exposure | The rule binds the installation's listener. The feedback server has a public address. D-160 changes: the installation listens on localhost by default, and on the chosen private network address only when remote access is on (D-248, C9). ngrok reaches neither admin console (D-248, F8) | D-160, (D-246, N6 hosting), (D-248, C9, F8). [new U23] |
| T-20 Secret in the record | A maintainer can redact a kept report, and the reporter is told to rotate the secret | (D-248, C13) |
| Spam and abuse (no G.3 row) | Registration cap, per-installation limits, budget | (D-246, N6 identity), (D-246, N6 limits). More controls [new U16] |

## 7. Acceptance tests

| Test | Expected outcome | Source |
|---|---|---|
| Registration needs approval [new U18] | An installation with no operator approval gets no client identity | (D-246, N6 identity) |
| Revoked installation [new U18] | A revoked installation's report is refused | (D-246, N6 identity) |
| Size limit [new U18] | A report over 256 KB is refused | (D-246, N6 limits) |
| Daily limit [new U18] | The 51st report of one installation in one day is refused | (D-246, N6 limits) |
| Limits in the UI [new U18] | A maintainer changes each limit and the budget in the feedback server's UI | (D-246, N6 limits), (D-246, N6 quota guard) |
| Budget refusal [new U18] | Near the budget a report is refused with a retry date. The installation keeps it and files it after that date | (D-246, N6 quota guard) |
| Daily status checks [new U18] | An installation makes no more than one status check round per day | (D-246, N6 quota guard) |
| Quota spike [new U18] | The behaviour of ngrok at its monthly quota is measured and recorded. A test exhausts the quota and checks the retry after the reset | (D-246, N6 quota guard), (D-248, F4) |
| Retry after a lost response [new U18] | One report, not two. An identical retry returns the first receipt | D-121 R15, (D-248, F7) |
| Exact text [new U18] | A text that differs from the AP-FILE text needs a new approval. Different text under the same request id is refused | PM §9.1, (D-245, X2), (D-248, F7) |
| Security route [new U18] | The server holds only ciphertext. No private key is on the server. The ordinary route never carries a security report | (D-246, N6 security) |
| Public page [new U18] | It shows only published titles and statuses. No report text, reporter identity or security report | (D-246, N6 public view) |
| Released [new U18] | A release whose notes list a report id marks it "released in version X". The installation moves the item to Released. A security fix is never named publicly | (D-246, N6 to work), PM §4.23, (D-248, C12) |
| Pull once [new U18] | A crash and a redelivery during the pull give one Inbound item. Each accepted report is imported once by its stable report id | (D-246, N6 to work), D-121 R15, (D-248, C10) |
| Closed kept [new U18] | A closed report stays in the store | (D-246, N6 limits) |
| Silence notice [new U18] | 14 days with no status change tell the operator once | PM §4.23, D-240 (SP5 U18) |
| Spoofed status [new U18] | A status from a non-maintainer changes nothing on the installation. An older or repeated status never undoes a newer one | (D-248, F1) |
| Foreign actions [new U18] | An installation cannot read or act on a report that it did not file | (D-249, H6) [new U8] |
| Restore drill [new U18] | The store and the Keycloak of SP7 restore from a backup | [new U14] |
| Separation [new U18] | The feedback server reaches no installation volume, credential or Docker socket on a shared machine [new U23]. Public sign-ins and a backup run while a local hook and an approval run, and ngrok reaches neither admin console (D-248, F8) | [new U23], (D-248, F8) |
| Redaction | A redacted report keeps a record with no content. The reporter is notified. A restore applies the redaction | (D-248, C13) |
| H5-15 Feedback server end to end | As PD H.5 row H5-15, the SP7 exit test in M5: registration, report, triage, pull, released from release notes, daily status return, and a security report that never shows on the public page | (D-248, F6) |

## 8. Unresolved decisions

### 8.1 Operator's

| Id | Item | Options | Recommendation |
|---|---|---|---|
| U1 | Owner of the installation-side filing component: filing, security encryption, status checks, reporter actions, the client credential | (a) SP5 keeps it, as D-237 (SP1 U6) gave the forge filing component to SP5. (b) SP7 builds it as a client part that SP6 ships in the installation. (c) SP1 builds it | (a): (D-246, N6 owner) keeps the product side with its current owners. Ruled by D-248 (F2): SP1 owns the sender and the pull, transport and state. SP2 builds and screens the report text. SP4 owns the screens. SP7 owns the server contract. The feedback server's Keycloak issues the installation's identity. After a restore, re-registration recovers access to earlier reports |
| U2 | Owner and timing of the pull into the maintainers' installation, which creates Inbound items | (a) SP1 builds the pull as an intake adapter in v1. This changes the "after v1" of PM §10 ([call C39]). (b) SP5 builds it in v1. (c) After v1, as PM §10 says | (a): Inbound items live in SP1, and (D-246, N6 to work) needs a working loop. Ruled by D-248 (F2, C10): SP1 owns the pull, transport and state. The pull of accepted reports is in v1. Each accepted report is imported once by its stable report id, also after a crash |
| U3 | The server contract: routes, records, refusal form, request-id rules, the pull confirm | (a) SP7 owns one versioned HTTPS JSON contract in a new PD F section. The LLD lists the routes under L2. (b) The contract joins PD F.9 under the owner of U1 | (a): the server is a separate product part with its own owner. Open. D-248 (F2) states that SP7 owns the server contract. D-248 (F7) states the request-id rule. The form and the place of the contract stay open |
| U4 | How an installation registers, and how registration is limited | (a) The device authorization grant from the installation's settings screen. Automatic approval up to a daily cap. Maintainers revoke. (b) Each registration waits for a maintainer's approval. (c) A maintainer issues an invitation code | (a): anybody can report (D-242 constraint 2) with no maintainer on the path. Facts A: Keycloak supports the device grant |
| U5 | Who may triage: maintainer roles, factors, the first maintainer, the pull identity | (a) A "maintainer" role and a "security maintainer" role in SP7's realm. The first maintainer comes from a single-use setup code, as (D-245, U2) rules for an installation. Factors as (D-245, K8). The maintainers' installation pulls as a service client with a pull-only role. (b) One maintainer account only, as (D-245, K9) rules for an installation | (a): a product repo can have several maintainers, and the pull needs no human |
| U6 | The triage workflow and the status set | (a) Statuses that map one to one to PM §4.23: Received, Accepted, Declined, Released, plus Duplicate. Each change records its maintainer. (b) Free labels that maintainers define | (a): SP1 validates each observation against PM §4.23 (D-240 Q14). Ruled by D-248 (F1): keep the PM §4.23 states and add "filing pending". Filed is the server's receipt. Received, Accepted and Declined are statuses that only a maintainer role sets. Declined is a Closed disposition. Released means that a tagged release's notes name the report. The 14-day silence notice stays. A new Report Id field. Advisory Id stays for a real advisory. Security reports have their own states. An older or repeated status never undoes a newer one. D-249 (H4) changes this: a security report uses the same states as an ordinary report. No ruling adds Duplicate |
| U7 | What counts as a signal, and who may read a status, after (D-246, N6) reverses D-68 | (a) Only a status change by a signed-in maintainer is a signal. Only the installation that filed a report reads the private report and its full status detail. The public status page still shows a published title and status (D-246, N6 public view). (b) As (a), and any registered installation reads every full status | (a): it keeps the PM §4.23 trust rule ([call C18]) and keeps reports private. Ruled by D-248 (F1) for the signal: only a maintainer role sets Received, Accepted and Declined. Released comes from a tagged release's notes. An older or repeated status never undoes a newer one. Ruled by D-249 (H6): only the reporting installation and the maintainers read a private report and its full status. Anyone reads a published title and status |
| U8 | Reporter actions: withdraw, verified after a re-run, reopen | (a) Owner-only action routes on the server. The installation's operator acts in its Feedback area, and SP1 makes the PM §4.23 move. (b) Withdraw only on the server. Verify and reopen stay local to the installation | (a): maintainers then see the author's verify and reopen (D-66). Open. D-248 (F1) states that the reporting installation verifies, reopens or withdraws through the server |
| U9 | How a maintainer publishes a public status line | (a) A publish action per report, with a title that the maintainer writes. Unpublish at any time. (b) Publish only on Accepted, with a maintainer-written title | (a): (D-246, N6 public view) allows any status |
| U10 | Encryption format and key rotation for security reports | (a) The age format. A versioned public key file in the product repo. Each release pins the fingerprint. A new key comes in a new release, and the old key is accepted for a set period. (b) The OpenPGP format, with the same key file rules | (a): one recipient and a small format. Its licence and library facts are looked up before the ruling |
| U11 | Handling of a security report on the server | (a) The server keeps the ciphertext, its size, time and installation only. A security maintainer downloads it and decrypts away from the server. The reporter sees "received" only. The Advisory Id field (D-240 (SP5 U21)) holds the server's report id. An unverified key holds the report on the installation. (b) As (a), and the reporter sees every status | (a): the least metadata and status leave the private path. Open. D-248 (F7) states that an encrypted security report retries its stored encrypted bytes. D-249 (H4) states that only maintainers with the security role see a security report, and that Released is set through the maintainer-only record, never through public release notes |
| U12 | The move and approval of a security report on the installation. PM §4.23 bars Security from the filing move | (a) A new move Proposed to Filed for Feedback Kind Security, by SV, after AP-FILE on the redacted text before encryption. (b) The operator downloads the ciphertext and sends it by hand | (a): (D-246, N6 security) names an installation that sends. Ruled by D-248 (C11, F7): a security report takes its own move on the encrypted route, never the ordinary filing move. AP-FILE approves the exact redacted text and the private destination before encryption. A failed encryption or a refused receipt leaves it pending. An encrypted security report retries its stored encrypted bytes. Still open: the name and the actor of the move |
| U13 | How the server reads release tags, and from which repo host | (a) It polls the product repo's tags and release notes through the forge read API. GitHub and Forgejo are the v1 forges (D-245, N3). A report is released when the release notes name its report id. (b) A maintainer marks a report released by hand. The server checks that the named tag exists | (a): a tag alone names no report, and release notes do. Ruled by D-248 (C12) for what names a report: the notes of a tagged release list the ordinary report ids it fixes, and the feedback server reads them. A security fix is never named publicly: a maintainer-only record links it. Ruled by D-249 (H7): the feedback server reads release notes from the product repo's host that the maintainers configure (GitHub or Forgejo), through that host's release API. Still open: the behaviour when that host is unreachable, and the reader credential |
| U14 | Backups of the server's store and its Keycloak | (a) A nightly dump of both databases, plus the Keycloak configuration, to a private, encrypted destination set in the UI, as (D-245, M1) rules for an installation. A restore drill is a test. (b) The host's own backup, outside the design | (a): closed reports are kept for good, so loss is not acceptable |
| U15 | The exact monthly budget number | (a) 80% of the public address quota: 16,000 requests for the operator's ngrok plan. (b) 90%: 18,000 requests | (a): room for page views and sign-ins, which the server cannot hold back. Still open (spike S19). D-248 (F4): the monthly budget counts what the public address meters: requests and outbound bytes, including token calls, public page reads and refusals. It refuses new reports near either limit |
| U16 | Spam and abuse beyond the limits | (a) Revoking an installation hides its open reports from triage. Report text renders as plain text with no links. (b) As (a), plus a challenge at registration | (a): registration already needs the installation operator's approval |
| U17 | The product side on an installation: settings screen, credential, default | (a) A Feedback screen in Settings: the server address (default: the address that the product repo publishes), register, registration state, on and off. Off by default. The client credential follows (D-245, U4). The health screen shows the feedback server. (b) As (a), on by default | (a): an off default sends nothing until the operator chooses, and keeps the quota low. Open. D-248 (F5) states that feedback sending is off until the operator turns it on and the installation registers. Turning it off stops dispatch and retries at once and shows pending reports. Sending to a changed destination needs a confirmation |
| U19 | A secret or personal data in a stored report, with "kept for good" | (a) A maintainer can redact a field of a stored report. The redaction records who and when. The report stays. (b) No change to a stored report | (a): PM §10 asks for the rotation path, and the forge edit no longer exists. Ruled by D-248 (C13): a maintainer can redact a kept report. A record with no content stays (hash, actor, reason, time). The reporter is notified and told to rotate the secret. Backups and restores apply the redaction. An encrypted security report follows its own offline procedure |
| U20 | The feedback server's admin screens and languages. Ruled in part: English and Arabic (D-19), and the wrapped Keycloak actions (D-245, U1). Open: the feedback-specific screen inventory | (a) The triage UI holds every setting and wraps the Keycloak actions it needs, in English and Arabic, as (D-245, U1) and D-19 rule for the product. (b) English only. The Keycloak console for identity. Option (b) conflicts with D-19 and (D-245, U1) | (a): D-242 constraint 3 applies to the system |
| U21 | The milestone, exit test, image and spike of SP7 | (a) SP7 joins M5 with feedback filing. The exit test: a registered installation files, a maintainer triages, a release marks the report released, and the installation shows Released. The image joins the signed bundle. The quota spike runs at M0. (b) A new milestone after M5 with its own exit test. The image ships apart from the bundle. The quota spike runs before that milestone | (a): M5 already holds feedback filing (PD H.2). Ruled by D-248 (F6) for the milestone and the exit test: SP7 is built in M5, with its own end-to-end exit test: registration, report, triage, pull, released from release notes, daily status return, and a security report that never shows on the public page. Ruled by D-249 (H8): the feedback server image ships in the same signed bundle. Spike S19 runs with the other spikes, before the LLD |
| U22 | Token life and revocation of installation credentials at SP7, and behaviour when SP7's Keycloak is down | (a) 5-minute tokens, checked offline, with SP7's own deny list, as (D-245, K3) rules for an installation. Reports wait on the installation while tokens fail. (b) Online introspection on each call | (a): the server checks tokens with no Keycloak call per request, and a deny it commits bites at once |
| U23 | Separation from the installation on a shared machine | (a) Its own Compose project. Its listener is on loopback only, and the tunnel agent forwards to it. No shared volume, network, credential or Docker socket with the installation. (b) A separate VM | (a): D-160 keeps the installation off the public address with the least machinery. Open. D-248 (F8) keeps two separate Keycloak servers for the pilot. A test checks that ngrok reaches neither admin console. SP7 owns the load test of two Keycloak servers on one machine, with SP6 (D-249, H13) |
| U24 | Report text in the triage UI and in logs | (a) Plain text with no live links. Report bodies never enter logs. The F.8 rendering rules apply to the triage UI. (b) Sanitized HTML, with bodies in debug logs only | (a): report text is untrusted (D-121 R14), and plain text gives no script path |
| U27 | Feedback inside one installation. The intent line says "both", and no later N6 line places it | (a) Not in v1. An Outbound item that the operator does not file stays local. (b) A local intake that creates Inbound items in a project of the same installation | (a): no ruling asks for it, and (b) adds a second intake path. Ruled by D-248 (F3): "inside one installation" means the maintainers' own installation reports upstream like every other. One mechanism. Feedback about a project's own code is ordinary work in that project |

### 8.2 Builder's

| Id | Item | Settled by |
|---|---|---|
| U18 | The new tests of section 7 join the step-5 case list. Case specs are step 5 | Internal |
| U25 | Memory and start time of a second Keycloak and PostgreSQL on the operator's one machine | A probe in the step-4 plan. D-248 (F8) adds a test: public sign-ins and a backup run while a local hook and an approval run. SP7 owns that load test, with SP6 (D-249, H13) |
| U26 | Server language, framework and store schema | The technology batch of (D-245, L2) |

## Conflicts

| Id | Conflict | Evidence |
|---|---|---|
| X1 | Resolved in part by D-248 (F1): only a maintainer role sets Received, Accepted and Declined, and the reporting installation verifies, reopens or withdraws through the server. Finding before the ruling: By its words, (D-246, N6) reverses D-68 whole, but only "the GitHub parts" of Q14, Q30, R6, R7 and R19 (D-247). PM §10 and the T-21 row tag the trust rules (maintainer-only signals, author-only verify and reopen) with D-68 and [call C18]. PM §4.23 tags the two author moves with D-68 and D-66 only. (D-245, X2) and (D-245, K7) still name AP-FILE, and PD C.8 steps 5-6 keep web approval. The trust rules keep [call C18], but their forge wording has no ruled replacement | batch.md line "N6". PM §4.23. PD F.8 rule row on the Keycloak sign-in and step-up. PD G.3 "High-impact approval by chat" row. U7, U8 |
| X2 | Resolved by D-248 (C10): the pull of accepted reports is in v1. Finding before the ruling: (D-246, N6 to work) makes the pull into the product's project part of the working loop. PM §10 and SP5 §1.2 place product-side intake "after v1" ([call C39]) | PM §10 "Product side, after v1". `sp5-migration-feedback.md` §1.2. U2 |
| X3 | Resolved by D-248 (F2): SP1 owns the sender and the pull, and SP7 the server contract. Finding before the ruling: (D-246, N6 owner) keeps the product side with its current owners. The register reverses FL-26 and FL-56 (D-246) and gives FL-53 to the SP1 surface. No ruling names the installation-side owner of FL-65 to FL-69 | `00-flow-register.md` FL-26, FL-53, FL-56, FL-65 to FL-69. U1, U2 |
| X4 | Resolved in part by D-249 (H1): the Issue Number field of PM §3.23 is dropped. The Report Id replaces it. Finding before the ruling: (D-246, N6) lists the rulings it reverses. These ruled rows and spec texts rested on the forge and are not in the list: D-240 (SP5 U17) labels, D-240 (SP5 U19) maintainer list, the "records the advisory id" of D-240 (SP5 U21), and the Issue Number field of PM §3.23. The second apply replaced the PD G.3 note on private vulnerability reporting, PM §10 bullet 2, and the PD F.9 Forge adapter and Security report handoff rows. PD F.9 now has Registration, Report and Security report rows | PD F.9, G.3. PM §3.23, §10. `sp5-migration-feedback.md` §8.1 |
| X5 | Resolved by D-248 (C11): a security report takes its own move on the encrypted route, never the ordinary filing move. Finding before the ruling: PM §4.23 says an item of Feedback Kind Security never takes the filing move. (D-246, N6 security) has the installation send it on a separate route | PM §4.23 row Proposed to Filed. U12 |
| X6 | Resolved by D-248 (F2): the feedback server's Keycloak issues the installation's identity. SP1 owns the client. Finding before the ruling: PD G.2 has SP1 check tokens offline and keep the one inventory, and Keycloak issues every identity (D-245, K1). The installation's client identity comes from SP7's Keycloak, not the installation's Keycloak | PD G.2 rule rows. (D-246, N6 identity). U1, U22 |
| X7 | Resolved by D-248 (C12): the notes of a tagged release list the ordinary report ids it fixes. Finding before the ruling: (D-246, N6) reads "released" from the repo's tags. (D-246, N6 to work) marks a report when "a release names it". A tag holds no report reference | batch.md lines "N6" and "N6, to work". PM §4.23 Accepted to Released. U13 |
| X8 | Resolved by D-248 (C13): a maintainer can redact a kept report. Finding before the ruling: "Closed reports are kept for good" (D-246, N6 limits). PM §10 and PD G.3 now name the feedback server: after sending, the installation cannot recall the report, and the brief tells the operator to rotate the secret. | PM §10 write-scan bullet. PD G.3, G.8. U19 |
| X9 | Resolved by the second apply. PD G.3 T-21 now reads: the feedback server reads "released" from the repo's release tags, and only maintainers sign in to the triage UI (D-246). `00-completeness.md` maps T-21 to SP7. What counts as a signal on the installation stays open | PD G.3 "Spoofed feedback status". `00-completeness.md` T-21. U7 |
| X10 | Resolved by D-248 (C9, F8): the installation listens on localhost, and on the chosen private network address only when remote access is on. The feedback server keeps its own Keycloak, and ngrok reaches neither admin console. Finding before the ruling: D-160 and T-22 allow only localhost and the tailnet for the installation's listener. (D-246, N6 own host) puts a public address on the same machine | PD G.3 "Network exposure". U23 |
| X11 | Resolved by D-248 (F4): the budget counts token calls, public page reads and refusals. Finding before the ruling: Ambiguity, not a conflict: (D-246, N6 quota guard) counts "sign-ins". It does not say whether the installations' token requests count | batch.md line "N6, quota guard". U15, U22 |
| X12 | Checked, no conflict: D-67 asks for a public component, and the product repo is notified, fixes, releases and informs the clients. (D-246, N6 public view) says D-67 holds through the moderated page. Report text stays private, which both reviewers flagged as a narrowing of public issues | batch.md line "N6, public view". Views, round 2 (Codex point 5, OpenCode 5.2). U9 |
| X13 | Checked, no conflict: (D-245, K9) rules one operator per installation. SP7 is not an installation (D-246, N6), so several maintainers do not breach it | batch.md lines "K9" and "N6". U5 |
| X14 | Resolved by D-248 (F3): one mechanism. Finding before the ruling: Ambiguity: the intent line says "both": feedback inside one installation and to the maintainers' server. No later N6 line places feedback inside one installation | batch.md line "N6, intent". U27 |
