# Mapping review by the tamheed agent

Status: INPUT. Source: the tamheed agent (the agent that owns the tamheed repo and its project memory), under the read-only
query contract, 2026-12-02 (D-60). It checked the proposed family-to-type mapping of `06` and `09` against
`plugins/tamheed/db/schema.sql`, the migrations and `RELATION_RULES`. Tags: [repo] = read in a file, [memory] = its project memory.
Its reply is kept verbatim below. Line breaks are rejoined where the terminal wrapped them.

Q1. Lost rules, most severe first
[repo] db/schema.sql: AC + TEST as one Test Case breaks the AC rule. Approved ACs are immutable (trigger), while a test's Pass/Fail is mutable state.
[repo] db/schema.sql: AV rows key on ac_id only. Merged with tests, a verdict could attach to a test, and readiness (ACs latest-Met) loses its subject.
[repo] db/schema.sql: NFR moved off the backlog drops it out of requirements. NFR is requirements.kind, so it has mandatory source_kind/source_span, mvp, verification_method, ACs, G-TRACE and G-REQ-SRC.
[repo] db/schema.sql: DEC + ADR under one Tier field keeps the immutability only if Tier drives it. The trigger blocks edits to an Approved ADR (including confirmation). DEC is a full-row upsert, and amends targets decisions.
[repo] db/schema.sql: SC + WVR fuse two contracts. SC needs a NOT NULL decision_ref, Proposed→Approved→Merged and drift deltas.
[repo] db/schema.sql: WVR is rule + approver ("never the working agent") + expires, with no lifecycle. It is reported waived, never silent.
[repo] server/tamheed_server.py: GATE as a field loses the blocked_by → execution-gate target. It also loses gate_kind (ready/done/checkpoint/approval), outcome Go/Hold/Redirect/Kill, package-wide applies_to and human_required.
[repo] db/schema.sql: DW as a Deferred story loses activation_trigger, invariant_at_stake and the Activated state.
[repo] server/tamheed_server.py: it also loses the carries edge (WBS→DW) behind the deferred-work-carried advisory. The DDL calls deferred work "the strongest signal" from the field.
[repo] server/tamheed_server.py: supersedes is SAME_TYPE and stays within one family (governance.md). In merged types, a DEC could supersede an ADR, or a Spike-HYP a POC, unless the rule checks Kind.
[repo] server/tamheed_server.py: kind-specific endpoints are lost unless the rules read Kind. Examples: discharges targets assumption/OQ/hypothesis but not dependency; verifies targets hypothesis but not POC; satisfies comes from POC only.
[repo] db/migrations/002_lessons.sql, 003_skills.sql: LL + CONV + SKL loses the operator-confirm gate on lessons and learned_from (exactly six targets). It also loses skills.upstreamed_to / lessons-stranded and CONV's mitigates → risk.

Q2. Mapped wrong or too lightly
[repo] db/schema.sql: DEF as child of a User Story is wrong. found_in points at a slice, phase or AC, and fixed_by names the fix. A defect need not break a story.
[repo] db/schema.sql: DEF readiness blocks on open critical/high severity. Keep severity plus that rule, and make the parent optional.
[repo] db/migrations/005_feedback.sql: FB as metadata is too light. It is the field's report channel: Proposed → Confirmed (operator_confirm + confirmed_by), local-tool rows, then Reported.
[repo] db/migrations/008_prompts.sql: PRT as an Epic/Feature field is too light. Prompts are kickoff/phase/situational rows, and the emit refuses without an Approved kickoff named by entry_point.
[repo] server/tamheed_server.py: STK as metadata breaks provenance. derives_from targets a stakeholder.
[memory] Field project B joined 121 list-valued layers with '+' to fit a declared set (6.9.0). Custom fields need list values from day one.
[repo] db/schema.sql: MS as an iteration node is acceptable. v4 already demoted it to a label (phase_id + due, no lifecycle), and "a milestone that gates is an execution_gate".
[memory] RISK as its own type is right. Field project B's RISK-013 shows that risk_state + discharged_by are set only on the operator's word.
[memory] WBS → Task is right. Field project A has 398 of 488 work-done entries carrying slice_id, so Task→Feature parenting matches real use.

Q3. Keep from v4
[repo] CLAUDE.md: keep Review on Task and Feature, distinct from Closed and never counted as done. Keep closing Epic/Feature guarded by the readiness blocking rules, with force needing the operator's words.
[repo] db/schema.sql: verdicts append, and only the LATEST counts. Keep against_commit, verified_by human/agent/ci, and an evidence chain.
[repo] db/schema.sql: keep one id namespace (entity_index) across all types, plus G-IDS consistency.
[repo] db/schema.sql: keep disposition + disposition_reason_ref and introduced_in/retired_in (supersede, never delete).
[repo] db/schema.sql: keep omissions. G-SET needs "absent on purpose" recorded, not inferred from an empty table.
[repo] db/schema.sql: keep relates_to as the one untyped escape hatch. binds_to was deleted for zero usage, so measure link use before adding 14 custom link types.
[memory] Do NOT copy trg_requirement_auto_advance as is. F9: a load re-advances a requirement that was set back. The parked fix moves the cascade into audit_record, journaled.
[repo] plugins/tamheed/db/CANONICAL.md: keep a byte-stable export (an idle round trip gives zero diff) as the reviewable history.

## Second review (2026-12-03), on the revised mapping

Q1 still unfixed (it saw a summary, not `design/01-process-model.md`): stakeholder as a provenance target, list-valued custom fields, the severity rule for open critical/high defects, a Bug linking to the AC it fails, supersede-never-delete (disposition_reason_ref, introduced_in/retired_in), Lesson upstreamed_to and the lessons-stranded advisory and CONV mitigates Risk, AC immutability also locks its parent links, measure each custom link type before shipping it.
Q2 prompts as documents loses: the emit refusal without an APPROVED kickoff (execution-plan approval approves the plan, not the text the agent runs), Draft/Approved/Superseded on the prompt text, the phase link, the binding of a situational prompt to a scenario skill, the roster of approved prompts that a fresh agent reads, kind-specific scans (status claims in kickoff rows, dangling ids, plain-English checks). Minimal fix proposed: a Document of kind prompt with status, phase link, skill binding, and an emit refusal without an approved kickoff.
Q3 new losses: feedback text leaves the project, so redaction must be part of the approved text, and local-tool feedback rows need a home. Production Bug Found In must allow zero or many stories (cause = environment, bugs spanning stories). State whether an open critical/high Production Bug blocks the next release. Tier must freeze once approved, and Amends must refuse an ADR-tier target (supersede only). Verdicts for Closed-after-merge must be against the MERGE commit, and the green run recorded by verified_by = ci. Name the integration branch per project, not always `develop`. Open ruling R9: does an agent's Met verdict advance a requirement.
