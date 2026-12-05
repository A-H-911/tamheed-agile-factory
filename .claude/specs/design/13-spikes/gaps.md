# Spike plan gaps

Hand-written. The data is in `spikes.yaml`. `spikes.py check` reports the same gaps as "GAP" lines.
Ruling ids read "D-252 P10". Former probe ids read "P-01".
D-253 (batch 6, `batch6.md`) ruled this plan on 2026-12-05. Each place it settles or changes carries [D-253].

## What D-253 settles [D-253]

- The decisions D1 to D8 before any spike runs (old section (d)). They are rules in the header of `plan.md`.
- The fail outcomes F1 to F7 (old section (b)): S25 (F1), S6 (F2), S15 (F3), S17 (F4), S18 (F5), S19 (F6), S28 (F7). Each is now the spike's fail result.
- Q1: if chat capture (S4) fails everywhere, web-only approval lets M3 pass when the H.2 limits hold.
- Q2: the server binds sessions by OpenCode's MCP `_meta` only if S14 proves it. Until then, the brief-supplied session id.
- The mechanical fixes (no ruling) are applied: C3 to C9, E1 to E12, the effects corrections, the support matrix per platform and runtime, and the pilot minimum with proved fallbacks (`still-works.md`).
- The contradictions found before the ruling (list below) are all resolved, except 8, which stays a tension.

## (a) The former probes are cases of their spikes [D-253 E12]

| Former probe | Now | Placement |
|---|---|---|
| P-01 | S19 case, host load (baseline for the load test, C9) | batch |
| P-02 | S20 case | writer's placement: same Keycloak rig and milestone M1 |
| P-03 | Dropped (E11): D-248 C9 needs configured, tested TLS for the private address | batch |
| P-04 | S18 case (mobile passkeys) | batch (effects S18) |
| P-05 | S17 case | writer's placement: the same Keycloak tokens |
| P-06 | S18 case (iOS notices) | batch (effects S18) |
| P-07 | S19 case, provider | writer's placement: Funnel is a host-exit example of SP7 1.1 |
| P-08 | S26 case | writer's placement: HT-OC-2 pairs it with the subagent half of S26 |
| P-09, P-10 | S25 case | writer's placement: what the model sees at resume |

New cases from the mechanical fixes: S19 provider cases PROVIDER-1 to PROVIDER-3 and the host-load case LOAD-1 (E6); the S14 case META (Q2); the S10 case CLI-SQLITE (C7, writer's placement: S11 is scoped to the server image).

Items that sit inside a spike (no case made): the runner VM placement report (S13, C9); HT-CC-1 (S14); HT-OC-1 (S3); the facts.md Keycloak sign-in items (S17); the facts.md Compose programs (S15); facts E webhook payloads and forge memory (S16); the epoch question of apply-gaps-5 (S17 and S23).

The scanner cannot see two id-less names: SP1 2.2 "Forgejo pull-request flow" (S16) and SP6 2.2 "Free container runtimes" (S15). S16 is cited by id only in its H.4 row. The scanner does not expand ranges such as "S22 to S28".

Not spikes, kept out of the plan: the G.4 phone delivery test before M4 (SP4 2.2); facts E "a non-maintainer setting labels" (moot since D-246); the SP1 U22 staging probe and the D-240 Q12 digest probe.

## (b) Cases whose fail outcome no ruling states

D-253 D6 sends each of these results to the operator on the results page. D7 makes a case not applicable when the pilot does not claim its capability.

| Case | Missing part |
|---|---|
| S20/P-02 | No fallback if a Keycloak restore does not bring the realm back |
| S18/P-04 | No phone fallback if passkeys fail under a local CA (applies only if the pilot claims phone passkeys, D8) |
| S18/P-06 | No fallback for iOS notices (applies only if the pilot claims them, D8) |
| S19/P-07 | No fallback for Funnel (applies only if Funnel is a claimed host exit, D8) |
| S26/P-08, S25/P-09, S25/P-10 | Measurements for the LLD. batch5 Part C sends them to the LLD; no fail outcome is ruled |
| S10/CLI-SQLITE | No outcome if the CLI uses SQLite and the packaged SQLite fails |

## (c) Pass bars to fix before the run [D-253 E7]

The rulings give no binary bar for these. The operator fixes each bar before its spike runs.

| Item | What to fix |
|---|---|
| S1 | The wait length and the restart count |
| S2 | The number of parallel sub-agents and the crash points |
| S3 | What "bad output" is |
| S4 | The repeat count and the version span of "stable" |
| S6 | The path length and the hook list of the M0 checks |
| S7 | The list of "our task types" |
| S16 | The steps of the pull-request flow and the bar for "as on GitHub" |
| S22 | The number of new sessions and of sessions started in parallel |
| S24 | The list of Claude Code versions to test |
| S19/PROVIDER-1 | The byte limit (800 MB out of 1 GB is the writer's arithmetic) and the load that counts as real use |
| S19/P-01 | The memory and start-time bar for "the machine can carry it" |
| S19/LOAD-1 | The latency or error bar for the installation's hook and approval under load |
| S18/P-06 | What counts as delivery to a locked phone |
| S19/P-07 | The bandwidth that counts as usable |

Made binary from the rulings: S25 (F1: one brief form reaches the model at start and at resume), S26 (D-252 P13: seen, or turned off and checked), S27 (D-252 P16: renews only while ownership is proved), S28 (F7: native invocation), S15, S9 and S11 per runtime (E8), S14 with the `_meta` case (Q2).

Parts that cannot run before a product exists: the S6 M3 run and the real-interface part of S19. They stay open until M3 and M5. If one fails, it reopens the LLD (D7).

## (d) Open before the spike window

- The budget amount for paid model calls (D3). The operator sets it before the window.
- The devices (D8): the operator confirms the phones, the VMs and the tailnet, and which phone capabilities and host exits the pilot claims.
- The results folder (D4) is a plan only. No spike script, fixture or result scanner exists yet. The scanner and its own test, and each script, are written and reviewed before the first spike runs. The Windows script is hash-pinned (D1).
- The pass bars of section (c).

## (e) Other gaps that `spikes.py check` reports

- Milestone map (11 lines): for S14, S15, S17, S18, S20, S22, S23, S24, S25, S26 and S3, the milestones that a fail stops differ from the H.4 needed-by list. The map is the writer's reading of H.2. S4 and S16 carry a milestone note instead: their fail stops no milestone (D-253 Q1; D-245 N3).
- Effects that are the writer's reading (3 lines): the cases P-02, P-04 and P-06.
- S16 is cited by id only in the H.4 table.
- The pilot minimum now follows the H.2 Pilot row (install and connect, tracked writes, claims, the brief and the Pilot server capabilities), not the host's full capability list. This rests on the merit pass (Codex, pilot exit), not on a ruling. Against the old lists it drops only S4 and adds S14, S23 (their conditional effects) and S11 (its fallback must be proved on the pilot's runtime). The old "with web approval only" lists are gone.
- The writer added `fresh_approval` to the Pilot and M1 rows of the milestone map, because F5 keeps ordinary sign-in and blocks only the operations that need a fresh sign-in. The Gate C restore is such an operation (D-245 X2). Whether pilot stories need it is the writer's reading.

## Contradictions found before D-253

1. S17 on OpenCode had no ruled token path. Resolved by D-253 F4.
2. S15 against D-227: the VM fallback is not a fallback for S15. Resolved by D-253 F3.
3. SP7 2.2 said the registration spike had no id. Resolved (C3): SP7 2.2 names S21.
4. SP6 8 U16 said no spike covers the builder. Resolved (C4): U16 cites S12.
5. H.4's "—" gate read as "after the LLD". Resolved (C5): the column names the milestone that uses a result, and a dash never waives D-245 L1 (note under PD H.4).
6. S14 on OpenCode and `_meta`. Resolved by D-253 Q2.
7. S11 and the SQLite of the bundled Python. Resolved (C7): S11 is scoped to the server image, and the CLI's own dependency is the S10 case CLI-SQLITE.
8. S19's fallback moves the feedback stack to "another host", while D-242 says one machine is enough. D-248 F8 governs where the maintainers host it, and a reporter needs only its own machine. A tension, not a conflict (C8).
9. The two-Keycloak load test and the runner VM placement report stay in S19 and S13 (C9).

## Stale text outside this file set (not changed)

D-253 replaces these texts, but they are outside the files this apply may change:

- SP7 2.2 quota row, SP7 5 (quota row) and SP7 7 (quota spike row, U18): "A test exhausts the quota and checks the retry after the reset". D-253 D2 replaces it with real use against the 80% limits and a simulated refusal and retry.
- SP6 2.2 "Free container runtimes" row and SP6 5 row "A free container runtime fails its spike": "The D-227 VM fallback applies to the sandbox". D-253 F3 says S15 has no VM fallback.
- SP1 2.2, 5, 6.1, 8.3, 8.4 and 8.5 rows on the MCP sign-in fallback name a server-issued token for the failing host. D-253 F4 narrows it for OpenCode: no static token, else unlinked.

## Merit-pass details used, and points not applied

Used to make the batch's fixes concrete (from `merit-pass-batch6.md`): the S25 pass wording (evidence that the model received the brief), the S28 bar (native invocation, slash-command discovery apart), "delivers each report once" in the S19 retry case, the S19 rule that provider cases count only on a host that passed host load, "a Windows test runner cannot repair consumer hooks" (S6), "a failed mobile passkey case does not disable remote access" (S18/P-04), and the pilot minimum per the H.2 Pilot row.

Not applied (no ruling and no mechanical fix carries them):

- S14 and S23 depend on a working stub MCP endpoint rather than on S8 passing (Codex, order). The dependency on S8 stays.
- Clean snapshots for S10 and the host-native Python fallback on the same baseline (Codex, R5 and R7).
- S17: test repair and retry after only the MCP client enrolled (Codex).
- S18: test auth_time after a full sign-in too (Codex).
- S22: exercise resumed sessions with an immediate tool call (Codex). The pass names new and parallel sessions only.
- Record the versions that each case exercises, not only the rig versions (Codex, evidence).
