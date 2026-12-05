# The original tamheed: consumer-side mechanics and their field lessons

Recorded 2026-12-05. Read-only answer of the tamheed agent, kept as evidence for the consumer-agent part of the LLD (D-244). Citations point into the original tamheed repo. Nothing here is a decision.

Read only, nothing changed.
(1) Skills: there are 28 (plugins/tamheed/skills/*/SKILL.md).
- Ten load on their own when relevant: tamheed, package-writes, reading-the-record, written-claims, plain-english,
  operator-interview, session-handoff, ci-evidence, measurement-evidence, test-evidence.
- The other 18 are command-only (disable-model-invocation), which keeps their descriptions out of the context ([memory]
  v5.0.0).
- Used: loop-iteration and loop-guard, in the lab rehearsal (plans/evidence/loop-rehearsal-2026-11-17.md), and
  orient-resume in Field project B (FB-044). There is no evidence of per-skill usage counts or of skills being ignored.
- Lesson: a plugin that has a skills/ folder loads no root SKILL.md ([memory] v5.0.0).
  (2) Slash commands: there is no commands/ folder. The 18 command-only skills are the commands, run as /tamheed:<name>,
  for example /tamheed:standup and /tamheed:loop-iteration.
  (3) Hooks: one SessionStart hook, on startup, resume, clear, compact and fork. It runs server/resume_hook.py with a
  10-second timeout (plugins/tamheed/hooks/hooks.json).
- What it does: prints the resume block, at most 40 lines (resume_hook.py:43). It screens instruction-shaped prose, never
  takes the lock, and writes a trace line only when TAMHEED_HOOK_LOG is set.
- Failures:
  - JSON additionalContext did not work; plain stdout does (resume_hook.py:3-6, [memory] v5.1.0).
  - Since 6.5.1 the hook names a package whose store is behind and screens its own failure line ([memory] v6.5.1).
  - No evidence that it was slow.
    (4) Packaging: the marketplace and the plugin are both tamheed, installed per repo.
- Lessons:
  - A user-scope install record wins the load over the repo's own record ([memory] plans 211 and 216).
  - A reload restarts the server but keeps the tool list the session already recorded (FB-028, [memory] v5.8.1).
  - A resumed session keeps the old tool descriptions (FB-026, plans/165-169-batch-fb026-fb027.md:20).
    (5) Memory files:
- The root CLAUDE.md holds the heading plus @<pkg>/CLAUDE.md (tamheed_server.py:1459-1508). The package CLAUDE.md holds a
  marker span that handoff_emit rebuilds every time (:5763).
- Stale cases: a v1 note with no markers could never be updated (plan 027, :5755 comment), and a root file holding only
  the note gets a warning (:5742).
  (6) Handoff: a handoff journal entry written before a compaction, at a session's end, or when handing to another
  session.
- It has five sections: resume at, in flight, awaiting the operator, verified facts (each with its query), and do not
  carry. The caps are 25 lines and 4,000 characters (skills/session-handoff/SKILL.md:34-56).
- What went wrong: lines carried word for word through eight handoffs (FB-027). The handoff-repeated advisory now flags
  them (tamheed_server.py:4419).
  (7) Compaction: session-handoff runs before it, and the hook prints the resume block again after it (matcher compact).
- Lesson: a compaction re-records the server process's tool listing ([memory] v5.8.1). No other evidence of anything
  lost.
  (8) Resume: the hook output comes first, then server_info(), whose resume block is the same text.
- What went wrong: stale tool descriptions in a resumed session (FB-026). The handoff journal row's time was fixed in
  v6.5.1 (FB-033, [memory]).
  (9) Orientation: /tamheed:orient-resume reads the resume block, the package and the latest handoff. package-onboarding
  is for a first session.
- What went wrong: a started slice had no defined resume point until 6.9.0 fixed step 7 (FB-044,
  plans/256-field-round-6.9.0.md:47).
  (10) Subagents: none. No skill mentions a subagent or the Agent tool. There is no evidence of subagents in consumer
  sessions.
