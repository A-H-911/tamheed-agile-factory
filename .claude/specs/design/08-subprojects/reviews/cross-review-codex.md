# Cross-design review by Codex (23 findings and the duplicate table)

Recorded 2026-12-04 for step 3. Read-only review output, kept as evidence. Machine paths are removed.

• 1. High · 6, contradiction — SP1 §4 FL-35, SP3 U5/X3, SP6 §5, register FL-35/55. SP3 observes that “No F.4 answer carries one.” Connectors and runners must reject a former server with a lower epoch, yet the designs specify how to send a queued record’s epoch without specifying how a client
     first learns the server’s epoch. SP3’s proposed heartbeat answer also leaves a window before the first heartbeat. Define authenticated epoch discovery at connection or re-authentication, persist the highest accepted epoch, and test the first write or job lease against a returning
     server. Preserve D-237’s decision on live calls.

  2. High · 2, failure assumed away — SP1 §5, SP2 U17, SP4 U15, SP6 C4, register FL-31/36. SP4 recommends “SP2 sends every notice.” The home-server-loss notice must work with both the home SP2 process and the home ntfy service unavailable. D-218 and PD G.6.1 require the notice to reach the
     operator by an independent path. Assign that path to the second-machine service, distinguish it from ordinary approval and sign-in notices, and test receipt with the entire home stack down.

  3. High · 2, failure assumed away — SP1 §4 FL-49, SP2 U19, SP3 U16, SP5 U12/U15/U29, SP6 U12. D-237 makes completion depend on “every holder confirms.” FL-49 names stores and services, but defines no acknowledgment contract. Several designs can create additional copies containing the same
     text: a connector replay journal, preview, archive attachment or rehearsal volume. SP2’s proposed deletion of every session also exceeds a purge of named content unless authorized. Give SP1 a holder inventory and an idempotent completion contract. For each proposed copy, document
     whether it can hold the named content, who scrubs it, and what happens if a disconnected holder returns with an old copy.

  4. High · 6, contradiction — SP2 U10/U11 and §7 H5-13; SP1 §4 FL-30. SP2 recommends “The task may make one new call under a new reservation.” H5-13 expressly requires no second paid call after duplicate delivery or a crash after an external effect. A new reservation changes accounting but
     does not distinguish new work from a retry. Keep the original effect identity and reserved charge through reconciliation. Specify what separately authorized action can start genuinely new work.

  5. High · 1/3, conflicting ownership — SP1 §3.2; SP2 U4/U5/U19; SP4 U2/U4 and R11. For inter-agent messages, SP2 proposes “Message text lives in the session store” while SP4 recommends lifetime retention in the SP1 project store. Sessions are omitted from backups. The choices therefore
     yield different drill-down histories after restore and different purge responsibilities. Settle one authoritative record, retention period, writer, reader and recovery guarantee. D-238 assigns D-219 to SP2/SP4; any new SP1 storage work must appear in SP1’s contract.

  6. High · 1/2, unowned trust boundary — SP1 §§3.2, 6; SP2 U1–U4/U6; SP5 U20; SP6 U15; register FL-09/10/56/63. SP2 proposes “One worker credential. Each call names the agent principal and the task.” SP5 proposes writes as SV, and SP6 proposes a new CI writer. No common issuer and verifier
     contract specifies which service may assert each role, how assertions bind to project and task, or how revocation and pause affect queued work. Give SP1 responsibility for verification; specify issuer, audience and allowed actions for each caller. Test cross-role and cross-project
     denial, including a CI verdict write. Keep peer-token issuance in the same inventory (register F34).

  7. High · 6, contradiction — SP5 U13 versus SP1 §5 and PM §9.2 D-234/D-236. SP5 proposes that an import “refuses the load while the second machine is unreachable.” The binding outage rule permits consumption of a range already reserved off-site. Conversely, U13(b) would exempt import IDs
     even though a preview can expose them. Allocate every externally shown ID from a durable reservation. Decide only whether a load requiring more than the remaining reservation waits or refuses, and ensure a retry preserves ID assignments.

  8. High · 2/3, migration handoff — SP3 U11 and §7 connector switch; SP5 U1/U11/U15/U16/U34 and X7; register FL-52/64. SP3 recommends that connect make “the edits as one AP-PROC change.” SP5 recommends that the importer remove the old note span. A failed retry can consequently find neither
     tool responsible for restoring exactly the approved files. Settle one writer of the complete file change, one operation identity and one recovery owner. Keep SP1’s drift-and-contract proof, SP5’s import comparison and the post-success archive as separate steps.

  9. High · 1/2, release evidence — SP1 §§1.1, 6; SP6 U2/U14–U16/C7; register FL-15/50/63. SP6 proposes that “Docker-dependent stages stay pipeline results, evidence only” while also proposing a CI token that writes test results. The launcher client has no settled implementation owner, and
     S9 does not prove that the proposed builder can build Tamheed Agile Factory’s own images under the sandbox limits. Assign the runner client and ingestion contract. Demonstrate the path from exact source to artifact digest, combined run and receipt. Mark pipeline-only evidence distinctly so it
     cannot accidentally satisfy a trusted-run gate.

  10. High · 6, contradiction — SP2 U12/U13; SP5 §5 Imported text; SP1 §1.1 and D-237 U19. SP2 offers “Regex floor only, then clear” when the Screener cannot run. That would clear text already selected for screening without a Screener verdict. SP5 relies on such text remaining hidden. Keep
     the selection question open where necessary, but remove automatic clearance of selected or explicitly untrusted text during an outage. Test briefs, prompts and consumer reads while paid models are unavailable.

  11. High · 1/3, worker supervision — SP2 U6/U18/U25; SP6 U18; SP1 §5; register FL-57. The recommendations select different restart authorities. SP2 puts the heartbeat and restart in the server, while SP6 selects “Docker restart policy with a health check” and the standalone CLI. A failed
     health check alone does not specify who terminates a hung worker. Select one restart authority per install mode, assign the liveness signal and external pause enforcement, and demonstrate recovery from a live but stalled worker without restarting the engine.

  12. High · 2, connector enforcement — SP3 U4/U6/U13/U21/U31 and X4/X5/X7; SP1 §7 H5-07/H5-12. SP1 tests an idempotent worktree acknowledgment and pre-promotion refusal; SP3 says “F.4 lists no message for it.” The host’s MCP calls also bypass the connector command. Specify how a claim binds
     to the authenticated machine and session, how local setup is acknowledged after a lost response, and who compares the expected remote head before promotion. Test two sessions sharing a connector and a remote update between pre-check and push; a successful pre-check cannot itself prove
     promotion.

  13. Medium · 1/2, acceptance measurement — SP1 U36; SP2 U5; SP3 U10/U26; SP4 U5/U6/R6; register FL-58–60. SP4 says cost views show “Tamheed Agile Factory only” until a carrier exists. D-53 allows that label when host spend cannot be read; a missing transport can instead discard readable spend. H.7
     also needs active-time intervals and a fixed verification cohort shared across both anchors. Give the journal writer one versioned ingestion contract for each measure, including deduplication, missing values and anchor attribution. Name who computes the cohort and audit list; separate
     operator time from D-71 agent hours.

  14. Medium · 1, restore and operations — SP1 §§2.1, 5; SP6 U5/U10/C6; register FL-39/61/62. The register still lists “open (F31)” for both backup and upgrade. The CLI can start an operation that SP1 must authorize and resume, but neither design owns the reply after a crash between copy,
     swap and restart. Assign the server operation and durable status to SP1, command delivery and packaging to SP6, and name the owner of the weekly readiness result. Test retry on the same operation ID and refusal to activate a bad staging copy.

  15. Medium · 6, feedback authority — SP1 §6.1; SP5 U19/U20/U21/X4/X5; register FL-26/53/56; PD F.6/F.9. F.6 delivers feedback.signal “to SP5”, although SP5 now observes maintainer signals itself. Giving its polling component unrestricted SV authority would widen a credential boundary.
     Define a narrow authenticated observation from SP5, a validated catalog transition in SP1 and one resulting event. Bind filing to the approved bundle, preserve the author-only verification rule, and keep the private security handoff outside public filing.

  16. Medium · 4, already settled — SP2 U33; SP4 U7/U15/U18; SP1 §1.1. PD C.7 explicitly says “build the chat question text with the request id” in the approval service. That service runs in the server process; “the server” does not imply SP1 authors the question. F.1/FL-23 assign telemetry
     export to SP4, C.2.7/FL-31 assign ordinary approval notifications to SP2, and H.1 says SP4 replaces the minimal page. Remove those ownership choices. Keep exporter placement, notice delivery integration and cutover tests open where genuinely unspecified.

  17. Medium · 4, settled defaults presented as options — SP1 §§1–5; SP2 U13; SP3 U22; SP6 U9. SP1 still says “The queue-full answer is unset” and describes the second-machine receiver and unscreened-text policy as open. D-237 U1/U19/U21 resolves those. D-237 U11 fixes the Active-claim
     cadence, and F.11 fixes common product semver for server, connectors and images. Retain only timer mechanics, unruled artifact version details and actual remaining questions. Apply this correction to the body, not just §8.

  18. Medium · 5, wrong bin — SP1 U25/U29/U31; SP2 U25–U27/U31; SP3 U16/U21–U24/U26; SP5 U27/U29/U30; SP6 U21–U23/U27. Examples marked “Internal” include recovery-critical record placement, replay ordering, shared claim acknowledgment, brake thresholds, reportable host spend, credential
     separation and persistent poll position. These affect other components, stored history, enforcement or operator-visible failure. Split private mechanisms from their observable contracts. Leave implementation with builders; assign the cross-boundary guarantee or an existing ruling to
     each remaining part.

  19. Medium · 5, wrong bin — SP4 U21–U23/U27/U28; SP6 U19/U32. SP4 places “how the UI hands over a new token secret” in the Builder’s table. That is an enrollment security boundary shared with SP1/SP3, just as the stable inbox URL is shared with SP2 notices and the published guide format
     with SP6. Keep the framework and component choices internal. Place secret handoff, external names, URLs and published formats under one contract owner per surface.

  20. Medium · 6, purge and isolation — SP5 U12/U14/U15 and SP6 U12. SP5’s rationale says “A throwaway copy never leaves the server, so no purge is needed.” Server-local copies can still contain the named data. An archive zip stored as an attachment also enters backups and may restore source
     text the importer masked. Distinguish expiration from a named purge. Apply the secret scan, isolation, purge and restore rules to previews, attachments and real-store rehearsals before accepting either storage proposal.

  21. Medium · 7, untraced behavior — SP4 §5, “Stale or void approval answer” and “Purge holder fails.” The design promises “The main agent re-asks with a diff” for both stale and void answers, and promises a per-holder UI. PM §9.1 and F.8 require the diff for the failed batch recheck; they
     do not authorize reissuing every void request. D-237 U23 fixes completion semantics, not per-holder disclosure. Restrict re-asks to the applicable rule. Trace the per-holder view to an approved interface or mark it [new Un].

  22. Medium · 7, untraced actor responsibility — SP4 §7/R10 and SP2 §7. SP4 says “The SP2 design owns delivery.” PD G.4 specifies the locked-phone test and deadline, but assigning the sender does not by itself assign the end-to-end test covering delivery, navigation and missed-notice
     recovery. Name one test owner, place SP4’s inbox assertion and SP2’s delivery assertion in that test, and distinguish it from the independent home-loss notice.

  23. Low · 6, stale review basis — SP2 X1–X3; SP3 X1/X2; SP4 R1–R7; SP5 X1–X3/X6; SP6 C1/C2. Several local conflict tables still say “No flow covers worker supervision” or describe old owner cells. The current register has 64 flows, including FL-56–64. Preserve the real gaps in messages,
     test ownership and client implementation, but replace obsolete “missing flow” findings with the current FL IDs. This avoids asking the operator to settle D-237 a second time.

  Duplicate decisions to merge · Category 3

  Each entry identifies the common decision. Where rows overlap only partly, keep their independent portions separate.

   Open IDs                                                                     Shared decision and recommendation difference
  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   SP3 U1 = SP6 U1                                                              connect/connect --reauth client ownership. Both recommend SP3 implementation and SP6 packaging. FL-41’s server owner is already SP1.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP2 U18 = SP6 U18; SP2 U25 supplies the threshold                            Worker supervision. SP2 recommends the server in both modes; SP6 recommends Docker supervision and the standalone CLI.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP2 U20 = SP3 U12                                                            Unattended loop. Both choose a consumer-side driver, SP1 picker and SP2 brakes. Settle once, including the atomic claim and parking behavior.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP2 U4/U5 = SP4 U2, for message placement; SP4 U4 for delivery               SP2 recommends session storage for message text; SP4 recommends the durable project store for project-life history. Message delivery and UI depth remain separate fields of that contract.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP3 U11 = SP5 U1, switch-edit portion; SP5 U34 sets order                    SP3 gives the approved edits to connect; SP5 gives removal of the old span to the importer. Neither changes SP1’s settled ownership of the switch-passed mark.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP3 U2 = SP4 U27, token-handoff portion                                      SP3 recommends a one-time code and direct delivery to waiting connect; SP4 leaves browser handover to an internal decision. Use one enrollment design.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP1 U36 = SP4 U5, audit ownership portion; SP4 U6 supplies timing input      Both favor SP1 journal-backed audit records and SP4 presentation. Settle computation once; preserve SP4’s separate question about capturing active time.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP3 U26 + SP4 R6 + SP2 X3, FL-59                                             One host-spend interface. SP3 calls its readout internal; SP2/SP4 identify the missing carrier without U-ids. Settle the shared observation format once.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP2 U17 + SP4 U15/U22, notice interface                                      SP2 proposes authenticated publishing/subscription; SP4 recommends SP2 delivery but calls the inbox destination internal. Share one notice contract; exclude FL-36’s independent outage channel.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP2 U12/U13 + SP4 U11, clearance and visibility portion                      SP2 proposes flag/import-based selection and a hidden pending state; SP4 proposes plain-text operator display. Rule once on audiences. Operator inspection is distinct from consumer or prompt access.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP2 U1/U2, cost-tool authorization portion                                   U1 selects the principal; U2 decides how to represent that right in the definition. SP2 recommends per-agent calls and rows without E.4 keys. Approve the right once and derive the representation.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP2 U10/U11, lost paid-call disposition                                      Both rely on a reserved charge after the response is lost. Bill reconciliation and initiating new work need distinct outcomes under one effect identity.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP3 U24 + SP6 U19, host-floor publication portion                            Producer format versus release bundle. SP3 calls the floor table internal; SP6 proposes publishing it in the signed release bundle. Use one versioned artifact.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP4 U28 + SP6 U19/U32, published-guide format                                SP4 leaves guide format and place internal; SP6 proposes a bilingual publication bundle and separately leaves packaging format internal. Separate authored-guide layout from the one published manifest.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP1 U28 = SP6 U24/U27, S9 portions                                           Same daemon choice and Windows identity separation. No competing recommendation: D-177/D-227 and S9 govern the boundary; SP6 packages the verified result.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP1 U26 + SP6 U26, S11 portion                                               One runtime SQLite qualification and fallback build. Keep SP1 authorizer implementation separate from SP6 packaging.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP1 U33 + SP3 U19 + SP6 U27, S6 portions; SP5 U32 consumes the path rules    One Windows path/LF interoperability proof. Connector, importer and runner retain their distinct filesystem operations.
  ───────────────────────────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   SP1 U35 = SP2 U32 = SP3 U30 = SP4 U29 = SP5 U33 = SP6 U31                    All six ask whether their new tests enter the step-5 case list. The template already puts case specs at step 5. Use one plan instruction and retain each test’s owner.

  Overall verdict — Hold cross-design approval until the fencing, purge, trusted-result, supervision and migration contracts have one accountable owner and one failure test each.

  FLEET-DONE m2-tamheedlight-202612041654-sz10 ok
