# Merit pass on the second batch, before the ruling

Recorded 2026-12-05. Read-only review output, kept as evidence. Nothing here is a decision.

## Codex

M2 — Skipping one ID range still reuses IDs if two ranges were issued after backup. Without a surviving high-water mark, start a fresh namespace. Quarantine restored content until purge and revocation history is reconciled.
K5 — A passkey revoked after backup can authenticate again after restore. Require local OS-authorized recovery before reopening access, fence the old issuer and credentials, and enrol a fresh operator factor.
K1 — Choose (b) for product identities. Bind each grant to its audience and project, and worker delegation to its agent and task. Point enrolment at the current SP1 epoch. Spike both MCP hosts.
K2 — Choose (b). Generate tool scopes from the existing rights matrix. SP1 checks project, task, evidence and current state on every operation. Option (a) leaves machine authorization outside Keycloak.
K3 — A Keycloak-console revoke can escape SP1’s deny list until expiry. Set a bound including clock skew, test it on queued work and open streams, and reserve “immediate” for a committed local deny.
K6 — Choose (b). Bind chat delegation to the operator, connector, exact question and revision. An expired delegation leaves the approval pending for the web inbox.
M1 — “Any git remote” includes public repos and retained history. Require a private destination, a durable acknowledgment before issuing IDs, and a restore-tested way to prevent purged text resurfacing.
M3 — A configured destination proves no recovery bound. Show the age of the newest complete recoverable copy. Claim one hour only while that copy meets the target and survives the stated loss.
M5 — A same-host drill can probe itself or start two writers. Restore into isolated staging, fence the original before activation, and repeat at M3 with a real connector.
M8 — Choose (b). The cited free Tailscale plan is non-commercial. Keep Tailscale supported, offer private DNS/TLS, and specify how localhost passkeys and the Keycloak issuer migrate when remote access is enabled.
U2 — Localhost alone cannot identify who launched setup. Bind first-admin creation to a single-use proof from up, close bootstrap after use, and specify who may reopen it.
L7 — A local prompt can contain raw secrets and full tool results. Default to metadata, make text capture opt-in, scan both directions before storage, and apply expiry and purge to recoverable copies.
K7 — auth_time proves recency only when the validated token carries it. Specify the claim source and fail closed on a missing claim or unavailable step-up. Bind the approval to the reviewed operation.
S5 — The sandbox trust assumptions cover known repos. Require explicit trust at intake for unfamiliar code, and retain the product-only R17 fallback when no local runner VM is available.
S1 — A standby alert can lose its five-minute grant just as the fifth heartbeat is missed. Give the observer an independently usable, narrowly scoped credential and rule its revocation bound.
M7 — Push can run on Android alone. Apply the locked-iPhone exit test only when iOS delivery is claimed, and test failure of its upstream relay against inbox delivery.
N5 — The dependency inventory leaves the real-host login unexplained and lists three pipeline credentials in one design, four in another. Identify its entitlement and isolate the provider key to the paid inference stage.
N2 — A locally signed pilot bundle needs a trust root. Specify how a clean CLI authenticates the pilot signing key without a private registry or trusting a key supplied by the bundle itself.
S9 — The one-model preset can leave verification waiting forever. Validate it against the project’s Verifier floor at setup, and test S12 with that exact local preset.
S6 — Choose (b). State, errors and run history support diagnosis. Defer animation and give message text a separate retention rule from durable gate evidence.
U3 — A connector cannot fetch a corrected server address from an unreachable server. Provide a local browser repair path and show when each connector last applied the central settings.
U4 — Removing a stored forge or provider secret leaves the issuer’s credential usable. Distinguish local removal from confirmed issuer revocation and show any outstanding issuer action.
U5 — Checking only the 61 unplaced choices misses CLI-, file- and tool-only controls. Classify all 193 entries and test every actual setting through its authorized UI write path.
L1 — Freeze every spike-dependent choice before the D-243 page. A failed probe that changes a ruling returns to the operator under D-170 before the LLD can be marked complete.
L2 — Asking about every non-derived name or index makes the operator finish the LLD on the review page. Delegate mechanical choices and resolve new policy, trust or cost decisions before publishing the complete design.
L4 — “Haiku-class” gives no reproducible capability or price target. Pin an actual model, context limit and cost ceiling for the check. Include a local target if claiming local-builder readiness.
L5 — One packet can pass while its consumer implements a different retry rule. Test every module and paired producer/consumer traces against withheld denial, duplicate and crash cases.
L6 — A bilingual C4 model alone cannot supply the required sequence diagrams or section feedback. Specify workflow sequences and bind each comment and approval to the reviewed section revision.
S11 — Choose (b) for the first public release. A signed bundle for each supported OS gives users an install path while deferring the cost of maintaining three publication channels.

## OpenCode

M2 — (a) is unsafe: post-backup IDs can be reused and old backups can resurrect unknown purges. Without a trusted ledger, restore into a fresh ID namespace/non-authoritative copy, or refuse activation; a warning is not a control.
K7 — Facts say lightweight access tokens omit auth_time. Pin a token profile that carries it and validate issuer/audience/signature/skew; otherwise AP-FILE/AP-OPS step-up can silently degrade or fail.
K3 — SP1’s deny list makes only SP1-initiated revocations immediate. A Keycloak-console revocation of an offline JWT remains TTL-bounded unless SP1 receives or polls not-before state; correct the claim or specify that channel.
U2 — The first-browser wizard needs the one-time localhost bootstrap secret plus Host/Origin/CSRF checks. Also name the post-setup privileged path that edits, restarts and rolls back Compose/Keycloak server options, or they become CLI-only.
L1 — D-244 requires a complete LLD before D-243. State that probes are disposable non-product work and D-243 waits for every provisional freeze; otherwise spike code precedes its LLD and the page can show an unfinished design.
N5 — The LLM exception does not prove Claude Code itself needs no paid entitlement. Certify a no-paid-host route or mark its results separately; identify C.2.14’s real-host test login, which D-28 cannot leave as subscription login.
K1 — (a) needs a full machine-credential contract: enrolment, storage, rotation, revocation and UI coverage for every identity. The shared worker credential also lets a caller assert Verifier unless agent/task authority is separately bound.
K4 — Add Keycloak DB/config/themes to backup/restore and reconcile realm/clients with the restored catalog; K5 must distinguish product-token re-enrolment from external-secret re-entry and test a clean Keycloak restore.
S3 — (a) is conditional: Colima/WSL2 and nested rootless trusted runs are untested. Gate it on N1/S9 and keep a CLI-only S10 because bundled Python remains; otherwise retain a no-Docker fallback.
M8 — Prefer (b), or name Headscale: facts limit free Tailscale to non-commercial use, so (a) leaves commercial users without a supported remote path. Localhost must remain the complete no-network install.
S2 — Prefer (b) unless the operator accepts a fleet workstream: D-242 does not require standby in v1, while D-244 makes its recovery, identity and failure-matrix LLD a large parallel surface. If (a) stays, it must not gate solo M1.
S6 — Prefer (b): animation and lifetime transcripts add UI, storage and privacy work without helping D-243/D-244. Make L7 opt-in or metadata-only by default; encrypt and audit any enabled prompt/completion capture.
M1 — Define “independent” as a separate failure/security domain with access control and encryption; a mounted second disk is not machine-loss or ransomware protection. M3 must promise RPO from the last successful verified backup, not a
destination’s existence.
M4 — A restarted sole server knows last-seen and restart times, not exact “down from X to Y”. M5 must isolate staging and stop the activation probe hitting itself or leaving two writers.
M6 — Explicitly allow a user-supplied same-machine VM/runner with platform labels; otherwise (a) lets a one-machine user accept work that can never close. Keep it optional and show blocked evidence, never a false green.
U5 — Do not generate every screen from the catalog: enrolment, migration, approvals and restart flows need designed workflows. Generate metadata/docs/simple controls; define “readable” for write-only secrets as status/fingerprint, never value.
L2 — Limit D-243 asks to consequential new rules; otherwise every column/index/file name becomes operator work. The technology batch must cover UI, server, migration, test and build frameworks, not assume ten picks suffice.
L4 — No field evidence supports a Haiku-class target; select by blind packet trial and a capability threshold. L5’s Q&A alone does not prove buildability: scratch-build hard modules and score independent failure/transaction tests.
L6 — C4 alone does not satisfy D-243: add versioned sequence diagrams, glossary, per-section reasoning and feedback/approval records. Stable IDs must cross-validate SQL, APIs, settings and components.
K2 — Uncovered I38: the SV server-rule actor is used but has no defined non-login principal, authority or journal attribution. Specify these before a cheap builder implements server-initiated moves.
X3 — Uncovered C39: PD C.2.14 lists four pipeline credentials including the provider key; SP6 §6.1 lists three. Rule one inventory and its UI/rotation scope; the signing-key ruling does not resolve it.
