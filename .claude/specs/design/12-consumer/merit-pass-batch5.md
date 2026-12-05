# Merit pass on batch 5

Date: 2026-12-05

Codex and OpenCode read `batch5.md` before the ruling and only read files. The tamheed agent answered seven questions from its field records of the original plugin, as evidence (field project names are replaced by neutral labels). The consolidation is in `batch5.md`.

## Codex

- X1 | agree | S17 already covers MCP sign-in and both connector credential flows on each host. | Correct both stale references. Keep S14 for session and version binding.
- X2 | amend | C8 settles connector enrolment. Replacing Q8 globally would change enrolment for other clients. The operator sees the user code, while the client retains the device code. | Test expiry, denial and interruption between enrolment of the two clients.
- X3 | amend | Set `onFailure: "block"` on Claude Code enforcement hooks. Configuring a handler cannot prove that the host loaded it. | Test denial, timeout, crash and missing registration on each supported floor. Claim hard enforcement only where proved.
- X4 | agree | Q10 puts the repo edits under one AP-PROC switch. R14 also requires proof that the legacy plugin stopped loading. | Keep claims blocked until a fresh session confirms the old note does not return.
- X5 | amend | Transferring a still-Active claim to another session changes who may write. An LLD author cannot resolve that by naming an endpoint. | Rule when the old session loses authority and how simultaneous resume attempts resolve.
- X6 | agree | The observations concern two independent outcomes: which plugin actually loaded and which text reached the model. Both need a probe on the pinned host. | Check model-visible content after start and resume, and refuse an effective user-scope install.
- P1 | amend | With SP1 up, a valid, non-denied token still works offline, including delegation checks. After expiry, treating failed authentication as a network outage could admit tracked work from a revoked machine. | Deny authenticated actions, retain only permitted local facts, and route uncapturable answers to the inbox.
- P2 | amend | A server-held grant avoids another machine secret. The pre-check cannot guarantee acceptance because expiry, sign-out, revocation or a web answer can occur while the dialog is open. | Recheck machine, request, choices, revision and delegation at capture. Keep web-only approvals out of chat.
- P3 | amend | Count shipped skills separately from promoted project lessons. The host evidence does not establish that an OpenCode skill automatically becomes a slash command. | Prove direct invocation. If needed, use a thin native alias only for a required command.
- P4 | agree | The marked pointer and promoted lessons give the connector a clear write boundary. A pointer instruction cannot prevent the host itself from retaining a summary. | Preserve user-authored text. On a conflicting pointer or lesson filename, stop and show the conflict.
- P5 | amend | A lower epoch in the result arrives after the first write may have committed. A pre-hook on a different connection cannot establish which server receives the MCP call. | Fence the actual MCP connection before mutation. If the host cannot prove that, use a scoped proxy or disable MCP writes.
- P6 | amend | A machine/version approval does not identify which repos’ protected files may change. One shared plugin upgrade can also affect sessions already running. | Approve the signed digest and affected repo edits. Recheck each loaded version and restore the last compatible signed version on failure.
- P7 | amend | Unlinking does not authorize deletion of unacknowledged journal entries under B4-11. Protected files can also contain user-owned settings. A lost machine cannot execute `uninstall`. | Drain or explicitly record discard, remove only managed entries, and allow remote revocation without claiming a local scrub.
- P8 | amend | A capture-only failure already falls back to web approval. A failed write-enforcement hook cannot itself guarantee that the session is read-only. | SP1 refuses claims and writes for that session. If native edits cannot be blocked independently, show the limit and stop tracked work.
- P9 | amend | A modified plugin can report its own expected digest. Verification at session start can also happen after plugin code has executed. | Have the trusted installer or launcher verify the resolved package before loading it. Keep the signed pilot bundle as the offline source.
- P10 | amend | An observed event can arrive after the first tool call. A plugin-load brief can belong to a different session and does not satisfy B4-6. | Gate each session’s first tracked action on initialization. If S3 finds no reliable gate, return that host limitation to the operator.
- P11 | amend | `headersHelper` runs per connection, so a long-lived connection can outlast its token. C7 already rules the failed-host MCP fallback. A local proxy alone neither refreshes authority nor preserves the approval boundary. | Test expiry mid-connection. Keep credentials separate and use C7 only for the failing MCP path.
- Part C G-05/O12 | Operator decision under X5. Distinguish reconnecting the same session from transferring an Active claim to a new session, including a fork with the original still alive.
- Part C G-14/O7 | Rule the fallback if the host cannot switch into the acknowledged worktree. Keep tracked writes blocked until the session proves its binding, or require a new bound session.
- Part C G-16/G-22/O8/O13 | Rule which operations remain available when Code Mode, a child session, an opaque shell action or an outage prevents enforcement. The hook names and message formats can stay in the LLD.
- Part C G-26 | Redacted local diagnostics can stay mechanical. A consumer-side telemetry exporter would add a data-egress path beyond the ruled SP4 exporter and needs an operator decision.
- Part C G-27/O15–O17 | Stop-word spelling is mechanical. Who may stop the unattended loop, whether a brake stops the next dispatch, and whether a headless session may act for an operator are authority decisions.
- Missing | Lost MCP write reply. P5’s “not sent” message is unsafe after an ambiguous timeout. Distinguish known-unsent from outcome-unknown and reconcile the original request ID before repeating the write.
- Missing | Approval credential access. An OS credential store alone does not prove that model-invoked commands lack access. Spike the actual access boundary on each host and OS. If hook-only access cannot be demonstrated, use web approval.
- Missing | Partial enrolment. If the MCP client succeeds but the approval client fails, define whether the installation stays unlinked or enters an explicit limited mode, and how retry reuses or revokes the first client.

## OpenCode

- X1 | agree | S17 is the ruled Keycloak MCP sign-in spike, so both stale statements should cite it. | None.
- X2 | agree | Device grant replaces SP1’s token handoff; “add machine” can still show the command while the client displays the user code. | State that tokens come from Keycloak; keep O1’s epoch carrier explicit.
- X3 | amend | S3 is OpenCode-only; Claude’s onFailure needs its own per-host contract test. D-29’s factual premise should be corrected, not just its implementation. | If the pinned Claude version fails, use soft enforcement and make no hard- block claim.
- X4 | agree | Later Q10/H.3.1 make switch mode the single AP-PROC editor, including plugin disable. | Failed switch restores prior plugin state and proves a new legacy session does not recreate the note.
- X5 | disagree | Extending claim_resume to a still-Active claim changes claim ownership and fencing, not LLD mechanics. | Split G-05: re-orientation is LLD; the operator must rule Active-claim resume/takeover.
- X6 | agree | Both conflicts need pinned-version tests; user-scope refusal must hold regardless of precedence. | Use plain stdout if additionalContext fails; retain the scope-refusal fallback.
- P1 | amend | Prefer (a), but queue-facts is wrong when the server is reachable and hooks stop. Fail closed: no tracked work after token expiry; claims/approvals never queue; chat waits on web. | Specify the unauthenticated health/brief path and lease/heartbeat behavior.
- P2 | agree | (a) keeps granting behind fresh web sign-in and server-side state. Pre-check failure or timeout must go to web. | Recheck delegation and exact question at capture; pre-check is not authorization.
- P3 | agree | (a) separates product-shipped skills from project-owned lessons, so learning does not stop at the cap. | Screen/review promoted lessons and budget their context; command-only product skills still count.
- P4 | agree | (a) keeps the memory footprint minimal; hooks and refusals, not a second rules file, carry discipline. | Add a doctor warning for conflicting user memory; never rewrite user-authored files.
- P5 | amend | (a) should not make hooks or per-result epochs the correctness boundary. Keep server-side epoch/session fencing; use hooks as defense in depth and to journal observed outcomes. | Name the Claude test; if MCP hooks/Code Mode fail, use the proxy or read-only/web fallback, not silent soft enforcement.
- P6 | agree | (a) matches protected-file approval and signed-release verification. Approval should bind version plus digest and every affected repo. | Disable floating auto-update; keep the old package runnable if the new connector cannot start.
- P7 | agree | (a) is necessary; guide-only removal leaves live credentials and protected files. | Add offline uninstall with pending revocation, active-claim/worktree handling and purge-holder confirmation.
- P8 | amend | (a) must be server-enforced: quarantine the session on a failed or missing self-check; a broken hook or brief cannot make it read-only. | Preserve reads, repair, handoff and rescue paths; define treatment of an already Active claim.
- P9 | amend | (a) needs an independent check: modified connector code can suppress its own digest check. Use cached signed metadata outside the package and CLI/server verification where possible. | Mismatch or unavailable metadata blocks tracked work, even offline; allow repair.
- P10 | amend | (a)’s fallback only turns chat off; it does not satisfy B4-6 or enforcement self-checks when no per-session signal exists. | Fallback must amend B4-6 or restrict OpenCode to read-only/web; test the first-MCP-call/session-id signal.
- P11 | amend | (a) is the only K3-compatible option. C7 must govern failed MCP sign-in; a local proxy must not invent a new token issuer. | Protect loopback proxy auth/lifecycle; OS storage is same-user, not agent-proof; handle store or connector outage.
- Part C: G-05/O12 | Operator | Active-claim resume changes ownership and fencing, as X5 says; only re-orientation belongs in the LLD.
- Part C: G-13 | Conditional operator | If heartbeat/cleanup requires a resident connector daemon, choose that architecture explicitly; otherwise accept lease expiry. Do not let the LLD silently add a daemon.
- Part C: G-22/G-16 | Conditional operator | If subagents or Code Mode hide tool calls from hooks, that is an enforcement escape and needs a ruled fallback, not an LLD note.
- Part C: O15 | Operator | Whether the loop driver or the new session claims changes actor and claim ownership; rule it with D-240 Q21.
- Part C: O18 | Drop as carried | It is already P6; keeping it in Part C creates two decision homes for the same upgrade contract.
- Part C: O1 | Conditional | It stays LLD only if existing enrolment/session-start calls can carry the epoch; a new token claim or C8 amendment returns to the operator.
- Missing row | Concurrent host sessions on one machine: shared machine actor, session-id source, claim/worktree isolation and wrong-session fencing need an end-to-end contract.
- Missing row | Host and connector auto-update: exact version pinning versus OpenCode floating checks and host upgrades, including a broken host upgrade, needs a ruled path.
- Missing row | Unify the P5/P11 local MCP endpoint: loopback binding, caller authentication, process/port lifecycle, crash recovery and token non-disclosure; do not build two proxies.

## Tamheed agent (field evidence)

- (1) Skills and commands
- 28 skills shipped: 10 load on their own and 18 are command-only, run as /tamheed:<name>. There is no commands/ folder (plugins/tamheed/skills/).
- Seen in use: loop-iteration and loop-guard in the lab (plans/evidence/loop-rehearsal-2026-11-17.md), orient-resume in field-b (FB-044), and standup and the slate page in both fields (FB-032, FB-033, FB-043). There are no per-skill usage counts.
- Promoted lessons become skill files: skill-promote writes .claude/skills/<name>/ in the repo by default, or ~/.claude/skills/ (skills/skill-promote/SKILL.md:35). Those files are operator-owned, and stale references in them are only reported (:89). No field trouble on record.
- The trouble that did happen: before v5.0.0 the plugin also had a root SKILL.md, and a plugin with a skills/ folder never loads it ([memory] v5.0.0).
- (2) Writing into host memory
- Tamheed writes the root CLAUDE.md: a stub when there is none, or an appended note section, and never more (tamheed_server.py:1474-1510). It also writes the package CLAUDE.md span, plus promoted skills on the operator's word.
- It never writes auto memory or rules files, and since plan 216 nothing at user level.
- On agents' own memory: lessons say to sweep the field's decisions and journal, not memory alone ([memory] v5.5.0 and v5.6.0). There is no evidence that tracker state kept in agent memory caused a field defect.
- (3) MCP versus the hook path
- All reads and writes go through the MCP tools. The one hook is SessionStart and reads only, so no hook sees tool calls; there is no PreToolUse or PostToolUse hook (hooks/hooks.json).
- There is no CLI. Lesson: a transcript with no hook rows cannot prove a hook did not run ([memory] v5.5.0).
- (4) Upgrades
- The operator runs claude plugin update --scope project in each repo, and a per-field brief guides the update. It has a guarded pre-check, a PRE commit, a restart, then package_migrate when the schema changed (plans/briefs/field-a-6.9.0.md:42-60).
- What went wrong:
- A user-scope record won the load over the repo's own ([memory] plan 216).
- A resumed session kept old tool descriptions (FB-026).
- The operator updating first broke the brief's PRE step (FB-036).
- The old migrate swap could lose data, but that was caught on copies before the release ([memory] v6.5.0).
- No evidence that a failed upgrade broke a field session.
- (5) Uninstall
- uninstall --scope strips the enable entry ([memory] plan 211). No field uninstall is on record.
- Left behind ([reasoning], from what was written):
- the package folder, which is committed;
- the root CLAUDE.md note section;
- the .claude/settings.json marketplace record;
- promoted skills;
- the uv cache.
- (6) Hook failure
- It fails open. On POSIX the command ends ; exit 0, and any exception prints one line, tamheed: resume unavailable (…), then exits 0 (plans/123-session-start-hook.md:16,30). The timeout is 10 seconds.
- The Windows twin has no ; exit 0, so a missing uv would exit non-zero ([reasoning], hooks.json). No field crash is on record.
- (7) OpenCode
- No evidence for OpenCode as a host. opencode ("Marid") appears only as the name of a v1 Keystone consumer repo (plans/006-b7-artifact-set-review.md:72, plans/010-*.md:35).

## Second pass (new rows P12 to P18, and the rewrites)

Codex: P12 amend (prove the old session ended, or explicit handoff; else lease or operator takeover; fence old heartbeats). P13 prefer (b) for paths that can write files or git refs. P14 amend (test unauthorized capture through the helper, not only credential reading). P15 amend (SP1 refuses half-enrolled clients; resume the same attempt; revoke on cancel or expiry). P16 amend (renew only with proved ownership; let the lease expire when unknown). P17 prefer (b): no session id exists before the host starts. P18 amend (bind the new session through P12; check write targets; park unattended work). Rewrites: X3 and P6 conflict with P8's quarantine; X6 test both output forms at resume; P2 web-only request types never go to chat; P4 do not scan private memory; P5 compare the client's high-water epoch, and enforce each tool's own claim rules; P8 state the local-write limit; P9 verify at each load.

OpenCode: X8 block writes when no trustworthy session id exists. P1 an unauthenticated health read, and the lease outcome. P3 a context budget for promoted lessons. P7 offline uninstall. P8 quarantine when the self-check report never arrives. P9 trusted check at session start. P11 fail closed when refresh cannot run; no static fallback token. P12 positive evidence of session end. P13 prefer (b) for write-capable paths. P14 agree and broaden to indirect use; a total failure needs a redesign. P15 agree; clean up abandoned clients. P16 amend; (c) as the fallback. P17 prefer (b). P18 agree; only for claims that need a worktree.
