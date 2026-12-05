# Batch 5: consumer-agent gaps

Date: 2026-12-05

Status: RULED on 2026-12-05 (D-252). Revised after two merit passes before the ruling. See the Rulings section.

## Sources

- `grid.yaml` and `grid.md`: the coverage grid, 85 rows over both hosts (Claude Code: 95 ruled, 11 spike, 38 open carriers; OpenCode: 80 ruled, 17 spike, 49 open, 3 not applicable).
- `gaps.md`: the 31 gaps G-01 to G-31 of the grid, and the three checks.
- `flows.md`: 17 sequence diagrams, 21 open points O1 to O21, 9 contradictions T1 to T9.
- Evidence: `views-blind.md`, `host-facts.md`, `../11-constraints/consumer-mechanics-tamheed.md`.

Each operator row merges the gaps and open points on one subject. Rows marked [mine] carry the consolidating agent's own recommendation. Every option that rests on a spike names it and its fallback.

## How the merit pass changed the batch

Codex, OpenCode and the tamheed agent answered before the ruling (`merit-pass-batch5.md`). Both reviewers amend most rows the same way: enforcement decisions sit on the server, a hook or a brief is never the only wall, and a check that the checked code can fake is not a check. The recommendations below are rewritten with their points. Both reviewers lift four carried items to the operator (P12 to P16 below). Tamheed field evidence: its one hook (SessionStart) failed open; every read and write went through MCP, and no hook saw a tool call; it wrote only its CLAUDE.md note, never host memory; a user-scope install once won the load over the repo's own; no field uninstall happened.

## Part A: confirmations

| Id | Contradiction or settled point | Fix |
|---|---|---|
| X1 | SP3 2.2 and SP1 say "no ruling names the spike" of the MCP sign-in through Keycloak (grid 5, T5) | Cite S17 (PD H.4, D-248). S14 stays for session and version binding |
| X2 | PD F.8 and D-240 (Q8) say the server hands the token to the client; D-245 (U3) says the "add a machine" screen shows the one-time code (T4, T8) | For connectors only, use the D-248 (C8) wording: tokens come from Keycloak by its device grant; the client keeps the device code, the screen shows the user code, and the operator approves on the signed-in page. Other clients keep Q8. Enrolment also returns the server epoch (C8) |
| X3 | D-29 says both hosts document fail-closed hooks; Claude Code hooks fail open unless the hook sets `onFailure: "block"` (grid 6, T1); tamheed's own hook failed open | The connector sets `onFailure: "block"` on every Claude Code enforcement hook, and a per-host contract test proves denial, timeout, crash and a missing registration on each supported version. A version that fails is left out of the published floor table, so it is not supported; a runtime self-check failure quarantines the session (P8). D-29's premise is corrected to "fail-closed when configured and proved" |
| X4 | PD D.3.5 P-16 says the operator disables the tamheed plugin; D-240 (Q10) and PD H.3.1 put every repo edit of the switch in the connect switch mode (T6) | The switch mode disables it under the AP-PROC approval. Claims stay blocked until a fresh session shows that the old note does not come back; a failed switch restores the old plugin state |
| X5 | PM §6.4.1 says "explicit resume call"; F.2.4 `claim_resume` covers only Paused and Verifying claims (T7) | Re-orientation on resume goes to the LLD (G-05). Who owns an Active claim on resume is row P12 |
| X6 | Evidence against evidence: JSON `additionalContext` against plain output; user-scope against project-scope load (grid 7, T9; tamheed: user scope won once) | Both become hands-on tests on the pinned host versions. The user-scope refusal holds whichever wins. Both output forms are tested for what the model sees at start and at resume, with competing install scopes present |
| X7 | Consumer-side telemetry (G-26): a local exporter would add a data path beyond the one SP4 exporter of D-240 (U7) | No exporter on a consumer machine. Redacted local diagnostics only (format in the LLD) |
| X8 | Several host sessions on one machine (missing row, OpenCode) | Settled: each session is recorded under the machine actor (D-48, SP3 U31 a), holds at most one claim (D-49), and each claim binds its own worktree. A write from a session that does not hold the claim is refused, by the session id (S14, with the D-241 brief-supplied session id as its fallback). Where no trustworthy session id exists, tracked writes are refused |

## Part B: rows for the operator

### P1. Keycloak down while the server is up (G-02)

Ruled: hooks stop when Keycloak is down longer than the token life (D-245 K1). Not ruled: what they answer.

- (a) [mine, amended by both] An unexpired, non-denied token keeps working, since SP1 checks tokens offline. After it expires, the session is fail-closed: no claim, no write, no tracked work. Claims and approvals never queue. The "queue facts" outage level is not used, because the server is reachable. A chat answer that cannot be captured waits in the web inbox. An unauthenticated health read gives the session the "sign-in service down" message for its brief; the health screen shows it too. The Active claim's heartbeat stops, so its lease runs out as ruled.
- (b) A grace period: the server accepts an expired machine token for a set time while Keycloak is down (a setting). A revoked machine keeps working for that time.

### P2. The 12-hour chat-approval delegation (G-03, O11)

Ruled: per-machine operator delegation, 12 hours (D-245 K6), carrying only the operator's own answers (D-248 C4).

- (a) [mine, amended by both] The operator grants it in the web UI after a fresh sign-in, for one machine. The server keeps it; nothing on the machine holds it. Before the dialog shows, a pre-check asks the server whether the question may be answered in chat: a live delegation for this machine, and a request type that is not web-only (AP-FILE, AP-OPS and the other web-only approvals never go to chat). If not, or if the pre-check fails or times out, the question goes to the web inbox. The pre-check is not the authorization: at capture the server checks again the machine, the request, its type, the choices, the revision and the delegation. It ends at 12 hours, at sign-out in the web UI, or by a revoke on the machine's screen.
- (b) The operator grants it from the machine with the connector command, by a device-code sign-in. The other rules as (a).

### P3. Skills, slash commands and promoted lesson files (G-09, G-10)

- (a) [mine, amended] The product ships at most three skills, counted apart from the project's promoted lesson files (PM §3.20), which do not count. Product skills that are command-only still count. Each product skill can be started as a slash command; a spike proves this on OpenCode, and if it fails, a thin native command alias is added only for a skill that needs one. Promoted lessons are screened and reviewed like other lessons, load on demand, and their descriptions share a context budget that the LLD sets.
- (b) As (a), and promoted lesson files count against the cap.
- (c) No cap on shipped skills; each one must earn its place in review.

### P4. What the connector writes in host memory (G-11)

- (a) [mine, both agree] Only the pointer section (3 to 5 lines) and the promoted lesson skill files. Never host auto memory, other instruction files or global files, and never user-written text. On a conflict in a file the connector manages (pointer or lesson file name), it stops and shows the conflict. It never reads or scans the operator's private host memory. The pointer says that the tracker is the source of truth.
- (b) As (a), plus one rules file per host for the discipline text.

### P5. MCP calls go around the connector (G-15)

MCP calls go from the host to the server directly, so the connector cannot fence them or put them in the local journal.

- (a) [mine, rewritten after both] The server is the wall. Each MCP write carries the client's highest seen epoch (a durable high-water mark on the machine), and a server with a lower epoch refuses the write (D-231): this catches a restored older server, which would accept its own epoch. The server also fences by session id and enforces each tool's own claim rules. Hooks also see MCP tool calls where the host fires them (a spike proves it on both hosts), as a second wall and to record outcomes. A lost MCP write reply is never reported as "not sent": the next call reconciles it by its request id (D-121 R15). MCP writes do not queue while the server is down; the next brief lists what is unsent or unknown. PM §9.2 offline replay covers only the facts the connector records. A host path that hides MCP calls from hooks follows P13.
- (b) A local MCP endpoint in the connector carries every MCP call, so one path fences and journals all of them. More machinery: loopback binding, caller check, process life, crash recovery.

### P6. Connector and host upgrade (G-23, O18)

- (a) [mine, amended by both] The operator approves one upgrade: the signed package digest and the protected-file edits in each affected repo, in the web UI or at the upgrade command. Floating auto-update is off; versions are pinned. After the upgrade each session rechecks the loaded version. On a failure the connector restores the last compatible signed version and reports it. A host version that is not in the floor table, or that fails its checks, quarantines its sessions (P8) until the operator restores a supported host or a compatible signed connector passes its checks.
- (b) An upgrade from a signed release needs no approval; the drift report records it.

### P7. Unlink a repo, remove a machine, uninstall (G-24, O20)

- (a) [mine, amended by both] The connector command has `unlink` (one repo) and `uninstall` (the machine), each approved in the web UI. They first drain the journal (send what is unacknowledged) or record the operator's discard (B4-11); they remove only the entries the connector manages and keep user settings and committed history; they release or hand off an Active claim and keep a worktree with unpushed commits. Uninstall also disables the plugin and revokes the machine's Keycloak clients. A machine that cannot reach the web UI can still uninstall after a local confirmation: it wipes its credentials, and the revocation and the purge confirmation wait for the next contact or are done from the web UI. A lost machine is removed from the web UI: its clients are revoked there, with no claim of a local scrub.
- (b) Not in v1: a guide only.

### P8. A failed enforcement-hook self-check (G-30)

- (a) [mine, amended by both] The server quarantines that session: SP1 refuses its claims and writes. A session must send its initialization and contract report before its first tracked write; with no report, its writes are refused the same way. Reads, repair, handoff and the rescue push (under its existing rules) stay open. An Active claim of that session is paused. The brief says why, how to repair, and that SP1 cannot stop local file and git writes on that machine. A failed chat-capture check alone only turns chat approval off.
- (b) A warning only.

### P9. Connector package integrity (G-31)

- (a) [mine, amended by both] The trusted CLI, a separate signed program, checks the resolved connector package against the signed list of the installed release, from signed data kept outside the package (the pilot bundle when offline): at install, upgrade and `connect`, and at each session start when the start hook runs it. The connector's own report is only a second check. A mismatch or missing signed data quarantines the session (P8) until a repair. Limit, stated in the guide: plugin code that the host loaded before the check has already run.
- (b) Trust the host's marketplace or npm install.

### P10. OpenCode has no session-start hook (G-04, T2)

D-250 (B4-6) runs the contract test at each host session start. OpenCode plugin setup runs at plugin load, which can serve many sessions.

- (a) [mine, amended by both] The first tracked action of each new session id is held until that session is initialized (brief, contract test, epoch read). A spike proves that the signal comes before the first tool call. If no reliable gate exists, OpenCode sessions do no tracked work (read and web approval only) until a later host version gives one; this changes OpenCode's place as the first-built host (D-245 N5) and returns to the operator then.
- (b) Amend B4-6 for OpenCode: the checks run at plugin load only, and a long-lived plugin process serves sessions that were never checked.

### P11. Fresh 5-minute tokens on the machine (G-01, O21, T3)

- (a) [mine, amended by both] The connector command refreshes tokens and keeps its refresh credential in the OS credential store. The host MCP config holds no token: on Claude Code, `headersHelper` asks the connector command for a fresh token on each connection, and a spike tests a token that expires during a long connection; on OpenCode, S17 tests its OAuth with Keycloak. If a refresh cannot run (credential store or connector failure), tracked work stops and the screen shows the repair; no long-lived token is placed in the host config. If S17 fails on a host, only D-248 (C7) applies: only that host's MCP path falls back to the K1 fallback (server-issued machine tokens). No new token issuer.
- (b) A longer token life for MCP only (for example 1 hour) in the host config. Changes D-245 (K3).

### P12. Resume and takeover of an Active claim (X5, G-05, O12; both reviewers: operator)

- (a) [mine, rewritten after both] A new session on the same machine takes over the Active claim at once only with positive evidence that the old session ended (its session-end event, or the connector's check that its process is gone) or with the old session's explicit handoff. The move is atomic from the expected owner. From then on the server refuses writes and heartbeats from the old session id. With no such evidence, the claim waits for its lease to end or for the operator's forced takeover in the web UI, and the worktree is reconciled. On another machine, the ruled takeover and rescue rules apply.
- (b) No fast path: the claim always waits for its lease to end (30 minutes) or for the operator's forced takeover in the web UI.

### P13. A host path that hooks cannot see (G-16, G-22, O8; both reviewers: operator)

Examples: OpenCode Code Mode, a host subagent whose tool calls fire no hook, a compound shell command.

- (a) [changed to the reviewers' choice] The connector turns such a feature off where the host allows it, and checks at each session start that it stays off. A path that hooks cannot see and that can write files or git refs makes the session read-only for tracked work, because the server cannot undo a local write. A path that provably cannot write may stay, and the brief says it is not watched. A compound shell command that the classifier cannot read is refused in a tracked session.
- (b) [the first recommendation] Soft enforcement for an unseen path that cannot be turned off: the health screen and the brief say so, and the server-side walls still hold.

### P14. The approval credential and the model's own commands (missing row, Codex)

The OS credential store is per user, so a shell command that the model runs may read the approval credential.

- (a) [mine, amended by both] A spike tests, per host and per operating system, both ways a model-run command could approve: reading the approval credential, and calling the connector's capture path or its local socket without the operator. Where either works or stays unproved, chat approval is off on that host and system (web approval only). If it fails everywhere, chat approval returns to the operator for a redesign.
- (b) Accept the risk: the K6 delegation and the capture checks limit what a stolen credential can approve.

### P15. Partial enrolment (missing row, Codex)

C8 enrols two clients per connector. The MCP client can succeed while the approval client fails.

- (a) [mine, both agree] The machine stays not linked until both clients are enrolled, and SP1 refuses a client of a machine that is not fully enrolled. After a crash the same enrolment attempt resumes. Cancel or expiry revokes the clients that did enrol, in either order. If one credential is lost later, the machine returns to not linked until it is enrolled again.
- (b) A limited mode: MCP works, chat approval off, until the approval client enrols.

### P16. Heartbeat and timers with no hook firing (G-13; OpenCode: operator if a daemon is needed)

D-237 (U11) renews an Active claim by a heartbeat every 5 minutes, also while no hook fires (a long dialog).

- (a) [mine, amended by both] A small helper process per host session sends the heartbeat and runs the drift timer, with no machine-wide daemon. It renews only while it can prove that its session still owns the claim; when ownership or liveness is unknown, it stops and the lease runs out. A spike tests it through idle dialogs, crashes, sleep, reboot, resume, Windows and OpenCode. Fallback if the helper fails: (c), no timer, and the lease runs out during a long idle time.
- (b) One resident connector process per machine runs all timers.
- (c) No timer: the 30-minute lease runs out during a long idle time. This amends D-237 (U11).

### P17. Authority in the unattended loop (G-27, O15 to O17; both reviewers: operator)

D-240 (Q21) splits the loop into the SP3 loop driver, the SP1 picker and the SP2 brakes and parking.

- (a) [changed to the reviewers' choice] The loop driver starts a host session; once the session is initialized, it picks and claims for itself through the SP1 picker, atomically. Brakes are checked before each dispatch, and a brake stops the next dispatch. Only the operator stops the loop (a stop word typed by the operator, or stop in the web UI); the current headless session then hands off and ends. A headless session never answers an approval; approvals wait in the web inbox.
- (b) [the first recommendation] The loop driver claims for each new session before it starts it, and passes the claim. A failed start can strand that claim.

### P18. Worktree binding when the host cannot move into it (G-14, O7; Codex: operator)

- (a) [mine, amended by both] For a claim that needs a worktree, tracked writes stay blocked until the session works in that worktree and its write targets are checked. If the host cannot move the session there, the operator starts a new session in the worktree folder, and it takes over the claim through P12. In the unattended loop, a failed restart parks the work. A missing or broken worktree is repaired without switching the main checkout.
- (b) The session works in the main checkout on the claim's branch.

## Part C: carried with no ruling

To the LLD (mechanical): G-05 re-orientation on resume (ownership is P12), G-06 re-orientation after compaction, G-07 asking for a handoff, G-08 agent-facing text, G-12 host events beyond F.4, G-13 timers, G-14 worktree setup and reuse (the fallback is P18), G-16 tool names and descriptions (unseen paths are P13), G-17 OpenCode MCP config place, G-18 "user scope" on OpenCode, G-19 settings-applied report, G-20 intake proposals, G-21 local state and journal format, G-22 host subagents (escapes are P13), G-25 purge to the connector, G-26 local diagnostics format (X7), G-27 loop stop-word spelling (authority is P17), G-28 framework adapters, G-29 host spend reading; flow points O1 to O10, O13, O14, O16 and O19 where they match these. O1 stays in the LLD only if the enrolment answer of C8 carries the epoch, as X2 says.

To the spike plan (hands-on tests): FIRST in the plan, the OpenCode per-session gate (P10): OpenCode is built first (D-245 N5), and a "no" makes OpenCode read-only for tracked work, so it must be known before building starts (side agent's note, 2026-12-05). Then: tool hooks on MCP tools on both hosts (P5), `headersHelper` with a token that expires mid-connection and OpenCode OAuth with Keycloak (P11, S17), `onFailure: "block"` per version (X3), `additionalContext` and scope precedence (X6), Code Mode, subagents and compound shell (P13), credential access by a model-run command per host and system (P14), skills as slash commands on OpenCode (P3).

LLD requirement (side agent's note, 2026-12-05): with no cap on product skills (P3 c), the LLD sets a size budget for skill names and descriptions in each session, beside the context budget of promoted lesson files, so that the count can grow without crowding every session.

Spike plan requirement (side agent's note, 2026-12-05): many D-252 rows fail safe by stopping work (L1, P6, P8, P9, P10, P13, P14), and several depend on spikes S22 to S28 that have not run. The spike plan must include a one-page view: for each spike, what still works on each host if it fails, and the combined worst case, shown to the operator before building starts.

The 17 diagrams of `flows.md` are checked by a lint script but not yet rendered. They render on the review page.

## Rulings

Operator answers, 2026-12-05:

- X1 to X4: confirmed as written.
- X5 to X8: confirmed as written.
- P1: (a) fail closed after the token expires.
- P2: (a) granted in the web UI.
- P3: (c) no cap on product skills; each one must earn its place in review. Not the recommendation. The parts of (a) that (c) does not state (each product skill also a slash command, the load-on-demand and context budget of promoted lesson files) are not ruled and go to the LLD as open items.
- P4: (b) the pointer, the promoted lesson files, and one rules file per host for the discipline text. Not the recommendation. The rest of (a) holds: never auto memory, global files or user text; stop on a conflict; never read private host memory.
- P5: (a) the server is the wall, with the client's high-water epoch on each MCP write.
- P6: (a) approve the signed digest and the protected-file edits; versions pinned.
- P7: (a) `unlink` and `uninstall`.
- P8: (a) server quarantine.
- P9: (a) the trusted CLI checks the package.
- P10: (a) gate the first tracked action of each OpenCode session.
- P11: (a) the connector refreshes tokens.
- P12: (a) fast path only with proof of the old session's end or its handoff.
- P13: (a) turn the feature off, else read-only for write-capable unseen paths (the reviewers' choice).
- P14: (a) test both ways per host and system, else web approval only.
- P15: (a) not linked until both clients enrol.
- P16: (a) a helper process per host session, fallback no timer.
- P17: (a) the session claims for itself (the reviewers' choice).
- P18: (a) tracked writes wait until the session works in the worktree.

Every row is ruled. Recorded as D-252 in `decisions-log.md`.
