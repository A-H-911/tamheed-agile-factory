# Prune pass (D-214): what to cut

Status: RAW PROPOSALS, NOT VERIFIED. Both reviewers worked read-only, on 2026-12-03, after D-218. They were asked only for removals and merges, each with the operator minutes per week it saves. Cutting a D-row needs the operator; cutting a call does not. The verified, merged list feeds the "cut" column of the Gate A page.

## Codex

[inspected] Read-only review. I read files only, changed nothing, ran no state-changing commands, started no agents, and answer only in this pane.

**P0-1 · [reasoning]** The largest saving is to stop creating a separate release for routine feedback. The safest saving is to remove the Verifier’s test-authoring rights: that reduces both its conflict of interest and the operator’s mandatory audit population. Removing approval *names* saves little where D-136 already gives the operator one answer.

**P0-2 · [inspected]** Minutes below are combined across both anchors. **Operator** means the cut revises a binding decision. **Call only** means the provisional mechanism can be cut without reopening the cited decision. D-206 keeps approved types in v1, so actual type removals are operator choices under D-214. No cut below erases historical records.

### Ranked cuts

| No. | What | Remove or merge into | Estimated operator min/week saved | What breaks or which risk returns | Decision touched |
|---|---|---|---:|---|---|
| CUT-01 [reasoning] | Dedicated Patch for routine accepted feedback | Put the fix in the next scheduled release. Keep the existing urgent Hotfix path and notification of the fixed version. | **4.0** = one avoided Patch per fortnight × 8 min of incremental scheduling, Go and release-check audit | Routine fixes reach consumers later. Story and test audit obligations travel with the fix. | **Operator** D-65, D-67, D-145, D-164; PM §10 |
| CUT-02 [reasoning] | Verifier rights to create or ready Test Cases | Remove both rights. Existing consumer/Analyst authors and consumer readying cover the work. Verifier retains rejection, inspection and verdicts. | **2.0** = two future Verifier-written cases/week × 1 min of audit beyond the ordinary sample | A missing test goes back to its author and can lengthen verification wait. Existing Verifier-written tests still receive the D-213 audit. | **Operator** D-153, D-200; preserves D-213; PD §E.2.5 |
| CUT-03 [reasoning] | Routine prose in the daily standup report | Drop the recap. Keep the existing pending decisions, exceptions, chores, operator checks and restructuring undo entries together in the daily report. | **2.0** = four reads × 30 seconds of duplicated narration | Less narrative context when returning after an absence. The journal and board already retain events and state. | **Operator** D-117 for report scope; D-125, D-185, D-187, D-199 entries retained |
| CUT-04 [reasoning] | AP-CLOSE for a sprint whose members are all Done | Close automatically on the existing Done outcomes and freeze the report. Keep AP-CLOSE for carry, return, split, cut or cancel. | **1.0** = one clean close/week × 1 min of outcome review; no credit for a second click when the next seal is batched | Operator loses the opportunity to hold an otherwise completed sprint open. No unfinished work is disposed of automatically. | **Operator** D-83, D-120; PM §§6.2–6.3 |
| CUT-05 [reasoning] | H.7 weekly retrospective time estimate and 20% discrepancy investigation | Remove this second account of the week. Use the existing deduplicated active-time records, chat capture and manual entries for outside work. | **1.0** = one weekly self-report × 1 min; no credit for investigations | Missing manual entries become harder to detect. This is the least attractive top-ten cut if much operator work happens outside the product. | **Call only**, PD §H.7; D-194/D-207 still count every minute |
| CUT-06 [reasoning] | AP-EPIC as a second end-of-phase decision when the same scope already has release Go | Merge that Epic decision into the existing Go answer when both are ready. Retain independent Epic go/no-go when scope or timing differs. | **0.75** = one coincident Epic/release per fortnight × 1.5 min of repeated context | No saving for an Epic spanning releases or whose exit criteria become provable later. | **Operator** D-83, D-109; D-136 already supports content-bound batches |
| CUT-07 [reasoning] | AP-OPTOUT and the Verifier’s regression opt-out right | Remove the exception. Fixed defects’ reproducing tests stay in regression. | **0.5** = one opt-out decision per fortnight × 1 min | Slow or obsolete cases can consume runner time. This trade is unfavorable for a fleet dominated by long-running regression tests. | **Operator** D-91, D-200; C105 opt-out clause |
| CUT-08 [reasoning] | AP-MOVE exception above the daily restructuring cap | Remove the over-cap approval path. The existing cap ends restructuring for that day; existing under-cap undo remains. | **0.5** = one exceptional batch per fortnight × 1 min | A genuine bulk reorganization takes more days. Rank edits remain free. | **Operator** D-199; C104; PD §F.2.8 |
| CUT-09 [reasoning] | AP-RPT as an approval of the report itself | Freeze the existing report as the record of AP-GO or AP-CLOSE. Drop its separate approval meaning. | **0.25** = one remaining snapshot/week × 15 seconds of report-specific review; **zero clicks saved** | The operator attests the decision, but no longer separately attests the report wording. Historical snapshots remain. | **Operator** D-83; D-136 already shares the answer; PM §4 |
| CUT-10 [reasoning] | Post-seal sprint date edits and their AP-SEAL exception | Remove the edit. Use the existing end date, late-work marking and close outcomes. | **0.25** = one date exception per four weeks × 1 min | A genuine calendar disruption appears as late or carried work. | **Operator** D-109; removes the date-change clause of C67; D-76 fixed cadence |
| CUT-11 [reasoning] | Feature AP-PLAN, its approval flag and its conditional transition | Drop the optional `execution-plan-approved` rule. Keep the Feature’s plan text and ordinary scope approvals. | **0 by default**; about **1** for each enabled plan review in a week | Projects using the option lose the explicit implementation-plan checkpoint. The separately approved skeleton plan is unaffected. | **Call only** C102, AP-PLAN clause; PM §§3.3, 4.2; D-196 retained |
| CUT-12 [reasoning] | Spike kind **Hypothesis** as a separate parent record | Merge into the existing Hypothesis field of Experiment or PoC. Remove the parent’s special auto-close and copied Outcome. | **0–0.5** = at most one duplicate outcome to read per fortnight × 1 min | Several experiments can no longer share one independently tracked hypothesis. Each completed Spike still needs its D-95 follow-up. | **Operator** D-61, D-192 m1; C11 and corresponding C102 clause |
| CUT-13 [reasoning] | Shared Steps and Shared Parameters types and their two dedicated links | Keep steps and parameter values in Test Cases or their existing automation references. Remove the two shared-record lifecycles and their freshness pins. | **0–0.5** = at most one shared-definition investigation per fortnight × 1 min; principally a design saving | Shared manual scripts can diverge. Imported suites using shared records lose that editing granularity. Command, adapter, image and case-revision freshness still matter. | **Operator** D-84, D-206, D-218; PM §§3.12–3.13, 5; C12/C127 in part |
| CUT-14 [reasoning] | `Satisfies / Satisfied By` | Use the already specified C25 mapping to `Implements` where endpoints permit it. Drop `Satisfies` from new work. | **0–0.25** = an occasional link-choice clarification; no gate reads it | A historical distinction is lost in new work. PoC sources need particular care because `Implements` has narrower source endpoints. | **Operator** D-61; C25 already identifies the cut; PM §§5–5.1 |
| CUT-15 [reasoning] | Live link-use census and monitoring the share of `Related` | Drop the live control-plane counts. Keep the existing preview-import fidelity counts. | **0 normally**; up to **0.25** if someone reviews the chart monthly | Less evidence about post-migration link usage. No item or gate loses evidence. | **Call only** C24/C26 in part; D-40 import reporting retained |
| CUT-16 [reasoning] | G-SET and its recorded-omission exception | Remove the project-wide required-kind inventory gate and its omission paperwork. Keep per-story readiness, trace and criterion checks. | **0 normally**; about **1–2** in a week requiring an omission decision | An empty or atypical project loses an early warning that its expected artifact types are absent. | **Operator** D-22, D-135; C86; PM §8 |
| CUT-17 [reasoning] | The 29 opt-in advisories | Remove the optional catalog from v1. Keep the blocking gates, evidence checks and named operational health signals. | **0 with defaults**; savings only where advisories were enabled and read | Projects lose optional early warnings. This is predominantly a scope cut, not a route to the weekly target. | **Operator** D-22; PM §8 |
| CUT-18 [reasoning] | Separate `decision_draft` and `risk_draft` engine tools | Merge into the Architect’s existing scoped `item_create` for those types. Keep the same create rules and independent approval. | **0 recurring**; two fewer tool contracts, no human answer removed | Less specialized tool guidance for the Architect. | **Call only** for tool shape, PD §§E.2.8, F.2.3, F.2.8; D-163 authorship retained |
| CUT-19 [reasoning] | Separate Gate A rulings for clauses already superseded or settled | Merge C31’s unapproved-tag clause into D-209/C121, C100’s deploy-observation clause into D-218, and C108’s force prohibition into D-203. Keep genuinely discretionary clauses in their parent calls. | **0 recurring**; about **1.5 minutes once** = three duplicate rulings × 30 seconds | Less historical rationale on the ruling page; the original decision log retains it. | **Call only** C31/C100/C108 in part; D-188 still covers every genuinely provisional choice |

### P1 · Top ten

**P1-1 · [reasoning]** In rank order: **1** fold routine feedback into scheduled releases; **2** remove Verifier test authorship and readying; **3** cut daily recap prose; **4** auto-close all-Done sprints; **5** drop the second weekly time estimate; **6** combine coincident Epic and release decisions; **7** remove regression opt-outs; **8** remove over-cap restructuring approvals; **9** drop separate report attestation; **10** freeze sealed sprint dates.

### P2 · Weekly minutes before and after

**P2-1 · [inspected]** Week Trace 2 §6.4 gives **8 batched operator answers in Flow and 12 in Sprint over two weeks**. It counts answers and runs, not observed operator minutes. H.7 counts human time across both anchors, including audits and outside work. D-207 applies the ceiling to **each** calendar week.

**P2-2 · [reasoning]** For a combined scenario with one anchor at each traced workload, the baseline is **36 minutes/week**: 10 batched answers × 1.25 minutes = **12.5**; release audits **12**; daily-report reading **2.5**; weekly reconciliation **1**; other operator work, including uncoded interventions and exception handling, **8**. These durations are assumptions. Machine runtime contributes zero unless the operator actively attends to it.

**P2-3 · [reasoning]** The top ten save **12.25 minutes/week** in that scenario, taking **36 → 23.75**, or **about 24 minutes/week**. CUT-01 counts only the avoided release overhead. CUT-02 counts incremental audit work on releases that still happen. CUT-04, CUT-06 and CUT-09 count only residual review time after existing batching. No type, link, tooling or one-time Gate A saving enters this total.

**P2-4 · [reasoning]** The margin depends on the actual work mix. If no routine Patch disappears and no incremental Verifier-written cases would have been audited, the estimate becomes **29.75 minutes/week**. One exceptional release week can still fail D-207. The estimate supports pruning; it does not establish acceptance.

### P3 · Cuts considered and rejected

**P3-1 · [reasoning]** **Reject cutting release-audit coverage or excluding audit time.** That makes the metric easier to pass by weakening the evidence used to detect a false green. CUT-01 removes an actual release; CUT-02 removes self-authorship. Neither excuses an audit that is due. (D-181, D-194, D-207, D-213.)

**P3-2 · [reasoning]** **Reject merging the PR check, post-merge run and combined release run.** They answer questions about different commits or artifacts. A second parallel merge can fail after both PR heads passed. (D-103, D-175–176, D-210.)

**P3-3 · [reasoning]** **Reject automatic approval with undo for Go, disclosure, purge or an unverified merge.** A later reversal cannot recall a deployed artifact, public text or erased data. The existing undo fits reversible backlog restructuring. (D-68, D-128, D-189, D-199, D-209.)

**P3-4 · [reasoning]** **Reject erasing Acceptance Criterion, Waiver or Change Request as types.** Their identities bind evidence, exceptions and scope changes to specific revisions. Removing them would shift reconciliation back to the operator, especially after a partially applied change is revoked. (D-61, D-96, D-186, D-211.)

FLEET-DONE m2-tamheedlight-202612031800-a45o ok


## OpenCode

Copied from the screen; every number CUT-1 to CUT-40, P1 to P3 present.

READ-ONLY PRUNE: I used only read/grep within permitted specs, excluded both private analysis files from every search, ran no commands, changed or shared nothing, started no agents, and answer only here.
Estimates are operator minutes/week; “call” means Gate A can cut it, while a D-row needs the operator.
CUTS — ranked by minutes saved against risk
- CUT-1 | [reasoning] Remove standalone SM daily report/daily S1 set → existing brief, health and approval inbox | 10/wk: 2 anchors × 5 days × 1 min reading | chores/drift less visible | D-117,D-142,D-187,D-199; C47
- CUT-2 | [reasoning] Remove routine operator re-audit of every release check/story sample → existing independent gate examples and known-bad fixtures; VE-written tests stay separate | 24/wk: 2 anchors × 16 items × 45 s | correlated false
greens may escape | D-181,D-194,D-207; C120
- CUT-3 | [reasoning] Remove Sprint mode, AP-SEAL/AP-CLOSE/AP-MODE/AP-AWAY and sprint membership → Flow only | 5/wk: 2 answers × 1.5 min + 2 min setup | sealed cadence and H7 mode coverage lost | D-73,D-76,D-83,D-131,D-198,D-206; C29,C67
- CUT-4 | [reasoning] Remove hour estimates, capacity, velocity/burndown and verified-hours reports → existing throughput/cycle-time views | 2/wk: one Flow setup input × 2 min; report review unpriced | weaker capacity forecasting | D-51,D-77,
D-116,D-138,D-143; C5,C6,C47
- CUT-5 | [reasoning] Remove in-flight migration resume/already-merged machinery → import settled items; re-enter active work manually under D-216 | 2/wk: 8 min/repo over four weeks | active history/context needs re-entry | D-40,D-171,D-192,D-
203,D-215,D-216,D-218; C110,C124
- CUT-6 | [reasoning] Remove mandatory Change Request Decided By links and Won’t-fix Approved Decision → Change Summary/Change Set and resolution reason | 2/wk: one avoided Decision/AP-DEC per week across anchors | weaker decision traceability
| C85; D-61,D-83 if ratified
- CUT-7 | [reasoning] Remove VE create/Ready Test Case rights and the VE-written release audit → CA/AN author; VE executes/reviews | 2/wk: two audited cases × 1 min | less independent test authorship | D-47,D-91,D-200,D-213; C105,C120
- CUT-8 | [reasoning] Merge AP-EPIC into AP-GO; an Epic outside a release closes on its VE gate → no separate Epic answer | 1.5/wk: one Epic/week combined × 1.5 min | go/no-go judgment less prominent | D-83,D-109; C84
- CUT-9 | [reasoning] Remove Patch kind/AP-SEAL scheduling → ordinary Release | 1.5/wk: one Patch/week combined × 1.5 min | same-day feedback batching weakens | D-65,D-72,D-145,D-164; C28,C32
- CUT-10 | [reasoning] Remove multi-repo atomic release/candidate/promotion → one release per repo | 1.5/wk: six extra review minutes per four-week multi-repo release | cross-repo atomicity lost | D-80,D-122,D-169,D-175,D-180; H.7 coverage
call
- CUT-11 | [reasoning] Remove AP-MOVE/daily cap and MA-PL restructuring path → PL ordinary edits with existing inverse-move undo | 1.5/wk: one capped batch/week × 1.5 min | injected restructuring returns | D-125,D-199; C104
- CUT-12 | [reasoning] Merge per-story AP-REQ into one Feature approval containing stories/criteria → same content hash set | 1/wk: four stories × 15 s less navigation | stories easier to rubber-stamp | D-62,D-83,D-136; C85
- CUT-13 | [reasoning] Remove AP-OPTOUT → VE reason applies, audited in release evidence | 0.5/wk: one opt-out/fortnight × 1 min | regression coverage can shrink | D-91,D-200; C105
- CUT-14 | [reasoning] Remove Execution Gate type, Gates link and AP-GATE → existing transitions/AP-FORCE | 0.5/wk: one gate answer/week assumed | custom human checkpoints lost | D-63,D-110,D-144,D-206; C16
- CUT-15 | [reasoning] Merge Lesson Improve+Sustain and approve once at promotion → one Lesson kind, one AP-LES | 0.5/wk: one less lesson answer/fortnight | unreviewed lessons reach brief sooner | D-61,D-83,D-97; C21
- CUT-16 | [reasoning] Remove tag-only mode → git flow only | 0.5/wk: one branch/tag exception/week assumed | main-only repos need migration | D-78,D-123,D-172,D-209; C31,C121
- CUT-17 | [reasoning] Remove Change Request Revoked/compensating CR → approved CR immutable; correct forward with a new CR | 0.5/wk: one revoke/compensation per fortnight assumed | partial plans need forward repair | D-192,D-211; C102,C123
- CUT-18 | [reasoning] Remove G-SET and recorded omissions/AP-PROC → ordinary required-field validation | 0.5/wk: one omission/month/anchor × 2 min | missing types less visible | D-22,D-83,D-135; C86
- CUT-19 | [reasoning] Remove AP-PLAN/execution-plan-approved → Execution Plan stays informational | 0/wk unless enabled | plans lose explicit review | D-192; C102
- CUT-20 | [reasoning] Merge AP-RPT into AP-CLOSE/AP-GO → automatic snapshot from the same answer | 0/wk: already shared answers | snapshot corrections lose a distinct gate | D-83,D-136; C47,C87
- CUT-21 | [reasoning] Merge AP-MODE into AP-PROC → one generic process-change approval | 0/wk: rare mode switches | none material | D-73; C29
- CUT-22 | [reasoning] Remove mandatory per-Task Test Case/rule T → parent criteria and merge-run evidence | 0/wk direct; removes eight branch runs/anchor/fortnight | Tasks can close without direct tests | D-85,D-86,D-108; C85
- CUT-23 | [reasoning] Merge Test Plan into Release’s existing test-run view → remove type/states | 0/wk: server-created only | test-run grouping less explicit | D-84,D-206; C12,C13
- CUT-24 | [reasoning] Merge Shared Steps/Parameters into versioned Test Case fields; remove both types and links | 0.2/wk: less evidence navigation | reuse becomes duplication | D-84,D-206; C12,C27,C127
- CUT-25 | [reasoning] Remove project-defined register types → built-in types only | 0/wk: avoids occasional AP-PROC | custom registers unavailable | F-04,D-39,D-83,D-206; C19
- CUT-26 | [reasoning] Remove Deferred Work and Carries → Deferred story/Feature with Activation Trigger | 0.2/wk: one less triage object/fortnight | unformed scope enters backlog earlier | D-63,D-206; C10,C20,C27
- CUT-27 | [reasoning] Merge Issue Assumption→Question and Dependency→Impediment | 0/wk | RAID distinctions move to fields | D-61,D-93,D-94; C24,C27
- CUT-28 | [reasoning] Merge Spike Experiment+PoC→Experiment and Hypothesis→Research; remove Hypothesis auto-close | 0/wk | hypothesis lineage/PoC label lost | D-61,D-95,D-166; C11,C102,C113
- CUT-29 | [reasoning] Remove Satisfies → Implements | 0/wk | legacy semantics broaden Implements | D-61; C25,C27
- CUT-30 | [reasoning] Remove Split From → Derives From | 0/wk | split lineage less specific | C27,C29 only
   Tamheed Agile Factory plan review  ✕  +
+ 1 thought
- CUT-31 | [reasoning] Merge Amends into Modifies; keep tier refusal on that rule | 0/wk | Decision-change queries need source-type logic | D-61,D-114; C27
- CUT-32 | [reasoning] Merge Mitigates and Discharges into one Discharges link | 0/wk | mitigation/discharge distinction moves to source type | D-61,D-93,D-183; C27
- CUT-33 | [reasoning] Merge G-PROGRESS into acs-met and slices-closed into wbs-done | 0/wk | less precise failure messages | D-22,D-61; C86
- CUT-34 | [reasoning] Merge decisions-approved+adrs-approved; rel-untracked+rel-unverified-merge; rel-acs-met+rel-e2e-met | 0/wk | waiver/report granularity drops | D-22,D-122,D-135,D-146,D-183,D-189; C86
- CUT-35 | [reasoning] Remove all 29 opt-in advisories and Verifier advisories from v1 | 0/wk: disabled by default | warnings unavailable | D-22,D-63; C86
- CUT-36 | [reasoning] Remove opt-in rel-ci-green → trusted combined/regression runs | 0/wk | external CI status no longer gates | D-145; C28
- CUT-37 | [reasoning] Reject C116 operator claim/create expansion → keep D-203 consumer/Architect defaults | 0/wk | OP must delegate Spikes/finish stories | D-153,D-201,D-203; C116
- CUT-38 | [reasoning] Remove Product Goal bool/special edit rule → current Active Epic Objective | 0.2/wk: no flag maintenance | ambiguous with several active Epics | D-201; C103
- CUT-39 | [reasoning] Remove Analyst close rights → VE/PL handles duplicate/cannot-reproduce | 0/wk | slightly more VE/PL triage | D-203; C114
- CUT-40 | [reasoning] Remove SM-specific Impediment resolution path → ordinary assignee resolves | 0/wk | SM coordination weakens | D-117,D-203; C115
P1 — Top 10
- P1-1. CUT-2: automated release-oracle merge, 24 min/wk; largest saving, highest false-green risk.
- P1-2. CUT-1: remove daily report, 10 min/wk; low risk because brief/health already exist.
- P1-3. CUT-3: Flow-only v1, 5 min/wk; removes whole approval families and away mode.
- P1-4. CUT-4: remove hours/capacity, 2 min/wk; simplifies every sprint-free anchor.
- P1-5. CUT-5: settled-only migration, 2 min/wk; also deletes C110/C124 complexity.
- P1-6. CUT-6: drop CR Decided By, 2 min/wk; low-risk traceability trade.
- P1-7. CUT-7: remove VE test authorship/audit, 2 min/wk; improves independence.
- P1-8. CUT-8: merge AP-EPIC into AP-GO, 1.5 min/wk.
- P1-9. CUT-9: remove Patch kind, 1.5 min/wk.
- P1-10. CUT-10: single-repo releases, 1.5 min/wk; largest scope/integration trade after CUT-2/CUT-3.
P2 — Minutes before and after
- P2-1. [reasoning] Trace-derived base: 10 answers/week across two anchors × 1.5 = 15; setup = 4; release audits = 24; daily reports = 10; VE-written audit = 2; total 55.
- P2-2. [reasoning] Add about 5 for amortized migration, multi-repo and away work: about 60 min/week before. Top-10 savings total 51.5: about 8.5 min/week after.
- P2-3. [reasoning] Method: Trace 2 supplies answer/release frequencies; 1.5 min/answer, 45 s/audit item, 1 min/day/anchor for reports, and four-week amortization for coverage work.
- P2-4. [reasoning] This is an arithmetic model, not a measurement. False blocks, incidents, re-approvals and retries can add 5–15 minutes; H7 must reject or confirm the result.
- P2-5. [reasoning] No build-time or one-time Gate A savings are counted. CUT-3’s removal of away mode is also left uncounted, which makes the estimate conservative.
P3 — Considered but rejected: risk too high
- P3-1. [reasoning] Remove AP-GO, AP-FILE or AP-OPS: irreversible shipping, public filing and purge need explicit human authority.
- P3-2. [reasoning] Remove Acceptance Criterion or rule T for Bugs/Production Bugs: criterion-level false greens return.
- P3-3. [reasoning] Remove rel-combined-e2e, rel-unverified-merge or unapproved-tag quarantine: bypassed code can ship silently.
- P3-4. [reasoning] Remove claims, worktrees or Verifying: parallel overwrites and dead claims return.
- P3-5. [reasoning] Remove Change Request or Change Set: scope changes lose their auditable before/after contract; only its Decision link is cut.
- P3-6. [reasoning] Merge Waiver into Change Request: exceptional release evidence becomes harder to distinguish from normal scope change.
- P3-7. [reasoning] Merge Verifier into MA or Screener into MA: self-verification and hostile-text exposure return.
- P3-8. [reasoning] Remove server epoch, purge records or recovery-code consumption: split-brain writes and resurrected secrets return.
- P3-9. [reasoning] Remove result adapters or known-bad fixtures: missing/renamed/skipped tests can read green again.
- P3-10. [reasoning] Remove two-token separation or question binding: approval forgery and question-swap risks return.
FLEET-DONE m2-tamheedlight-202612031800-459j ok

## Verified and merged (2026-12-03)

An independent read-only check merged both lists into 47 cuts, checked each premise against the specs, and grouped them. A = only provisional calls or tool shapes (Gate A drops them without a new decision). B = reverses an older decision, low risk unless marked. C = reverses a decision made on 2026-12-03 (D-184 to D-220). D = rejected as high risk by a reviewer.

| Group | Cuts | Examples |
|---|---|---|
| A | M-1 to M-12a | Drop the H.7 self-report; drop AP-PLAN; drop live link counts; fold draft tools into item_create; Satisfies becomes Implements; Split From becomes Derives From; merge AP-MODE into AP-PROC; drop the Decided By link on Change Requests; drop Analyst closes; daily report without recap prose |
| B | M-13a to M-31 | Routine feedback rides the next release; drop the Patch scheduling approval (a spec gap); auto-close all-Done sprints; fold Epic go/no-go into a coincident Go; no separate report attestation; no sprint date edits after seal; G-SET and the 29 advisories out of v1; kind merges for Issue, Spike and links; reject C116 (reverses D-153) |
| C | M-12b, M-32 to M-44 | Remove the daily report; remove Verifier test writing; remove or ease regression opt-out; change the restructuring cap; Flow-only v1; settled-only migration; remove Shared Steps, Execution Gate, Test Plan, register types, Deferred Work, tag-only mode; Product Goal from the active Epic; drop rule T for Tasks |
| D | M-45 to M-47 | Remove the operator's release re-audit (conflicts with D-207; Codex rejects it); remove Change Request revoke handling; merge rel-untracked with rel-unverified-merge |

Minute models: both reviewers' arithmetic is correct, but both average the week, while D-207 scores each week; the release week binds and neither model checks it. Inputs from week trace 2 are answer counts only; every duration is assumed. The two baselines (Codex 36, OpenCode 55 to 60) diverge on two unmeasured inputs: the release audit (12 or 24 minutes) and daily-report reading (2.5 or 10). The timed real audit of D-220 settles the first. Without its high-risk audit cut, OpenCode's own arithmetic ends at 32.5 minutes, over the bar.

Top 8 by minutes against risk, from groups A and B: M-13a, M-12a, M-14, M-15a, M-1, M-19, M-16, M-17.

Wrong premises: Codex CUT-14 (D-61 does not govern Satisfies), CUT-01 (feedback intake is after v1), CUT-03 (no recap is defined); OpenCode CUT-5 (D-216 governs going back, not re-entry), CUT-9, CUT-1, CUT-2 (D-207 governs), CUT-37 (reverses D-153), CUT-10, CUT-4 (one-time input), CUT-28, CUT-33.

## Merged list, full (authoritative ids)

Format: id | group | cut | sources | minutes Codex / OpenCode | risk | decisions and calls | premise.

| Id | Grp | Cut | Src | Min C / O | Risk | Touches | Premise |
|---|---|---|---|---|---|---|---|
| M-1 | A | Drop the H.7 weekly self-report and 20% gap investigation | C05 | 1.0 / - | Weakens measurement | H.7 call; D-194, D-207 kept | OK |
| M-2 | A | Drop AP-PLAN and execution-plan-approved | C11, O19 | 0 / 0 | No Feature plan checkpoint | C102 | OK |
| M-3 | A | Drop live link counts and Related share | C15 | 0-0.25 / - | Less post-migration evidence | C24, C26 | OK |
| M-4 | A | Fold decision_draft and risk_draft into the Architect's item_create | C18 | 0 / - | Weaker tool guidance | PD F.2.8, E.2.8 | OK |
| M-5 | A | Collapse settled rulings: C31 into D-209, C100 into D-218, C108 into D-203 | C19 | 0 / - | None | C31, C100, C108 | OK |
| M-6 | A | Satisfies imports as Implements | C14, O29 | 0-0.25 / 0 | PoC sources lose the link | C25, C27 | PARTLY (call-only) |
| M-7 | A | Split From becomes Derives From | O30 | - / 0 | Less specific lineage | C27, C29 | OK |
| M-8 | A | Merge AP-MODE into AP-PROC | O21 | - / 0 | None | C29; D-73 | OK |
| M-9 | A | Drop Change Request Decided By and the Won't-fix Approved Decision rule | O6 | - / 2.0 | Decision traceability | C85 | PARTLY (2/wk unsupported) |
| M-10 | A | Remove the Analyst's close rights | O39 | - / 0 | More VE and PL triage | C114 | OK |
| M-11 | A | Drop the Scrum Master's Impediment-resolution proposal | O40 | - / 0 | Weaker coordination | C115; D-117 | OK |
| M-12a | A | Daily report without recap prose, all entries kept | C03 | 2.0 / - | Less narrative context | D-117; PD E.2.4 | PARTLY |
| M-13a | B | Routine accepted feedback ships in the next scheduled release; Hotfix kept | C01 | 4.0 / - | Slower routine fixes | D-65, D-67, D-145, D-164, D-63 | PARTLY (frequency unverified) |
| M-13b | B | Remove Patch kind and its scheduling AP-SEAL | O9 | - / 1.5 | Same-day batching lost | D-65, D-145, D-164; C28, C32 | PARTLY |
| M-14 | B | Auto-close an all-Done sprint | C04 | 1.0 / - | Cannot hold a finished sprint open | D-83, D-120; C29 | OK |
| M-15a | B | Fold AP-EPIC into a coincident AP-GO | C06 | 0.75 / - | None when coincident | D-83, D-109, D-136; C84 | OK |
| M-15b | B | Drop AP-EPIC; Epic outside a release closes on the Verifier gate | O8 | - / 1.5 | MED: no human go/no-go | D-83, D-109 | OK |
| M-16 | B | AP-RPT no longer a separate attestation | C09, O20 | 0.25 / 0 | Report wording not attested | D-83, D-136; C47, C87 | OK |
| M-17 | B | No sprint date edits after seal | C10 | 0.25 / - | Disruptions show as late work | D-109, D-76; C67 | OK |
| M-18a | B | Spike kind Hypothesis becomes the Hypothesis field | C12 | 0-0.5 / - | No shared hypothesis | D-61, D-95; C11, C102, C113 | OK |
| M-18b | B | Merge Experiment and PoC; Hypothesis into Research | O28 | - / 0 | Breaks D-166 ownership | D-61, D-95, D-166; C11, C102, C113 | PARTLY |
| M-19 | B | Drop G-SET and recorded omissions | C16, O18 | 0 / 0.5 | No warning for an atypical project | D-22, D-135; C86 | OK |
| M-20 | B | Drop the 29 opt-in advisories | C17, O35 | 0 / 0 | Optional warnings lost | D-22, D-63; C86 | OK |
| M-21 | B | Drop hours, capacity, velocity, burndown | O4 | - / 2.0 | MED: Definition of Ready and seal capacity rework | D-77, D-51, D-116, D-138, D-143; C5, C6, C47 | PARTLY (about 0/wk) |
| M-22 | B | Per-story AP-REQ becomes one Feature approval | O12 | - / 1.0 | Rubber-stamping | D-62, D-83, D-136; C85 | PARTLY |
| M-23 | B | One release per repo; no multi-repo candidate | O10 | - / 1.5 | HIGH: half a requirement ships | D-122, D-169, D-175, D-176, D-180 | PARTLY |
| M-24 | B | Merge Lesson Improve and Sustain; approve once at promotion | O15 | - / 0.5 | Unreviewed lessons reach the brief | D-61, D-83, D-97; C21, C85 | OK |
| M-25 | B | Issue Assumption into Question, Dependency into Impediment | O27 | - / 0 | RAID distinctions move to fields | D-61, D-93, D-94; C24, C27 | OK |
| M-26 | B | Amends into Modifies, tier refusal kept | O31 | - / 0 | Type logic in queries | D-61, D-114; C27 | OK |
| M-27 | B | Merge Mitigates and Discharges | O32 | - / 0 | MED: blurs risks-discharged evidence | D-61, D-93, D-183; C27 | PARTLY |
| M-28 | B | G-PROGRESS into acs-met; slices-closed into wbs-done | O33 | - / 0 | Less precise failures | D-22; C86 | PARTLY |
| M-29 | B | Merge decisions-approved with adrs-approved, rel-acs-met with rel-e2e-met | O34 parts 1, 3 | - / 0 | Coarser waivers | D-22, D-122, D-135, D-183; C86 | PARTLY |
| M-30 | B | Drop opt-in rel-ci-green | O36 | - / 0 | External CI no longer gates | D-145 | OK |
| M-31 | B | Reject C116 (operator as claimer and author) | O37 | - / 0 | Operator must delegate | C116; D-153, D-201, D-203 | PARTLY (reverses D-153) |
| M-12b | C | Remove the daily report | O1 | - / 10 | Named homes lost | D-187, D-199, D-117, D-142; C47 | PARTLY |
| M-32a | C | Remove Verifier test writing and readying; audit kept | C02 | 2.0 / - | Longer waits | D-200, D-213, D-220, D-153 | OK |
| M-32b | C | Same, and drop the Verifier-test audit | O7 | - / 2.0 | Same | D-200, D-213, D-220, D-47, D-91; C105, C120 | OK |
| M-33a | C | Remove regression opt-out entirely | C07 | 0.5 / - | Runner time | D-200, D-91; C105 | OK |
| M-33b | C | Drop AP-OPTOUT; Verifier opts out with a reason | O13 | - / 0.5 | Regression shrinks | D-200, D-91; C105 | OK |
| M-34a | C | Daily cap becomes a hard stop; no AP-MOVE | C08 | 0.5 / - | Bulk reorganisation takes days | D-199; C104 | OK |
| M-34b | C | Remove cap, AP-MOVE and the apply path | O11 | - / 1.5 | Injected restructuring returns | D-199, D-125; C104 | OK |
| M-35 | C | Flow-only v1 | O3 | - / 5 | Sealed cadence and away runway | D-206, D-198, D-73, D-76, D-83, D-131; C29, C67 | OK |
| M-36 | C | Settled-only migration; active work re-entered | O5 | - / 2.0 | Context re-entry | D-203, D-218, D-215; C110, C124 | PARTLY |
| M-37 | C | Remove Shared Steps and Shared Parameters | C13, O24 | 0-0.5 / 0.2 | Scripts drift | D-206, D-218, D-84; C12, C27, C127 | OK |
| M-38 | C | Remove Execution Gate, Gates link, AP-GATE | O14 | - / 0.5 | Custom checkpoints lost | D-206, D-63, D-110, D-144 | OK |
| M-39 | C | Test Plan into the Release test-run view | O23 | - / 0 | Less explicit grouping | D-206, D-84; C12, C13 | OK |
| M-40 | C | Remove project-defined register types | O25 | - / 0 | No custom registers | D-206, F-04, D-39; C19 | OK |
| M-41 | C | Remove Deferred Work and Carries | O26 | - / 0.2 | Unformed scope enters backlog | D-206, D-63; C10, C20 | OK |
| M-42 | C | Remove tag-only mode | O16 | - / 0.5 | Main-only repos adopt git flow | D-206, D-209, D-78, D-123, D-172; C31, C121 | OK |
| M-43 | C | Product Goal from the active Epic | O38 | - / 0.2 | Ambiguous with several Epics | D-201; C103 | PARTLY |
| M-44 | C | Remove rule T for Tasks | O22 | - / 0 | Tasks close untested | D-187, D-203, D-85, D-86, D-108; C85 | OK |
| M-45 | D | Remove the operator's release re-audit | O2 | - / 24 | Correlated false greens | D-207, D-194, D-213, D-220; C120 | PARTLY |
| M-46 | D | Remove Change Request revoke handling | O17 | - / 0.5 | Manual repair | D-211; C102, C123 | OK |
| M-47 | D | Merge rel-untracked with rel-unverified-merge | O34 part 2 | - / 0 | Unverified merge becomes waivable | D-189, D-203, D-176; C97, C108 | OK |

Pairs a/b are alternatives; do not add their minutes.
