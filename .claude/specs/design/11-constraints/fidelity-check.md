# Fidelity check of D-240 to D-247, and the SP7 cross-design review

Recorded 2026-12-05. Read-only review output, kept as evidence. Nothing here is a decision.

## Codex (product design, process model, SP1 to SP6, register)

- 05-quality-security-ops.md G.2.1, D-245 K2/K7 — The rewrite drops the operator cookie’s Secure, HttpOnly and SameSite=Strict requirements, 12-hour idle expiry, seven-day absolute expiry and five-minute freshness window. K3’s five minutes applies to machine tokens.
- 05-quality-security-ops.md G.2.1, D-245 U2 — The first-admin code remains single-use and local, but its existing 15-minute expiry disappeared.
- 05-quality-security-ops.md G.2, D-245 X3 — “Secrets live in Docker secrets” includes the release-signing key. The operator connects that file only for publication.
- 05-quality-security-ops.md G.2, D-245 S8 — The import-token holder is still the product CLI’s import command. The separate import tool holds that credential.
- 05-quality-security-ops.md G.2, D-245 K1 — The fallback says failure “on a host” switches machine clients to server-issued tokens. K1 does not authorize a global switch after one host fails.
- 05-quality-security-ops.md G.6, D-245 M1/M2 — The first backup rule still mandates a private GitHub repo. The operator may choose another private destination or run without one.
- 05-quality-security-ops.md G.6, D-245 M1/M2 — ID issuance always waits for acknowledgment from a backup destination. That leaves a new installation with no destination unable to issue its first ID.
- 01-architecture.md C.2.13, 05-quality-security-ops.md G.6 and 05-bugs-gates-journal.md §9.2, D-245 M3 — All promise at most one hour of loss merely because a destination exists, even when the latest checked complete copy is older.
- 05-quality-security-ops.md G.6, D-245 M1 — After failover, ID issuance stops until another standby is named. A reachable independent backup destination can acknowledge a new reservation without a standby.
- 04-interfaces.md F.2/F.9, 05-bugs-gates-journal.md §9.2, sp1-server-core.md §5 and sp5-migration-feedback.md §5, D-245 M1 — The refusal still says “id reservation needs the second machine.” The missing dependency is a durable reservation at the configured destination.
- 01-types.md §3.23, D-246 — The feedback schema still uses a forge Issue Number and Advisory Id as tracking fields. Neither the ordinary receipt nor the encrypted route was ruled to return those identifiers.
- 02-transitions.md §4.23, D-246 — Filing still uses the operator’s token, and receipt, acceptance and decline still depend on public-issue signals. The installation authenticates to SP7, which owns triage.
- 02-transitions.md §4.23, D-246 — Verification, reopening and withdrawal still require the forge issue author or a public-issue close. There is no such issue in the ruled channel.
- 01-architecture.md C.8, D-246 — The sequence moves a report to Released after a daily poll even though its own rule table leaves the status mapping open. Its quota-refusal branch also falls straight through to triage.
- 01-architecture.md C.8, D-246 — The diagram sends every “other kind” to SP7, including Local tool. PM §10 keeps that kind inside the installation.
- 04-interfaces.md F.1/F.9 and 00-flow-register.md FL-65–69/F36, D-246 — The applied text attributes installation-side sender and pull-client ownership to SP1 as a ruling. D-246 assigns SP7 the server and preserves existing product-side ownership. F36 itself records that no prior ruling
- named these clients’ owner.
- sp5-migration-feedback.md §1.1, D-246 — The bundle step is marked “moved to SP7.” Redaction and exact-text approval happen on the reporting installation before transmission.
- sp5-migration-feedback.md §§1.1, 3.2, 5–7, D-246 — Active instructions still require a forge token, issue filing, label polling and issue-author checks. Several label these duties “moved to SP7,” assigning SP7 work the operator abolished.
- sp5-migration-feedback.md §§1.1, 7, D-246 — The security path still asks the operator to follow a private-reporting link, file by hand and enter an advisory ID. The installation encrypts and sends the report itself.
- sp5-migration-feedback.md §7 and 06-roadmap.md H.4, D-246 — SP5 still assigns label-retention testing to SP7, and H.4 still calls S1 through S7 required. S5 was removed outright.
- sp4-control-plane.md §§1.1, 2.1 and sp5-migration-feedback.md §2.1, D-246 — SP4 still names SP5 as filer and bundle supplier, while SP5 moves the installation’s Feedback screens to SP7. SP7 owns the separate triage and public views.
- sp6-distribution.md §6.1, D-246 — The standby credential list still directs the operator to add the operator forge token after activation. Its feedback-filing purpose was abolished.
- 07-coverage-matrix.md D-68 row, D-246 — The updated description still traces filing to SP5 and the operator’s token. It omits SP7 and the installation’s feedback client identity.
- 02-transitions.md §4 and 05-bugs-gates-journal.md §7.4, D-240 SP4 U10 — Both still put the one-tap AP-OPTOUT answer in the brief. The operator moved it to the inbox.
- 00-flow-register.md FL-51, D-240 Q12/D-241 R10 — The flow shows only SP1 reading the target. For the product’s own release the CLI sends one receipt per deployment attempt using a local-tool token, with every required service digest checked.
- sp6-distribution.md §8.1 U17 and 04-backlog-sprints-releases-claims.md §6.5.1, D-247 R20 — Release channels as environments and the running home server as production appear only inside an old option. The operative deployment rules omit both.
- 00-flow-register.md FL-63 and sp6-distribution.md §6.1, D-245 K1 — The CI and standby tokens still have SP1 as their unconditional issuer. Server-issued machine tokens are the failed-spike fallback.
- sp4-control-plane.md §§1.1, 4 FL-47, D-245 K2 — Both still assign the sign-in mechanism to SP1. Keycloak owns sign-in and freshness proof. SP1 retains application sessions, CSRF and process checks.
- sp6-distribution.md §1.1 M1 delivery slice, D-245 S2/M5 — The second-machine package is still listed as an M1 deliverable, and Gate C cites the standby runbook’s steps. The solo M1 gate uses isolated staging on the same machine.
- sp6-distribution.md §1.1 Release channels, D-245 N2 — The operative channel list still prescribes a private npm scope, tap and Chocolatey feed before appending the reversal. npm was dropped and pilot delivery of the latter packages remains open.
- 06-roadmap.md H.4 S10, D-245 S3 — The CLI bundling spike still treats Docker-only installation as a fallback requiring a ruling. Docker-only is settled. The remaining question is how the CLI ships Python.
- 04-interfaces.md F.4/F.8, D-245 U3 — session_start omits delivery of centrally held connector and repo settings. The Connectors UI row also omits local repair when the central server cannot be reached.
- 06-roadmap.md H.4 S19, D-246 quota guard — The spike lists the quota guard as its fallback. The operator made the guard unconditional and asked the spike to measure ngrok’s behavior at quota.
- sp3-connectors.md §1.1, D-245 X4 — Grok Build is still promised later at level 1 in the same row that calls it a possible later host. Only the latter was ruled.
- 06-roadmap.md H.6 and 07-coverage-matrix.md D-243 row, D-243 — The cited completion step omits section-level comments, reasoning per section, the glossary and simple English. It does not require checking that all HLD and LLD views appear in both languages.
- 06-roadmap.md H.6.1 and sp1-server-core.md through sp6-distribution.md §8.2, D-244 — The method omits the explicit consumer mechanics, including slash commands, skills, hooks, memory, orientation, compaction and resume. All six designs still label implementation details as builder
- decisions.
- 06-roadmap.md H.6.1, D-245 X7 — The LLD method omits the specific instruction to define the SV actor as a derived detail and return it to the operator only if it introduces policy.
- 07-coverage-matrix.md D-212 row, D-245 X2 — It still says approval trust and G.2.1 are unchanged. X2 expressly supersedes D-212 for AP-FILE, AP-OPS and lost-holder attestation.

## OpenCode (G.2, G.2.1, feedback text, SP7 review)

PD 05-quality-security-ops.md G.2 (D-246): the feedback-client row falls under SP1’s offline-check, one-inventory and one-time-enrolment rules, but its issuer and verifier belong to the feedback server’s Keycloak; mark it external/SP7-verified
or exempt it.
PD 01-architecture.md C.2.12 and sp7-feedback-server.md §1 (D-246): “the GitHub parts of D-68 and D-69” narrows the ruling, which reverses D-68 and D-69; only Q14/Q30/R6/R7/R19 are qualified as GitHub parts.
PD 01-architecture.md C.2.12 and SP7 §1.1 (D-246): “installations/report sending are not affected” is unqualified; it is true only of ngrok’s warning page, while the quota guard expressly refuses reports near the budget.
PD 01-architecture.md C.8 step 8, 04-interfaces.md F.9 Report, and PM 06-feedback-boards-metrics.md §10 (D-246, D-121 R15): “checked/first checks before a retry” adds an unruled preflight protocol; the rulings require idempotent request-id
retry and retention of refused reports.
PD 04-interfaces.md F.1/F.9 Accepted reports, register FL-69, and SP1 §§1.1/4 (D-246): “SP1 owns this pull” is not ruled; N6 says only that the maintainers’ installation pulls, and SP7 U2 leaves the owner open.
Register FL-65–FL-68 and SP1 §§1.1/2.1 (D-246): SP1 is made producer of registration, report/security sending and status polling without a ruling; SP7 U1 leaves that owner open, and D-237 U6 had SP5.
SP7 §4.1 (D-246): “SP7 holds no role in the register yet” and treating FL-26/53/56 as live is stale; register revision 5 gives SP7 FL-65–FL-70, reverses FL-26/FL-56, and assigns FL-53 to the SP1 surface/SP4 UI.
SP7 §§1.2/2.1 (D-246): status observations still go through FL-56, which is reversed and replaced by FL-66; this cites the wrong flow and contract.
SP7 §2.2 (D-246): the ngrok quota spike is said to have no H.4 id, but PD H.4 already defines S19 with its quota test and fallback.
SP7 §1.2 and §8.1 U27 (D-246 N6 intent): “whether v1 has it” and recommending not-in-v1 drop the operator’s explicit “both” intent; internal feedback needs a design, not silent removal.
SP7 §5 (D-246, D-121 R15): “same request id with different text” cannot remain open; AP-FILE binds the exact approved text, so different text needs refusal and a new approval, while only an identical retry dedupes.
SP7 §1.1 and §8.1 U15 (D-246 quota guard/own host): 16,000 requests covers only the request quota; the 1 GB quota has no budget or guard, so the total monthly budget below the public-address quota is incomplete.
SP7 §8.1 U6(a) (D-246): the claimed “one to one” PM §4.23 status set omits Verified, Withdrawn, filing-pending and other states needed by U8; the mapping is not one-to-one.
SP7 §8.1 U7(a) (D-246 public view): “only the installation that filed a report reads its status” conflicts with public reading of the published title/status; restrict the rule to the private report and full status detail.
SP7 §6.2 T-21 (D-246): the control is called open, but PD G.3 already uses release-tag derivation and maintainer-only Keycloak triage for spoofed status; the two designs must agree.
SP7 §1.1 and §8.1 U20 (D-19, D-245 U1): UI/documentation language and Keycloak wrapping are treated as open; English/Arabic and product screens are already ruled, leaving only the feedback-specific screen inventory open.
