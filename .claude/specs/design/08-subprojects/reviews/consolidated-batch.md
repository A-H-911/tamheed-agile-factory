# Step 3 consolidated decision batch (cross-design reviews)

Recorded 2026-12-04. This file merges the two cross-design reviews into one batch for the operator's ruling.

- Sources: `cross-review-codex.md` (C1 to C23 and its duplicate table), `cross-review-opencode.md` (O1 to O44 and its duplicate table), the section 8.1 tables of the six designs, the register Findings, and the open items of 2026-12-04.
- Status: PROPOSED. Nothing in this file is a decision. Nothing here enters a design, the product design (PD), the process model (PM) or the decision log before the operator rules.
- The operator ruled SP1 U1 to U23 in D-237. This batch holds every Operator's decision that is still open: 105 rows in six designs, plus the new rows that the reviews raised.

## How to read it

| Part | Content | Operator action |
|---|---|---|
| A | Text fixes that add no rule. Applied to the designs now | None. Listed for the record |
| B | Rows that a source seems to settle already. Each still needs the operator's answer | Confirm or reopen each row. No row closes by silence. A reopened row moves to Part D |
| Q | Cross-design rows (Q1 to Q30). Each merges findings and duplicate rows into one decision | Rule each row |
| D | Rows kept as the design wrote them. A note says what a review changed | Rule each row. Options are in the section 8.1 table of the design |
| E | PD and PM text amendments that follow from settled rules | Approve as one set |
| F | Bin changes: Builder's items that hold a cross-boundary contract | Held back. Options are written first, then the operator rules each move |
| G | Coverage ledger: every finding and every open row has one disposition | None |

A recommendation marked "(changed)" differs from the recommendation in the design. A recommendation marked "(new)" has no design row behind it. Both are proposals of the consolidation, not of a reviewer.

**Warning for the ruling.** 19 of the 30 Part Q rows carry such a recommendation: 11 new (Q2, Q3, Q7, Q13, Q19, Q24, Q25, Q26, Q27, Q28, Q30) and 8 changed (Q1, Q4, Q9, Q11, Q12, Q14, Q17, Q18). No design and no reviewer proposed them. The operator rules each of them on its own, not as a set. 14 Part Q rows add work to the SP1 design that D-237 ruled.

## Part A. Text fixes applied now (no new rule)

| Id | Fix | Source | Findings |
|---|---|---|---|
| A1 | SP1 sections 1 to 7 state the D-237 rulings as settled, not as open or unset | D-237 U1 to U23 | C17, O1 |
| A2 | SP1 section 6.1: SP5 owns filing and polling with the operator forge token. SP1 keeps the read credentials only. No source names the holder of the token file, so the holder is row Q30 | D-237 U6 | O4 |
| A3 | SP2 to SP6: flow tables and conflict tables follow register revision 3 (FL-56 to FL-64). A row that the register or D-237 resolved reads "Resolved". A real gap keeps its row with the current FL id | Register revision 3, D-237, D-238 | C23, O8 |
| A4 | SP5 cites FL-64 for the archive step | Register FL-64 | O13 (first half) |
| A5 | SP5 section 1.5: the dropped-pair sentence carries the mark [new U25] | SP5 U25 | O44 |
| A6 | SP3, SP4 and SP6 cite D-239 for the product, CLI, package, image and env-prefix names | D-239 | Open item 1 |
| A7 | SP4 section 5: the re-ask with a diff applies to a stale answer only, not to a void one. The per-holder purge view carries the mark [new U30], and SP4 gains the open row U30, which is row Q27 | PM §9.1 | C21 |

O8 and O13 were cut off on the reviewer's screen. Their fixes are read from their evidence text. The fidelity check asks the reviewer to confirm both.

## Part B. Rows that a source seems to settle (the operator confirms each one)

Each source sentence was read in the cited file, not taken from the reviewer's quote. That check was not enough: the first draft held 13 rows, and the Codex fidelity check showed that 4 of them (SP4 U7, SP5 U16, SP5 U34, SP6 U3) were not settled. The OpenCode check found a fifth (SP4 U18). They are back in Part D. No row of Part B closes by silence.

| Id | Row | Closes on | Source sentence | Findings |
|---|---|---|---|---|
| B1 | SP2 U33, who builds the chat question text | (a) The SP2 approval service builds it in the server process. SP1 stores it with its hash | PD C.7 step 4: "build the chat question text with the request id" | C16, O37 |
| B2 | SP2 U6, where brakes run | (a) Server side. The SP1 pause check that this needs is new SP1 work (see Q29) | PM §9.2: "Server brakes on write, refusal and cost rate per sub-agent pause a misbehaving agent" | O30 |
| B3 | SP2 U13, Screener cannot run | (a) Text stays "not screened" and hidden | D-237 U19: unscreened text is "stored, marked and kept from briefs, prompts and consumers". D-121 R8 | C10 . Test: with the Screener down, selected text stays hidden from briefs, prompts and consumer reads |
| B4 | SP3 U3, storage of the approval token | (a) The OS credential store | PD G.2: "Secrets live in the OS keychain or in Docker secrets, never in the store or the export" | O22 |
| B5 | SP3 U31, actor identity per machine | (a) Each machine's token is its own actor | D-48: "One actor per connector token". D-59: tokens are per machine | O41 |
| B7 | SP4 U15, producer of phone notices | The FL-31 split: SP2 sends approval notices, SP1 sends the sign-in lock notice, SP4 is the inbox that a notice opens | PD C.2.7, PD G.2.1, register FL-31 | C16, O39 |
| B12 | SP1 U35, SP2 U32, SP3 U30, SP4 U29, SP5 U33, SP6 U31 (Builder's): new tests join the step-5 case list | One plan instruction for step 5. Each test keeps its owner. Not six decisions | Template: case specs are step 5 | Both duplicate tables |
| B13 | Spike duplicates (Builder's): S9 (SP1 U28, SP6 U24, SP6 U27), S11 (SP1 U26, SP6 U26), S6 (SP1 U33, SP3 U19, SP5 U32, SP6 U27) | One probe per spike in the step-4 plan. Each sub-project keeps its own output | PD H.4 | Both duplicate tables |

## Part Q. Cross-design rows (rule each)

"SP1 work" marks a recommended option that adds work to the ruled SP1 design (O3). These options that are not recommended add SP1 work too: Q1 (b), Q2 (b) and (c), Q5 (b), Q13 (a), Q16 (b). The SP1 addendum covers whichever option the operator accepts. After the ruling, each accepted "SP1 work" option becomes a row of an SP1 addendum.

| Id | Decision | Merges | Options | Recommendation |
|---|---|---|---|---|
| Q1 | How a connector or a runner first learns the server epoch. PD F.4 asks the client to refuse a lower epoch, and no answer carries one. The reviewers differ: Codex keeps D-237 U3, OpenCode reads any option as an amendment of D-237 U3 | SP3 U5, SP3 X3, register FL-35 and FL-55. C1, O6 | (a) Amend PD F.4 and F.5, and with them D-237 U3: requests still carry no epoch, but answers now do. OpenCode: this is an amendment of D-237 U3, and the row must say so. Codex: keep D-237 U3 for live calls. The answer to the first authenticated call of a connection carries the epoch: `session_start` and `heartbeat` for a connector, the job lease for a runner. The client stores the highest epoch and refuses a lower one before its first write. A re-authentication reads the epoch again. Tests: the first write and the first runner lease against a former home server that returns. (b) Every hook answer and every runner answer carries the epoch. (c) No change: the client fences only records that it queued. Codex: this leaves the first write and the first lease open | (a) (changed: adds the runner and the first-call rule). It closes the window before the first heartbeat with the smallest change. SP1 work |
| Q2 | Channel of the home-server-loss notice. It must arrive while the home SP2 process and the home ntfy are both down (D-218, PD C.2.11) | Register F26, FL-36. SP6 C4. Parts of SP2 U17 and SP4 U15. C2 | (a) The second-machine process of SP1 sends it through a second ntfy instance on the second fleet machine. The phone subscribes to both. SP6 packages it. (b) The second machine sends it through a hosted push service outside the fleet. (c) The second machine sends an email | (a) (new): no notice text leaves the fleet, and it reuses the phone setup of the normal notices. The test runs with the whole home stack down. SP1 work |
| Q3 | The purge holder list and the confirmation contract. D-237 U23 rules that a purge completes only when every holder confirms. No list of holders exists, and no confirmation message exists | Register F25, FL-49. Parts of SP2 U19, SP3 U16, SP5 U12, U15, U29, SP6 U12. C3, C20, O14 | (a) SP1 keeps one holder list per project: project store, catalog, raw test reports, SP2 sessions and LLM-call rows, connector local journals, runner workspaces and runner logs, the ntfy cache, preview projects, archive attachments, rehearsal copies, the snapshot repo and the off-home copies. Each purge command is idempotent, each copy has a named scrubber, and each holder confirms. A holder that was offline confirms before the server accepts its next call. A design that adds a copy of project text adds a holder. (b) Only holders on the server confirm. Client copies end by their retention time. Codex: this conflicts with D-237 U23, because an expiry gives no confirmation | (a) (new): "every holder confirms" then has a list to check, and a returning client cannot bring back purged text. SP1 work |
| Q4 | A paid call whose response is lost. H5-13 expects no second paid call. SP2 U11 (a) lets the task make one new call | SP2 U11, SP2 X7. C4 | (a) The lost call keeps its effect identity and settles at its reserved amount. The task fails with "paid call lost". The dispatching agent may start a new task, which is new work under the normal budget and brakes. (b) As (a), but the task waits for the operator. (c) SP2 U11 (a): one automatic new call under a new reservation. H5-13 then needs an amendment | (a) (changed): H5-13 holds as written, and no retry hides inside one task |
| Q5 | The one record of inter-agent messages for the D-219 drill-down: store, writer, retention, recovery. SP2 recommends the session store. SP4 recommends the project store. Sessions are not in backups | SP2 U5, SP4 U2, SP4 R11. C5, O11 | (a) SP2 writes messages, tool call names and result codes into the project store through SP1 engine tools. Kept for the life of the project. A backup carries them and a purge reaches them. (b) As (a), plus full tool arguments and results. (c) Message text in the SP2 session store for 30 days, then ids and measures only. A restore loses the text | (a): the SP4 recommendation. The drill-down then reads the same after a restore, and D-219 already requires that a purge reaches the text. SP1 work |
| Q6 | The place of SP2 state: task records, job records with their definition version, LLM-call rows, brake and pause state, routing and budget settings. O36 finds that options (b) and (c) of SP2 U4 conflict with the SP2 storage rule, PD E.1 and D-121 R10 | SP2 U4, SP2 X8. O3, O36 | (a) SP1 stores them through engine tools and catalog settings. SP2 owns the row shape. (b) or (c) of SP2 U4, each with a decision change | (a): the design's recommendation, and the only option with no decision change. SP1 work, and A2A task state moves from SP2 to SP1 storage |
| Q7 | One issuer and one verifier for every identity. PD F.8 Tokens covers connector, local tool and runner tokens only | Register F34. Parts of SP2 U3, SP2 U17, SP5 U1, SP6 U15, SP6 U6. C6, O5 | (a) SP1 issues, verifies and revokes every identity. PD G.2 and F.8 gain one row each for: the worker credential with its agent principals, the A2A peer token, the import token, the CI results token, the ntfy publisher and reader tokens, the second-machine token. Each row names the audience, the allowed calls, the project and task binding, and the effect of a revocation or a pause on queued work. Tests deny each role the calls of another role and of another project, and deny a verdict write to the CI token. (b) Each sub-project issues and checks its own credentials | (a) (new): SP1 already owns sign-in and the one F.8 surface (D-237 U5). The single rows of each identity stay in Part D. SP1 work |
| Q8 | One enrolment contract for a client that has no token yet: `connect`, `connect --reauth`, the importer, a runner | SP3 U2, the handoff part of SP4 U27, the import-token part of SP5 U1. C19, O31 | (a) The client shows a one-time code. The operator approves it on the signed-in web page. The server hands the token to the waiting client. No token text shows in the browser. (b) The operator issues a token in F.8 Tokens and pastes it into the client | (a): the SP3 recommendation, used for every client. No token text passes through a clipboard, a chat or a host transcript. SP1 work |
| Q9 | Import ids and id reservations. The reviewers differ: OpenCode closes the row on D-234 and D-236, Codex leaves one open point. Settled part: an import takes every id from a reserved range, as any item does (D-234, D-236). SP5 U13 (b), the exemption, is dropped | SP5 U13. C7, O20 | (a) A load that needs more ids than the reserved range holds is refused whole before any write, with "id reservation needs the second machine". A retry gives the same ids to the same rows. (b) The importer waits, before it submits the load, until the second machine answers. D-236 still refuses a load on an exhausted range, so a wait inside the server needs a change of D-236 (OpenCode). Both options keep the same ids for the same rows on a retry | (a) (changed): D-236 refuses a new item in the same case, and a whole refusal leaves no half import |
| Q10 | The one writer of the repo edits at the connector switch. The sources differ: PD D.3.5 P-16 says the importer removes the old span and writes the pointer, and D-59 gives the pointer to `connect`. The reviewers differ: Codex leaves the row open and asks for one writer, OpenCode closes it on P-16 | SP3 U11, SP3 X2, the span part of SP5 U1, SP5 X7, register FL-52. C8, O21 | (a) The importer makes every edit as one change, as P-16 says. (b) A `connect` switch mode makes every edit as one AP-PROC change after the final import. P-16 then needs an amendment. (c) The importer removes the span and `connect` writes the pointer: two writers. Codex: this fails the one-writer need of its finding 8 | (b): the SP3 recommendation. `connect` already owns the committed footprint (D-59) and sends the drift and contract reports that mark the switch (D-237 U9), so one tool writes, reports and recovers. Whichever option wins: one operation id, one recovery owner, and SP1's proof, SP5's comparison and the archive stay three steps |
| Q11 | The trusted build of the product's own release images. SP6 U16 (a) needs an image builder with no daemon socket (D-177), and no spike covers one | SP6 U16, SP6 C7. C9, O7 | (a) Add a probe for a daemonless builder under the sandbox limits to the step-4 spike plan. If it passes, the launcher builds the images as a trusted build. If it fails, option (b) applies. The proof runs from the exact source to the artifact digest, the combined run and the receipt. Pipeline-only results carry a mark and never pass a trusted-run gate. The trusted combined end-to-end run of the product's own release is ruled in SP6 U14. (b) The pipeline builds the images and the manifest marks the build "operator-attested" | (a) (changed: adds the probe): only a trusted build counts as tested bytes (PD C.2.8, D-192), and the fallback is ruled in advance |
| Q12 | The deploy observation of the product's own release. SP6 U17 (a) has the server read its own running digest. SP6 U10 (a) keeps daemon access out of the server process | SP6 U17. O15 | (a) The CLI on the home server reads the running digest from the daemon and sends the receipt, as SP1's probe. D-237 U20 has SP1 read the digest on the target, so this option amends D-237 U20 for the product's own release (OpenCode). The receipt reads "observed". (b) The receipt reads "operator-attested". (c) The server reports the digest that its own image carries. Codex: an embedded digest alone is not "observed" | (a) (changed): D-218 asks for evidence from the target, the CLI already has daemon access, and the server keeps none |
| Q13 | Supervision of the agent worker (D-167): the liveness signal, the restart authority per install mode, and who ends a hung worker. Docker applies a restart policy when a container ends, not when a health check fails | SP2 U18, SP2 U25 (Builder's), SP6 U18, register F27, FL-57. C11, O10 | (a) SP2 U18 (a): the server process watches the heartbeat and restarts the worker in both modes. In Docker mode the server has no daemon access, so it cannot restart a container. (b) SP6 U18 (a): Docker restart policy with a health check, the CLI in standalone mode. A hung worker that still runs is not restarted. (c) A small watchdog process runs beside the worker in its container, apart from the worker's event loop. It ends the worker when the worker's heartbeat stops. Docker restart policy starts the container again in Docker mode, the CLI in standalone mode. Test: the worker is alive, its event loop is frozen, and the engine still serves. The server watches the heartbeat, refuses new agent work with a retry time while the worker is down, and shows the state on the health screen. SP2 owns the signal and the deadline, SP6 the restart, SP1 the watch. The stall deadline becomes a project setting with a default | (c) (new): each mode has one restart authority, a hung worker ends without daemon access in the server, and the engine does not restart. Codex corrected the first draft: a worker that is fully stalled cannot end itself, so the watchdog is a separate process. SP1 work |
| Q14 | The write path of a maintainer signal. SP5 polls the forge (D-237 U6), and Feedback items live in the SP1 catalog. Codex: SV authority for the polling component widens a credential boundary | SP5 U20, SP5 X4, register F13, FL-26, FL-53, FL-56. C15, O18 | (a) SP5 U20 (a): the SP5 component runs in the server process and writes moves as SV. (b) SP5 sends each observed signal to SP1 through one narrow authenticated call. SP1 validates the transition and makes the move. `feedback.signal` is the name of the SP5 to SP1 observation (register FL-56). After the move, SP1 emits its normal item move event for SP4 and the brief. The reviewers differ on the event name: Codex has SP1 emit `feedback.signal`, OpenCode keeps that name for SP5 to SP1 only | (b) (changed): the polling code holds the issues token and no power to move items. Filing stays bound to the approved bundle. SP1 work |
| Q15 | Who computes the D-181 verification cohort, the release audit sample and the Verifier-written audit list | SP1 U36, the audit part of SP4 U5. C13 | (a) SP1 computes them from the journal as read tools. SP4 shows them. (b) SP4 computes them from the F.8 API and F.6 events | (a): both designs recommend it. One cohort serves both anchors. SP1 work |
| Q16 | One PD F.8 amendment for the missing areas | The area part of SP4 U5, SP5 U3. O12 | (a) One amendment adds: the write-scan pass, the daily report and report snapshots, the restore drill record, the two audits, and a migration area (previews, fidelity reports, the phase 2 review, the final import, the switch state, the archive). SP4 builds the views. (b) As (a) without the migration area: migration reports are CLI files | (a): both designs recommend their part. "Switch failed" and the phase 2 review need one place in both languages (D-19). SP1 work |
| Q17 | Life of a preview project. A preview is still a project (D-121 R1, D-127, D-182), and SP5 U12 (a) exempts it from snapshots and replaces it with no purge | SP5 U12. O16, C20 | (a) An explicit preview exception: reads only, no claims, writes, approvals, snapshot push or off-home copy. It is a purge holder while it exists, and a named purge reaches it. Replacement deletes it with a journal entry. It is isolated from other projects, and a restore checks it against the purge records. (b) A normal project with normal backup and purge rules. The operator removes it by purge | (a) (changed: adds the holder rule and the journal entry): a preview stays cheap, and expiry no longer stands in for a purge |
| Q18 | The archive tag and the archive zip. A reserved tag prefix needs an SP1 mirror rule, or D-209 reads the tag as unapproved. A zip in the project enters backups and can hold text that the importer masked | SP5 U15, SP5 X6, register FL-64. O13 (second half), C20 | (a) The importer tags locally under a reserved prefix, and the operator pushes it. SP1's mirror classifies that prefix as "archive, not a release". The zip becomes a project attachment. The write scan runs on it and it is a purge holder. (b) The same tag and mirror rule. The zip is committed at the tagged commit. (c) The same tag and mirror rule. The zip stays out of the server, and the report records its digest. In (b) and (c) the copy still holds project text, so it needs a named holder | (a) (changed: adds the mirror rule, the scan and the holder rule). SP1 work |
| Q19 | The carrier of host model spend into reports (D-53). PD F.4 `post_tool` carries active hours only. The label "Tamheed Agile Factory only" is for a host whose spend cannot be read, not for a missing carrier | SP3 U26 (Builder's), SP4 R6, SP2 X3, register F29, FL-59. C13 | (a) PD F.4 gains one host-spend observation with a version, sent when the host exposes its spend. SP3 reads it, SP1 records it with the cost record, SP4 shows it. The label applies only when the host exposes none. The contract covers duplicates, missing values and the anchor of each amount. (b) No carrier in v1. Every cost view carries the label. Codex: this drops readable host spend, against D-53 | (a) (new). SP1 work |
| Q20 | The D-237 cost tools and the Risk Retired proposal in `process-definition.yaml`: the right, then its form | SP2 U1, SP2 U2, open item 3. Codex duplicate table | (a) Role "any sub-agent" for the two cost tools only: the worker calls under the principal of the agent that makes the paid call. The Risk Retired proposal stays with the Architect (D-231, D-237 U10). Three `engine_tools` rows with no `e4` key. SP1 names the tools. (b) A new service actor for the budget guard, with a PD G.2 identity. (c) SV | (a): the SP2 recommendation for both rows. Cost stays per agent (D-43) |
| Q21 | Split of the unattended loop (CA-24) | SP2 U20, SP3 U12. Both duplicate tables | (a) SP3 ships a loop driver that starts one host session per item. SP1 picks and claims atomically. SP2 gives the brakes and the parking notice. (b) The SP2 main agent drives the loop through A2A | (a): both designs recommend it |
| Q22 | Owner of the `connect` and `connect --reauth` code (client half of FL-41) | SP3 U1, SP6 U1, register F11. Both duplicate tables | (a) SP3 builds both as one module. SP6 ships it inside the CLI. (b) SP6 builds the commands | (a): both designs recommend it |
| Q23 | The published release bundle and its parts | SP6 U19, SP3 U24 (Builder's), SP4 U28 (Builder's), SP6 U32 (Builder's). C19, both duplicate tables | (a) One signed bundle in English and Arabic. SP3 owns the versioned host-floor table. SP4 owns the guides. SP6 owns the one manifest and the packaging. (b) Separate files per item | (a): the SP6 recommendation, with one owner per part |
| Q24 | Names of the Claude Code plugin, the marketplace and the MCP server. Not `tamheed` (D-239). A tool name `mcp__plugin_<plugin>_<server>__<tool>` has a 64-character limit, so the full id is too long | Open item 2 | (a) Plugin `taf`, MCP server `taf`, marketplace `tamheed-agile-factory`. (b) Plugin `agile-factory`, MCP server `af`. (c) The operator names them | (a) (new): it matches the `TAF_` prefix and the TAF Origin code, and leaves the most room for tool names |
| Q25 | Coexistence with tamheed in one repo. tamheed finds its CLAUDE.md note by the exact text "## Tamheed progress tracking" and edits only its own note spans (`tamheed-store-facts.md`) | Open item 6 | (a) SP3 and SP5 never write that heading text or those span markers. Only the switch step of Q10 removes the span. One test asserts it. (b) No rule | (a) (new): two tools then never edit the same span |
| Q26 | Owner of the PD G.4 phone delivery test: delivery, opening the inbox, recovery of a missed notice | SP4 R10. C22 | (a) SP2 owns one end-to-end test that holds SP4's inbox assertion. The home-loss notice of Q2 has its own test. (b) SP4 owns it | (a) (new): delivery is SP2 (PD C.2.7), and the test must exist before M4 |
| Q27 | The purge view. SP4 section 5 promises a state per holder. D-237 U23 gives the operator one purge state | SP4 U30, SP4 section 5. C21 | (a) One purge state, plus the names of the holders that have not confirmed. (b) One state only | (a) (new): the operator can then see which machine to switch on |
| Q28 | Technology of the M1 minimal approval page. D-33 sets TypeScript for the web control plane. SP4 replaces the page at M4 (PD H.1) | SP1 U34 (Builder's). O43 | (a) TypeScript, as D-33 says. (b) A page rendered by the Python server with no front-end build, as a stated exception to D-33 until M4 | (a) (new): no exception to a ruled decision. (b) is less work at M1 and is thrown away at M4 |
| Q29 | The SP1 pause check that B2 needs: SP1 refuses the calls of a paused agent | SP2 U6, SP2 X5, SP2 X8. O3, O30 | (a) Accept it as SP1 work. (b) The worker alone enforces a pause, which reopens B2 | (a): "a misbehaving worker cannot skip a check outside it" (SP2 U6). SP1 work |
| Q30 | Holder of the operator forge token. D-237 U6 gives SP5 filing and polling "with that token". PD G.2 names the holder as "The server, per machine". O4 reads D-237 U6 as "SP5 alone holds it" | SP1 section 6.1, SP5 X5. O4 | (a) Only the SP5 filing component reads the token. SP1 mirror code never reads it. PD G.2 says so. (b) The server process holds it, and any server component may read it. Codex: this reopens D-237 U6 | (a) (new): the reason of D-237 U6 is that "the issues token stays away from mirror code" |

## Part D. Rows kept as the design wrote them (rule each)

Options and recommendations are in the section 8.1 table of each design. A note states what a review changes.

| Design | Rows with no review change |
|---|---|
| SP2 | U7, U8, U9, U15, U21, U22 |
| SP3 | U8, U9, U14 |
| SP4 | U1, U3, U8, U9, U13, U14, U16, U17 |
| SP5 | U2, U4, U5, U6, U7, U8, U9, U10, U17, U18, U22, U23, U24, U25, U35 |
| SP6 | U4, U8, U11, U13 |

| Row | Note from the reviews |
|---|---|
| SP2 U3 | Stays, inside the inventory of Q7. The contract must bind each call to its project and task (C6) |
| SP2 U10 | Stays. The effect identity of Q4 holds until the operator reconciles (C4) |
| SP2 U12 | Stays. It selects the text for the Screener. It gives no automatic clearance to selected text (C10). Linked to SP4 U11 |
| SP2 U14 | Stays. Option (a) is SP1 work: SP1 ships the scan as a shared module (O3) |
| SP2 U16 | Narrowed. The agent-to-level table and the Verifier floor are settled (PD E.5.1). Only the model per level is open (O42) |
| SP2 U17 | Stays, inside the inventory of Q7. It does not cover the home-loss notice of Q2 (C2) |
| SP2 U19 | Stays. Option (a) drops every session of the project, which is more than the named content. The ruling must say so (C3) |
| SP3 U4 | Stays. The ruling must cover two sessions that share one connector (C12) |
| SP3 U6 | Stays. The acknowledgment must be safe to repeat after a lost answer (C12). The claim-id handoff of SP3 U21 joins this contract (Part F) |
| SP3 U7 | Flagged. Option (b) is the contract as written (PD C.7 step 8, F.4). Option (a) needs a PD amendment (O38). The design recommends (a) |
| SP3 U10 | Stays. Agent hours (D-71) stay apart from operator time (C13) |
| SP3 U13 | Stays. A passed pre-check does not prove a promotion. The mirror stays the record (C12) . Test: the remote main moves after the pre-check, and the promotion fails against the old expected head |
| SP4 U4 | Stays. Option (a) is SP1 work and settles the owner of FL-58 (O2, O3) |
| SP4 U6 | Stays. It settles the owner of FL-60. The ruling covers duplicate marks and missing values (C13) |
| SP4 U7 | Narrowed. SP4 owns the exporter (PD F.1, register FL-23). Open: the worker sends its spans to that one exporter (a), or the worker exports too under the same allowlist (c) (C16, O23) |
| SP4 U10 | Flagged. PD F.8 shows AP-OPTOUT "in the brief". Option (b) then needs an amendment of F.8 and D-200 that moves it to the inbox (O17). The design recommends (b) |
| SP4 U11 | Stays. Operator inspection is a different audience from briefs, prompts and consumers (Codex duplicate table) |
| SP4 U12 | Stays. Option (a) is SP1 work: the D-204 definition holds every code (O3) |
| SP4 U18 | Narrowed. PD H.1 settles that SP4 replaces the minimal page at M4. Option (b), a fallback page, stays as a choice that needs a PD amendment (O40) |
| SP4 U19 | Flagged. PD F.6 says a restarted consumer "reads from its last journal position". Option (b) follows it. Option (a) needs a statement that a browser view reads state again and is not such a consumer (O24). The design recommends (a) . OpenCode: register FL-17 calls the browser a consumer, so option (a) needs an amendment of PD F.6, not a sentence in the design |
| SP5 U1 | Stays for the place of the importer and the caller identity. Its token handoff is Q8. Its span removal is Q10. The SP6 dependency on the importer follows this ruling (O35) . After the ruling, SP6 gains the packaging contract for the importer: SP6 section 2.1 still says "Importer code for the server image" |
| SP5 U11 | Narrowed. Option (b) conflicts with the import API (PD F.9, D-237 U8). Option (a) stays, and the ruling covers how the previous project is retired (O27) |
| SP5 U14 | Flagged. The refusal and the operator's pass at the final import are settled (PM §9.2). Only the masking in a preview is open (O29) |
| SP5 U16 | Stays. D-146 allows two paths: the operator accepts the commit as a chore, or an item claims it. The reviewers differ on whether D-146 closes the row (O28) |
| SP5 U19 | Stays. Author-only verification stays as PD F.9 states it (C15) |
| SP5 U21 | Stays. Either option needs a PM §3.23 or PD F.9 amendment (O19) . The private security handoff stays out of public filing (C15) |
| SP5 U34 | Stays, ruled with Q10. D-237 U9 puts the switch mark after `connect`. It does not order each file edit against `connect` (O26) |
| SP6 U2 | Stays. It settles the author of the runner client (register F33, FL-15) (C9, O2) |
| SP6 U3 | Narrowed. PD G.6.1 needs working recovery commands at M1. The rest of the M1 slice list is open (O25) |
| SP6 U5 | Stays. It settles the owner of FL-39 (register F10) (C14, O2) |
| SP6 U6 | Stays, inside the inventory of Q7 |
| SP6 U7 | Narrowed. Option (b), a registry on the home server only, cannot serve a restore after the home server is lost (PD G.6.1). It stays only with a copy on the second machine (O34). Option (a) puts images in a private registry outside the fleet |
| SP6 U9 | Narrowed. One release semver is settled (PD F.11). The CLI and runner packaging stay open (C17) |
| SP6 U10 | Stays. It settles FL-61 and FL-62: SP1 owns the server operation and its durable status, SP6 the command. The tests retry on one operation id and refuse a bad staging copy (C14) |
| SP6 U12 | Stays. A rehearsal copy is a holder in the list of Q3, or the operator rules an exemption (O14, C20) . Each kept copy needs a scan, isolation and a purge check at restore |
| SP6 U14 | Stays. Pipeline-only evidence carries its own mark and never passes a trusted-run gate (C9) . Option (b), a runner VM, is the only path to a trusted combined end-to-end run of the product itself (O7) |
| SP6 U15 | Stays, inside the inventory of Q7. It settles FL-63 (register F32) |

## Part E. PD and PM text amendments that follow from settled rules (approve as one set)

Each row changes wording only. The rule is already settled by the source in the last column.

| Id | Place | Change | Settled by | Findings |
|---|---|---|---|---|
| E1 | PD C.2.7 | SP2 orchestrates approvals. SP1 holds the request records, the capture intake, the hashes, the batch re-checks and the Stale, Void, Late and Revoked records | PD F.1, PD H.1, overview K3 | O9, SP2 X4 |
| E2 | PD F.6 and the F.1 diagram | `feedback.signal` goes from SP5 to the SP1 catalog. What SP1 emits after the move follows the ruling on Q14 | D-237 U6, register FL-56 | O18, register F13 |
| E3 | PD F.6 | The consumers of the approval events read "SP4 inbox" and no longer "SP4 inbox and push" | PD C.2.7, register FL-31 | Register F35 |
| E4 | PD C.2.4 | The line on filing feedback issues and reading maintainer signals moves from the SP1 forge adapter to SP5 | D-237 U6 | SP5 X5 |
| E5 | PD F.7 heading | SP5 also produces an F.7 snapshot for the import | D-237 U8 | SP5 X3 |
| E6 | PD I.6 | The matrix ends at D-239 | D-237 to D-239 | Open item 5 |
| E7 | SP2, SP3, SP5 section 4 | Each design names the register finding that this batch settles, after the ruling | This batch | O2 |

## Part F. Bin changes (held back: not asked as one set)

**Held back.** This set is not put to the operator as one approval. An approval would open 16 new Operator's rows, and 13 of them have only a one-line topic: no options and no recommendation. Before any of them is asked, each gets written options and a recommendation, and both reviewers check them. The operator then rules each move on its own. That is a second ruling round.

A Builder's item stays with the builder for its mechanism. The contract that another sub-project or the operator sees moves to an owner or to a row of this batch.

| Row | Contract that crosses a boundary | Goes to | Findings |
|---|---|---|---|
| SP2 U25, stall thresholds | The stall deadline of the worker | Q13 | C18 |
| SP3 U21, claim id after `claim_take` | How the connector learns the claim id | The contract of SP3 U6 | C12, C18 |
| SP3 U23, the OpenCode protected-file list | The list is the D-70 and D-132 security boundary. The drift timer stays Builder's | New Operator's row in SP3, with options from the SP3 design | O32 |
| SP3 U24, format of the floor table | The published floor table | Q23 | Codex duplicate table |
| SP3 U26, reading host spend | The spend observation | Q19 | C13, C18 |
| SP3 U28, "connector start" | The D-74 contract-check cadence: each host session start, or each connector process start | New Operator's row in SP3 | O33 |
| SP4 U22, the inbox address | The stable address that a notice opens. SP4 owns its form. SP2 uses it (FL-31) | SP4 contract in FL-31. No ruling | C19 |
| SP4 U27, attachment origin and token handoff | The token handoff. The isolated attachment origin: SP1 serves it, SP4 uses it | Q8 for the handoff. New Operator's row in SP4 for the origin | C19, O31 |
| SP4 U28 and SP6 U32, guide format | The published guide format | Q23 | C19 |
| SP1 U25, place of recovery records | Recovery records survive and restore together | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP3 U16, local journal | Durable ordered replay, epoch fencing and purge of the journal | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP5 U30, poll position | Polling resumes with no skipped and no repeated transition | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP1 U29, event bus | A durable replay position per consumer | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP1 U31, job order | Scheduling across projects, with no starved project | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP2 U26, reservation estimate | The reserved amount that budget admission uses | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP2 U31, repeated loops | The trigger that pauses an agent for repeated loops | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP5 U27, schema refusal and census | The refusal on a schema that is not the pinned one, and the census of branches and worktrees | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP5 U29, import records | Baseline and comparison records: durable, isolated, reached by a purge | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP4 U23, telemetry names | The published telemetry names and the allowlist | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP6 U21, Compose layout | Volume persistence, network isolation and health signals | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP6 U22, listener binding | The test that the listener answers on localhost and the tailnet only | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP6 U23, pipeline stages | What each release stage needs first, and which evidence counts | New Operator's row in its design, after this set is approved. Contract named by Codex in the fidelity check | C18 |
| SP2 U27, SP3 U22, SP4 U21 | None. Codex: these stay Builder's. SP3 U22 cites D-237 U11 for the five-minute heartbeat of an Active claim | Builder's | C17, C18, C19 |

## Part G. Coverage ledger

### Findings

| Finding | Disposition |
|---|---|
| C1 | Q1 |
| C2 | Q2 |
| C3 | Q3. Notes on SP2 U19 and SP6 U12 |
| C4 | Q4. Note on SP2 U10 |
| C5 | Q5 |
| C6 | Q7. Note on SP2 U3 |
| C7 | Q9 |
| C8 | Q10 |
| C9 | Q11. Notes on SP6 U2, U14, U15 |
| C10 | B3 with its test. Note on SP2 U12 |
| C11 | Q13 |
| C12 | Notes on SP3 U4, U6, U13. Part F (SP3 U21) |
| C13 | Q15, Q19. Notes on SP3 U10, SP4 U6 |
| C14 | Notes on SP6 U5, U10 |
| C15 | Q14. Note on SP5 U19 |
| C16 | B1, B7. Notes on SP4 U7, U18 |
| C17 | A1. Notes on SP6 U9. Part F (SP3 U22) |
| C18 | Part F |
| C19 | Part F, Q8, Q23 |
| C20 | Q3, Q17, Q18. Note on SP6 U12 |
| C21 | A7, Q27 |
| C22 | Q26 |
| C23 | A3 |
| O1 | A1 |
| O2 | Q13, Q19, Q22. Notes on SP4 U4, U6, SP6 U2, U5, U10, U15. E7 |
| O3 | The "SP1 work" marks of Part Q and Part D. Q29 |
| O4 | A2, Q30 |
| O5 | Q7 |
| O6 | Q1 |
| O7 | Q11 |
| O8 | A3 |
| O9 | E1 |
| O10 | Q13 |
| O11 | Q5 |
| O12 | Q16 |
| O13 | A4, Q18 |
| O14 | Q3. Note on SP6 U12 |
| O15 | Q12 |
| O16 | Q17 |
| O17 | Note on SP4 U10 |
| O18 | E2, Q14 |
| O19 | Note on SP5 U21 |
| O20 | Q9 |
| O21 | Q10 |
| O22 | B4 |
| O23 | Note on SP4 U7 |
| O24 | Note on SP4 U19 |
| O25 | Note on SP6 U3 |
| O26 | Note on SP5 U34 |
| O27 | Note on SP5 U11 |
| O28 | Note on SP5 U16 |
| O29 | Note on SP5 U14 |
| O30 | B2, Q29 |
| O31 | Part F (SP4 U27), Q8 |
| O32 | Part F (SP3 U23) |
| O33 | Part F (SP3 U28) |
| O34 | Note on SP6 U7 |
| O35 | Note on SP5 U1 |
| O36 | Q6 |
| O37 | B1 |
| O38 | Note on SP3 U7. Not closed: the design recommends the option that needs an amendment |
| O39 | B7 |
| O40 | Note on SP4 U18 |
| O41 | B5 |
| O42 | Note on SP2 U16 |
| O43 | Q28. Not closed: D-33 does not name the minimal page |
| O44 | A5 |

### Open Operator's rows (105)

| Design | Row | Disposition |
|---|---|---|
| SP1 | U36 | Q15 |
| SP2 | U1 | Q20 |
| SP2 | U2 | Q20 |
| SP2 | U3 | D note |
| SP2 | U4 | Q6 |
| SP2 | U5 | Q5 |
| SP2 | U6 | B2, Q29 |
| SP2 | U7 | D |
| SP2 | U8 | D |
| SP2 | U9 | D |
| SP2 | U10 | D note |
| SP2 | U11 | Q4 |
| SP2 | U12 | D note |
| SP2 | U13 | B3 |
| SP2 | U14 | D note |
| SP2 | U15 | D |
| SP2 | U16 | D note |
| SP2 | U17 | D note |
| SP2 | U18 | Q13 |
| SP2 | U19 | D note |
| SP2 | U20 | Q21 |
| SP2 | U21 | D |
| SP2 | U22 | D |
| SP2 | U33 | B1 |
| SP3 | U1 | Q22 |
| SP3 | U2 | Q8 |
| SP3 | U3 | B4 |
| SP3 | U4 | D note |
| SP3 | U5 | Q1 |
| SP3 | U6 | D note |
| SP3 | U7 | D note |
| SP3 | U8 | D |
| SP3 | U9 | D |
| SP3 | U10 | D note |
| SP3 | U11 | Q10 |
| SP3 | U12 | Q21 |
| SP3 | U13 | D note |
| SP3 | U14 | D |
| SP3 | U31 | B5 |
| SP4 | U1 | D |
| SP4 | U2 | Q5 |
| SP4 | U3 | D |
| SP4 | U4 | D note |
| SP4 | U5 | Q15 (audit part), Q16 (area part) |
| SP4 | U6 | D note |
| SP4 | U7 | D note |
| SP4 | U8 | D |
| SP4 | U9 | D |
| SP4 | U10 | D note |
| SP4 | U11 | D note |
| SP4 | U12 | D note |
| SP4 | U13 | D |
| SP4 | U14 | D |
| SP4 | U15 | B7 |
| SP4 | U16 | D |
| SP4 | U17 | D |
| SP4 | U18 | D note |
| SP4 | U19 | D note |
| SP4 | U30 | Q27 (row added by fix A7) |
| SP5 | U1 | D note (place and caller), Q8 (token), Q10 (span) |
| SP5 | U2 | D |
| SP5 | U3 | Q16 |
| SP5 | U4 | D |
| SP5 | U5 | D |
| SP5 | U6 | D |
| SP5 | U7 | D |
| SP5 | U8 | D |
| SP5 | U9 | D |
| SP5 | U10 | D |
| SP5 | U11 | D note |
| SP5 | U12 | Q17 |
| SP5 | U13 | Q9 |
| SP5 | U14 | D note |
| SP5 | U15 | Q18 |
| SP5 | U16 | D note |
| SP5 | U17 | D |
| SP5 | U18 | D |
| SP5 | U19 | D note |
| SP5 | U20 | Q14 |
| SP5 | U21 | D note |
| SP5 | U22 | D |
| SP5 | U23 | D |
| SP5 | U24 | D |
| SP5 | U25 | D |
| SP5 | U34 | D note |
| SP5 | U35 | D |
| SP6 | U1 | Q22 |
| SP6 | U2 | D note |
| SP6 | U3 | D note |
| SP6 | U4 | D |
| SP6 | U5 | D note |
| SP6 | U6 | D note |
| SP6 | U7 | D note |
| SP6 | U8 | D |
| SP6 | U9 | D note |
| SP6 | U10 | D note |
| SP6 | U11 | D |
| SP6 | U12 | D note |
| SP6 | U13 | D |
| SP6 | U14 | D note |
| SP6 | U15 | D note |
| SP6 | U16 | Q11 |
| SP6 | U17 | Q12 |
| SP6 | U18 | Q13 |
| SP6 | U19 | Q23 |

### Count for the ruling

| Group | Rows to rule |
|---|---|
| Part Q, cross-design rows | 30 |
| Part D, kept rows | 73 |
| Part E, one set | 1 |
| Part F, one set, plus 16 new rows after it | 1 |
| Part B, the operator confirms each | 8 |

### Register flow owners that this batch settles

| Flow | Settled by |
|---|---|
| FL-15, runner client author | SP6 U2 |
| FL-36, notice channel | Q2 |
| FL-39, weekly readiness check | SP6 U5 |
| FL-41, client half | Q22 |
| FL-49, purge messages | Q3 |
| FL-57, worker supervision | Q13 |
| FL-58, activity carrier | SP4 U4 |
| FL-59, host spend | Q19 |
| FL-60, control-plane active time | SP4 U6 |
| FL-61, FL-62, backup and upgrade | SP6 U10 |
| FL-63, pipeline results | SP6 U15 |
| FL-48, peer token issue path | Q7 |

## Rulings (operator, 2026-12-04, not yet applied to any spec)

| Row | Ruling |
|---|---|
| Q2 | (a) A second ntfy instance on the second fleet machine, with a publisher token and a reader token in the Q7 inventory |
| Q3 | (a) One full holder list |
| Q13 | (c) A watchdog process in the worker container. Default stall deadline: 2 minutes with no heartbeat, set again after the pilot |
| Q24 | (a) Plugin `taf`, MCP server `taf`, marketplace `tamheed-agile-factory` |
| Q1 | (a) The answer to the first authenticated call carries the epoch. This amends D-237 U3 |
| Q4 | (a) The task fails with "paid call lost". A new task is new work |
| Q7 | (a) SP1 issues, verifies and revokes every identity, from one inventory |
| Q9 | (a) The load is refused whole before any write |
| Q11 | (a) A probe for a daemonless builder first. The operator-attested build is the fallback |
| Q12 | (a) The CLI reads the running digest as SP1's probe. This amends D-237 U20 for the product's own release |
| Q14 | (b) SP5 sends the observed signal. SP1 validates it and makes the move. After the move SP1 emits its normal item move event. `feedback.signal` names only the SP5 to SP1 observation |
| Q17 | (a) The preview exception, with purge reach |
| Q18 | (a) The zip is a project attachment. The mirror reads the archive prefix as "archive, not a release" |
| Q19 | (a) PD F.4 gains a host-spend observation |
| Q25 | (a) The coexistence rule and its test |
| Q30 | (a) Only the SP5 filing component reads the operator forge token |
| Q26 | (a) SP2 owns the one end-to-end phone delivery test |
| Q27 | (a) One purge state, plus the names of the holders that have not confirmed |
| Q28 | (a) TypeScript for the M1 page, as D-33 |
| Q10 | (b) A `connect` switch mode makes every edit as one AP-PROC change. PD D.3.5 P-16 is amended |
| Q5 | (a) Messages, tool call names and result codes in the project store, for the life of the project |
| Q6 | (a) SP1 stores SP2 state through engine tools and catalog settings |
| Q8 | (a) The one-time code enrolment for every client |
| Q15 | (a) SP1 computes the cohort and the audit lists. SP4 shows them |
| Q16 | (a) One PD F.8 amendment with every area, including migration |
| Q20 | (a) Role "any sub-agent" for the two cost tools. The Architect keeps the Risk Retired proposal |
| Q21 | (a) SP3 loop driver, SP1 picker, SP2 brakes and parking |
| Q22 | (a) SP3 builds `connect` and `connect --reauth`. SP6 ships them in the CLI |
| Q23 | (a) One signed bundle, one owner per part |
| Q29 | (a) SP1 refuses the calls of a paused agent |
| B1 | Confirmed: SP2 U33 closes on (a) |
| B2 | Confirmed: SP2 U6 closes on (a), server side |
| B3 | Confirmed: SP2 U13 closes on (a), with its test |
| B4 | Confirmed: SP3 U3 closes on (a), the OS credential store |
| B5 | Confirmed: SP3 U31 closes on (a), each machine's token is its own actor |
| B7 | Confirmed: SP4 U15 closes on the FL-31 split |
| B12 | Confirmed: one step-5 plan instruction |
| B13 | Confirmed: one probe per spike in the step-4 plan |
| E1 to E6 | Approved as a set |
| SP3 U7 | (a) The server checks the question before the dialog. PD C.7 and F.4 are amended |
| SP4 U10 | (b) No web brief. AP-OPTOUT moves to the inbox. PD F.8 and D-200 are amended |
| SP4 U19 | (a) The UI reads its views again on reconnect. PD F.6 is amended for browser views |
| SP2 U7, U8, U9, U15, U21, U22 | The design's recommendation on each: (a) on all six |
| SP3 U8, U9, U14 | The design's recommendation on each: (a) on all three |
| SP4 U1, U3, U8, U9, U13, U14, U16, U17 | The design's recommendation on each: U1 (b), the others (a) |
| SP6 U4, U8, U11, U13 | The design's recommendation on each: (a) on all four |
| SP5 U2, U17, U18, U22 | The design's recommendation on each: (a) on all four |
| SP5 U4, U5, U6 | The design's recommendation on each: (a) on all three |
| SP5 U7, U8, U9, U10, U35 | The design's recommendation on each: (a) on all five |
| SP5 U23, U24, U25 | The design's recommendation on each: (a) on all three |
| SP2 U3 | (a) One worker credential. Each call names the agent principal and the task |
| SP2 U10 | (a) The operator enters the billed amount |
| SP2 U12 | (c) Regex-flagged text, plus all imported and inbound feedback text |
| SP2 U14 | (a) The SP1 scan module runs in the worker |
| SP2 U16 | (a) Claude models at all three levels until the operator adds a local provider |
| SP2 U17 | (a) ntfy publisher and reader tokens |
| SP2 U19 | (a) A purge drops every session of the project. The operator accepts that this removes more than the named content |
| SP3 U4 | (b) Session id and version as MCP headers, proved by a new M0 probe. Fallback if the probe fails on a host: (c) claim tools take a session id that the brief supplies, and the server refuses an id that matches no open session of that token |
| SP3 U6 | (a) A named F.4 acknowledgment message, safe to repeat. It also gives the connector the claim id |
| SP3 U10 | (a) The sum of gaps between hook events, each capped at 5 minutes |
| SP3 U13 | (a) The release-finish hook checks the remote main. The mirror stays the record |
| SP4 U4 | (a) One PD amendment: an agent state event and new Runs and agents fields |
| SP4 U6 | (a) The UI sends activity marks. SP1 journals active intervals |
| SP4 U7 | (a) One SP4 exporter module in the server process. The worker sends its spans to it |
| SP4 U11 | (a) Plain text with a "not screened" mark in operator views |
| SP4 U12 | (a) The D-204 definition holds every code. A code with no Arabic text fails the build |
| SP4 U18 | (a) Retire the minimal page at M4, after the parity test |
| SP5 U1 | (a) An import command of the CLI on the consumer machine. Token by Q8, switch edits by Q10 |
| SP5 U11 | (a) A new project. The previous project is retired, kept and not purged, after the operator confirms |
| SP5 U14 | (a) A preview masks and lists a hit. The final import refuses an unpassed hit |
| SP5 U16 | (a) The operator accepts the switch commit as a chore, through the D-146 path |
| SP5 U19 | (a) The operator sets the maintainer list in server settings |
| SP5 U21 | (a) Feedback Kind Security and an Advisory Id field. PM §3.23 is amended |
| SP5 U34 | (a) Final import, repo link and `connect`, switch, archive |
| SP6 U2 | (a) SP1 writes one runner client. SP6 packages it |
| SP6 U3 | (a) The M1 delivery slice |
| SP6 U5 | (a) SP1 owns the weekly readiness check. SP6 packages it |
| SP6 U6 | (b) Only the credentials that the G.6.1 runbook needs |
| SP6 U7 | (a) Private external channels: GHCR, tap repo, Chocolatey feed, npm scope, marketplace repo |
| SP6 U9 | (a) One CLI on all three operating systems. The runner is a CLI role |
| SP6 U10 | (a) The CLI gets and swaps. The server takes AP-OPS and copies. SP1 owns the operation and its status |
| SP6 U12 | (a) Real-store copies only in the home-server pipeline. The copy is a holder in the Q3 list |
| SP6 U14 | First ruled (a), then ruled again on 2026-12-05 as (b): the Docker-dependent stages and the combined end-to-end run execute on a runner VM as trusted runs. Reason: rel-combined-e2e needs a combined trusted run on every release and is never waived (D-173, D-176), so (a) left the product's own release with no path to Go |
| SP6 U15 | (a) A CI token that writes test results only |

Not ruled: Part F (held back for a second round, after its options are written and checked).

## Follow-up rulings from the merit pass (operator, 2026-12-05, not yet applied)

The merit pass is in `merit-pass.md`. Each row below adds one point to a ruled row. The recommendations were written by the consolidating agent from the reviewers' points.

| Row | Adds to | Ruling |
|---|---|---|
| R2 | Q3 | The operator may mark a holder "lost or destroyed" with a reason, on the web with a fresh sign-in. The server revokes that holder's token. The purge then completes and records the attested holders |
| R3 | Q4 | After a lost paid call, the same work is not dispatched again until the lost call is reconciled or the operator approves the repeat |
| R4 | Q7, Q2 | The second ntfy checks its own publisher and reader tokens locally. They are created at the second-machine install and listed in the inventory |
| R7 | Q30 | The SP5 filing and polling component runs as its own process, with exclusive access to the operator forge token |
| R1 | Q1 | The client receives the current epoch with its token at enrolment (Q8). Stated residual risk: an old server that is not powered off can serve a client that never met the new server |
| R5 | Q13 | The stall deadline is an installation setting, default 2 minutes. The watchdog is the main process of the worker container |
| R6 | Q14 | The SP5 component has its own identity in the inventory, for the observation call only. Each observation names the filed issue and the forge event. SP1 drops duplicates and refuses an older transition |
| R8 | Q18 | Only a tag whose repo, name and target commit match a recorded archive is exempt from the unapproved-tag rule |
| R9 | Q18 | A scan hit in the archive zip follows the final-import rule: the archive step waits until the hit is fixed in tamheed or the operator passes it |
| R10 | Q12 | The CLI sends the receipt with a local-tool token, one receipt per deployment attempt id. It lists the running digest of every required service. The release reads "observed" only when all match the manifest |
| R11 | Q9 | An import reserves its whole id allocation in one atomic step against a durable import id, and a retry uses it again |
| R15 | Q20 | SP1 accepts a cost settle call only from the principal and task that made the reservation |
| R12 | Q17 | The old preview stays until its replacement and that replacement's fidelity report are both ready |
| R13 | Q19 | Host spend that fits no single item shows as "unattributed host spend" of the project |
| R14 | Q25 | SP1 marks the switch passed only when the connector's report shows the tamheed plugin disabled in that repo. A test opens a new legacy session after the switch and checks that the note does not come back |
| R16 | SP6 U14 | The runner VM is a new runner role: each such job runs in a disposable Linux VM with its own private Docker daemon. The job never gets the server's or the sandbox's daemon. This amends D-177 for this one role. A new spike in the step-4 plan proves it and decides where the VM runs (the home server first, else a fleet runner machine), and reports to the operator |
| R17 | SP6 U14 | Fallback if that spike fails: for the product's own repo only, the combined trusted run is the set of layers that run in the sandbox with no Docker. Docker stages stay marked pipeline evidence, and the release notes say so. D-173 and D-176 stay as they are |

Merit points with no new ruling: Q11 (OpenCode): with R16, a failed builder probe leaves an operator-attested build and a trusted combined run on the runner VM, which D-192 M23 allows. Q7 (Codex) and Q14 (OpenCode) are covered by R4 and R6.

## Gap rulings after the apply (operator, 2026-12-05)

The writers that applied D-240 and D-241 reported gaps. The operator ruled these three. The rows are not in the decision log yet.

| Row | Adds to | Ruling |
|---|---|---|
| R18 | Q5, SP2 U5 | An LLM-call row also holds the prompt text and the completion text. This is option (b) of SP2 U5, not the design's recommendation |
| R19 | Q14, SP5 U20 | The SP5 filing component reports "filed", with the issue number and the request id, through its one authenticated call. SP1 checks it and makes the move to Filed. A repeat with the same request id changes nothing |
| R20 | Q12, SP6 U17 | The release channels are the environments of the product's own project. Production is the home server that runs the release |
