# Merit pass on the spike plan (batch 6)

Date: 2026-12-05

Codex and OpenCode read `plan.md`, `still-works.md`, `gaps.md` and `spikes.yaml` before the ruling and only read files. The consolidation is in `batch6.md`.

## Codex

- D1 | amend | Keep Windows query-only. The operator can run one reviewed script and return its redacted result. | Assign the Windows half of R7 and the Linux half of S4 explicitly.
- D2 | prefer another | Choose (b) unless the operator confirms the account has no other users and reserves a reset window. Simulate quota refusal and test retry locally. | Record real exhaustion and reset as unproved under D-248 F4.
- D3 | amend | Use (a) with an enforceable stop at the cap. Run deterministic cases without model calls where possible. | A budget stop leaves specific host cases unproved. OpenCode evidence cannot certify Claude Code.
- D4 | prefer another | Choose (b) for reproducibility. Publish reviewed scripts, synthetic fixtures and redacted observations. Keep raw logs private. | The public lint cannot establish that a transcript is safe to publish.
- D5 | agree | A throwaway macOS account tests real host precedence at low cost. | Verify its effective config paths and exclude inherited system-wide registrations before interpreting results.
- D6 | amend | Apply a ruled fallback immediately when the observed branch matches its trigger. Record separately whether the fallback works. | An unrun S9 cannot authorize the D-227 VM, and a failed fallback returns to the operator.
- D7 | amend | Gate on resolved design dependencies before the technology batch. Optional probes may remain unproved if their unsupported scope is explicit. | S19 needs representative load evidence before the LLD. Only real-interface confirmation can wait for M5.
- D8 | amend | Record availability per case. Missing phones hold only the affected mobile claims. Missing Windows or Linux evidence affects platform certification. | Use a clean VM on the same machine where valid. Keep an untested platform explicit.
- C1 / S17 | Test native OpenCode OAuth first. If it fails, require proof of short-lived token delivery and renewal through the existing issuer. Otherwise stop that host’s MCP writes and return the transport choice to the operator.
- C2 / S15 | Correct H.4. Failure to run Compose has no VM fallback. D-227 permits a sandbox VM only after S9 demonstrates the specified rootless-container limitation and the VM passes the same isolation tests.
- C3 / S21 | Replace SP7 §2.2’s “no id yet” with S21. Keep the single-use invitation fallback and the one-client-per-installation requirement.
- C4 / S12 | Update SP6 U16 to cite S12. Record operator-attested pipeline evidence when the daemonless builder fails.
- C5 / H.4 | Separate “run before LLD” from “milestone consuming the result.” A dash in the milestone column does not waive D-245 L1.
- C6 / S14 | Test _meta as a candidate, including isolation between two sessions sharing one machine token and connector-version binding. Until ruled, use the brief-supplied fallback and refuse writes without trustworthy binding.
- C7 / S11 | Run the server store tests against the Docker image. Identify the actual CLI dependency before applying the same criteria to bundled Python. Pinning SQLite in the image cannot repair a host CLI.
- C8 / S19 | D-248 F8 governs maintainer placement. A reporter still needs only its own machine. If co-hosting fails, publish the measured resource requirement and leave maintainer hosting unresolved until a suitable host exists.
- C9 / S13, S19 | Keep the VM placement report under S13 and the two-Keycloak load test under S19. P-01 supplies baseline measurements to S19.
- S25 | Require evidence that the model received the expected brief on both start and resume. If neither form works, hold tracked work on that host path and return brief delivery to the operator.
- S28 | Test native skill invocation separately from slash-command discovery. If native invocation works, document it and omit slash aliases unless the operator makes them a requirement.
- S6 | If Windows worktree setup or enforcement hooks fail, withhold the affected Windows tracked-work claim. Retain the claim for reconciliation after partial setup. A Windows test runner cannot repair consumer hooks.
- S15 | Try another free Compose runtime on the affected OS. If none passes, return that platform’s certification to the operator. Retain the Docker requirement and the results for passing platforms.
- S17 | Failed approval-client enrolment leaves the machine unlinked. Test repair and retry after only the MCP client enrolled, without duplicating clients or enabling partial access.
- S18 | Test auth_time after full sign-in too. If freshness still cannot be verified, hold actions requiring fresh proof and return the token profile to the operator. Preserve ordinary sign-in.
- S19 | If either admin console is reachable, close ingress and retest both. If quota recovery fails, retain pending reports and test idempotent delivery after reset or through the approved HTTPS hosting alternative.
- Order / S23, S26 | S23 supplies hidden MCP paths to S26 but runs eleven places later. Run S23 first or explicitly reopen S26 before signing its result.
- Order / S8, S14, S17 | Prepare the shared MCP stub early. S14 and S23 need a working endpoint, not successful dual-revision conformance. Exercise epoch delivery on actual writes in S17/S23, including a stale session after restore.
- Order / S22 | Keep S22 first. Exercise new, resumed and concurrent sessions with an immediate tool call. One successful startup cannot establish that initialization always wins the race.
- R5 / R7 | A fresh user can inherit machine-wide Python and packages. Use clean snapshots for S10 and test the host-native Python fallback on the same clean baseline.
- Effects / S14, S23 | Both appear “unaffected” although either can uncover a tracked-write blocker. Carry the conditional effect into the host’s pilot result until session binding and hidden write paths are resolved.
- Effects / S16 | The capability table defines second_forge, yet calls S16 failure unaffected. Mark Forgejo unavailable for v1 and keep the GitHub pilot path available.
- Effects / S18, P-04, P-06 | Track fresh approvals, mobile passkeys and optional iOS notices separately. A failed mobile passkey case does not disable remote access generally. Measuring upstream limits cannot prove locked-phone delivery.
- Effects / combined | An unlinked or quarantined host already cannot answer in chat. Show that operational state alongside the pending S4 redesign. Propagate a failed prerequisite milestone separately from later milestones’ own exit tests.
- Pilot minimum | Compute viable paths for one host version, OS and free runtime. Count demonstrated fallbacks for S9, S17, S18 and S20. Include trustworthy S14 binding and S23/S26 coverage. The published lists are neither necessary nor sufficient.
- Pilot exit | Web-only approval can carry the pilot if the story meets H.2’s operator-time, answer, verification-wait and correctness limits. Upgrade and unattended-loop coverage belong to later exits.
- Run cost | Capture P-01 during S19 and P-08 through P-10 during the corresponding host runs. Keep distinct observations without separate rig setups, reports or operator decisions for every measurement.
- Evidence | Set observable criteria before running S2, S16, S19 and S27. Record versions of components each case actually exercises. A long rig inventory cannot compensate for an undefined pass condition.

## OpenCode

- D1 | agree | Least privilege preserves the query-only Windows agent while producing reproducible evidence. | Hash-pin scripts and record interactive checkpoints; operator unavailability or a broken handoff leaves results unproved, not newly privileged.
- D2 | agree | Only (a) performs D-248’s exhaustion/retry test without an unverified second account or deliberate failure. | Cover provider-terms refusal, account suspension and reset slippage; do not consume capacity needed by a live service.
- D3 | agree | This matches D-242’s non-local LLM exception while retaining a firm spend boundary. | Set per-spike call/cost ceilings and budget-exhaustion handling; incomplete cases become unproved, never silently skipped.
- D4 | prefer another | Prefer (b): publish sanitized spike code and redacted results for reproducibility; keep credentials and raw logs external. | The current lint scans YAML/rendered text, not results, tokens, hostnames or usernames; add tested result scanning and manual review.
- D5 | agree | A macOS account preserves real user-scope semantics that Linux or containers cannot prove for this pilot. | Require a clean home/Keychain, no operator secrets, post-run verification and destruction; use a VM if writes escape the account.
- D6 | agree | This implements H.2/D-170: universal waiting adds delay, while universal application can hide decision changes. | Route ambiguous fallback classifications to the operator and record the classifier and evidence.
- D7 | amend | H.4 spikes must close before LLD, but independent probes should not all become unconditional LLD gates. | Add N/A for unclaimed optional capabilities and explicit reopen/stop triggers when integrated S6 or S19 results invalidate the LLD.
- D8 | amend | D-245 M7 makes phone evidence conditional; “no phone” does not justify dropping P-07 Funnel. | Add N/A: require P-03/P-04/P-06 only for claimed capabilities, and P-07 only when Funnel is a claimed host exit. Five contradictions
- C1 | Forbid static OpenCode tokens: require working OAuth/Keycloak or operator-approved connector-refreshed delivery; otherwise OpenCode stays unlinked and its first-built position returns to the operator.
- C2 | Separate S15 from S9: only S9’s proven rootless-container failure permits the D-227 sandbox VM; S15’s free-Compose failure preserves Docker-only and returns platform scope to the operator.
- C3 | SP7 2.2 is stale: replace “no id” with S21 and retain D-250 U4’s invitation-code fallback; this needs no new ruling.
- C4 | SP6 8 U16 is stale: replace “No spike covers that builder” with S12 and D-240 Q11; this is documentation reconciliation, not a design conflict.
- C5 | Treat H.4’s “—” as “no milestone gate,” not “after LLD”; later D-245 L1/D-248 G28 require the spikes first, with S19 also explicitly governed by D-249 H8. No ruled fail outcome
- S25 | Require at least one usable brief form at start and resume per supported host/version; otherwise hold tracked work there and return host scope to the operator.
- S28 | Keep this in LLD ownership: test discovery/invocation/arguments, then use an explicit skill-loading path if slash commands are unsupported; no operator gate unless policy changes.
- S6 | Restrict the existing fallback to path/EOL failures; worktree or hook failure blocks affected Windows migration/claims until fixed or the operator changes Windows scope.
- S15 | If no free Compose runtime works on a platform, certify none there and return platform scope to the operator; never restore standalone mode or require paid Docker Desktop.
- S17 | Approval-credential failure leaves the machine unlinked; OpenCode token-delivery failure follows C1, with no static secret or silent build-order change.
- S18 | Return the fresh-auth mechanism to the operator and block fresh-sign-in operations until resolved; never mistake token issue time for auth_time.
- S19 | Admin exposure is a release-blocking security failure; unusable quota/retry behaviour keeps reports queued and lets maintainers select another compliant public HTTPS Docker host. Errors and simplifications
- E1 | Run order is wrong: S26 is #19 but S23 is #30, although S23 failure can add unseen MCP paths to S26; make S26 depend on S23.
- E2 | Rig coverage is incomplete: S4 requires Linux cases, but only macOS R1 and Windows R5 exist; assign an actual Linux host rig with both hosts.
- E3 | S11 promises macOS/Windows bundled-Python SQLite evidence but has only R3; add R7/R5 package-runtime cases or remove that commitment.
- E4 | S21’s R2 leg conflicts with the “SP7-only Keycloak belongs in R4” explanation; clarify it and preserve two isolated Compose projects, or remove R2.
- E5 | S14’s brief-delivered fallback needs S25 evidence on both hosts, and S22 on OpenCode; encode those preconditions rather than relying only on current ordering.
- E6 | S19 follows P-01, but P-01 failure changes the feedback host; split ngrok/provider cases from host-load cases and do not grant final S19 passage on the rejected host.
- E7 | P-01’s “can carry,” S25/S26’s measurements and S19’s quota cases lack usable pass bars; define binary/resource criteria before deriving blockers or order.
- E8 | S9/S15 and the keep sets are runtime-global, not smallest: one failed runtime should shrink the support matrix, and Docker Desktop failure must not negate a passing free runtime.
- E9 | S4 says no milestone waits although M3 explicitly delivers chat capture; either hold M3 for the all-host redesign or explicitly rule that web-only approval satisfies M3.
- E10 | Keep sets omit S6 because windows_consumer is absent from their Pilot map; label them non-Windows sets or add S6 for any Windows pilot claim.
- E11 | P-03 is largely obsolete after D-248 C9 mandates configured, tested TLS; test the real HTTPS/callback path instead of an HTTP exception, or drop it.
- E12 | P-01–P-10 mostly duplicate parent-spike/LLD checks: keep one evidence and fallback owner per H.4 spike instead of creating ten peer-looking M0 gates.
