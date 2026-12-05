# Tamheed Agile Factory process v1: appendices

Part of the process model. Read `00-index.md` first for status, precedence and tags.

## Appendix A. Coverage of the operator decisions

| Rows | Applied in, or N/A |
|---|---|
| F-01, F-11 | §2.2 uses the roles. The rest is N/A: product-level design and the agents sub-project |
| F-02, F-05, F-17 | §9 (one store and id namespace per project, export). Isolation, backup, restore and upgrades are N/A: server core sub-project |
| F-03, F-13, D-07, D-11, D-14, D-58 | N/A: connectors sub-project |
| F-04, F-08, D-21 | §3, §4 and §5 |
| F-06, D-18 | §11. The views and telemetry are N/A: web control plane sub-project |
| F-07, D-24, D-32 | N/A: documentation and tests run through all sub-projects |
| F-09, D-19 | §11 (bilingual labels), §6.5 (notes). The UI is N/A: web control plane sub-project |
| F-10, D-08, D-27, D-28, D-35, D-37 | N/A: agents sub-project |
| F-12, D-04, D-40 | §3.1 (Source Alias), §5.1 (link counts in preview imports). The utility is N/A: migration sub-project |
| F-14, F-15, D-13, D-20, D-33 | N/A: distribution sub-project. F-15 also §10 (the intake polls, no GitHub CI) |
| F-16, D-52, D-56, D-78, D-81 | §6.5, §7.3 |
| F-18, D-01 | N/A: product-level design (capability map, rationale) |
| D-02, D-17, D-47, D-48 | §2.2, §7.3. The pipeline is N/A: distribution sub-project |
| D-03, D-31, D-38, D-42 | §9, §4 |
| D-06, D-83 | §2.2, §4 |
| D-09, D-50, D-73, D-75, D-76 | §6.1 |
| D-10, D-29, D-41, D-57, D-70 | §6.4. Hooks are N/A: connectors sub-project. Adopt (D-41) is N/A: migration sub-project |
| D-12, D-16, D-34, D-74 | §9, §4. D-34 relaxes D-16 |
| D-05, D-15, D-26, D-87 | N/A: server core and connectors (home server, tokens, MCP revisions). D-05 also §5 (cross-organization links dropped) |
| D-22, D-92 | §8, §6.6 |
| D-23, D-36 | §3. D-61 to D-63 settle D-23. This document re-presented the model for D-36. D-150 accepted it |
| D-25, D-39, D-55, D-79, D-82 | §3.1 |
| D-30, D-43, D-49, D-53, D-54 | §11, §6.4 |
| D-44, D-45, D-88, D-89, D-90 | §3.6, §7.1, §6.5 |
| D-46, D-60 | §5 (closed by D-85 to D-97), Appendix B |
| D-51, D-71, D-77 | §2.1 |
| D-59, D-98 | §3.5, §3.20. Onboarding is N/A: connectors sub-project |
| D-61, D-63, D-64, D-72, D-84 | §3 and §5, §3.21 to §3.23 and §10, §7.2, §6.3, §3.10 to §3.13 |
| D-62, D-80 | §3.4, §3.17, §8 |
| D-65, D-66, D-67, D-68, D-69 | §10, §4.23 |
| D-85, D-86, D-91 | §7.3, §7.4, §6.6 |
| D-93, D-94, D-95, D-96, D-97 | §3.16, §3.9, §3.8, §3.19 and §8, §3.20 |
| D-99, D-100 | N/A: build order and design location. This document is sub-project 1 |
| D-108, D-109, D-110, D-111 | §3.5, §4, §3.22, §3.25, §4.24 |
| D-115, D-116, D-117, D-118, D-119, D-120 | §2.1, §2.2, §4.8, §6.2, §6.3, §6.4, §7.2 |
| D-112, D-113, D-114 | §3.7, §6.6, §3.15, §6.4, §7.3 |
| D-121 | §2.3 (rules R1 to R15), applied in §3.1, §5, §6.3 to §6.8, §7.3, §8, §9, §9.1, §9.2, §10 |
| D-122 | §6.6 (rel-acs-met, which took in the split-requirement check under D-227), §6.8, §3.3 |
| D-123 | §6.5 |
| D-124 | §3.1, §4 (Removed rows), §6.3 |
| D-125 | §6.8 |
| D-126 | replaced by D-140 |
| D-127, D-128, D-130 | §9.2. D-184 and D-193 refine D-128 |
| D-129 | §6.5.1, §9.1 |
| D-131 | §6.2.1, §4 (AP-AWAY), §2.2, §9.1, §11 |
| D-132 | §6.4.3 |
| D-134 | §6.4.2, §6.4.3, §6.7, §6.9, §7.3 |
| D-135 | §8, §6.6, summary item 13 |
| D-136 | §9.1, §4 (AP-REQ per Feature, D-227), §3.18, §6.3 |
| D-137 | §3.1 |
| D-138 | §2.1, §6.9, §7.2 |
| D-139 | §6.4.3 (the branch per item stays) |
| D-140 | §3.23, §10 (replaces D-126) |
| D-141 | §2.2, §7.3 |
| D-142 | §6.3 |
| D-143 | §2.1, §11 (C4 accepted) |
| D-144 | §3.22, §4.22, §8 (C16 accepted) |
| D-145 | §6.5, §6.5.1, §6.6 (C28 and C68 accepted) |
| D-146 | §6.6, §6.7 (C70 accepted) |
| D-147 | §7.3, §9, §9.2 (C75 accepted). D-186 refines the Met evidence |
| D-148 | §8, §9 (C22 superseded by D-135) |
| D-149 | §4 (AP-SEAL), §6.5 (C88 accepted) |
| D-150 | `00-index.md` status line, Appendix C.2 |
| D-151 | §7.3, §6.9 |
| D-152 | §7.3 |
| D-153 | §2.2 names the roster. The access tables are N/A: product design (agents and access) |
| D-154, D-157, D-159, D-161 | N/A: distribution and pipeline sub-projects |
| D-155 | §9.2 off-site copies (D-127), one branch per project (D-184). The targets are N/A: distribution |
| D-156, D-158 | N/A: agents sub-project (budget defaults, local-only switch). §11 cost rules stay |
| D-160 | N/A: server core sub-project (listener) |
| D-162 | §11 push notifications (D-131). The ntfy server is N/A: web control plane |
| D-163 | §2.2, §4.7, §4.6, §4.15 to §4.17, §7.2 |
| D-164 | §2.2, §6.5, §6.5.1, §6.9, §10 |
| D-165 | §2.2 |
| D-166 | §2.2, §4.7, §6.5 (notes) |
| D-167 | N/A: agents sub-project (supervised agent worker). The model is unchanged |
| D-168 | §7.3 (second Docker daemon, low-privilege Windows runner) |
| D-169 | §6.5 (repo rows, Ready, Go), §6.6 rel-combined-e2e, §6.8, §3.3, §8 |
| D-170 | N/A: acceptance plan and spikes (product design) |
| D-172 | §6.5 (tag-only branch, now cut before the candidate) |
| D-173 | §6.5, §6.6 |
| D-174 | §9.2 |
| D-175 | §6.5 (candidate manifest, no commits after Go), §6.5.1, §6.6, §6.8 |
| D-176 | §6.6, §8 |
| D-177 | §7.3 |
| D-178 | §6.5, §3.3 (combined-run verdict), §6.4.3 (worktree sentence removed). The exit tests are N/A: product design |
| D-180 | §6.5 (partial promotion) |
| D-181 | §11 (acceptance anchors and bar) |
| D-182 | §9.2 (recovery objectives, backup-age warning at one hour per D-192 M7) |
| D-183 | §8 (decisions-approved, which covers both Tiers under D-227, risks-discharged), §3.18, §4.18, §6.6 rel-crs-merged, §9.2 (restore ids) |
| D-184 | §9 (export on the project's branch), §9.2 (one snapshot branch per project, purge rewrites only that branch) |
| D-185 | §2.2, §4.3 (Resolved to PR passed: VE or OP), §6.4.3, §6.7, §9.2 (hand verification under D-133) |
| D-186 | §7.3 (Met evidence), §3.3, §3.4, §3.14, §4.3 (Resolved to Closed), §5 (Tests read by), §6.6 rel-acs-met, §8 acs-met |
| D-187 | §3.4, §3.5, §4.3 and §4.4 (Chore enabler rows), §6.2 (never members), §6.4.1, §6.4.3, §6.7 |
| D-188 | `00-index.md` status line, Appendix C note |
| D-189 | §6.6 rel-unverified-merge, §6.7, §8 absence checks |
| D-190 | §11 (walking-skeleton pilot gate) |
| D-191 | §9.2 (restore target and drill) |
| D-192 | B3: §6.4.1, §2.2, §4.7, §4.8, summary item 9. B4: §3.18, §4.18. M2: §6.4.1, §6.4.2, §11. M4: §9. M5: §7.3, §3.12, §3.14, §9 |
| D-192 (cont.) | M7: §9.2. M11: §6.5. M13: §9.1. M17: §6.5. M19: §6.2. M20: §9.2. M23: §6.5, §6.5.1. m2: §6.4.3 |
| D-192 (m1) | Final Cause: §7.2, §3.6, §4.5, §4.6 (D-203 adds the Converted move). Revoke: §4.18, §4.19. The other two m1 items were cut at Gate A (D-227: M-2, M-18a) |
| D-192 (N/A) | B1, M6, M10, M15, M16, M21, M22 and m3 to m5 are N/A: product design. M1, M3, M8 and M9 are D-185, D-187, D-184 and D-188 |
| D-193 | §9.2 (a purge cleans only our own copies, exposed secrets, forge support) |
| D-179 | §6.5 (finish story timing and claim, fast-forward promotion, diverged main, merge-backs), §4.3 create row. Exit tests are N/A: product design |
| D-171 | §7.3, §8 rule T, §3.12, §6.6 (B2). §6.5 finish PR (B4). §9.1 shown-question check (B1). §6.7 unknown git facts (M1). §6.5 import (M8). Other items are N/A: product design |
| D-133 | §9.2. D-185 defines the hand verification |
| D-101, D-102, D-104, D-106, D-107 | §6.4, §5, §7.3, §9. Hooks and worktrees are N/A: connectors sub-project |
| D-103, D-105 | §3.1, §4.3, §4.5 to §4.7, §7.3 |
| D-194 | §11 (every operator minute counts, the release audit included, one combined week, open requests reported). Refined by D-226: the release audit counts apart, at most 20 minutes per release |
| D-195 | §11 (one-story pilot bar per story) |
| D-196 | §11 (the skeleton is kept, its plan comes first). Plan step 5 and Gate C are N/A: product design |
| D-197 | §2.2 (sub-agents run only when called), §11 (pilot measures calls and cost per agent) |
| D-198 | §6.2.1, §2.2, §4 (AP-AWAY) |
| D-199 | §6.8 (one-tap undo per batch, daily cap), §4 (AP-MOVE) |
| D-200 | §7.4, §3.12, §4.11 (opt-out row), §4 (AP-OPTOUT), §11 (audit sample) |
| D-201 | §2.2 (MA row, product owner), §3.2 (Product Goal flag), §3.4, §6.1, §6.2, §10, §11 |
| D-202 | §6.4.1 (`whats_next` advice, queue target), §11 (item age, target finish time). D-49 limits stay advisory |
| D-203 | Merge hook: §9.2, §6.4.3. Verdict writers: §7.3, §9. Chore enabler: §3.4. Chore Task close: §3.5, §4.4, §6.4.1, §6.4.2, §6.4.3, §7.3. Waiver and force: §6.6, §8, §3.19. Final Cause at Converted: §3.6, §3.7, §4.5, §4.6, §7.2 |
| D-204 | Product design `06` H.6 step 1 (one machine-readable process definition generates §4). N/A in this model |
| D-205 | §11 (pilot budget is an estimate. Up to 50% over passes with a review) |
| D-206 | N/A: product design (the tested and certified set of routes, dashboards and result adapters). This model keeps every role, type and mode |
| D-207 | §11: every week at or under 30 minutes. A fixed verification cohort with "insufficient evidence". The small-release audit population. The minute formula fixed at Gate A |
| D-208 | §6.5: the plugin disable is the freeze. The switch runs right after the final import, at a slice boundary. A re-import compares with the previous final import. The archive is a tagged commit plus a zip. No tamheed release: N/A, nothing to model |
| D-209 | §6.5: "unapproved tag" blocks the deploy record and the next Go, until accept or rollback. Also the tag-only bullet. §6.7: detection, no forge token. §8: a block, not a check. §4: AP-FORCE never clears the mark |
| D-210 | §6.4.1 (parallel merges stay, one fix owner, no double claim, exit test). The field measurement is N/A: product design |
| D-211 | §3.18, §4.18 ("partly applied, revoked", compensating Change Request) |
| D-212 | No change. §9.1 already holds D-34. Purge sign-in is N/A: product design |
| D-213 | §7.4, §3.12, §11 (every Verifier-written case a release uses is in the audit) |
| D-214 | Appendix C note (the "cut" column on the Gate A page). The prune pass itself is N/A: product design |
| D-215 | §3.1 (Legacy Settled field), §6.5 (flag, badge), §8 (gate populations leave it out), §11 (badge, never in verified counts) |
| D-216 | §6.5 (no way back after the archive, no reverse export) |
| D-217 | §2.2, §11 ("unexercised" agents, measured at first real use) |
| D-218 | §6.5: imported ordinary Task, already-merged import, code item list, legacy id markers. §9: Source Alias markers, one operation id, process-definition version. §9.1: version on approvals. §6.4.1: version on claims, queue target below the bar. §6.5.1: observed deploy needs target evidence. §3.12 and §7.3: Pass currency. §9.2: server epoch, used recovery codes, rebuildable agent sessions |
| D-218 (N/A) | Product design: the SP5 importer mapping table. The importer reads committed JSONL at a pinned schema, after the package-data census. The lost-response charge rule. Plan step 5 proof sources. Independent gate and evidence examples. Signed checksums. The heartbeat watch that tells an outage from no work. The static Gate A page. Worktree-to-project lookup, which this model does not cover. Rank stays free: §3.1 already holds D-124 |
| D-203 (cont.) | Received to Accepted: §4.23. Result adapter: §6.9, §7.3. Change Set at create: §3.18, §4.18. Migration resume and failed switch: §6.5. Catalog copy: §9.2. Analyst closes: §3.1, §4.6, §4.7, §4.11, §4.14. Decision create: §4.15. Architect Spike: §2.2, §3.8, §4.7. Impediment resolver: §3.9, §4.8. Definition of Done view: §11. Stalled `Verifying` claim: §6.4.1. D-175 "tested bytes": N/A, the model already reads the recorded build (§6.5, D-192 M23) |
| D-219 | N/A: product design (live agent activity view, sub-project 4) |
| D-220 | §7.4, §11 (per-release cap on the audit of Verifier-written tests). D-226 refines it |
| D-221 | Appendix C note (default ticks of the cut column). The Gate A sheet is N/A: product design |
| D-222 | N/A: D-225 replaces the timing before Gate A with estimates |
| D-223 | N/A: product design (approval of the execution plan, `06` H.6) |
| D-224 | Appendix C note (cut defaults refined). No model text |
| D-225 | §7.4, §11 (the cap and the audit times rest on estimates until measured) |
| D-226 | §11 (release audit outside the weekly bar, Verifier-written test audit inside it, cap 3), §7.4, §3.12 |
| D-227 | `00-index.md` update line. Appendix C.1 statuses. The 25 cuts: §2.2, §3, §4, §5, §6, §7.2, §8, §9, §10 and §11, each changed place tagged [D-227]. C122 rule: §6.4.1. Pilot budget: §11 |
| D-228 | §3.9 and §4.8 (dependency Impediment), §3.20 and §4.20 (lesson approved at promotion), §4 AP-REQ and AP-CON, §4.3, §4.14, §4.17 (criterion approval fallbacks), §6.5 (Patch kind), §8 (Verifier advisories stay) |
| D-229 | §4 tables generated from `../process/process-definition.yaml`. §3.1, §4.2, §4.8, §4.9, §4.15 to §4.23 rows normalized (wording only) |
| D-230 | §4.3 PR-check row ("VE, OP"). Kind paths of §4.20 checked by the generator |
| D-231 | §3.16 and §4.16 (Risk Retired moved by the Verifier), §6.6 rel-crs-merged (partly applied revoked Change Request), §9.2 (replay after a restore, durable id reservation) |
| D-232 | §8 G-TRACE (not applicable outside a live MVP requirement story), §8 acs-met special reading and rel-sprints-closed not applicable for a Hotfix or Patch, §6.6 rel-untracked (bot allowlist) and rel-acs-met (manifest-bound end-to-end verdict) |
| D-233 | §8 special readings (acs-met and rel-acs-met not applicable without a requirement story) |
| D-234 | §9.2 (4-hour clock, power-off before restore, manifest choice, off-home records, after failover, lost-window claims) |
| D-235 | §6.5 (Partially promoted state, per-repo row states, Go lost in restore) |
| D-236 | §6.5 (row-state definitions, Tag elsewhere, void after a Tagged row), §9.2 (hourly manifest, ids run out, lost-window merge, weekly readiness check) |
| D-237 | §6.5 (Main advanced stall time) |
| D-239 | Every part: the product name. §5 (TAF origin code and its legend). §3 (template name "Tamheed Agile Factory process") |

## Appendix B. Dispositions of the review findings

Keys: 10-Qa.b = file 10, question a, finding line b. 05-Cn = the n-th correction bullet of the 05 verification section. 05-Mn = the n-th "missing knowledge" bullet.

| Key | Finding (paraphrased) | Disposition | Where or why |
|---|---|---|---|
| 10-Q1.1 | criteria and tests merged break criterion immutability | adopted | §3.14, own type [D-61] |
| 10-Q1.2 | verdicts key on the criterion only | adopted | §3.14 verdicts, §3.12 results |
| 10-Q1.3 | NFR off the backlog loses requirement rules | adopted | §3.4 [D-62] |
| 10-Q1.4 | Decision and ADR immutability must follow Tier | adopted | §3.15, Tier freezes [D-114] |
| 10-Q1.5 | scope change and waiver fuse two contracts | adopted | §3.18, §3.19 [D-61] |
| 10-Q1.6 | a waiver is rule, approver, expiry, reported waived | adopted | §3.19, §8 |
| 10-Q1.7 | gate as a field loses kind, outcome, scope, blocking | adopted | §3.22 [D-63] |
| 10-Q1.8, 10-Q1.9 | deferred work loses trigger, invariant and the carries edge | adopted | §3.21, §5 Carries [D-63] |
| 10-Q1.10, 10-Q1.11 | supersede across merged kinds, kind-specific endpoints | adopted | §5 kind-aware table [D-61] |
| 10-Q1.12 | lesson merge loses the operator check gate, the six learned-from targets, upstreaming, convention mitigates | adopted | §3.20, §5 (the six targets kept, plus three) |
| 10-Q2.1 | a defect need not break a story | rejected | D-45, D-88 to D-90 decide placement. D-64 causes cover gaps |
| 10-Q2.2a | keep severity and the blocking rule on open severe defects | adopted | §3.6, §8 defects-closed |
| 10-Q2.2b | make the defect parent optional | rejected | D-45 and D-64 require a parent. Only Production Bug has none (D-88) |
| 10-Q2.3, 05-C5 | feedback as metadata is too light, local tools governed as feedback | adopted | §3.23 (kind Local tool), §10 [D-63] |
| 10-Q2.4 | prompts as rows, with an approved kickoff guard | adopted | §3.25 [D-111] |
| 10-Q2.5 | stakeholder as metadata breaks provenance | adopted | §3.4: Requested By references a Stakeholder record [call C53] |
| 10-Q2.6, 05-M7 | list-valued fields from day one | adopted | §3.1 [D-82] |
| 10-Q2.7 | milestone as an iteration node | adopted | a dated label that never gates [call C2] |
| 10-Q2.8, 10-Q2.9 | Risk as its own type, work breakdown item to Task | adopted | §3.16, §3.5 |
| 10-Q3.1, 05-M1 | keep the claimed state, never done, a proposed decision never shown approved, guarded closing, force by the operator | adopted | §3.2 to §3.4, §8. Task has no claimed state of its own: rule T stands in (§7.3) |
| 10-Q3.2 | verdicts append, latest counts, commit, writer class | adopted | §9 |
| 10-Q3.3, 10-Q3.5 | one id namespace and its gate, recorded omissions | adopted | §9 [call C23], G-IDS, G-SET [D-135]. G-SET and recorded omissions cut by D-227 (M-19) |
| 10-Q3.4 | disposition, reason link, introduced and retired | adopted | §3.1 Disposition, Plan Revision stamps, Decided By |
| 10-Q3.6a | keep Related as the one untyped escape hatch | adopted | §9, §5 [call C24]. D-93 is its only rule |
| 10-Q3.6b | measure link use before adding custom link types | adopted | §5.1 [call C26]. Satisfies is the drop candidate [call C25]. Satisfies cut by D-227 (M-6) |
| 10-Q3.7, 05-C3 | do not copy the auto-advance trigger | adopted | §3.1, no triggers [call C40] |
| 10-Q3.8, 05-M4 | byte-stable export | adopted | §9 [D-38] [call C37] |
| 05-C1 | silent overwrite, create flag, write marker | adopted | §9 [call C73] |
| 05-C2, 05-C4, 05-C6, 05-C7, 05-C8, 05-C9, 05-C10, 05-M5 | file swap, user-scope install, stale tool listings, locks, release overhead and line ends, prompt-only discipline, graph tool, staged migration | adopted (other sub-project) | migration (D-40), connectors (D-87), server core (D-31, D-25), distribution, D-10. The export uses LF (§9) |
| 05-C11, 05-C12 | the unattended loop ran once on a fixture, adopt usage unknown | adopted | §6.4 parking [D-41]. Adopt is deferred [D-41] |
| 05-M2, 05-M3 | approved items superseded never edited, waivers reported waived, force audits itself | adopted | §3.14, §3.15, §8 |
| 05-M6 | a huge resume file led to handoffs | adopted | §9 handoff [D-42] |
| 05-M8 | measure, do not quote | adopted | §5.1 names no number without a census |
| 10-R2.Q1a | stakeholder as a provenance target | adopted | §3.4 [call C53] |
| 10-R2.Q1b | list fields, severe-defect rule, supersede never remove, measure each custom link | adopted | §3.1, §8, §9, §5.1 |
| 10-R2.Q1c | a Bug links the criterion it fails, criterion immutability locks its links | adopted | §3.6, §3.14 |
| 10-R2.Q1d | Lesson upstreamed-to, lessons-stranded, Convention mitigates Risk | adopted | §3.20. lessons-stranded cut by D-227 (M-20) |
| 10-R2.Q2 | prompt documents with status, phase link, skill binding, scans, roster, emit refusal | adopted | §3.25 [D-111] |
| 10-R2.Q3a | redaction inside the approved text, a home for local-tool rows | adopted | §10, §3.23 [D-68] |
| 10-R2.Q3b | Production Bug Found In zero or many stories, open severe ones block the next release | adopted | §3.7, §6.6 [D-112] [D-113] |
| 10-R2.Q3c | Tier freeze, Amends refuses ADR, merge-commit verdicts by ci, integration branch per project, agent Met | adopted | §3.15, §7.3, §6.4 [D-114]. D-203: CI writes the merge-commit result, the Verifier or the operator writes the verdict. Amends cut by D-227 (M-26): Modifies keeps the ADR refusal |

## Appendix C. Design calls and open questions

Note (D-188): before any sub-project design work starts, every provisional call below goes to the operator in one batch. Gate A comes before step 1 of the execution sequence (`../06-product-design/06-roadmap.md` H.6), because steps 1 and 2 are SP1 and SP6 design work. One web page groups the calls by topic, each with a recommendation. The operator accepts all of them, or unticks the calls to discuss. A "cut" column beside each call shows the prune pass result: remove or merge, with the operator minutes it saves (D-214).

### C.1 Design calls

Every call below is PROVISIONAL unless its Status names the decision that accepted or superseded it. An answer to Q1 does not accept them. The operator accepts or rejects each call, or each group, separately. Gate A (D-227) ruled every call still provisional: each one is accepted, except C11, which M-18a cut.

| Id | Call | Source | Status |
|---|---|---|---|
| C1 | The state set and state categories of each type, carried from 06 §3.6 and 09 §2 where no log row decides | 06 §3.6, 09 §2 | accepted at Gate A (D-227) |
| C2 | Phase = Epic, slice = Feature, work breakdown item = Task. A milestone is a dated iteration label that never gates | 06 Q4, 10 | accepted at Gate A (D-227) |
| C3 | Actor codes and sub-agent roles. The server (SV) moves items only by rule | 09 §2, 08 §3.2 | accepted at Gate A (D-227) |
| C4 | Verified hours = the baseline Original Estimate of Done members. Completed Work shows beside it | new | accepted as D-143 |
| C5 | Backlog items carry an Original Estimate that the Planner proposes (D-116). Task sums replace it once Tasks exist. The server writes agent Completed Work. The operator enters own hours. D-138 now sets the cold-start defaults | 08 C8, review M-24 | accepted at Gate A (D-227) |
| C6 | Capacity members are the operator and the consumer agents, not the sub-agents | new | accepted at Gate A (D-227) |
| C8 | "Requirement story" means Story Kind Requirement or Non-functional | reading of D-62 | accepted at Gate A (D-227) |
| C10 | A parked item uses its Deferred state. Deferred Work holds deferred scope with no item yet. Activation creates an item that Derives From it | 09, D-63 | accepted at Gate A (D-227) |
| C11 | Spike Kind Hypothesis, closed through the Experiment or PoC that Derives From it | 10 Q1 | cut at Gate A (D-227, M-18a) |
| C12 | One Test Plan per Release of every kind, created by the server. Test Plan and Test Suite end in Closed. States of Shared Steps and Shared Parameters | D-84, D-79 | accepted at Gate A (D-227) |
| C13 | Plan and suite membership is a row or a query, not a link. Feature and regression suites are derived | new | accepted at Gate A (D-227) |
| C15 | A spec-gap criterion Tests the story from the start. Rules skip it until its Bug is Closed. It then stays as a regression criterion | 11 §A3, review M-01 | accepted at Gate A (D-227) |
| C16 | Execution Gate: the Gates link replaces applies-to and blocked-by. The kind picks the blocked move. The latest outcome counts. A new gate starts at Hold. Scope Project gates requirement-backlog items only. Kill needs Scope Items and a Change Request | 10 Q1, review M-14 | accepted as D-144 |
| C18 | Feedback is one type: Outbound in the server catalog, Inbound in the product project. Its states, kinds, bundle, trust rules, the Source Kind value Feedback, filing pending, the silence notice and withdraw from any open state | 11 §B3 to §B5, sweep A G9, sweep C B5.1, B5.2 | accepted at Gate A (D-227) |
| C19 | Register type defaults: Proposed, Approved, Closed, Related links only | 06 §3.6 | accepted at Gate A (D-227) |
| C20 | An item-reference field type, checked by G-IDS | new | accepted at Gate A (D-227) |
| C21 | Leaving Approved or Promoted also needs the lesson approval | 06 §3.6, 05 | accepted at Gate A (D-227). M-24 merges two lesson kinds into kind Lesson (§3.20) |
| C22 | An empty population reads indeterminate unless a recorded omission covers it. Recording one is a process change | 06 §3.8, 10 Q3 | superseded by D-135 (D-148) |
| C23 | One integer id namespace per project. Ids are never reused | 10 Q3 | accepted at Gate A (D-227). D-218: legacy id markers resolve through Source Alias (§9) |
| C24 | Related stays untyped. 09's invalidated-assumption Related becomes Derives From. The Related share is measured | 10 Q3, 09 §4C | accepted at Gate A (D-227). M-3: the Related share is not measured. M-25: an assumption is a Question |
| C25 | Satisfies is the drop candidate. If dropped, the importer maps it to Implements | 06 §3.7, D-62 | accepted at Gate A (D-227). M-6: Satisfies is dropped, and the importer maps it to Implements |
| C26 | Measure link use in preview imports and live. Drop only by a process change. New links are not dropped for lack of data | 10 Q3 | accepted at Gate A (D-227). M-3: no live count. Preview import counts stay |
| C27 | The kind-aware endpoint table | 09 §4, 02 §4 | accepted at Gate A (D-227). M-6, M-7, M-18a, M-25 and M-26 change the endpoint table (§5) |
| C28 | Release iteration: states, repo rows, scope, stabilization list, release checks, notes drafting. Hotfix and Patch kinds with no sprints. The finish story per repo row, and the baseline Release at import | 09 §1.4, 08 §2, 11 §B7, review M-19, M-23 | accepted as D-145 |
| C29 | Sprint lifecycle, baseline, membership events, outcomes, S2 and S3 detail, members. The Planner creates sprints. Iterations keep their own end states | 07 §2 to §6, review M-24 | accepted at Gate A (D-227). M-7: a Split piece Derives From the original. M-8: a mode switch needs AP-PROC. M-14: an all-Done sprint closes with no AP-CLOSE |
| C31 | Tag-only mode: the Planner starts stabilization on main. A tag without Go ships with later checks and an advisory | 08 §2.3 | accepted at Gate A (D-227). D-209: a tag without Go is now a block ("unapproved tag"), not an advisory. M-5: D-209 and C121 rule the unapproved-tag clause |
| C32 | Version rule: Breaking = major, requirement story = minor, else patch. Hotfix and Patch = patch | 08 §2.6, 11 §B7 | accepted at Gate A (D-227) |
| C33 | Reclassification of the cause during the fix | 11 §A4, in hours | accepted at Gate A (D-227) |
| C34 | An environment cause closes an open Bug as Converted | 11 §A2 | accepted at Gate A (D-227) |
| C35 | A whole-rule Waiver covers the population at approval time only | 05 parked plan | accepted at Gate A (D-227) |
| C37 | Canonical JSON, sorted keys, UTF-8, LF, zero diff on an idle round trip | 10 Q3, 05-M4 | accepted at Gate A (D-227) |
| C39 | Product-side intake as Inbound Feedback, and its conversion | 11 §B6, §B7 | accepted at Gate A (D-227) |
| C40 | No triggers. Cascades are journaled server rules | 10 Q3 | accepted at Gate A (D-227) |
| C41 | Board placement, labels, swimlanes, pending marker, one transition for drag and MCP | 08 §1 | accepted at Gate A (D-227) |
| C43 | The hard block membership check, including the stabilization list. In Flow mode a claim alone starts a Bug or Production Bug | 07 §5, 09, review M-07 | accepted at Gate A (D-227) |
| C47 | Metric definitions in hours, at most three metric lines in the brief, and no titles or text in telemetry | 08 §4.2, D-77 | accepted at Gate A (D-227). M-16: a report snapshot has no approval of its own |
| C48 | The default Definition of Ready | 07 §2 | accepted at Gate A (D-227) |
| C49 | Branch prefixes per type and release kind (R7 now sets the merge targets). A Research Spike without code needs no pull request | reading of D-101, D-121 | accepted at Gate A (D-227) |
| C50 | The claim record fields, the Branch artifact link as the item-branch binding, and an existing branch named at the first claim | D-101, D-102, review M-23 | accepted at Gate A (D-227) |
| C51 | A PR check record by the Verifier. Stacking Allowed as an operator-only field | D-105, D-106 | accepted at Gate A (D-227). D-185 adds the operator PR check |
| C52 | A Task starts under the claim that covers its parent. A Bug that follows its open story uses the story's claim and branch, and closes on the story's merge | D-49, D-90, D-101, D-103, review M-13 | accepted at Gate A (D-227) |
| C53 | A Stakeholder metadata record with a namespace id, referenced by Requested By | 10 second review, D-63 | accepted at Gate A (D-227) |
| C54 | A prompt Document is a record, not a work item (D-79 does not apply). Its approval is the operator's. The scans include status claims | 10 second review, D-111 | accepted at Gate A (D-227) |
| C55 | Zero Found In stories is allowed at Triaged while the proposed cause is Environment | reading of D-112 | accepted at Gate A (D-227) |
| C57 | Stack Rank on User Story, Bug, Production Bug and Spike | builder fix, sweep B WO-13 | accepted at Gate A (D-227) |
| C58 | The approved content of each type | reading of D-124, sweep B WO-03 | accepted at Gate A (D-227) |
| C59 | Field edit rights follow move rights. The claimer edits its item. Tags are free | sweep B WO-02, WO-05 | accepted at Gate A (D-227) |
| C60 | A copy carries the source fields only, and Derives From or is Related to the source | sweep B WO-07 | accepted at Gate A (D-227) |
| C61 | The author voids its own item from the initial state when nothing depends on it. Bug and Production Bug gain Void | sweep B WO-23 | accepted at Gate A (D-227). C114 excludes the Analyst |
| C62 | Removed to New by the Planner. A forced reopen names a claimer and joins the backlog or the sprint | sweep B WO-24, WO-25, sweep A C4 | accepted at Gate A (D-227) |
| C63 | The claimer may take back its Resolved claim until the PR check passes | sweep B WO-29 | accepted at Gate A (D-227) |
| C64 | Link add and end rights. Only a predecessor that merges code blocks a claim. A new predecessor only notifies | sweep A C6, C11, sweep B WO-18 to WO-20, review M-06 | accepted at Gate A (D-227) |
| C65 | Claim tools: resume and release calls, rescue ref name, takeover grace. The current claimer owns the PR. Assigned To is read-only. End reason Revoked, hours after lease end, pause reasons. A PR pass returns the claim to Active. One Active claim per session on resume | sweep A A3, A6, A7, B5, sweep B WO-39, sweep C B1.6, review M-11, M-12 | accepted at Gate A (D-227). D-192 M2 replaces the PR-pass part: the claim goes to `Verifying` |
| C66 | Bound branch removed or renamed, removed PR or release branch | sweep A B1, B2, sweep C B3.9 | accepted at Gate A (D-227) |
| C67 | Sprint edge rules: mode switch with claims, seal only under a Planned or Active Release, capacity edits, date change trigger. Also sprint moves between releases, S2 actors, carry into a sealed sprint, Split pieces, Cancelled placement and rel-sprints-closed | sweep A D3, D4, J3, K2, K4, N1, sweep B WO-36, WO-40, WO-41, WO-43 | accepted at Gate A (D-227). M-17: the date change clause is removed. A sealed sprint keeps its dates |
| C68 | Release edge rules: cut freezes scope. The Release Manager drops open Severity 3 and 4 stabilization-list items before Ready. Deploy before tag refused, environments, failed and partial deploys | sweep A E4, K3, L6, sweep C B9.2, B9.3, B9.5, review M-05 | accepted as D-145. Text fixed to D-164: the Release Manager, not the Planner, drops the items (§6.5) |
| C69 | Check rel-scope-in-tag | sweep C B3.6 | accepted at Gate A (D-227) |
| C70 | Untracked Change records, chore acceptance and the bot allowlist behind rel-untracked | sweep C B3.11 | accepted as D-146 |
| C71 | Git event records, remap events, timer fetch, forge read token, Bug placement after a shipped revert. A new merge commit makes the server ask the Verifier for the post-merge trusted run | sweep A F5, O2, sweep C B3.1 to B3.3, B3.10, review M-09 | accepted at Gate A (D-227) |
| C72 | Approval request states, covered fields per code, the approval record fields, answers from fenced sessions, the ranked queue | sweep A G1, G2, H4, sweep C B6.2, 09 | accepted at Gate A (D-227) |
| C73 | One move per store transaction. Create and update are separate operations with write markers. Unique-key refusals, a request id on create, a bulk tool with one marker per item | sweep A O3 to O5, sweep B WO-08, 05-C1 | accepted at Gate A (D-227) |
| C74 | Read tools, as-of queries, Discussion field, follow, no templates | sweep B WO-04, WO-06, WO-52, WO-53, WO-55 | accepted at Gate A (D-227) |
| C75 | Sub-agent brakes and kill switch, model and level on verdicts, Met cites a run or commit | sweep C B4.3, B4.4 | accepted as D-147 |
| C76 | Connector checks: install scope, contract check per hook kind, protected-file hash, tool listing version and aliases | sweep C B1.2 to B1.4, B1.7 | accepted at Gate A (D-227) |
| C77 | Recovery details: restore id counter and lost window, integrity check, disk full, project Moving and Moved, backup age, rebuild command, health screen | sweep C B7.1 to B7.4, B7.8 to B7.10 | accepted at Gate A (D-227). D-192 M7 sets the backup-age warning at one hour |
| C78 | Secret write scan, scan on fetched commits and bundles, masking toward cloud models | sweep C B5.4, B8.1, B8.4 | accepted at Gate A (D-227) |
| C83 | Structure move limits: re-parent limits for Tasks and Bugs, Epic merge by moves, the Area Path check in both modes. Refusal messages for repo and project moves, cross-project copy | sweep B WO-10 to WO-12, WO-14, WO-15 | accepted at Gate A (D-227) |
| C84 | Fields, field values (Priority 1 to 4 included) and Disposition lists of each type. The Epic Gate Outcome field records the go/no-go answer | 06 §2.3, §3.6 | accepted at Gate A (D-227). M-2 removes the plan-approved Feature field. M-15a: a coincident AP-GO gives the Epic go/no-go |
| C85 | Type rules and transition rows: who moves an item, and the server rule of each move | 06 §3.6, 09 §2 | accepted at Gate A (D-227). Rows trimmed by the D-227 cuts carry [D-227] (§3, §4) |
| C86 | The scope and population of each gate and blocking rule, and the move each one blocks | 06 §3.8, review M-21 | accepted at Gate A (D-227). M-19, M-20, M-28 and M-29 change the gate list (§8) |
| C87 | Journal record fields: revisions, verdict and result fields with the run id, compensating corrections | 09 §1.3, 10 Q3 | accepted at Gate A (D-227). M-16: a successor snapshot needs no approval |
| C88 | D-109 reading: AP-SEAL covers non-bug feature work on a release branch. The finish story's version and changelog commits are release work and need none. Its finish-commit part is replaced by D-175: no commits after Go | D-109, trace 2 T2-C2 | accepted as D-149, finish commits replaced by D-175 |
| C89 | An operator PR check binds the head commit and still needs a trusted run pass at that head | D-185, review M1 | accepted at Gate A (D-227) |
| C90 | Criterion evidence: a current Pass is the latest live result for the current case revision. Checks that read Met read the evidence again. An inspection record names the criterion revision and the commit. The e2e criterion uses its linked e2e Test Case in the combined run | D-186, review B2 | accepted at Gate A (D-227) |
| C91 | Chore path: the server creates the Chore enabler in Active at repo link. A chore is a Task under it with its own code claim and a `chore/` branch. It merges into the integration branch. The claimer closes it under rule T at the merge commit | D-187, review M3 | accepted at Gate A (D-227). D-203: the claimer closes it while its claim is `Verifying` (C107) |
| C92 | Assignment claim: the agent worker renews the lease. A sub-agent of the same role takes over after expiry. The claim ends when the item leaves Active (Issue, Spike) or Proposed (Lesson). It never counts toward the one-claim rule of a session | D-192 B3 | accepted at Gate A (D-227) |
| C93 | Change Set entries: field change with old and new value, link add or end. A removal is a State change. Edits outside the set are refused. A field entry applies only while the old value holds | D-192 B4 | accepted at Gate A (D-227) |
| C94 | `Verifying` claim: only the merge of the head that passed, no heartbeat. A new push returns the claim to Active and voids the PR check | D-192 M2 | accepted at Gate A (D-227). D-203 adds the chore Task close (C107) and the stall exit (C109) |
| C95 | Results on two commit lines that neither descends from the other never replace each other | D-192 M5 | accepted at Gate A (D-227) |
| C96 | Flow release default list: independently verified backlog items with the merge commit on the cut point and in no earlier release. The Planner proposes changes before the cut (D-165) | D-192 M11 | accepted at Gate A (D-227) |
| C97 | rel-unverified-merge: the operator accepts one merged range with a reason, by an approval in the web UI or the chat. That acceptance is the override, so no Waiver is used | D-189, review B5 | accepted at Gate A (D-227). C108: AP-FORCE never clears it |
| C98 | Sprint Goal: the Planner proposes it, AP-SEAL approves it with the members, and the sprint report says whether it was met | D-192 M19 | accepted at Gate A (D-227) |
| C99 | Before approval the purge flow lists the copies it cannot reach, such as delivered phone notifications or a cloud provider's log | D-192 M20, D-193 | accepted at Gate A (D-227) |
| C100 | An observed deploy receipt reads the digest from the deploy target or its registry. Otherwise the receipt is operator-attested | D-192 M23 | accepted at Gate A (D-227). D-218 replaces the registry read: observed needs evidence from the deployment target. M-5: D-218 rules it |
| C101 | Worktree retention: the connector removes a worktree 7 days after its item is Closed. The project can change the period | D-192 m2 | accepted at Gate A (D-227) |
| C102 | m1 fixes: AP-PLAN approves a Feature's Execution Plan (D-83 does not list it). Waiver and Change Request revokes both need only the operator's reason and follow §9.1. A Hypothesis Spike closes through its Experiment or PoC, and D-95 is read through that Spike | D-192 m1 | accepted at Gate A (D-227). D-211 adds "partly applied, revoked" and the compensating Change Request (C123). AP-PLAN clause removed (M-2). The Hypothesis clause went with C11 (M-18a) |
| C103 | Product Goal: an operator-only bool on Epic, on a live Epic, at most one per project. Setting it clears the other in one journaled write. It is not approved content. While an Epic holds it, only the operator edits that Objective. It counts only while its Epic is live, else the board reads "no Product Goal" | D-201 | accepted at Gate A (D-227) |
| C104 | Restructuring guard: a daily cap of 10 moves per project, which the project can change. One move = one item whose parent or Area Path changes. Rank and tags do not count. New code AP-MOVE for moves above the cap. The undo runs inverse moves under their own rules and refuses the ones that now fail | D-199 | accepted at Gate A (D-227) |
| C105 | Verifier test rights: new code AP-OPTOUT for a regression opt-out, which the Verifier proposes and the main agent applies after the one-tap answer. "Verifier-written" is derived from the journal: the Verifier created the case or moved it to Ready. The audit sample flags such cases and does not grow for them | D-200 | accepted at Gate A (D-227). D-213 replaces "does not grow": every Verifier-written case a release uses is in the audit (C120) |
| C106 | Flow advice: the queue age is the wait of the oldest item that waits for a PR check or a post-merge run. The target defaults to 1 hour (the D-181 bar). Card age starts at the first In Progress state. Target finish time = start plus the 85th percentile cycle time of the last 20 delivered items of the type, "no data" below 5 | D-202 | accepted at Gate A (D-227). D-218 sets the queue target below the 1-hour bar: 45 minutes (C119) |
| C107 | Chore Task close: the claim goes from Active straight to `Verifying` at the PR pass. The one write it allows beyond the merge is the claimer's move of that chore Task to Closed after the post-merge pass. The claim then ends | D-203, D-187 | accepted at Gate A (D-227). C117 adds the handoff write that every non-Active claim allows |
| C108 | AP-FORCE never clears rel-unverified-merge. Only the Verifier's check or the operator's acceptance of the merged range clears it | D-203, D-189 | accepted at Gate A (D-227). M-5: D-203 rules it |
| C109 | Stalled `Verifying` claim: stall time 24 hours by default. The Scrum Master lists it. The operator ends it. A takeover claim binds the same branch. It starts `Verifying` while the head keeps its PR pass, otherwise Active. The exit test is in §6.4.1 | D-203 | accepted at Gate A (D-227) |
| C110 | Migration resume of non-code items: the normal owner is the actor of the item's next move in §4. A move that needs an approval asks the operator again | D-203, D-192 M17 | accepted at Gate A (D-227) |
| C111 | Each repo's tamheed store is archived only after that repo's switch passes. A failed connector switch: the repo reads "switch failed" and the freeze is lifted. tamheed writes again, claims on that repo's items are refused, and a new final import runs before the next switch. The operator owns the recovery with the main agent | D-203 | accepted at Gate A (D-227). D-208: the plugin disable at the switch is the freeze. After a failed switch the operator enables the plugin again, and the next final import compares with the previous one |
| C112 | The server catalog is copied at least hourly to the second fleet machine, with a health warning at one hour | D-203 | accepted at Gate A (D-227) |
| C113 | Architect technical Spike: the Architect owns it and never claims it. Every Experiment and PoC counts as a Spike with code and runs under a consumer agent's code claim. The claimer writes Findings and Outcome and moves it to Resolved. The Architect may append Findings and may abandon it. A Hypothesis Spike needs no claim | D-203, D-166 | accepted at Gate A (D-227). C116 adds the operator as a claimer. M-18a: the Hypothesis kind is gone |
| C114 | Analyst closes: only Production Bug as Cannot reproduce or Duplicate. The Analyst is removed from the criterion Superseded row and the Spike Abandoned row, and it voids nothing. The Planner or the operator voids an item that the Analyst created | D-203 | accepted at Gate A (D-227). M-10: the Analyst closes no item |
| C115 | Impediment resolver: the Scrum Master proposes the resolution. The claimer of a blocked item, or the operator, resolves it. The Verifier or the operator closes it | D-203, D-117 | accepted at Gate A (D-227). M-11: the Scrum Master no longer proposes the resolution |
| C116 | Operator as claimer and author. OP stands beside CA in each claim move of §4.3 to §4.7. These are the moves to Active, to Resolved, back to Active before the PR check, and the Task moves of §4.4. A Spike with code runs under the code claim of a consumer agent or the operator, which extends C113. OP also creates items of every type, Decisions and Risks included. This covers each create row of §4.1 to §4.24. OP also moves its own ADR draft to Proposed, as product owner. D-153 approved the OP create right in `../06-product-design/03-agents-and-access.md` E.4. The two server-only creates (the Chore enabler of §4.3 and the Test Plan of §4.9) stay server-only. The operator still never records a PR check or sets a verified state on an item it claimed. This call is pending Gate A. Until Gate A accepts it, D-179 and D-203 hold: a consumer agent claims the finish story and each technical Spike, and the Architect creates Decisions | D-153, D-201, §2.2 | accepted at Gate A (D-227) |
| C117 | Writes on a claim that is not Active. A `Verifying` claim allows the merge of the head that passed, and the chore Task close. Any non-Active claim allows the handoff write (D-119). Only a Paused or Expired claim also allows docs and the rescue push, because a `Verifying` claim refuses pushes. §6.4.2, `../06-product-design/04-interfaces.md` F.2 and `../06-product-design/05-quality-security-ops.md` G.3 hold one identical list | D-119, D-121 R4, D-192 M2, D-203 | accepted at Gate A (D-227) |
| C118 | Purge reach to the second fleet machine. The same purge run replaces or scrubs the copies on the second fleet machine: the nightly store copies and the hourly catalog copy. The purge does not leave them until the next nightly copy. The purge record blocks any older copy from a restore (§9.2) | D-128, D-193, D-127, D-203 | accepted at Gate A (D-227) |
| C119 | Queue-age target default: 45 minutes, below the 1-hour bar of D-181. The project can change it | D-218, D-202 | accepted at Gate A (D-227) |
| C120 | Acceptance scoring details. The verification cohort is every PR check and post-merge run request opened in the acceptance window. It is fixed at the window's end. "Most" means more than half. A pending request counts against the bar once its wait passes 1 hour. The result is "insufficient evidence" while the pending requests could still move the cohort across half. A release "uses" a Verifier-written Test Case when one of its release checks reads a result of that case | D-207, D-213 | accepted at Gate A (D-227) |
| C121 | Unapproved tag. It is a mark on a Shipped release, not a state and not a release check, so no Waiver or AP-FORCE clears it. It blocks the deploy record of that release and the Go of any release with a repo row in the same repo. The operator's acceptance is a journaled operator act with a reason, like the acceptance of an unverified merge, with no new approval code. The server refuses it while rel-combined-e2e or rel-unverified-merge fails on the tagged commit. AP-FORCE never clears the mark. A rollback keeps the tag as a git fact. The release reads "rolled back, not deployed". Its version is never used again. Its scope items count as not shipped, so the next release can hold them | D-209, D-123, D-56 | accepted at Gate A (D-227) |
| C122 | Parallel merge failure. Each merge commit receives its own post-merge run, in merge order. The fix owner is the item of the first failed merge commit. The run on the merge commit before it passed. Its claim alone returns to Active. This call does not settle an item merged later whose run also fails. It stays open for the operator at Gate A | D-210 | accepted at Gate A (D-227). D-227 settles the open case: a later failing merge commit waits as "blocked by the first failure", and the run on the first fix's merge commit decides (§6.4.1) |
| C123 | Compensating Change Request. "Partly applied, revoked" is derived: the Change Request closed as Revoked with at least one applied entry. The Planner proposes the compensating Change Request at once. It cites the same Decisions in Decided By, and its Change Set returns each target to a consistent plan. If the operator rejects it, the plan stays as it is and the mark stays | D-211 | accepted at Gate A (D-227) |
| C124 | Migration import details. Legacy Settled is a read-only bool that only the importer sets. The SP5 mapping table names which tamheed states are settled. A coverage check that becomes empty only because legacy-settled items left its population reads "not applicable". An imported ordinary Task waits In Progress with no writer until its parent has a new claim. An already-merged code item waits in Resolved with no claim. The Verifier's pass on its merge commit closes it, with its imported ordinary Tasks in the same move. The pass counts as the check of the merged range (§6.7). A fail returns it to Active, and the fix needs a new code claim | D-215, D-218 | accepted at Gate A (D-227) |
| C125 | Server epoch and recovery codes. A restore raises the server epoch by one. Connectors, runners and the second fleet machine keep the highest epoch they saw and refuse a lower one. The returning former home server reads "fenced" and accepts no write, claim or approval. The used-recovery-code list goes [D-248]. A restore voids recovery codes, and Keycloak keeps its own codes [D-245] | D-218 | accepted at Gate A (D-227) |
| C126 | Agent sessions are declared rebuildable, not copied. After a restore each agent resumes from its last handoff and the journal. The purge reach (C118) does not change | D-218 | accepted at Gate A (D-227) |
| C127 | Definition currency. "Current" pins are the Shared Steps and Shared Parameters revisions that the case uses now. They are also the command, result adapter and test image that the repo declares now. A change makes each affected Pass not current. An open Task then returns to In Progress through the stale-Pass row of §4.4. A Closed item stays Closed (R3). The next trusted run renews the Pass. Jobs that record the process-definition version are trusted run attempts and sub-agent tasks. The version is the version of the D-204 process definition | D-218, D-204 | accepted at Gate A (D-227) |

### C.2 Open questions

None. D-150 accepted the model and closed Q1.

## Appendix D. Scenario sweep: where each partly or not handled row went

Sources: `../03-scenarios-a-crossings.md` (ids A2 to O6), `../03-scenarios-b-operations.md` (WO-nn) and `../03-scenarios-c-failures.md` (Bn.n). Every P and N row is listed. "settled" = a rule R1 to R15 (D-121) or a decision D-122 to D-133 decides it. "call" = a builder call decides it. "open" = it still needs the operator.

Totals: 168 rows, 120 settled, 48 call, 0 open.

| Row | Result | Basis | Folded into |
|---|---|---|---|
| A2 | settled | R4: an Expired claim never revives | §6.4.1 |
| A3 | settled | R4 fencing and rescue ref, C65 grace and hours | §6.4.1, §6.4.2 |
| A4 | settled | R4, R6 and R9: claims and approvals never queue | §6.4.2, §9.2 |
| A5 | settled | R8 connector version floor | §6.4.2 |
| A6 | call | C65 resume call | §6.4.1 |
| A7 | call | C65 release call | §6.4.1 |
| A8 | settled | R4: the operator may end any claim | §6.4.1 |
| B1 | call | C66 | §6.4.3 |
| B2 | call | C66 | §6.4.3 |
| B3 | settled | R7: the PR check binds the head commit | §6.4.3 |
| B4 | settled | R4: a merge waits while Paused | §6.4.2 |
| B5 | call | C65: the current claimer owns the PR | §6.4.1 |
| C1 | settled | R5: a claim ends at Removed | §6.4.1, §4.3 |
| C2 | settled | R5: Resolved parks the claim | §6.4.1 |
| C3 | settled | R5 and R4: the owner resumes, or a takeover | §6.4.1 |
| C4 | call | C62 | §6.4.1 |
| C6 | call | C64: a notice, no re-check at Resolved | §6.4.1 |
| C7 | settled | R5: Kill removes the item, so the claim ends | §3.22, §6.4.1 |
| C9 | call | C1: the claim continues, Closed waits | §6.4.1 |
| C10 | settled | R1: links end, never removed | §5 |
| C11 | call | C64 | §6.4.1 |
| C12 | settled | R11: a move changes only the parent link | §6.8 |
| D3 | settled | R5, C67: Cancelled places like Returned | §6.3 |
| D4 | call | C67 | §6.3 |
| D6 | call | C29 re-tag, D-119 pause | §6.3 |
| D7 | settled | R4: fresh lease, then expiry and takeover | §6.4.1 |
| D8 | settled | D-124: scope = approved content | §6.3 |
| E1 | settled | R7: merge into the release branch | §6.4.3 |
| E3 | settled | R11 and R5 | §6.5 |
| E4 | call | C68 | §6.5 |
| E5 | settled | R7: Patch uses the hotfix branch | §6.4.3 |
| F1 | settled | D-122 split per repo | §6.8, §6.6 |
| F2 | settled | R7: unverified merge flag | §6.7 |
| F4 | settled | R3: Bug, regressed | §6.7 |
| F5 | settled | R3, C71 | §6.7 |
| F6 | settled | R3: one Impediment, then Bugs | §6.7 |
| F8 | settled | R1 retraction, R3 | §7.3 |
| G1 | settled | R6 content hash and re-ask | §9.1 |
| G2 | settled | R6, C72: derived fields never stale | §9.1 |
| G3 | settled | D-12 and R6: first answer wins | §9.1 |
| G4 | settled | R6 revoke | §9.1 |
| G5 | settled | R6: Void on a context change | §9.1 |
| G7 | settled | R6: server-built text with the request id | §9.1 |
| G8 | settled | R1: successor snapshot | §9 |
| G9 | call | C18 | §4.23 |
| H2 | settled | R6: never queued | §9.1 |
| H3 | settled | R8 version floor | §6.4.2 |
| H4 | call | C72 | §9.1 |
| I1 | settled | R6 Void | §6.3 |
| I2 | settled | R6: the request binds the outcome set | §9.1 |
| I3 | settled | D-123 Go void | §6.5 |
| I4 | settled | R6 Void | §6.5 |
| J2 | settled | R5 | §6.3 |
| J3 | call | C67 | §6.3 |
| K1 | settled | R11 named target | §6.5 |
| K2 | call | C67 | §6.6 |
| K3 | call | C68 | §6.5 |
| K4 | call | C67 | §6.2 |
| K5 | settled | R11, D-125 | §6.8 |
| L1 | settled | R3 | §6.7 |
| L2 | settled | R7 merge-back | §6.5 |
| L5 | settled | D-129 | §6.5.1 |
| L6 | call | C68 | §6.5 |
| M2 | settled | R3: checks freeze at the tag | §6.5, §8 |
| M4 | call | C35 | §8 |
| N1 | settled | R5, C67 | §6.1 |
| N2 | settled | R4, R5 | §6.1 |
| O2 | call | C71 | §6.7 |
| O3 | call | C73 | §9 |
| O4 | call | C73 | §9 |
| O5 | call | C73 | §9 |
| O6 | settled | R10 | §9 |
| WO-02 | call | C59 | §3.1 |
| WO-03 | settled | D-124 | §3.1, §6.3 |
| WO-04 | call | C74 | §9 |
| WO-05 | call | C59 | §3.1 |
| WO-06 | call | C74 | §9 |
| WO-07 | call | C60 | §3.1 |
| WO-08 | settled | R11 | §6.8 |
| WO-09 | settled | D-125, R11 | §6.8 |
| WO-10 | settled | D-125, R11 | §6.8 |
| WO-11 | settled | R11, C83 | §6.8 |
| WO-12 | settled | R11, C83 | §6.8 |
| WO-13 | settled | D-125, C57 | §6.1, §3.6 |
| WO-14 | settled | D-125, C83 | §6.8 |
| WO-15 | settled | R2, C83 | §6.8 |
| WO-16 | settled | R2 conversion | §3.1 |
| WO-17 | settled | R2: kind freezes at approval | §3.1 |
| WO-18 | call | C64 | §5 |
| WO-19 | settled | R1 | §5 |
| WO-20 | settled | R1, C64 | §5 |
| WO-21 | settled | D-124 | §4.3 |
| WO-22 | settled | R5 | §4.3 |
| WO-23 | call | C61 | §3.1, §4.5 |
| WO-24 | call | C62 | §4.3 |
| WO-25 | call | C62 | §6.4.1 |
| WO-29 | call | C63 | §4.3 |
| WO-30 | settled | R1 | §7.3 |
| WO-31 | settled | R1 | §9 |
| WO-33 | settled | R6 | §9.1 |
| WO-34 | settled | R6, D-129 | §9.1 |
| WO-36 | call | C67 | §6.3 |
| WO-39 | settled | R4, C65 | §6.4.1 |
| WO-40 | call | C67 | §6.2 |
| WO-41 | settled | D-109, C67 | §6.2 |
| WO-42 | settled | R11 | §6.2 |
| WO-43 | settled | R11, C67 | §6.2 |
| WO-44 | settled | R5 | §6.2 |
| WO-45 | settled | R11 | §6.5 |
| WO-46 | settled | R11 | §6.8 |
| WO-47 | settled | R11 | §6.8 |
| WO-48 | settled | R12 | §9.2 |
| WO-49 | settled | R12 | §9.2 |
| WO-50 | settled | R12 | §3.1 |
| WO-51 | settled | R12 | §9.2 |
| WO-52 | call | C74 | §9 |
| WO-53 | call | C74 | §9 |
| WO-55 | call | C74 | §9 |
| WO-56 | settled | D-140 (replaces D-126) | §3.23, §10 |
| B1.2 | settled | R8, C76 | §9.2 |
| B1.3 | settled | R8 and D-132 | §6.4.3, §9.2 |
| B1.4 | settled | R8, C76 | §9.2 |
| B1.6 | settled | R4, C65 | §6.4.1 |
| B1.7 | call | C76 | §9.2 |
| B2.1 | settled | R4, R8 | §6.4.1, §9.2 |
| B2.2 | settled | R9 replay inbox | §9.2 |
| B2.3 | settled | R4 | §6.4.2 |
| B3.1 | settled | R8, C71 | §6.7 |
| B3.2 | settled | R8 | §6.7 |
| B3.3 | call | C71 | §6.7 |
| B3.4 | settled | R8 | §6.7 |
| B3.5 | settled | R3 | §6.7 |
| B3.6 | settled | R3, C69 | §6.6, §6.7 |
| B3.7 | settled | R7 | §6.7 |
| B3.8 | settled | R3 | §6.7 |
| B3.9 | call | C66, R4 (branch stays) | §6.7 |
| B3.10 | settled | R3, C71 | §6.7 |
| B3.11 | settled | R7, C70 | §6.7, §6.6 |
| B4.1 | settled | R14, R8 | §9.2 |
| B4.2 | settled | R14 and D-133 | §9.2 |
| B4.3 | call | C75 | §9.2 |
| B4.4 | settled | R14 | §7.3 |
| B5.1 | settled | R15, R6 | §4.23, §9.1 |
| B5.2 | call | C18 | §4.23 |
| B5.4 | settled | D-128, C78 | §10 |
| B6.1 | settled | D-131 away mode | §6.2.1 |
| B6.2 | settled | R6 | §9.1 |
| B6.3 | settled | R6: never delegated | §9.1 |
| B6.4 | settled | R6 | §9.1 |
| B6.5 | settled | D-12, R6 | §9.1 |
| B7.1 | settled | R4, C77 | §9.2 |
| B7.2 | settled | D-127, R13 | §9.2 |
| B7.3 | settled | R1, R13 | §9.2 |
| B7.4 | settled | R13, C77 | §9.2 |
| B7.5 | settled | R13 | §9.2 |
| B7.6 | settled | D-130 | §9.2 |
| B7.7 | settled | R10 | §9 |
| B7.8 | settled | R10, C77 | §9 |
| B7.9 | call | C77 | §9.2 |
| B7.10 | settled | D-127, R15 | §9.2 |
| B8.1 | settled | D-128, C78 | §9.2 |
| B8.2 | settled | D-128 | §9.2 |
| B8.4 | call | C78 | §9.2 |
| B9.1 | settled | D-129 | §6.5.1 |
| B9.2 | call | C68 | §6.5.1 |
| B9.3 | call | C68 | §6.5.1 |
| B9.4 | settled | R7 | §6.5, §6.6 |
| B9.5 | settled | D-129, C68 | §6.5.1 |
