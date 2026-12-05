# Blind sweep by Codex for D-242 (the four product-wide constraints)

Recorded 2026-12-05. Read-only review output, kept as evidence. The reviewer got the four constraints and no list of conflicts. Nothing here is a decision.

### A. Conflicts and required amendments
• D-240 SP6 U7 · 1 · The ruled private npm package on the hosted npm registry requires a paid account. Use a public package, a signed tarball, or a free self-hosted registry. npm private-package requirements (https://docs.npmjs.com/about-private-packages/)
• D-13/D-33/D-154/D-168, PD B.5/F.10 · 1, 2 · Certify a no-fee container runtime on each supported home OS. Standalone Python still needs the trusted-run sandbox. Docker Desktop requires payment for some eligible product users. Docker licensing
  (https://docs.docker.com/subscription-billing/desktop-license/)
• D-20/D-161/D-240 SP6 U7, PD C.2.14 · 1, 2 · A private pilot may precede publication, but an independent user must be able to build and install a release without the maintainer’s private GHCR, tap, Chocolatey feed, npm scope or marketplace credentials.
• D-32/D-157/D-206, PD G.4/H.4 · 1 · The $5 test cap covers remote inference. Certify a real host path that requires no paid host entitlement, and identify paid-host results separately from evidence for that path.
• D-02/D-05/D-13/D-17, PD A.2/B.6/C.3 · 2 · The named M2 and fleet are pilot fixtures. The public topology needs one supported machine running the server, consumer, pipeline and trusted runner together.
• D-127/D-155/D-184, PD C.2.3/G.6, FL-19 · 1, 2 · Private GitHub plus nightly copies to an M1 are mandatory backup destinations. Permit a user-selected private destination, including local storage, and state which failures it survives.
• D-182, PM §9.2/PD G.6 · 2 · One hour of data loss and four hours to resume claims after physical machine loss require surviving data and replacement compute. Scope those promises to installations that have both.
• D-183/D-234/D-236/D-237 U12 · 2 · A permanently single-machine install eventually exhausts its 1,000-ID range and stops creating items. The local allocation rule must also prevent reuse of externally known IDs after rollback.
• D-240 Q9/D-241 R11, SP5 U13/FL-24 · 2 · A fresh import can exceed the very first range. Keep atomic allocation and stable retry IDs while removing the second-machine prerequisite.
• D-128/D-171/D-178/D-193/D-234, PD G.8/FL-49 · 2 · A local purge would wait forever for its off-home record. Purge actual holders and specify how an older backup is prevented from resurrecting erased text.
• D-234, PM §9.2/FL-37 · 2 · An approval revocation on a permanent solo install stays “not yet off-site” forever. Specify what becomes effective immediately and which restored approvals must be asked again.
• D-171/D-218, PD G.2.1/G.6 · 2, 4 · A restored catalog plus a used-code list on the M1 cannot recover Keycloak safely on one machine. Cover realm state, signing keys, consumed factors and post-backup revocations.
• D-191/D-196/D-223/D-236, PD H.2/H.5/H.6 · 2 · Gate C requires physical M2 loss and an M1 restore, repeated with real connectors at M3. Add a one-host, clean-volume restore test and reserve physical-loss certification for the independent-copy configuration.
• D-192 M7/D-203/D-234/D-236, PD G.5/G.6/FL-38–39 · 2 · Hourly catalog copies, nightly pins, weekly standby jobs, age alarms and daily “no second machine” notices assume a configured standby. Health must distinguish an absent optional destination from a failed configured one.
• D-237 U1/U2/U14/U15/U22, PD G.6.1/FL-35–40/46 · 2 · The synchronous receiver, heartbeat, remote manifest and probe of the former home address need fleet-specific branches. A same-host staged restore must neither probe itself as a rival primary nor activate two writers.
• D-218/D-240 Q2, SP1/SP2/SP6, FL-31/36 · 2 · A powered-off sole machine cannot deliver its own outage alert. State the solo behavior separately from detection by an optional independent observer.
• D-240 SP6 U3–U6, PD F.10 · 2, 4 · M1 delivery mandates a second-machine role, readiness job and prepositioned recovery credentials. A fresh solo install must start without provisioning that role or copying secrets to it.
• D-240 Q3/Q27/D-241 R2, PD F.8/G.8 · 2, 4 · Generate purge holders from copies actually created. Destroyed-holder attestation requires Keycloak step-up and revocation, while completion evidence must survive subsequent restore.
• D-131/D-160/D-162/D-240 Q26, PM §§6/11, PD G.4 · 1, 2 · A tailnet, phone, locked iPhone delivery test and second ntfy subscription cannot be prerequisites for approvals or away mode. Certify the local inbox independently.
• D-151, PM §7.3/PD B.6/C.2.8/D.3 Q-12/FL-15 · 2 · Cross-platform verification currently assumes a fleet runner. Accept a compatible runner or VM on the same machine and show unsupported platforms as unverified.
• D-241 R16/R17, SP6 U14 · 2 · The product’s own release falls back from a local VM to a fleet host. Try the ruled R17 reduced trusted suite when a solo install cannot run the VM, and disclose exactly which Docker stages have pipeline evidence only.
• D-152/D-177, PD G.3 · 2 · The sandbox trust statement covers the operator’s own repos and dependencies. Public onboarding must state that trust boundary and require an explicit choice before running unfamiliar code on the sole host.
• D-237 U4/D-240 Q28, PD C.2.10/H.1/FL-22 · 3 · M1 ships configurable infrastructure with an approvals-and-health page. Give each setting a UI when its feature first ships, including settings needed before SP4 arrives.
• D-154/D-160, PD F.10/SP6 U3/U22 · 3 · Install mode, bind address, public origin, storage paths and machine roles need a local setup UI usable before the normal server and identity service are ready.
• D-59/D-132/D-240 Q22, PD D.3 P-07/P-24/FL-28/41 · 3 · The CLI owns machine-local connector configuration. Provide a UI path for host, server address, project binding and re-enrolment while preserving approval and drift checks on protected files.
• D-10/D-11/D-14/D-29/D-240 SP3 U8/U9 · 3 · Expose enforcement level, unreachable behavior and tracked-path lists at their actual connector or repo scope. Show the effective level when host capabilities limit it.
• D-39/D-49/D-51/D-54/D-73/D-76/D-106/D-114, PM §§6/11 · 3 · Generic “project settings” does not establish editable coverage for templates and custom fields, board limits and labels, capacity, cadence, stacking and integration branch.
• D-134/D-151/D-152/D-203, PD F.5.1/F.8 · 3 · Repo intake captures test settings. Add an edit path for command, platform, adapter, report paths, runner binding and network allowlist, with evidence invalidation where the existing rules require it.
• D-28/D-43/D-133/D-156/D-158/D-174/D-240 SP2 U16, PD E.5 · 3 · Give provider endpoint and credential, model per level, agent and request routes, local-only mode, Verifier floor, budget and reserve explicit UI controls. Claude-first remains compatible with the remote-LLM exception.
• D-147/D-199/D-202/D-227/D-240 SP2 U7/U22/D-241 R5 · 3 · Expose configurable brakes, restructuring and audit caps, queue target, report time and installation-wide watchdog deadline at the scope each ruling specifies.
• D-127/D-155/D-191/D-240 SP4 U8/SP5 U19, PD F.8/G.5/G.6 · 3 · Health displays do not configure backup destination, optional standby, notification endpoint, telemetry destination or feedback maintainers. Give each a setup and edit path.
• PD G.2/F.8, SP1/SP4/SP5/SP6 · 3, 4 · Secret configuration needs UI actions to set, replace and revoke credentials without reading them back. Keep forge filing secrets exclusive to SP5 and signing secrets exclusive to the publisher.
• D-192 M15/D-237 U5, PD B.4/G.2.1/F.8/FL-47 · 4 · The design rejects OAuth as too heavy and makes SP1 own passwords, passkeys, TOTP, throttling, sessions and recovery. Move identity policy to Keycloak and retain application CSRF, audit and content-bound approval checks.
• D-15/D-26/D-48/D-140/D-151/D-240 Q7, PD G.2/FL-48 · 4 · SP1 currently issues, verifies and revokes every identity using catalog token hashes. Keycloak must own product identity and grants, while SP1 maps stable principals to journal actors and ends affected claims.
• D-16/D-34/D-74/D-212/D-240 SP3 U7, PM §9.1/PD C.7/FL-12 · 4 · A hook credential proves which connector answered. Rule how it carries Keycloak-authorized operator delegation for the exact question, including expiry, revocation and the web fallback.
• D-68/D-185/D-192/D-212/D-241 R2, PD F.8/G.2.1 · 4 · AP-FILE, AP-OPS and lost-holder attestation need verifiable fresh operator authentication. Refreshing a token for an old session must not restart the five-minute freshness window.
• D-240 Q8/D-241 R1, SP3/SP5/SP6/FL-41 · 4 · Keep one-time-code enrolment, browser approval and first-contact epoch fencing. Define which component delivers the Keycloak credential and how the client binds the SP1 epoch to that enrolment.
• D-153/D-171/D-178/D-204/D-229, PD E.3/E.4/F.2/F.3 · 4 · Reconcile Keycloak grants with generated tool rights. SP1 must still enforce project, task, current item state and evidence on each call, including resumed tasks and subscriptions.
• D-240 Q20/Q29/D-241 R15, FL-09/10/30 · 4 · A shared worker credential plus a caller-supplied agent name cannot establish delegated authority. Bind the Keycloak grant to the agent and task, retaining SP1’s immediate pause and reservation-owner checks.
• D-240 Q14/Q30/D-241 R6/R7, FL-26/56 · 4 · SP5 needs a Keycloak service identity scoped to the observation call. The upstream issues token remains forge-issued and confined to the filing process.
• D-240 SP6 U15/D-241 R10, FL-15/16/51/63 · 4 · Bind runner leases, CI result uploads and deploy receipts to separate Keycloak-authorized audiences. Preserve the CI verdict denial and per-attempt receipt checks.
• D-241 R4, PD G.2/FL-31/36 · 2, 4 · The second ntfy creates and checks its own credentials precisely when home identity services may be down. An optional observer needs a Keycloak-authorized offline grant with an explicit expiry or a different alert contract.
• D-167/D-237 U21, PD C.3/C.5/G.4 · 2, 4 · Both install modes need a local Keycloak service, durable state, readiness and recovery order. Add a Keycloak-only outage test while SP1, hooks and the worker remain up.
• PD G.1/G.3/G.4/H.5, SP1–SP6 · 4 · Existing identity-role denial tests omit wrong issuer or audience, stale signing keys, removed grants, expired streams and a restore that revives credentials. Exercise those cases across the real protocol boundaries.
• D-238, PD I/PM Appendix A/08 flow register · 1–4 · Coverage maps still trace the prior topology and identity owners. Add D-242 coverage for a free one-host install, UI coverage per setting, and Keycloak authorization and outage tests.
### B. Questions for the operator
• B1 · 1 · Which distribution path should replace private npm during the pilot: signed local tarballs, public packages immediately, or a free self-hosted registry?
• B2 · 1, 2 · What must a public install run without hosted accounts: the core with optional hosted forge integration, or a full claim-to-release path using a supported free local forge as well?
• B3 · 1 · Which first-run model choice should appear: local provider first, explicit local-or-remote selection, or Claude-first with a visible no-cost local route? The exception permits remote inference charges.
• B4 · 1, 2 · Which runtime will be certified: free native Linux plus documented local VMs on macOS/Windows, or tested no-fee runtime paths on all three host OSes at launch?
• B5 · 2 · What recovery promise should the solo UI show: local rollback only, physical-loss recovery with user-supplied independent media, or an additional four-hour target only for a tested standby?
• B6 · 2 · How should solo restore prevent public item-ID reuse: retain integers and require an independent high-water mark for same-namespace recovery, or start a fresh namespace after destructive restore and preserve earlier IDs as aliases?
• B7 · 2 · What establishes that an old backup is safe: a surviving purge/revocation ledger on separate media, or refusing authoritative activation when freshness cannot be established and allowing inspected import into a fresh installation?
• B8 · 2 · What replaces a home-loss alert on a sole host: a recovery notice at next startup, or an optional independent observer for users who want an alert during the outage?
• B9 · 2 · When a repo requests an unavailable platform, should intake reject that requirement immediately or accept the project and visibly block the affected verification until a compatible local or optional remote runner registers?
• B10 · 2 · Which artifacts become public before the pilot ends: source and build instructions immediately with binaries later, or source and signed binaries together at first public release? The repository already carries Apache-2.0.
• B11 · 3 · Which UI counts for pre-server setup: a localhost browser wizard or an installer UI that starts the same local configuration service? Either can leave CLI automation available.
• B12 · 3, 4 · Where should identity administrators work: Keycloak’s console linked from the product, or a small product UI for common actions with advanced settings in Keycloak?
• B13 · 3 · How should machine-local settings be applied: a local companion UI, or a central UI that creates an approved change which the connector applies and acknowledges?
• B14 · 4 · How should Keycloak run: a bundled local realm by default with optional existing Keycloak, or a product-managed local realm only? Both choices must support first boot and standalone mode on one machine.
• B15 · 4 · How should rights stay consistent: generate Keycloak roles and scopes from the process definition and check resource state in SP1, or use Keycloak resource policies for project/tool permission and keep workflow predicates in SP1?
• B16 · 4 · What authorizes a chat answer: short-lived Keycloak delegation bound to an operator and connector, or browser confirmation of each answer that requires operator identity?
• B17 · 4 · What happens to authentication after restoring stale identity state: invalidate sessions and re-enrol affected credentials, or restore a separately protected current identity store before accepting traffic?
• B18 · 4 · Which outage and revocation contract should apply: live checks for all protected actions, bounded offline grants for ordinary work, or bounded offline grants for ordinary work and delegated chat approvals?
### C. Keycloak outage and revocation choices
• C1 · All options · Hooks must still intercept actions and return a definite result. Gates must still evaluate stored evidence, preserve existing holds and refuse any move lacking current authority. Pending approvals stay pending. The configured offline path may journal permitted local
  facts, never a claim or approval.
• C2 · Live checks · With Keycloak down, deny protected hook actions, claim/merge transitions and all new approval answers. Keep local gate calculation and health available. A committed revocation blocks the next protected operation once the authority reflects it. Recheck queued work at
  execution and streams at delivery.
• C3 · Bounded ordinary work · Accept previously issued Keycloak grants for scoped hooks and ordinary gated moves for at most five minutes, including clock tolerance. Approvals, enrolment and identity administration fail closed. Revocation reaches online-checked actions at their next check
  and offline-validated actions within five minutes.
• C4 · Bounded delegated approvals · Apply C3 and permit an ordinary chat answer only with unexpired operator delegation bound to the connector and approval request. A revoked delegation can still approve until its five-minute bound. AP-FILE, AP-OPS and lost-holder attestation always wait
  for fresh online sign-in.
• C5 · All options · Measure revocation from a committed authority change. If Keycloak is down before it can record the revoke, offer an SP1 emergency deny that immediately blocks subsequent local actions, ends claims and streams, and reconciles on recovery. No outage path may mint or
  renew authority.
• C6 · Optional outage notifier · A live-only notifier loses the home-loss alert when its authority is down. An offline notifier works only for its grant’s remaining lifetime and accepts the same revocation delay. If the five-minute grant and outage-detection timers coincide, delivery is
  not guaranteed.
### D. Cuts or optional features
• D1 · Put the second receiver, second ntfy, credential cache, synchronous replication, weekly standby sandbox job and physical failover drill behind one optional standby setup.
• D2 · Use one local backup schedule and a visible restore test by default. Add remote Git push, nightly pin replication and standby readiness alarms only when their destinations exist.
• D3 · Make desktop inbox delivery sufficient for a solo install. Add phone push, tailnet access and away notifications when the operator enables remote access.
• D4 · Ship the existing signed bundle through one public release channel first. Add the tap, Chocolatey feed, marketplace and registry publication as demand warrants.
• D5 · Keep one trusted isolation boundary for ordinary repos. Install the disposable VM with its own daemon only for projects whose tests actually need Docker inside a job.
• D6 · Reuse one settings UI from M1 onward. Retire the separate approval-page replacement and parity project if the first screens can remain in the final application.
• D7 · Use Keycloak’s existing account, factor, recovery and administration screens wherever they meet the requirement. Cut the parallel SP1 credential system and duplicated SP4 screens.
• D8 · Start the activity view with state, current work and errors. Make animation, lifetime inter-agent transcript drill-down and operator-minute instrumentation optional outside the acceptance pilot.
• D9 · Keep tamheed migration, side-by-side previews, archive tagging and forge feedback polling dormant on a fresh project until explicitly used.
• D10 · Offer a single-model preset for all agent roles and a Flow preset for a solo operator. Expose routing tiers, sprint machinery, away planning and fine-grained caps when selected.
• D11 · Keep the multi-repo release and partial-promotion rules available, but hide their controls for one-repo projects. Preserve the required trusted combined run for the actual candidate.
• D12 · Make external A2A peer access and telemetry export opt-in. A local connector, local control plane and built-in health view can serve the base installation.
