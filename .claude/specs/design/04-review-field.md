# Field-friction review by the tamheed agent (2026-12-03)

Status: INPUT for the review round. Source: the tamheed agent, read-only query contract. It saw a summary of the core mechanics, not the spec. The start of its Q1 answer was cut by the terminal scrollback.

Q1. Where it will hurt or stall (most severe first, recovered top of the answer)
[memory] One claim, branch and worktree per item does not match how the fields worked. One field works on one feature branch per slice, and binds one commit to several work items routinely.
[memory] Per-item worktrees would multiply merges and CI runs for each slice.
[memory] The operator becomes the bottleneck. Hash-bound approval of every change to approved text means a typo fix needs a Change Request.

Correction by the coordinator after checking the spec: "a pause costs redone work" does not hold. A Paused claim resumes with a fresh lease, and an Expired claim leaves its branch, rescue ref and handoff for the next owner (`01-process-model/04` §6.4.1).

Q1. Where it will hurt or stall (most severe first)
[memory] One claim, branch and worktree per item does not match how the fields worked. Field project B works on one feature branch per slice,
and work_bind routinely binds one commit to several work items.
[memory] Per-item worktrees would multiply merges and CI runs for each slice.
[memory] The operator becomes the bottleneck. Hash-bound approval of every change to approved text means a typo fix needs a Change
Request.
[repo] plugins/tamheed/server/tamheed_server.py: v4 runs STE rewrites of existing register text "row by row, with a STOP per
batch". Under strict seal, every reworded approved row becomes a separate CR.
[memory] The field operator approves in batches from a recommendation (recommend-by-default since 5.4.0). Single-item hash
approvals would sit unanswered.
[memory] Closed only after merge plus CI on the merge commit: Field project B keeps long-lived slice branches, so items pile up in Resolved.
[repo] CLAUDE.md: the slice rule (open work including Review blocks closing) then holds the Feature open for the life of the
branch.
[memory] Heartbeat leases vs real sessions: compaction, long tool runs and operator pauses are normal. I already saw a dead-holder
lock and a named holder that was never checked.
[memory] Since an expired claim never revives, a pause costs redone work rather than a resumed one.
[memory] Windows worktrees: git objects are read-only (a plain delete fails), CRLF needed an eol=lf rule, and shell quoting mangles
scripts. Per-item worktrees multiply this on the Windows machine.
[memory] Away mode relies on the unattended loop, which was never run in the field. The only evidence is my headless lab rehearsal,
and it stopped at the slice close and at an open question.

Q2. Rules the field would break within a week
[memory] "Local tools read-only": both fields wrote package data through their own scripts (Field project A generators, Field project B batch scripts and
a layer-join fix).
[memory] Tamheed's answer was to govern those tools (operator-confirmed local-tool rows), not to ban them. Without a server-side
batch write, they would bypass the rule.
[memory] Field project B's 6.9.0 path was declare → census → fix every listed row in ONE merge batch. Per-row approval or per-claim fencing
breaks that.
[memory] One item per claim: agents would claim slice-sized items, or commit several items under one claim to keep the bind.
[memory] Strict seal: the operator would loosen it or pre-approve broadly. Field project A moved to "report only a failure", which shows the
operator's tolerance for ceremony is low.
[memory] Lease length: the first stall after a compaction would push the lease to "effectively never expires".
[repo] plugins/tamheed/db/migrations/008_prompts.sql: Approved prompt rows are edited in place in v4 (ruling P11). The field would
edit kickoff and phase prompts without a CR.

Q3. Still impossible
[repo] plugins/tamheed/db/schema.sql: in v4 an agent may record a verdict (verified_by agent), and the field's execution sessions
did so in-session. With agents barred, every AC waits on the Verifier, so G-PROGRESS coverage drops until it runs.
[memory] One commit bound to several items (work_bind with a list) has no place under per-item fencing.
[memory] The field keeps its package in its own repo beside the code, and commits package data with the work (the fields' git
history is the record). A standalone server loses that same-commit pairing unless the export is committed with each merge.
[memory] Local stdio use with no network: both fields run the server per repo through the plugin. Phone and web approval needs a
hosted service the fields never had to trust.
[memory] Fixing a wrong write right away by the agent itself (correction in the same session): the field did this through
substitute/merge and retire on edges. "Corrections append" keeps it, but only if agents may append corrections without the
operator.

