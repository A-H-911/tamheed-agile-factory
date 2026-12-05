# Tamheed Agile Factory product design: quality, security and operations

Part G of the product design. Read `00-overview.md` first for status and tags.
Recovery rules of the process model are in §9.2. This part places them in the product and adds the product-level calls.

## G.1 Tenancy isolation

The tenant is a project. A project links one or more repos. [D-09] [F-02]

| Layer | Wall | Tag |
|---|---|---|
| Token | Each connector token is scoped to one project and is revocable | [D-15] |
| Request | The server binds every request to the token's project before any engine call | [call] |
| Store | One SQLite file per project. A connection opens one project file only | [D-25] |
| Connection | Read tools use read-only connections. One writer task per project | [call K4] |
| Authorizer | An SQLite authorizer refuses ATTACH and tables outside the role | [call K4] |
| Agents | Agent session state is kept per project. ADK app-scoped and user-scoped state never hold project data. Session scope binds one project | [D-35] [call] |
| Agent worker | Tenant and actor are checked again on task resume, stream subscription and every delegated engine call | [D-171] [D-167] |
| Mirrors | Each repo has its own mirror. A runner sees only the job's repo and commit | [D-56] [D-152] |
| Telemetry | Ids and measures only, never titles or text | [call C47] |
| Exports | One branch per project in one private snapshot repo. Only the server writes it | [D-38] [D-127] [D-155] [D-184] |
| Control plane | The operator sees all projects. Cross-project views read each store on its own | [D-01] [call] |
| Feedback | Work item content never leaves in a feedback bundle | [D-67] [call C18] |

- A multi-tenant isolation test suite proves each wall. [D-32]

## G.2 Tokens and identities

| Token or identity | Holder | Can | Cannot | Tag |
|---|---|---|---|---|
| MCP token | The connector command, which refreshes it. The host MCP config holds no token. On Claude Code, `headersHelper` asks the connector command for a fresh token on each connection. On OpenCode, spike S17 tests its OAuth with Keycloak [D-252] | MCP tools and the A2A bridge for one project | Approve | [D-26] [D-15] [D-252] |
| Approval token | Hook scripts only. It lives in the OS credential store, and the connector command reads it | Send `approval_capture` | Call MCP tools. It is never in env vars or MCP | [D-26] [D-240] |
| Local tool token | A tool the operator accepts | Read tools and governed batch writes | Open the database. Approve | [D-140] |
| Runner token | A trusted runner | Lease jobs and report results | Write items. Read stores | [D-151] [D-152] |
| Peer token | An A2A peer agent | A2A tasks for one project | Approve | [call] |
| Operator session | The operator in the web UI, signed in through Keycloak | Everything, including web-only approvals and "operator-verified" PR checks | Bypass a fresh sign-in for AP-FILE, AP-OPS and the lost-holder attestation | [D-12] [D-68] [D-185] [call] [D-245] |
| Deploy key | The server mirror | Read one private repo | Push | [D-56] |
| Forge read token | The server | Read pull requests and git events | Write | [call C71] |
| Provider keys | The model router | Call LLM providers | Leave the server | [D-28] [call] |
| Standby token | The server, with the standby add-on | Write off-home records to the standby endpoint over the private network | Read stores. Approve | [D-237] [D-245] |
| Feedback client identity | The installation, registered once at the feedback server after its operator approves. The feedback server's Keycloak issues it, not SP1 [D-248]. SP1 holds the client: transport and state [D-248]. The operator starts registration in Settings, by the device grant. Its tokens live 5 minutes and are checked offline against the feedback server's own deny list. A one-time recovery code, kept outside the backup, proves continuity after a restore [D-250] | Send reports to the feedback server, and status checks | — | [D-246] [D-248] [D-250] |
| Worker credential | The agent worker | Engine calls. Each call names the agent principal and the task, and SP1 checks both | — | [D-240] |
| Import token | The separate import tool on the consumer machine, outside the product (`04` F.9 Importer) | Send the F.7 snapshot and the report to the import API | — | [D-240] [D-245] |
| CI results token | The pipeline, for one project | Write test results | Write a verdict | [D-240] |
| ntfy publisher token | The server | Publish notices to ntfy | — | [D-240] |
| ntfy reader token | The operator's phone | Read notices from ntfy | — | [D-240] |
| Second ntfy publisher token and reader token | Created at the standby install. The second ntfy checks them locally | Publish and read the home-server-loss notice on the second ntfy instance | — | [D-240] [D-241] [D-245] |

| Rule | Tag |
|---|---|
| Each connector has its own tokens. Revoking a token ends its actor's claims with reason Revoked | [D-15] [call C65] |
| The catalog stores token hashes only | [call] |
| Secrets live in Docker secrets, never in the store or the export. The approval token on a consumer machine lives in the OS credential store | [call] [D-245] |
| The release signing key is not a Docker secret. It is a file that the operator connects only to publish a release | [D-245] |
| A secret can be set, replaced and revoked in the UI, and is never shown again. The UI says when a removed secret is still valid at its issuer | [D-245] |
| Every identity is a Keycloak identity. Machines use the device grant and service accounts. Hooks stop when Keycloak is down for longer than the token life | [D-245] |
| While the server is up and Keycloak is down, an unexpired, non-denied token keeps working. After it expires, the session is fail-closed: no claim, no write, no tracked work. Claims and approvals never queue. A chat answer that cannot be captured waits in the web inbox (`04` F.4) | [D-252] |
| The connector command refreshes machine tokens and keeps its refresh credential in the OS credential store. The connector command, the upgrade command and the trusted CLI are one program: the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240 Q22). No token sits in the host MCP config. If a refresh cannot run (credential store or connector failure), tracked work stops and the screen shows the repair. No long-lived token is placed in the host config. If spike S17 fails on a host, only the D-248 fallback above applies to that host's MCP path. There is no new token issuer | [D-252] |
| SP1 checks tokens offline and keeps its own deny list. SP1 keeps this one inventory and the rights of each row | [D-240] [D-245] |
| Machine tokens live 5 minutes. A deny that SP1 commits is immediate. A revoke made only in Keycloak lasts until the token expires | [D-245] |
| Fallback if the MCP sign-in spike fails on a host (`06` H.4 spike S17): only the failing host's MCP path falls back to a server-issued token. Its approval hook, the other host and the runners keep Keycloak identities | [D-245] [D-248] |
| Each connector keeps two separate credentials, both Keycloak clients, enrolled by Keycloak's device code. The approval credential stays out of MCP. A spike proves both flows per host. Enrolment also returns the server epoch | [D-248] |
| A client that has no token yet enrols with a one-time code. The operator approves it on the signed-in web page (`04` F.8 Tokens) | [D-240] |
| For a connector, tokens come from Keycloak by its device grant. The client keeps the device code, the screen shows the user code, and the operator approves on the signed-in page. Enrolment also returns the server epoch | [D-252] |
| A machine stays not linked until both clients of its connector are enrolled. SP1 refuses a client of a machine that is not fully enrolled. Cancel or expiry revokes the clients that did enrol. If one credential is lost later, the machine returns to not linked | [D-252] |
| Uninstall revokes the machine's Keycloak clients. A lost machine is removed in the web UI, which revokes its clients there | [D-252] |
| The standby machine stores only the credentials that the G.6.1 standby runbook needs: snapshot repo read and push, deploy keys, the forge read token, the standby token and provider keys | [D-240] [D-245] |
| With the standby add-on, the standby machine serves an authenticated endpoint over the private network. When the machine is reachable, the endpoint answers each off-home record write synchronously, before the record takes effect (G.6). When it is unreachable, each record class follows §9.2 (D-234). A revocation then applies at once | [D-234] [D-237] [D-245] |

### G.2.1 Operator sign-in

The design below meets the D-192 requirement. Keycloak does authentication. SP1 keeps authorization of the process. [D-192] [D-242] [D-245]

| Part | Rule | Tag |
|---|---|---|
| Identity provider | Keycloak does sign-in for people and for machine clients. A Keycloak container and a PostgreSQL container run in the stack. The setup creates the realm through the Admin API | [D-245] |
| Existing Keycloak | v1 also accepts an existing Keycloak, only when the product gets administrator rights on its own realm there. Without them the setup refuses and says why | [D-245] |
| What Keycloak holds | Sign-in, the operator role and the proof of a fresh sign-in. SP1 keeps the generated rights matrix and every process rule | [D-245] |
| Users | One operator for each installation in v1 | [D-245] |
| First administrator | `up` starts the setup wizard in the browser on localhost. A single-use code from `up` creates the first administrator, and setup closes after use (`01` C.2.10) | [D-245] |
| Setup code | The single-use code from `up` is the only setup code. It is valid for 15 minutes, works only from localhost and closes after use | [D-248] |
| Password length | The minimum password length of 15 characters is a Keycloak password policy. Spike S20 checks it with the lockout values (`06` H.4 S20). If Keycloak cannot enforce 15 characters, the row returns to the operator. A lower default is never taken silently [D-250] | [D-249] [D-250] |
| Session | SP1 keeps its session cookie (Secure, HttpOnly, SameSite=Strict) and its lifetimes: 12 hours idle, 7 days at most | [D-248] |
| Factors | Keycloak's own factors: a passkey first, or a password with TOTP, recovery codes, and lockout turned on | [D-245] |
| Lockout and recovery codes | Keycloak holds the lockout and the recovery codes at the old values (10 failures in one hour, a 15-minute lock, ten codes) where a spike shows that Keycloak can enforce them (`06` H.4 S20). Else Keycloak's documented defaults apply: 30 failures, a wait up to 15 minutes, a reset after 12 hours, 12 codes | [D-248] |
| Host name | With remote access on, the control plane uses one stable name: the Tailscale name, or the user's own private DNS name. A passkey binds to that name, so a restore on the standby machine takes the same name. Setup configures and tests TLS, the Keycloak callbacks and passkey re-enrolment for the chosen private address [D-248]. Setup configures TLS for that address. With Tailscale it fetches the certificate itself. With the user's own name the user supplies the certificate files. SP6 owns it [D-249] | [D-192] [D-171] [call] [D-245] [D-248] [D-249] |
| Fresh sign-in | AP-FILE, AP-OPS and the lost-holder attestation need a fresh sign-in. A step-up proves it: the second factor only, not a full sign-in. With a passkey, one new passkey confirmation proves it. With a password, the TOTP code does | [D-192] [D-68] [D-245] |
| Step-up window | One step-up counts for 5 minutes. A token refresh never restarts the window | [D-248] |
| Token profile | The sign-in token profile carries `auth_time`. Spike S18 proves it | [D-248] |
| Step-up fallback | If Keycloak cannot step up for a factor, a full sign-in again proves the fresh sign-in (`06` H.4 spike S18) | [D-245] |
| Lockout | Keycloak's lockout is on. The health screen shows failed sign-ins. When push is on, ntfy tells the operator of a sign-in lock | [D-162] [D-245] |
| Machine tokens | Machine tokens live 5 minutes. SP1 checks them offline and keeps its own deny list (G.2) | [D-245] |
| Chat delegation | A chat answer also needs the operator's Keycloak delegation for that machine, bound to the exact question. The delegation for one machine lasts 12 hours. When it expires, the approval waits in the web inbox | [D-245] |
| Local reset | A local reset command on the home server needs OS access | [D-192] [call] [D-245] |
| Restore | After a restore every session ends, every machine client enrols again, and recovery codes are void. The first access needs the local reset with OS access. The operator then enrols a new factor. There is no used-recovery-code list: Keycloak keeps its own codes [D-248] | [D-245] [D-248] |
| Audit | Every sign-in, failure, lock, reset and recovery code use writes a journal event without secrets | [D-192] [call] |

## G.3 Threat model summary

Assets: the project record, approvals, verdicts, repo code, tokens, provider keys, the operator's public reputation on the forge.

| Threat | Example | Control | Residual risk | Tag |
|---|---|---|---|---|
| Untrusted text steers an agent | A repo file or an issue tells the agent to approve or change settings | An agent that reads untrusted text has no approve, process, budget or settings power. Deterministic paths need no LLM | An agent can still propose wrong items. The operator approves | [D-121 R14] |
| Prompt injection into consumers | Stored text reaches a consumer session | The Screener checks flagged text. A write scan runs on every write. The regex floor stays | Novel phrasing passes the regex | [call C78] [call] |
| Approval forgery in chat | The agent calls the server as if it were the hook | Two tokens. The hook captures the host dialog answer. The server builds the question text with a request id. A chat answer also needs the operator's Keycloak delegation for that machine, bound to the exact question. The operator grants it in the web UI, and the server checks it again at capture [D-252] | Hooks and the agent share an OS user. A spike tests, per host and operating system, whether a model-run command can read the approval credential or call the capture path without the operator. Where either works or stays unproved, chat approval is off on that host and system (web approval only). If it fails everywhere, chat approval returns to the operator for a redesign. Spike S4 [D-252] | [D-26] [D-16] [D-34] [D-121 R6] [D-245] [D-252] |
| Question swap | The relayed question differs from the stored request, but carries a valid id | The hook compares the shown text, choices and ids with the server's stored request. A mismatch falls back to web approval. `pre_tool` also covers the host question tool: the server checks the request id and the text hash before the dialog shows | None for chat answers | [D-171] [D-240] |
| Undocumented host behaviour changes | A host update changes the answer shape | A contract test per host version, in the pipeline and at connector start. On failure chat approval is off and the brief says so. The web always works. Connector start is each host session start. A failed or unclear result turns chat approval off for that host in that session, even if an earlier session passed [D-250]. Versions are pinned and floating auto-update is off. A host version that is not in the floor table, or that fails its enforcement-hook checks, quarantines its sessions. A failure of the chat-capture check alone only turns chat approval off, with no quarantine [D-252] | A gap between a host update and the next connector start | [D-74] [D-250] [D-252] |
| Pre-filled or timeout answers | A plugin fills answers. The host submits on timeout | Deny calls with answers. Refuse timeout answers and unknown shapes | Unknown future shapes fail closed | [call] |
| High-impact approval by chat | A feedback report to the maintainers | AP-FILE and AP-OPS accept the web UI only, with a fresh sign-in | None beyond web sign-in risk | [D-68] [D-121 R13] [D-245] |
| Web rendering attack | Item HTML or an attachment runs script in the operator's session | Sanitized HTML, a strict CSP, attachments on an isolated origin, CSRF tokens. The isolated origin is a second port with short-lived signed links. Its listener ignores the session cookie. It sends download-only, a sandbox content policy and no-sniff (`04` F.8) [D-250] | Browser bugs | [D-171] [D-250] |
| Agent worker stall | An ADK adapter hangs or leaks memory | The agent worker is a separate supervised process with bounded queues. Engine, hooks, approvals and web UI stay up. A watchdog process in the worker container ends the worker when its heartbeat stops | Agent work waits | [D-167] [D-240] |
| Absent connector | A host runs with the plugin missing or disabled, so no hook reports | Last good check per host build, mode and configuration. Silence shows "enforcement unknown since last contact". A session with no initialization and contract report before its first tracked write has its writes refused [D-252] | Silence cannot tell idle from disabled | [D-171] [D-178] [D-252] |
| Cost race | Parallel paid calls each see the same remaining budget | Atomic cost reservation before each call | None beyond one call's estimate error | [D-171] |
| Hook bypass | A shell command edits files past the Edit matcher | Hard block where hooks fail closed. The server refuses writes on non-Active claims. A claim that is not Active allows these writes only (§6.4.2). (1) A `Verifying` claim allows the merge of the head that passed. (2) A `Verifying` claim on a chore Task allows the claimer's close of that Task after the post-merge pass. (3) Any non-Active claim allows the handoff write. (4) A Paused or Expired claim also allows docs and one push to the rescue ref `rescue/<ID>/<claim id>`. The mirror shows pushed breaches afterwards. Worktree breaches stay unknown. Go stays blocked while any unverified-merge commit is on the release ref (rel-unverified-merge). No Waiver and no AP-FORCE clears it. On Claude Code every enforcement hook sets `onFailure: "block"`, proved per host version. A failed enforcement-hook self-check quarantines the session. A host path that hooks cannot see and that can write files or git refs makes the session read-only for tracked work. A compound shell command that the classifier cannot read is refused in a tracked session. The classifier is the connector's `pre_tool` (SP3). Where a write-capable unseen path cannot be turned off, SP1 refuses the session's tracked server operations [D-252] | Hooks are guard rails, not a sandbox. SP1 cannot stop local file and git writes on the machine of a quarantined session, nor on an unseen path that cannot be turned off; the brief says so [D-252] | [D-10] [D-29] [D-134] [D-189] [D-203] [D-227] [D-119] [call C117] [D-252] |
| Forged or hollow test results | The agent posts a fake Pass, or a suite skips the linked case | Only the trusted run or the operator verifies. Per-case results. A skipped or missing case is unproven | None for Closed | [D-134] [D-141] [D-171] |
| Unapproved tag | A release tag is pushed without Go | The mirror detects it and the server marks the release "unapproved tag", unless the tag reads "Go lost in restore" after a restore (D-235). The mark blocks its deploy record and the next Go in the same repos, until the operator accepts the tag or rolls the release back. No Waiver and no AP-FORCE clears it | The tag stays on the forge as a git fact. The server holds no forge write token | [D-209] [D-56] [call C121] |
| Returning former home server | After a restore, the old home server comes back and takes writes | A restore raises the server epoch by one. Connectors, runners and the standby machine refuse a lower epoch [D-245]. The returning server reads "fenced" and accepts no write, claim or approval. The answer to the first authenticated call of a connection carries the epoch. A client receives the current epoch with its token at enrolment. Each MCP write carries the client's high-water epoch, so a server with a lower epoch refuses it [D-252] | An old server that is not powered off can serve a client that never met the new server | [D-218] [call C125] [D-240] [D-241] [D-252] |
| Tampered release artifact | A changed image or package reaches an install | Each release publishes a signed checksum list (`04` F.10). The CLI checks the list at install, `up` and `upgrade`, and pins images by digest. The trusted CLI checks the connector package on a consumer machine at install, upgrade, `connect` and each session start, from signed data kept outside the package. A mismatch quarantines the session [D-252] | A stolen signing key. Plugin code that the host loaded before the check has already run [D-252] | [D-218] [call] [D-240] [D-252] |
| Untested bytes ship | Go or a deploy uses a version or build the combined run never tested | Immutable candidate manifest. Go and the deploy receipt bind to it. Any change makes a new candidate. The trusted build records the output digest. Other builds and unobserved deploys are marked "operator-attested". A deploy is observed only from evidence read on the deployment target, never from a registry digest | An operator-attested build or deploy can differ from the tested bytes. Only the operator's word covers it | [D-175] [D-192] [call] |
| History rewrite hides proof | A force-push removes the commit | The mirror pins evidence commits under its own refs | None | [D-107] |
| Sandbox escape or data reach | Test code reads other repos or calls out | Second Docker daemon apart from the server's. Unprivileged jobs, no sockets or runner credentials, no shared writable state, allowlist only, CPU, memory and disk limits | Shared kernel on the home server, unless the VM fallback of `01` C.2.8 is used. Hostile third-party code is out of scope | [D-152] [D-168] [D-177] [D-192] |
| Secret in the record | A token lands in a field | The write scan refuses secret patterns. The purge removes it from our own copies and keeps a tombstone. The secret counts as exposed, and the operator rotates it first. A maintainer can redact a kept report on the feedback server [D-248] | Old commits stay on the forge after a force-push, by commit id and in other clones. An encrypted security report follows its own offline procedure [D-248]: a security maintainer replaces it with a redacted copy [D-250] | [call C78] [D-128] [D-193] [D-250] |
| Spoofed feedback status | A stranger marks a report "released" | The feedback server reads "released" from the notes of a tagged release [D-248]. Only a maintainer role sets Received, Accepted and Declined [D-248]. Only maintainers sign in to the triage UI, through the feedback server's Keycloak. Released for a security report is set through the maintainer-only record, never through public release notes [D-249]. The server never marks Released from notes it could not read [D-250] | A compromised maintainer account | [D-246] [D-250] |
| Network exposure | A scan reaches the server | Localhost by default. The chosen private network address only when remote access is on [D-248]. Remote access is a setting: Tailscale, or the user's own private DNS name and certificate. Tokens on every call, except one unauthenticated health read that gives a session the "sign-in service down" message [D-252]. A negative test for each published port shows that no other interface and no IPv6 wildcard answers [D-250] | A compromised device on the private network | [D-15] [D-160] [D-245] [D-250] |
| Cloud data exposure | Repo content goes to a cloud model | Secret hits masked toward cloud providers | Non-secret content reaches the provider unless the local-only switch is on | [call C78] [D-158] |
| Runaway agent cost | A loop calls the model without end | Brakes, budgets, the operator's stop | Spend up to the brake threshold | [D-147] [D-43] |
| Supply chain | A compromised dependency | Pinned versions in the image build. SDK pin lint | Zero-day in a pinned version | [call] |
| Revoked machine identity | A machine token stays valid after a revoke in Keycloak | A deny that SP1 commits is immediate. Machine tokens live 5 minutes | A revoke made only in Keycloak lasts until the token expires | [D-245] |
| Sign-in service down | Keycloak is down while the server is up | An unexpired, non-denied token keeps working. After it expires, the session is fail-closed. Claims and approvals never queue. The health screen and the brief show "sign-in service down" | Tracked work stops once the tokens expire | [D-252] |
| Feedback server flood | Reports exhaust the feedback server's public quota | 256 KB per report, 50 reports per installation per day, and a total monthly budget below the quota. The budget counts requests and outbound bytes, including token calls, public page reads and refusals [D-248]. Near either limit the server refuses new reports. A refused report stays at the installation and is sent again. A refused 51st report of a day is retried with the same request id at the reset time that the server gives [D-251]. The two limits are each 80% of a metered quota. A daily cap limits new registrations. Revoke stops new reports at once [D-250] | Browser page views count against the quota | [D-246] [D-248] [D-250] [D-251] |
| Copied backup takes the feedback history | Someone with a readable copy of an installation's backup tries to take its feedback report history | The recovery code is kept outside the backup. Recovery uses it up and shows a new code. Attempts are rate-limited. The old client is revoked, and maintainers see the event (`04` F.9) | — | [D-250] |

- Security defects of Tamheed Agile Factory itself go to the feedback server on a separate route, encrypted to the security public keys that ship in the product repo (`04` F.9). The private keys never live on the feedback server. There is no public fallback. [D-69] [D-192] [D-246] [D-250]
- A security report uses the same states as an ordinary report, with its own move on the encrypted route. Only maintainers with the security role see it. [D-249]
- Security reports use the age format. A versioned key file in the product repo lists two or more security public keys, held by different security maintainers. Each release pins its fingerprint. A compromised key file version is revoked in the triage UI and refused at once. The feedback server keeps the ciphertext, its size, time and installation only, and refuses to publish a security report (`04` F.9). [D-250]
- A security report encrypted again after a key revocation uses only a verified pinned key file, never plaintext and never the old key. A failed key-file check holds the report unsent with "security key check failed" on the health screen. A report is never sent with an untrusted key, and there is no manual export (`04` F.9). [D-251]
- Security tests are part of the suite. [D-32]
- Untrusted text that the Screener has not cleared is stored and marked "not screened". It stays out of briefs, prompts and consumer reads until cleared. Exports and backups carry it. The secret write scan of §9.2 still runs first. A write that it refuses is never stored. [D-237]
- The Screener receives regex-flagged text, plus all imported text and all inbound feedback text. Unflagged text of other sources clears at write. The selection gives no automatic clearance to the selected text. [D-240]
- When the Screener cannot run, the text stays "not screened" and hidden. The brief counts it. [D-240]
- Operator views show text that the Screener has not cleared as plain text with a "not screened" mark. [D-240]

## G.4 Testing strategy

| Layer | Scope | Where it runs | Tag |
|---|---|---|---|
| Unit | Engine rules, router, parsers, exporters | Docker pipeline | [D-32] |
| Property | Transition tables, revision checks, canonical export round trip, id namespace | Docker pipeline | [D-32] [call C37] |
| Integration | Store, mirror, runner protocol, MCP and A2A edges, approval service | Docker pipeline | [D-32] |
| Multi-tenant isolation | Each wall of G.1, including cross-token reads and ATTACH | Docker pipeline | [D-32] |
| Per-host contract | Hook behaviour per supported Claude Code and OpenCode version, including chat capture. Each enforcement hook is tested for crash, timeout and bad output. The results set the published host version floor. The test also proves denial and a missing registration, and on Claude Code the `onFailure: "block"` setting of every enforcement hook. A version that fails is left out of the floor table [D-252] | Docker pipeline and connector start, which is each host session start [D-250] | [D-32] [D-74] [D-192] [D-250] [D-252] |
| Listener | A negative test for each published port, the attachment port included, shows that no other interface and no IPv6 wildcard answers. The feedback server's public entry is tested apart: through its entry network only its web service and Keycloak's public sign-in paths answer, never an admin console | — | [D-250] |
| Publish credentials | Only the ruled publish path on the home server receives signing or publish credentials. A test shows that no other trigger reaches them | — | [D-250] |
| Real-host end-to-end | A real host drives a seeded project through claim, PR, merge and Closed | Under a $5 cap per run | [D-32] [D-157] |
| Combined pre-Go run | The candidate's exact artifacts from every repo, every release. Bound to the manifest. Never waived or forced | Trusted run before Go | [D-169] [D-173] [D-175] [D-176] |
| Gate counterexamples | Rejected or deferred Decisions, link-only risk discharge, a Change Request with an unrelated edit, a rejected Change Request in release scope. Each must not read green | Docker pipeline | [D-183] |
| Evidence counterexamples | A criterion with only a bare commit citation. An out-of-scope unverified-merge commit on the release ref. A merge with only an operator inspection record and no head-bound PR check. An AP-FORCE or a Waiver on rel-unverified-merge. A CI verdict write. Each must not read green or apply | Docker pipeline | [D-186] [D-189] [D-203] [D-227] |
| Claim counterexamples | A `Verifying` claim that stalls past the stall time: the H.5 exit test. A chore Task close by its claimer under a `Verifying` claim passes. Any other write on a `Verifying` claim is refused | Docker pipeline | [D-203] [call C107] [call C109] |
| Result ingestion | Known-good and known-bad fixtures per adapter (`04` F.5.1). No known-bad fixture reads Pass | Docker pipeline | [D-192] |
| Telemetry redaction | Marker text in items and prompts never reaches an export. Only allowlisted attributes leave | Docker pipeline | [D-192] [call] |
| Sign-in | The first administrator code, the step-up and its fallback, lockout, the lock notice, the chat delegation and recovery codes of G.2.1 | Docker pipeline | [D-192] [call] [D-245] |
| Feedback server | The SP7 end-to-end exit test (`06` H.2 M5). The quota exhaustion test and the two-Keycloak load test (`06` H.4 S19). SP7 owns the load test of two Keycloak servers on one machine (D-248 F8), with SP6 [D-249]. A marked report sent through normal and error paths is in no log or trace. The server refuses to publish a security report [D-250] | M5 | [D-248] [D-249] [D-250] |
| Phone delivery | Only when push is on. The locked-iPhone test applies only when iOS delivery is claimed: a locked iPhone off Wi-Fi receives the notice. The web inbox works after a missed one. SP2 owns this one end-to-end test, and it holds SP4's inbox assertion. The home-server-loss notice of the standby add-on has its own test, run with the whole home stack down | Before M4 | [D-162] [call] [D-240] [D-245] |
| Migration and upgrade | Generic snapshot imports on fixtures, store upgrades on copies of older stores | Docker pipeline | [D-32] [F-17] [D-40] [D-245] |
| UI end-to-end | Control plane flows in English and Arabic, right-to-left layout. WCAG 2.2 AA in both languages | Docker pipeline | [D-32] [D-19] [D-240] |
| Load | Writes per project, many projects, long journals | Docker pipeline | [D-32] |
| Security | Token scope, approval forgery paths, sandbox limits, write scan | Docker pipeline | [D-32] |
| Identity roles | Each role is denied the calls of another role and of another project. A verdict write with the CI token is denied | — | [D-240] |
| Epoch at first contact | The first write and the first runner lease against a former home server that returns | — | [D-240] |
| Host hands-on tests | The D-252 spikes S22 to S28 of `06` H.4, with the S4, S14 and S17 notes. The OpenCode per-session gate (S22) runs first | Spike plan, before the LLD | [D-252] |
| Worker watchdog | The worker is alive, its event loop is frozen, and the engine still serves | — | [D-240] |
| Screener down | With the Screener down, the selected text stays hidden from briefs, prompts and consumer reads | — | [D-240] |
| tamheed coexistence | SP3 and SP5 never write the tamheed heading text or the tamheed note span markers. A new legacy session after the switch does not bring the note back. Claims stay blocked until that fresh session shows it [D-252] | — | [D-240] [D-241] [D-252] |
| Promotion pre-check | The remote main moves after the pre-check, and the promotion fails against the old expected head | — | [D-240] |
| Upgrade and backup | A retry runs on one operation id. A bad staging copy is refused | — | [D-240] |
| One-machine free path | A new one-machine install on the free path (free container runtime, OpenCode with a local model, no phone, no second machine) takes one story from claim to Closed. It runs at M3. SP6 owns it, and every sub-project contributes [D-248] | M3 | [D-245] [D-248] |

| Rule | Tag |
|---|---|
| A full testing suite is required | [D-24] |
| No GitHub CI. The same Docker pipeline runs on the home server and on any dev machine | [F-15] [D-17] |
| Windows and other platforms run on runners of that platform | [D-151] [call] |
| The D-74 contract test fails loudly when the host behaviour changes | [D-74] |
| A skipped host contract check counts as missing evidence for that host build | [D-171] |
| The local pipeline fails below 80% line coverage on the server code | [D-159] |
| Each lint fails on a mutated copy of the repo, so a lint cannot pass by accident | [call] |
| Docs in English pass the STE lint. Arabic docs keep the same structure | [D-19] [call] |
| Spikes in `06-roadmap.md` H.4 run before the build they gate, and before the LLD | [D-35] [call] [D-245] |

## G.5 Observability

| Rule | Tag |
|---|---|
| Built-in views: agent runs, LLM calls and cost, work item flow, errors | [D-18] |
| OpenTelemetry export of traces, metrics and logs for an optional external stack | [D-18] |
| GenAI semantic conventions for model calls. Prompt and completion capture stays off | [call] [D-192] |
| An attribute allowlist decides what leaves the server. A redaction test proves it | [D-192] [call] |
| Telemetry carries ids and measures, never titles or text | [call C47] |
| Every metric shows its population. No members reads "no data", never 0 | [D-22] |
| The health screen shows each boundary with its last good contact | [D-121 R8] [call C77] |
| Enforcement level per connector shows in the control plane. Only a host with no hooks at all reads "soft enforced" (D-29 level 1) [D-252] | [D-29] [D-121 R8] [D-252] |
| A host build older than the floor, not in the floor table, or failing its enforcement-hook checks, does not read "soft enforced": its sessions are quarantined on the server, and the brief gives the reason, the repair and the local-write limit [D-252], and a rollback to an old build is quarantined the same way (`01` C.2.9) | [D-252] |
| Monitoring and reporting: the Scrum Master's daily report, sprint and release report snapshots | [F-06] [D-117] [D-83] |
| On one machine there is no outage notice during an outage. At the next start the server reports the last-seen time and the restart time | [D-245] |
| With the standby add-on, the standby machine watches the home server's heartbeat, to tell an outage from no work. Its outage notice goes through the second ntfy instance on the standby machine, not through the home server (`01` C.2.11) | [D-218] [call] [D-240] [D-245] |
| The second ntfy checks its own publisher and reader tokens locally. They are created at the standby install and listed in the inventory (G.2) | [D-241] [D-245] |
| SP4 owns one exporter module in the server process. The agent worker sends its spans to it | [D-240] |
| The allowlist is fixed per release. Export is off until the operator sets a target on localhost or the private network | [D-240] [D-245] |
| When a telemetry export fails, the exporter drops the batch, counts the drops and shows "telemetry export failing" on the health screen. It never blocks a write | [D-240] |
| With the standby add-on, the home server sends its heartbeat every minute. The standby machine sends the outage notice after 5 missed heartbeats | [D-237] [D-245] |

## G.6 Backup and restore

| Rule | Tag |
|---|---|
| Snapshots go to the backup destination with one branch per project, never the public code repo | [D-127] [D-155] [D-184] [D-248] |
| The backup destination holds the project snapshots, the catalog copy, the recovery manifest and the id ledger. A standby machine, when present, receives copies. When they disagree, the backup destination is authoritative | [D-248] |
| The backup destination is optional. The operator sets it in the UI: any git remote, or a folder on another disk. It is private, with access control and encryption | [D-245] |
| Store files and mirror pins are copied every night to the backup destination, when one is set | [D-127] [D-155] [D-245] |
| The server catalog is copied at least hourly to the backup destination. The health screen warns when that copy is over one hour old | [D-203] [call C112] [D-245] |
| The backup holds the Keycloak database and configuration | [D-245] |
| Backups never copy a live database folder. Each PostgreSQL is dumped (pg_dump), and Keycloak's configuration is exported. Each stateful service keeps its data in its own subfolder of the data folder chosen in setup (`01` C.3) | [D-250] |
| Project records (candidate manifests, promotion rows) live in the project store. Installation records (the replay inbox, the local epoch, the reserved ranges) live in the catalog. One recovery manifest ties them together | [D-250] |
| A restore checks the snapshot digests and reconciles with the ledger before writes resume. A purge also removes the purged project's records from the replay inbox | [D-250] |
| The recovery promise that the UI shows follows the newest complete copy that passed a check. With no destination: no protection against machine loss. With a destination: the age of that copy. The 4-hour target shows only with a tested standby | [D-182] [D-234] [D-245] [D-248] |
| With the standby add-on, every linked repo can claim again within 4 hours of the operator's confirmation of the loss (G.6.1). Restore runs on the standby machine | [D-182] [D-234] [D-245] |
| An install with no backup destination runs, with a permanent warning | [D-245] |
| Snapshot pushes run at least hourly and after each write batch | [D-182] |
| Nightly copies are consistent copies of live files, never raw copies of a live write-ahead log | [call] |
| An integrity check runs at start and before each backup. A corrupt store takes only its project offline | [call C77] |
| Pushes carry a request id and are checked before a retry | [D-121 R15] |
| The health screen shows backup age and warns when the last snapshot push is over one hour old | [D-192] [D-182] |
| RPO and RTO monitoring. The health screen and the brief show snapshot age against the 1-hour loss limit, and nightly copy age. With the standby add-on, they also show the last full restore drill on the standby machine and its time against the 4-hour limit | [D-192] [D-182] [call] [D-245] |
| Gate C is a same-machine restore from the backup destination into isolated staging, with the original fenced. It passes before the build passes milestone M1 (`06` H.6 Gate C) | [D-191] [call] [D-245] |
| The two-machine loss drill is the exit test of the standby add-on | [D-245] |
| Milestone M3 repeats the one-machine restore drill with real connectors. The drill record keeps the loss, the confirmation, the lost window, the first claim and the last repo able to claim. Only the outage notice drops | [D-248] |
| A restore is disaster recovery, never an undo. It records the lost window | [D-121 R1] [call C77] |
| A restore runs on a copy, then swaps. Web approval only (AP-OPS) | [D-121 R13] |
| After a restore, work after the backup point reconciles from git as untracked work | [call C77] |
| A restore never reuses an item id that may be known outside the store | [D-183] [call] |
| Ids come from ranges reserved ahead. A new range waits for the destination's acknowledgment when a destination is set. While the destination is unreachable, the server uses the range it has. It refuses new items when that range runs out, with "id reservation needs the backup destination". With no destination, ranges are local. Changing or removing the destination first transfers the id high mark durably | [D-248] |
| A restore with no trusted ledger opens a new id namespace and keeps the old ids as aliases. The restored content stays marked "not reconciled" until the operator confirms the purges and revocations that came after the backup | [D-245] |
| Restore drills run in the pipeline on copies. Only the pipeline on the home server uses real-store copies, in a throwaway volume deleted after the stage. Dev machines use fixture stores | [call] [D-240] |
| A common recovery manifest ties together catalog, project stores, mirror pins, pending approvals and the snapshot head of one backup point. The manifest holds digests and references only. The catalog copy sits next to it. The hourly manifest carries the list of pinned commit ids. The pins themselves come from the forge and the nightly copy (D-236). It names agent sessions as rebuildable: they are not copied, and after a restore each agent resumes from its last handoff and the journal | [D-171] [D-218] [call C126] [D-245] |
| A restore raises the server epoch by one. Connectors, runners and the standby machine keep the highest epoch they saw and refuse a lower one. A former home server that returns reads "fenced" and accepts no write, claim or approval | [D-218] [call C125] [D-245] |
| After a restore every session ends, every machine client enrols again, and recovery codes are void. The first access needs the local reset with OS access (G.2.1) | [D-245] |
| After a restore, records that a connector or a runner queued under a lower epoch go to the replay inbox, facts included. They count as evidence only after a review applies them | [D-231] |
| Before a restore activates, the server checks the purge record. A copy that holds purged content is refused or purged first | [D-171] [D-128] |
| A purge record newer than the backup wins. Approvals answered or revoked in the lost window are asked again | [D-178] |
| The operator signs in to the restored server on its own, without the lost home server | [D-171] |
| Id reservations, purge records and approval revocations are written to the backup destination at each event when it is reachable, with the epoch. A restore reads them there. D-234 rules the unreachable case | [D-234] [D-245] |
| After a failover to the standby machine, snapshot pushes go on, and the health screen and the brief show "no second machine" every day until the operator names one. When the reserved id range runs out, new items are refused until then | [D-234] [D-236] [D-245] |
| With the standby add-on, a weekly readiness check on the standby machine: fetch the snapshot repo, build a staging copy from the newest manifest, integrity check, one sandbox job. The health screen shows the result. SP1 owns the check, as part of the standby process. SP6 packages it | [D-191] [D-236] [D-240] [D-245] |
| The health screen warns when the nightly copy is over 26 hours old or the readiness check is over 8 days old. It shows the drill date with no warning | [D-240] |
| `backup`: the CLI asks the server for an immediate snapshot push and a consistent copy. It resumes from an operation id. SP1 owns the operation and its status | [D-240] |
| The hourly recovery manifest lives on one manifest branch of the snapshot repo. That branch holds digests and refs only | [D-237] |

### G.6.1 Home-server-loss runbooks

One-machine restore. This is Gate C at milestone M1. At Gate C one scripted client per linked repo stands in for the connector [D-236]. The restore runs on the same machine, from the backup destination, into isolated staging. The original is fenced before activation. After the restore every session ends, every machine client enrols again, and recovery codes are void. The first access needs the local reset with OS access, and the operator enrols a new factor. The other rules of G.6 apply. [D-191] [D-245]

Milestone M3 repeats the one-machine restore drill with real connectors. The drill record keeps the loss, the confirmation, the lost window, the first claim and the last repo able to claim. Only the outage notice drops. [D-248]

Standby runbook. The runbook below belongs to the standby add-on. The two-machine loss drill is the exit test of the standby add-on. [D-245]

The 4-hour limit runs from step 2 until the last linked repo can claim again (step 9). The budgets below are estimates until a drill measures them. They sum to 3 hours 10 minutes from the loss when the operator confirms within 10 minutes of the notice. [D-182] [D-234] [D-236]

| Step | Action | Actor | Done when | Budget | Tag |
|---|---|---|---|---|---|
| 1 | The standby machine misses the heartbeat and sends the outage notice through its second ntfy instance, a path that does not use the home server | standby machine | the notice arrives | 10 min | [D-218] [D-234] [D-240] [D-245] |
| 2 | The operator confirms the loss. A home server that still answers is powered off or cut from the network | operator | the home server is silent | 20 min | [D-234] |
| 3 | `tamheed-agile-factory restore prepare` on the standby machine: fetch the snapshot repo, take the newest complete hourly recovery manifest (digests and references only, with the catalog copy next to it) whose digests verify, build the staging copy, rebuild the mirror from the forge and the nightly pin copy, run the integrity and purge-record checks | operator starts it, the server runs it | a restore report names the backup point, the lost window and any missing part | 45 min | [D-171] [D-128] [call C77] [D-234] [D-245] |
| 4 | The operator gets first access to the staging server with the local reset with OS access, enrols a new factor, and approves AP-OPS | operator | AP-OPS is recorded | 15 min | [D-121 R13] [D-192] [D-245] |
| 5 | Activation: swap, epoch plus one, new ids above the highest reserved range. Every session ends, and recovery codes are void | server | the health screen shows active and the new epoch | 10 min | [D-218] [D-183] [D-121 R1] [D-245] |
| 6 | `tamheed-agile-factory connect --reauth` on each consumer machine and runner: every machine client enrols again. The client shows a one-time code, and the operator approves it on the signed-in web page. The client receives the current epoch with its token. The address stays, because the restored server takes the same stable name (G.2.1) | operator, per machine | each connector passes its contract check | 60 min | [D-59] [D-234] [D-240] [D-241] [D-245] |
| 7 | Reconcile: fetch every repo. Commits after the backup point become untracked work. Lower-epoch records go to the replay inbox. Approvals pending at the backup point are asked again | server, Scrum Master, Planner | the lost-window report is complete | 30 min | [call C77] [D-231] [D-178] |
| 8 | A claim from the lost window answers "claim unknown after restore, claim again". The new claim binds the existing branch | consumer agent | the item is claimed again or listed as untracked work | — | [D-234] |
| 9 | Every linked repo can claim again: its connector passed its contract check, and a claim on one of its items or a test claim succeeded. Claims are then available | server | the drill record shows the loss, notice, confirmation, first-claim and last-repo times | — | [D-182] [D-234] |

- Activation (step 5) needs both the operator's confirmation in the AP-OPS request that the old home server is off, and a probe that finds no answer at the old address. [D-237]
- The standby machine holds only the credentials that this runbook needs (G.2). Step 7 runs the Scrum Master and the Planner. [D-240] [D-245]

## G.7 Upgrade and compatibility

| Rule | Tag |
|---|---|
| Backward compatibility and migration from older versions | [F-17] |
| An upgrade runs on a copy, then swaps atomically, removes nothing, and needs web approval | [D-121 R13] |
| Store files migrate at open after a consistent copy. A file newer than the server is refused | [call] |
| After a bad upgrade, fix forward with a patch release | [D-130] |
| Roll back to the pre-upgrade copy only when the store is unreadable. Record the lost window. Newer files go to quarantine | [D-130] [D-121 R13] |
| Process template upgrades reach projects as a reviewed migration | [D-39] |
| Process changes never rewrite item data | [D-121 R12] |
| Approvals, claims and jobs record the process-definition version. An upgrade that changes the D-204 definition raises the version. Old records keep their version | [D-204] [D-218] [call C127] [call] |
| The server sends `list_changed` after an upgrade and keeps tool names stable | [D-87] |
| Each project sets a minimum connector version | [D-121 R8] |
| Upgrade rehearsals on copies of real stores run in the pipeline before a release. Only the pipeline on the home server uses these copies, in a throwaway volume deleted after the stage. Dev machines use fixture stores. Each copy is a holder in the purge holder list (G.8) | [call] [D-240] |
| `upgrade`: the CLI gets and checks the artifacts. The server takes AP-OPS and makes the copy. The CLI swaps the containers. The new server migrates at open. The upgrade resumes from an operation id. SP1 owns the operation and its status | [D-240] |
| A direct upgrade works from any release of the current and the previous major. Older releases step through | [D-240] |

## G.8 Purge

| Rule | Tag |
|---|---|
| A purge reaches the live store, every revision, derived copies, mirror pins of named commits and the snapshot history | [D-128] |
| Only the purged project's snapshot branch is rewritten and force-pushed. Other projects' branches and recovery manifests stay valid | [D-128] [D-184] |
| A purge cleans only our own copies. A force-push does not remove old commits on the forge: they stay reachable by commit id and in other clones | [D-193] |
| A secret that reached the store, a snapshot or the forge counts as exposed. The purge flow and the brief tell the operator to rotate it first. They also tell the operator to ask the forge support to clear cached commits when needed | [D-193] |
| Scope also names: ADK agent sessions, LLM-call logs, runner logs and workspaces, and ntfy message caches | [D-192] [call] |
| An external telemetry stack is outside the server's reach. Telemetry carries no text, so a purge needs nothing there | [D-192] [call C47] |
| Before approval the purge flow lists the copies it cannot reach, such as a delivered phone notice or a cloud provider's log | [call C99] |
| A tombstone keeps who, when, which field and why, never the content | [D-128] |
| Web approval only | [D-128] [D-121 R13] |
| A purge runs on a copy, then swaps | [D-121 R13] |
| The same purge run replaces or scrubs the copies on the backup destination and, with the standby add-on, on the standby machine [D-245]. These are the nightly store copies and the hourly catalog copy. The purge does not leave them until the next nightly copy. The purge record blocks any older copy from a restore | [D-155] [D-171] [D-128] [D-193] [call C118] |
| A purge invalidates every snapshot push still queued. The one snapshot writer applies the history rewrite alone | [D-171] |
| A report sent to the feedback server is outside the installation's reach. Closed reports are kept for good there. The brief tells the operator to rotate the secret | [call C78] [D-246] |
| A maintainer can redact a kept report. A record with no content stays: the hash, the actor, the reason and the time. The reporter is notified and told to rotate the secret. Backups and restores apply the redaction. An encrypted security report follows its own offline procedure | [D-248] |
| SP1 keeps one holder list per project: project store, catalog, raw test reports, SP2 sessions and LLM-call rows, connector local journals, runner workspaces and runner logs, the ntfy cache, preview projects, archive attachments, rehearsal copies, the snapshot repo and the off-home copies. A purge sends one purge command to each holder. Each purge command is idempotent, each copy has a named scrubber, and each holder confirms. The purge completes only when every holder confirms. A failed holder keeps it open, and the server retries | [D-237] [D-240] |
| A holder that was offline confirms before the server accepts its next call. A design that adds a copy of project text adds a holder | [D-240] |
| The operator may mark a holder "lost or destroyed" with a reason, on the web with a fresh sign-in. The server revokes that holder's token. The purge then completes and records the attested holders | [D-241] |
| The operator sees one purge state, plus the names of the holders that have not confirmed (`04` F.8) | [D-240] |
| The inter-agent messages, tool call names and result codes of the activity view live in the project store, so a purge reaches them (`01` C.2.10) | [D-240] |
| In the SP2 holders a purge drops every session of the project and scrubs its LLM-call rows. Agents resume from handoffs. The operator accepts that this removes more than the named content | [D-240] |
| Raw test report files stay for the life of the project. A purge reaches them | [D-237] |
| The stored prompt and completion text of an LLM call, when text capture is on (`03` E.5.1). A purge drops it | [D-245] |
| Captured text is kept 30 days by default, a setting. Shortening the retention applies to existing captures. Expired text stays expired after a restore | [D-248] |
| SP1 runs a daily job that deletes expired captured prompt and completion text | [D-249] |

## G.9 Budgets

The rules are in `03-agents-and-access.md` E.5.2. The operations view adds:

| Rule | Tag |
|---|---|
| Budget state shows on the health screen and in the brief | [D-43] [call] |
| A spent budget never blocks deterministic paths | [D-121 R14] |
| The Verifier floor holds verification instead of using a weaker model | [D-133] |
| Real-host test runs stop before $5 per pipeline run and report what they skipped | [D-32] [D-157] |
| A host check that a capped run skipped counts as missing evidence for that host build | [D-171] [D-157] |
| The $5 and $60 default is provisional. Measured costs from the first field release set it | [D-156] [D-174] |
| A Verifier reserve slice, proposed 30%, keeps verification running when other agents spend the rest | [D-174] |

## G.10 Other operations

| Rule | Tag |
|---|---|
| Fail closed, and say so: a failed boundary refuses with its name and the last good contact | [D-121 R8] |
| A server outage freezes leases. A client outage lets them expire | [D-121 R4] |
| Disk full turns the server read-only and tells the operator | [call C77] |
| A project move freezes the project on the old server and imports it on the new one. It checks counts and gate results and leaves a redirect | [D-121 R13] [call C77] |
| One rebuild command regenerates every derived output. Any diff on a sound store is a defect | [D-121 R10] [call C77] |
| Docs, diagrams and user guides ship with each release, in English and Arabic | [F-07] [D-19] |
| A production rollback keeps Deployed, adds a rolled-back event per repo and environment, and needs the operator's answer | [D-129] |
| After a rollback, scope items show "not in production". A Production Bug explains it. The fix ships under a new version | [D-129] |
