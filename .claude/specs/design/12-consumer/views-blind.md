# Consumer agent: blind lists of aspects and flows

Recorded 2026-12-05. Read-only answers, kept as evidence. Codex and OpenCode got only the goal sentence. The tamheed agent answered what its first ten points (`../11-constraints/consumer-mechanics-tamheed.md`) missed. Nothing here is a decision.

## Codex

1. Consumer surfaces the LLD must specify
Deployment and trust diagram — host, model, plugin, connector command, OS credential store, repo/worktrees, Keycloak, server and forge. Show what can read, write or approve on one machine and across machines.
File inventory — exact paths, scope, owner and precedence for manifests, plugin enablement, MCP and hook config, the 3–5-line managed pointer and user-authored instructions. Keep secrets and absolute paths out of commits.
Entry points — distinguish operator CLI commands, host commands or aliases, skills, hooks and model-callable tools. Give each its caller, arguments, output, side effects and failure behavior.
Skills and frameworks — specify discovery, invocation and text for at most three skills. Map ECC and Superpowers outputs to items, evidence and handoffs while preserving each framework’s working method.
Agent-facing text — specify the pointer, approved kickoff prompt, brief order and line budget, lessons, pending obligations, handoff, tool-result guidance and controlled-English refusals with rule, boundary and next step.
Host events — map start, resume, tool request/result, question/answer, idle, compaction, stop and abnormal exit to payloads, ordering, timeout and fallback. Mark unavailable events explicitly.
Tool contracts — cover MCP read, plan, write, claim, evidence, converse and feedback groups. Give each its schemas, authority, expected revision, request ID, retry result and errors.
Identity — bind project, machine actor, host session, connector version and claim separately. Specify Keycloak enrolment, token storage, expiry/revocation and exact-question operator delegation.
Local state — define stores for repo mapping, active claim/worktree, highest epoch, cached outage policy, last contact, link operation and replay journal. Specify locking, crash recovery, purge and retention.
Git and filesystem — define tracked paths, protected files, docs exceptions, branch/ref rules, shell and native-tool coverage, worktree discovery, cleanup and Windows behavior.
Operations — specify UI settings and local repair, signed install/update, compatibility floors, drift, health, redacted diagnostics, revocation and safe unlink/uninstall.
2. Flows needing sequence diagrams, with failure branches
Install and connect → detect host/framework, enrol, approve repo intake, create Chore enabler. Show greenfield, adoption/intake, extra repo or machine, denied approval, interrupted link and same-operation retry.
Legacy switch → final import, AP-PROC edits, disable old plugin, verify drift and contracts. On failure restore the old writer. A fresh legacy session must not recreate the note.
Start or resume → resolve repo, authenticate, check epoch, loaded scope, floors and hook contracts, then inject the brief. Show unlinked repo, user-scope install, stale host, stale connector and unreachable server.
Pick and claim → atomic selection, branch/worktree setup, acknowledgment. Race two sessions, fail setup and lose the acknowledgment. Retry the same claim before allowing takeover.
Edit or run a shell tool → classify operation and paths, check claim/worktree, allow or deny, record actual result. Show docs, protected config, compound commands, hook crash and tool failure.
Record work → revision-checked MCP write, progress push, evidence and git_ping, then mirror fetch. Show stale revisions, duplicate creates, failed push and delayed mirror observation.
Wait, pause or take over → heartbeat an Active claim even during a dialog. Show expiry, revocation, handoff, one permitted rescue push and reclaiming the existing branch.
Ask the main agent or propose feedback → task ID, input-required reply or redacted proposal. Show timeout, resumed task, rejected access and web-only filing approval.
Approve in chat → pre-check exact question, show host dialog, capture answer, reconcile web race. Show prefill, timeout, changed choices, expired delegation, stale request and late answer.
Verify and merge → trusted run, head-bound PR pass, Verifying, merge, post-merge pass and close. Show head change, parallel merge failure, stalled takeover and the chore claimer’s close.
Finish release → check Go and expected remote head, promote, tag and confirm through the mirror. Show void Go, moved main, reused tag, partial promotion and lost acknowledgment.
Compact, stop or crash → request handoff when possible, recover from the journal otherwise, then build the next brief. Show an interrupted write and a still-live claim.
Disconnect and recover → apply cached block/queue policy, reconnect, compare epochs, replay once. Claims and approvals never queue. Lower-epoch records go to review. Restore requires re-enrolment and lost-window claims bind the existing branch.
Run unattended → start one session per item, pick and claim atomically, then park or continue. Show stop words, brakes, no eligible work and a host that exits mid-item.
Upgrade, purge or detach → recheck loaded versions and drift, scrub local queued copies, then acknowledge. Show an offline holder, a failed upgrade and a worktree retained for unpushed commits.
3. Host differences to prove on pinned builds
Claude Code loads marketplace plugin taf and CLAUDE.md. OpenCode loads a pinned npm plugin and AGENTS.md. Specify project-scope discovery, skill/command availability and protected paths for each.
Claude Code fetches the brief through SessionStart. OpenCode injects it through plugin setup. Test resume, compaction and stop separately on each host, including a missing callback.
Claude Code uses PreToolUse denial. OpenCode’s permission hook needs S3 crash, timeout and malformed-output tests before claiming hard enforcement.
Claude Code question capture relies on observed PostToolUse behavior. OpenCode’s form reply needs S4 correlation with the question. Failed capture routes that host to the web.
Probe MCP authentication and session/version headers per host. S14 fallback accepts only a brief-supplied session ID open for that token. Probe spend separately and distinguish unavailable, zero and unattributed amounts.
4. Most likely omissions
Two sessions can share a machine credential. MCP calls go directly from host to server, so associating them with the last hook session can fence the wrong claim.
Three independent conditions need different outcomes. A host below its floor is soft-enforced, a connector below its floor retains reads only, and silence leaves enforcement unknown.
Approval authority can leak through ordinary-looking text. Keep tool replies, host questions, capture credentials and web step-up distinct. Screen untrusted content before it enters briefs or prompts.
A passing PR can change before merge. Bind proof to the exact head. A hook notification, inspection record or agent-reported verdict cannot establish Closed.
Leases, hours and cost use different clocks. Heartbeat through idle waits, cap activity gaps at five minutes, and preserve unattributed spend when no item can be identified.

## OpenCode

1.1) Aspects—packages/install: Claude plugin/marketplace versus OpenCode npm package, project-scope-only install, host/version detection, connector floors and upgrades, plugin manifests and MCP configuration.
1.2) Repo/onboarding: CLAUDE.md/AGENTS.md pointer, plugin enable, protected files, connect/--reauth/switch command arguments and exit codes, one-time enrolment, AP-PROC link, intake values, resumable operation id and Chore enabler.
1.3) Local state/secrets: exact state/journal paths and schemas, server/repo map, cached levels, epoch, last contact, pending link, session/claim/worktree map and timers; MCP token in host config, approval token in OS credential storage, never
env/MCP.
1.4) Session/context: start, resume, multiple sessions, idle/wait, compaction, stop and handoff; brief content/line budget, current obligations, lessons, soft-enforcement notices and at most three skills.
1.5) Hook protocol: every matcher and message—session start, pre/post tool, git ping, heartbeat, handoff, contract/drift, replay, worktree ack and approval capture—with fields, output, exit codes, timeouts and fail-closed behavior.
1.6) MCP/A2A: remote HTTP authentication, session/version headers and fallback session id, tool schemas/errors, dual MCP revisions, list_changed, restart/renamed-tool behavior, floors and the A2A bridge; no approval through MCP/A2A.
1.7) Claims/worktrees/loop: one active claim per session, all claim states, branch/worktree binding, setup ack, lease/heartbeat, takeover/lost-window reuse, cleanup with unpushed commits, and the unattended loop’s picker, stop words, brakes
and parking.
1.8) Enforcement: source-path lists, edit/write/commit/push/merge/tag checks, direct-main refusal, non-Active exceptions and rescue ref, protected-file drift, head-bound PR checks, release Go, used-version tags and expected-main promotion.
1.9) Approvals: question pre-check and text/id hash, host dialog, approval-token capture, first-answer-wins, Stale/Void/Late, pre-filled/timeout/unknown shapes, mismatch to web, contract failure disabling chat and no offline queueing.
1.10) Offline/restore/purge: unreachable level and cache, facts-only queue, replay/inbox split, epoch fencing, token re-auth, lost-window reclaim, lost-ack dedupe, lower-epoch replay review and local-journal scrub/confirmation.
1.11) Evidence/adapters: post-tool facts, git pings, active hours, host spend, handoffs, test command/platform/adapter/report paths, ECC/Superpowers mappings, lesson candidates and untrusted-text screening.
1.12) Agent text/diagnostics/tests: pointer, skills, brief, tool descriptions and controlled-English deny/notice codes; connector logs/OTel/last-good-contact/silence; per-host crash/timeout/bad-output, capture, upgrade, real-host and Windows
tests.
1.13) Tamheed migration: final-import order, approved switch edits, plugin disable as freeze, old-span removal/pointer write, drift/contract evidence, claims blocked until pass, failed-switch rollback and no legacy-note resurrection.
2.1) Flow—connect/enrol/link: detect → code → web approval → token delivery → intake/Chore/pointer writes; branches: refusal/expiry, user-scope host, missing intake, interruption/resume, denied protected-file change and server unreachable.
2.2) Flow—session start/MCP/upgrade: load plugin → scope/version/contract/drift reports → session_start → cache levels/epoch/brief → bind MCP session; branches: silence, soft enforcement, chat off, cache-empty block, lower epoch, stale tool
listing/renamed tool.
2.3) Flow—claim/worktree/loop: pick/claim → branch/worktree setup → idempotent ack → active session/heartbeat; branches: setup failure or lost ack with same claim, takeover/lost-window reuse, missing test intake, no item, stop/brake/parked and
unpushed cleanup.
2.4) Flow—edit/commit/push/stop: pre-tool allow/deny → work → post-tool facts/hours → git ping → heartbeat/handoff; branches: wrong item/branch/worktree, non-Active claim, hook crash/timeout, server down/queue, expired lease, missing handoff
and retained worktree.
2.5) Flow—chat/web approval: request → pre-dialog match → operator answer → capture → first-answer application; branches: pre-filled, timeout, unknown shape, text/id mismatch, no request id, Stale/Void/Late, revoked approval and web-only
fallback.
2.6) Flow—offline/restore/re-auth/purge: journal facts → replay/dedupe → inbox review; branches: state writes never replay directly, lower-epoch records, former-server refusal, token refusal/connect --reauth, lost-window reclaim and offline
purge confirmation.
2.7) Flow—merge/release finish: head PR pass → Verifying → merge → post-merge evidence/tag; branches: operator-verified check, parallel-merge ownership, head without pass, diverged main, void Go, reused version and non-Active write exceptions.
2.8) Flow—connector switch: final import → AP-PROC edits → plugin disabled → reports → switch passed/claims open; branches: incomplete evidence keeps claims closed, failed switch restores tamheed writes, and a later legacy session must not
recreate the old note.
3.1) Host differences—mechanics: Claude uses marketplace plugin, CLAUDE.md and SessionStart/PreToolUse/PostToolUse; OpenCode uses npm plugin, AGENTS.md and plugin-setup instructions; question/form shapes, MCP headers, config files and
protected-file lists differ.
3.2) Host differences—capability/fallback: OpenCode hard block depends on S3, chat capture on S4 for both hosts, MCP headers on S14, and handoff/spend on host support; otherwise use soft enforcement, web approval, brief session ids or “spend
unavailable”.
4.1) Most likely missed—races/bypasses: MCP calls bypass the connector command, so session binding, claim/worktree ack, first-contact epoch, lost replies, replay idempotency and tool-list upgrades need explicit end-to-end cases.
4.2) Most likely missed—local lifecycle/false security: state/journal format, retention and purge are easy to omit; hooks share the agent’s OS user, shell/worktree breaches can be invisible, and silence, unpushed worktrees and stale agent text
must not read as compliance.

## The tamheed agent (what the first answer missed)

Read only, nothing changed. These are the parts the last answer did not cover.
- Learning which tool to call, and in what order:
  - The tamheed skill holds the 22 stages (plugins/tamheed/references/workflow.md).
  - The note's operating rows and rosters arrive with handoff_emit, and the TOOLS descriptions are what the client reads
    ([memory] v5.7.0: the registered text in TOOLS[name][1], never the docstring).
  - The client defers tool loading, so the first lab pass guessed three parameter names before it loaded the schemas (F6,
    plans/evidence/loop-rehearsal-2026-11-17.md).
- Description length: no total was measured. The note's growth in characters was recorded per change
  (plans/256-*.md:109). Docs that vary by product keep a 25-word cap ([memory] v6.3.0).
- Refusals and error text:
  - Refusals name the allowed columns (FB-035, R147) and the existing row's title plus the next free id (FB-034, R146)
    (plans/256-*.md:35-36).
  - An agent sending partial rows was refused (F6).
- Operator approvals in chat: operator_confirm plus confirmed_by on guarded writes, and force only on the operator's own
  words (CLAUDE.md gates section). The operator-interview skill and the slate page put the questions
  (plugins/tamheed/server/slate*.py).
- Two sessions or worktrees: a single-writer data/.lock per checkout, read by observe_lock, cleared by package_unlock
  (db/CANONICAL.md; plans/224-lock-boot-session.md). A copied lock counts as a stray ([memory] v6.4.0). Ids are not
  coordinated across branches.
- Version mismatch:
  - package_open refuses a store that is not 4.x, and a store behind the schema shows as missing columns
    (tamheed_server.py:1906).
  - server_info reports the server version, and the hook's trace line names the bundle version ([memory] v5.6.0).
  - The client can list old tool descriptions after an update (FB-026).
- Uninstall: uninstall --scope strips the plugin's enable entry ([memory] plan 211). Package data stays in the repo,
  since it is committed. No other evidence.
- Offline or server down: the server and the hook run through uv with PEP 723, and the first run fetches the MCP SDK
  (CLAUDE.md commands). There is no evidence on offline behaviour. If the server is down the hook still prints, because
  it reads the store without the server or the lock (resume_hook.py:10).
- Settings the operator changes: the install scope is the measured case (a user-scope record wins the load, [memory]
  plan 216). The lab harness runs with --setting-sources (rehearsal §1). There is no other evidence.
- Output styles and status lines: no evidence.
- The agent's memory against the store: the reading-the-record and written-claims skills say to query the row before
  claiming anything about it, and that a fact without its instrument is only a memory of a fact
  (skills/session-handoff/SKILL.md:50). Lesson: sweep the field's own memory too ([memory] v5.6.0).
- Cost and context:
  - 18 skills are command-only to keep their descriptions out of the context ([memory] v5.0.0).
  - The handoff is capped at 25 lines and 4,000 characters, and the hook block at 40 lines.
  - A limited read returns the lowest ids, not the newest rows ([memory] v5.6.1).
  - The Field project A package size was measured before the standup page was built ([memory] v6.6.0).
  - The lab loop passes cost 4.41 USD for 5 passes ([memory] plan 248).
- Generated pages: review.html and the standup page are rebuilt by export_html and standup_report. The review page's
  history was the field's main secret-scan cost (DEF-224 and ADR-0052, plans/165-*.md:26).
