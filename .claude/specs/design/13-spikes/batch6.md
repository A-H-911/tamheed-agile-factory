# Batch 6: the spike plan

Date: 2026-12-05

Status: RULED on 2026-12-05 (D-253). See the Rulings section.

Sources: `plan.md`, `still-works.md`, `gaps.md` and `spikes.yaml` in this folder; the merit pass by Codex and OpenCode (`merit-pass-batch6.md`), run before this batch. No spike has run. [mine] marks the consolidating agent's recommendation.

## Mechanical fixes to the plan (no ruling; a writer applies them)

Stale text: SP7 2.2 names S21; SP6 U16 names S12 (C3, C4). The H.4 gate column names the milestone that uses a result; a dash never waives D-245 L1 (C5). S11 is scoped to the server image; the CLI's own dependency is checked apart (C7). The runner VM placement stays in S13 and the two-Keycloak load test in S19 (C9). Run S23 before S26 (E1). Add a Linux rig with both hosts (E2). Fix S11 and S21 rig placement (E3, E4). State each spike's preconditions, e.g. S14 needs S25 and S22 (E5). Split S19 into provider cases and host-load cases (E6). Every pass criterion is binary and is fixed before its spike runs (E7). The support matrix is per runtime and per platform, not global (E8). Label the keep-one-host sets "not Windows" (E10). Drop P-03 (D-248 C9 needs tested TLS anyway) (E11). Fold the probes into their parent spikes, with one evidence and fallback owner each (E12). Effects: S14 and S23 carry a conditional effect on tracked writes; S16 failure makes Forgejo unavailable in v1, GitHub stays; S18 splits fresh approvals, mobile passkeys and iOS notices. Recompute the pilot minimum per host version, platform and free runtime, counting proved fallbacks.

## Decisions before any spike runs

### D1. Who runs which spike
- (a) [mine, both reviewers] This Mac's main session runs every rig in throwaway accounts, containers and VMs, including a Linux VM. On the Windows machine, the operator runs one reviewed, hash-pinned script and returns its redacted result file; the Windows agent stays query-only. A missing run leaves that case unproved.
- (b) The operator grants the Windows agent run rights for the spike window only.
- (c) The operator runs every spike by hand.

### D2. The ngrok quota test (S19); the reviewers split
- (a) [OpenCode] Use the operator's account before the feedback server serves anyone, and run out the quota once, so that the reset falls before go-live. It is the only way to test real exhaustion and retry.
- (b) [Codex] Measure real use against the 80% limits only. Simulate the quota refusal locally and test the retry. Real exhaustion and reset stay unproved, so the quota guard stays on.

### D3. Paid model calls
- (a) [mine, both reviewers] A fixed budget for the spike window on the operator's existing Claude Code sign-in, with a ceiling per spike; at the ceiling the spike stops and its open cases are unproved. Cases that need no model run without one. OpenCode uses a local model where the model does not matter; OpenCode evidence never certifies Claude Code.
- (b) No cap; record the cost per spike.
- (c) No paid calls; the Claude Code half stays unproved.

### D4. Where spike code and results live (this repo is public)
- (a) [both reviewers] Reviewed spike scripts, synthetic fixtures and redacted results are committed under `13-spikes/`. Raw logs and credentials stay outside the repo. A tested result scanner and a manual review run before each commit.
- (b) [the writer's first choice] Spike code and raw logs outside the repo; one redacted result file per spike committed.

### D5. Isolation of a user-scope install (S25, part of S3)
- (a) [mine, both reviewers] A throwaway macOS user account: clean home folder and keychain, no operator secrets, its real config paths checked before reading results, removed after the run. A VM if anything escapes the account.
- (b) A Linux VM with both hosts.

### D6. Applying a ruled fallback after a result
- (a) [mine, both reviewers] When the observed result matches a ruled fallback's trigger, the fallback is applied and recorded at once, and whether the fallback itself works is recorded apart. A result that returns to the operator, amends a ruling, has no ruled fallback, or is ambiguous goes to the operator on one results page.
- (b) Every fallback waits for the operator.

### D7. Go or no-go for the technology batch and the LLD
- (a) [mine, both reviewers] Go when every H.4 spike has a recorded result (pass, or fail or unproved with its fallback applied or the operator's decision). A case for a capability the pilot does not claim is "not applicable". Integrated parts (S6 at M3, the real-interface part of S19 at M5) stay open, with stated triggers that reopen the LLD if they fail.
- (b) Go when S22 and every spike that returns to the operator or amends a ruling are decided; the rest finish during the technology batch.
- (c) Go only when every spike passes.

### D8. Devices the rigs assume (phones, VMs, the tailnet)
- (a) [mine, both reviewers] The operator confirms what exists. A phone case is needed only for a capability the pilot claims; Funnel only if it is a claimed host exit. A missing device makes only that case unproved or not applicable.
- (b) Drop all phone and tailnet cases from the plan.

## Failure outcomes that no ruling states (both reviewers converge)

| Id | Spike | Proposed outcome [mine, both reviewers] |
|---|---|---|
| F1 | S25 brief form | If no brief form reaches the model at start and at resume on a host version, tracked work is held there and the host scope returns to the operator |
| F2 | S6 Windows | Path and line-ending failures use the existing fallback. A worktree or hook failure blocks Windows tracked work until fixed or the operator changes the Windows scope |
| F3 | S15 Compose | Try another free Compose runtime on that system. If none passes, that platform is not certified and returns to the operator. Docker for all stays; never a paid Docker Desktop, never a mode with no Docker. S15 has no VM fallback: the D-227 sandbox VM needs the S9 result (C2) |
| F4 | S17 on OpenCode (C1) | Native OAuth with Keycloak first. Else a proved short-lived token delivered and renewed by the connector. Else OpenCode stays unlinked and its first-built place returns to the operator. Never a static token. A failed approval-client enrolment leaves the machine unlinked (D-252 P15) |
| F5 | S18 step-up | If a fresh sign-in cannot be proved, operations that need it are blocked and the mechanism returns to the operator. Ordinary sign-in stays. Token issue time never stands in for the sign-in time |
| F6 | S19 feedback | A reachable admin console is a release-blocking security failure: close the entry and test again. Unusable quota or retry: reports stay queued, and the maintainers may choose another public HTTPS Docker host (D-246 hosting c) |
| F7 | S28 skills as commands | LLD owns it (D-252 P3 c left slash commands to the LLD): test native invocation; no operator gate |

## Two new questions from the merit pass

### Q1. Does web-only approval satisfy milestone M3 if chat capture (S4) fails everywhere? (OpenCode E9, Codex)
- (a) [mine] Yes. M3 passes with web approval when the H.2 limits (operator time, answers, verification wait, correctness) hold; chat approval waits for the redesign of D-252 (P14).
- (b) No. M3 waits for the chat-approval redesign.

### Q2. May the server bind sessions by OpenCode's MCP `_meta` (C6)? OpenCode sends the session id there, not as a header
- (a) [mine] Yes, if S14 proves isolation between two sessions that share one machine token, and binds the connector version. Until then, the brief-supplied session id (D-241) is used, and a write with no trustworthy binding is refused.
- (b) No. Only a header or the brief-supplied id.

## Rulings

Operator answers, 2026-12-05:

- D1, D3, D5, D6, D7, D8: (a) as written. The budget amount of D3 is set by the operator before the spike window.
- D4: (a) reviewed scripts, synthetic fixtures and redacted results committed under `13-spikes/`; raw logs and credentials outside.
- D2: (b) measure against the 80% limits, simulate exhaustion and retry locally; real exhaustion stays unproved and the quota guard stays on (Codex's option).
- F1 to F7: accepted as written.
- Q1: (a) web-only approval lets M3 pass when the H.2 limits hold.
- Q2: (a) `_meta` binding only if S14 proves it; until then the brief-supplied session id.

Inputs given later on 2026-12-05: D3 budget: the operator's Claude Code subscription with its normal limits, with a ceiling per spike counted in sessions, no extra spend. D8 devices: a VM program on this Mac, the Windows machine (operator-run script), an iPhone and/or Android phone, and the operator's tailnet all exist.

Every row is ruled. Recorded as D-253 in `decisions-log.md`.

## Follow-up row (side agent's note, after the ruling)

### P19. Host self-updates against the quarantine of untested versions (D-252 L1, P6)

L1 quarantines every session on a host version that is not in the floor table. P6 pins the connector's own version, but no ruling covers the hosts' own self-updates. Claude Code updates itself often; OpenCode can too. Only OpenCode 2.4.3 is tested so far (S22).

- (a) [mine] The connector's setup turns off each host's self-update where the host allows it (a setting with a UI, on by default during the pilot), and the health screen shows the pinned host versions. A host update becomes an operator action: the contract tests run on the new version, and only a version that passes is added to the floor table (the existing upgrade approval of P6). If a host cannot turn off self-update, the brief warns before the update lands.
- (b) Keep self-updates on. After each update, a quick retest of the new version runs (the contract tests); until it passes, that host's sessions are quarantined as L1 rules.
- (c) As (a) for the pilot only; after the pilot, the operator decides.

Merit pass on P19 (before the ruling): OpenCode prefers (a) amended; Codex prefers (b) as the default so that security updates keep flowing, with pilot pinning (c) only with consent and a stated end. Shared amendments: an urgent security update installs at once, and the new version stays quarantined until its contract tests pass and the operator approves it; the contract tests run as a staged candidate on the same machine (D-242 one machine); a host that cannot turn self-update off is disclosed at setup, and the server detects the running version and quarantines an unlisted one; pinning that affects other repos needs the operator's consent.

P19 RULED (operator, 2026-12-05): (a) pin; host updates by the operator's approval, with the shared amendments of the merit pass. Added to D-253. Not yet applied to the designs (SP3, SP6, PD C.2.9, F.11, the floor table, the health screen).

## Rows from the spike results

### R-S7. Which A2A run counts (spike S7, `results/S7.md`)

Run 1, the rig as fixed, fails one MUST requirement of the A2A conformance kit (CORE-SEND-003: a message with an unsupported media type is accepted). Run 2 turns on one documented SDK option, `validate_input_modes=True` (off by default), and passes 66 of 66 executed MUST requirements; the streaming requirements and the five task-type checks pass in both runs. The kit registers 17 MUST requirements it never tests (auth scopes, versioning, binding equivalence). The ruled fail outcome is the operator's choice between an own A2A layer and a new decision.

- (a) [mine] Run 2 counts: a documented SDK option is configuration, not a code change. S7 passes; `validate_input_modes=True` becomes a build requirement in the LLD with a test. The 17 untested MUST requirements are listed as not covered by the kit, and the LLD adds the product's own contract tests for the ones the product uses.
- (b) Run 1 counts: S7 fails, and the operator chooses an own A2A layer or a new decision.
- (c) Run 2 counts, but S7 stays unproved until own tests cover the 17 untested MUST requirements.

R-S7 RULED (operator, 2026-12-05): (a) with both reviewers' amendments. S4 part 4 RULED: design the gate in the LLD and retest later; chat approval stays off until a gated design passes. Recorded as D-254.
