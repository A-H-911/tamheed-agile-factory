# Merit pass on the 19 rows with consolidation-written recommendations

Recorded 2026-12-05. Read-only review output, kept as evidence. The operator ruled these rows before this pass ran. Each point below is a candidate follow-up row. None is ruled.

## Codex

- Q1 A client that missed promotion will accept the former home’s last epoch, and a lease reply arrives after the grant. Require proof the server is still primary before it grants work.
- Q7 Live verification by home SP1 would disable Q2 precisely during home loss. Rule which credentials the second machine can verify offline and how long cached authority lasts.
- Q18 A scan hit in an original archive member forces a choice between preserving the original and copying a flagged secret into backups. Rule whether the archive stops, is redacted, or needs an explicit pass.
- Q4 A dispatcher can repeat the same paid request under a fresh task ID after each lost response. Require reconciliation or explicit operator approval before redispatching the same work.
- Q3 A destroyed device can never acknowledge deletion. Rule what evidence of destruction counts and keep an unaccounted-for device visibly pending.
- Q12 The receipt can describe the new server while an old worker still runs. Bind the observation to the target, deployment attempt and running digest of every required service before marking the release observed.
- Q30 A component boundary inside one process cannot protect the token from other code in that process. Give SP5 a separate process identity with exclusive access to the secret.
- Q13 One worker serves multiple projects. A project’s short stall deadline could repeatedly restart everyone’s worker. Make the watchdog deadline an installation setting.
- Q18 An archive prefix alone lets an unrelated tag escape the unapproved-tag check. Exempt only a tag whose repo, name and target commit match a recorded archive.
- Q14 SP1 can receive an old poll result after a newer one. Bind each observation to the filed issue and forge event, and rule how SP1 rejects duplicates and stale transitions.
- Q9 A capacity check can pass for two concurrent loads that need the same remaining IDs. Reserve the whole allocation atomically against a durable import ID and reuse it on retry.
- Q17 Replacing a good preview before its successor validates loses the operator’s review baseline. Keep the old preview until the replacement and its fidelity report are ready together.
- Q19 A host may expose one session total across several items. Rule how to report shared or unattributable spend so each item does not inherit the full charge.
- Q25 tamheed appends its note when it finds none. Require the old writer to be disabled before switch success, and test opening a fresh legacy session after cutover.

## OpenCode

- Q11 If the probe fails, an operator-attested build still lacks a trusted combined run; SP6 U14(a) excludes Docker stages while D-176 forbids waiver. Rule a lawful trusted fallback.
- Q4 “New task” can repeat the same lost paid effect. Require reconciliation and separate authorization, or H5-13’s no-second-paid-call guarantee fails.
- Q13 Killing the worker need not stop its container, so Docker’s restart policy may never fire. Rule PID 1/exit propagation and a numeric stall deadline.
- Q18 A blanket archive prefix lets a release tag hide from D-209. Trust only the exact archive tag and commit recorded before the push.
- Q1 A fresh or rebuilt client has no epoch baseline; authenticated first use is still trust-on-first-use. Anchor first use to off-home recovery state.
- Q3 A destroyed holder can never confirm, so purge stays open forever. Add an operator-attested lost-holder outcome rather than permanent deadlock.
- Q7 If verification is online-only in home SP1, the second ntfy cannot authenticate publisher or phone during an outage. Require local verification and revocation state.
- Q14 Q7 names no credential for SP5’s authenticated observation call. Rule its caller identity and replay key; transition validation alone is insufficient.
- Q30 Modules in one server process share an OS identity, so mirror code can read the same token file. Require process/secret isolation or explicitly accept that risk.
- Q12 The CLI receipt leaves its endpoint, caller credential and idempotency unstated. Rule these and target binding before treating its assertion as “observed”.
- Q20 “Any sub-agent” needs reservation-owner checks, or one principal can settle another’s reservation. Bind settlement to the original principal, task and reservation.
