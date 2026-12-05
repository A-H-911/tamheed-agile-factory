# Scenario sweep: everyday work item operations

Status: SWEEP RESULT for operator review. One generator of the scenario sweep (`02-scenario-sweep-plan.md`).
Scope: the everyday work item operations that Azure DevOps offers, plus the field input in 02 from the tamheed agent.
Input: `01-process-model.md` and `decisions-log.md`. This file changes neither. Azure DevOps is a model only [D-21].

## 1. Method and legend

1. The operation list comes from the Azure DevOps docs (§8). Every page was read through a targeted extraction query, not as full text.
2. Each operation is checked against 01 and the log, in Sprint mode and in Flow mode [D-73].
3. "Handled" needs four parts: who triggers, who approves, who executes, and the effect on an active claim and its branch.

Classes:
- H-D: a log row decides it. The Basis column quotes the 01 sentence and names the D-row.
- H-C: only a [call] in 01 decides it. If the needed part of a mixed-tag sentence rests on the call, the class is H-C.
- P: 01 names some of the four parts, not all. N: 01 names none, or the operation is absent.
- A refusal that 01 states counts as handled. It takes the class of the refusing sentence.
- The catch-all of §4 ("A move that a table does not list is a forced move.") covers state moves only. An unlisted state move is P. The catch-all does not cover parent, link, rank, Area Path or tag changes.

Keys:
- WO-nn = an operation of this sweep. ADOn = a source in §8. S1, S2 and S3 are always seal levels [D-72].
- Actors as in 01 §2.2: CA, MA, AN, PL, CU, SR, VE, OP, CI, SM, SV.
- Effects: C = claim, Br = branch, Sp = sprint membership and baseline, Rel = release scope, V = verdicts and test results, L = links, X = git export. A key not named means no effect.
- X is the same for every write unless a row names it: rows change, no row ever disappears (FR-1).
- Tags in §4: FR-n = family rule (§2). BC = builder call, which the operator may override (the log's own convention, as in D-87 and D-114). Q-WOn = operator question (§6). A resolution that names an actor's right or extends an approval always carries BC or a Q-WOn tag.
- Rank = likelihood x damage, each H, M or L. Ties go to the higher damage first.
- "Adds" uses: state, field, table, tool, screen, nothing.

## 2. Proposed family rules

Each rule names the decisions or 01 places it generalizes. None adds to the D-83 approval set or gives an actor a new right.

| Id | Rule | Generalizes |
|---|---|---|
| FR-1 | Nothing is erased. Items end Closed or Removed. Links end with an end revision, actor and reason. Records are voided, never edited. No export row ever disappears. | §9 [C1], C29 compensating events, D-107 pinned evidence, D-38 |
| FR-2 | Corrections append. A wrong record, link or approval is countered by a new record that names it and gives a reason. A move already made is not undone automatically. The item is flagged and the Verifier re-checks it. | C14 latest counts, C29, §3.4 "a later Not-met verdict never reopens a Closed story" [C1] |
| FR-3 | Identity is fixed. Id, project and type never change. A type change is a conversion: the old item closes as Converted and a new item Derives From it. Kind freezes at approval. | §7.2 [C33] [C34], C39, D-114 Tier freeze, C23 |
| FR-4 | The claim follows claimability. When a claimed item stops being claimable, the D-119 steps run and the claim pauses. When it can never be worked again (Removed, Converted, closed as non-delivery), the claim Ends. The branch always stays. | D-119, D-102, C56 |
| FR-5 | No silent orphans. A container with live contents (parent, sprint, release, Area Path) is retired only with a named target for those contents. Otherwise the move is refused. Iterations and paths are referenced by id, so a rename changes a label only. | §4.1 and §4.2 Resolved needs every child Closed or Removed, C23, the Azure DevOps pattern [ADO6] [ADO7] |
| FR-6 | Bulk is many single writes. Each item runs its own rules, revision check and approval. The result has one marker per item, including "refused" with the reason. One approval may name a set of items. | D-31, C38 markers, D-120 close set |
| FR-7 | One writer. Only the server writes the store. Every reader and writer is an actor with its own token. Nothing opens the database file directly. The git export is the offline read copy. | D-25, D-15, D-26, D-48, D-38 |
| FR-8 | Process changes never rewrite item data. A removed field is retired with its values kept. A retired state refuses entry, and a migration plan moves the items in it. A disabled type refuses create. | D-39 reviewed migration, D-83 AP-PROC, §9 [C1] |
| FR-9 | Closed is frozen. Closed items, Closed sprints and Closed containers keep their structure. Corrections are compensating events. | C29 "A Closed sprint is read-only", D-89, §8 wbs-done and slices-closed |

Two more candidates are decisions, not family rules, because they add approval triggers or give rights: approved content (Q-WO1) and who restructures the backlog (Q-WO2). Local tool writes are Q-WO3.

## 3. Catalog

### 3.1 Create, edit, copy, bulk

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-01 | Create-only write versus update of an existing id (field input) | S yes, F yes | T: the actor a §4 create row names. A: none. E: SV | C, Sp: none. A create never overwrites. An update names the revision it read | H-C | §9 "Create and update are separate operations. Each write returns a marker: inserted, updated or unchanged." [C38]. "An id is never reused." [C23] |
| WO-02 | Edit ordinary fields of a live item. ADO: any field, with edit rights on the area node [ADO2] | S partly, F partly | T, E: not named, §4 lists state moves only. A: none | Gap: no field-edit rights per actor. Concurrency is set [D-31]. Estimates are set [D-116] | P | §4 "Every move names the revision it read" [D-31], §2.1 [D-116] |
| WO-03 | Edit the approved content of a requirement story | S: sealed member only. F: no guard | Sealed member: AP-SEAL under S1. Otherwise not named | Gap: approved content is not defined for stories. Criteria, ADRs, Lessons and Decisions are protected. "Change a member's scope" has no definition | P | §6.3 [D-72], §3.14 [D-61], §3.15 [D-114] |
| WO-04 | Comment or discuss on an item. ADO: Discussion, mentions [ADO13] | S no, F no | none | Gap: no Discussion field. Handoffs exist [D-42] | N | none |
| WO-05 | Add or remove tags. ADO: a permission to create tag names, 100 tags per item, no delete in the web UI [ADO11] | S partly, F partly | Field exists. Who: not named | Gap: who edits tags, tag rename, tag retire | P | §3.1 Tags (list) [C1] [D-82] |
| WO-06 | Work item templates: prefill, and bulk apply to existing items [ADO12] | S no, F no | none | Gap: absent | N | none |
| WO-07 | Copy or clone. ADO: new item, a Related link and a comment, no history, optional direct children [ADO4] | S partly, F partly | D-80 split only, by AN at intake | Gap: a general copy, and what a copy carries (state, approvals, verdicts, membership, claim) | P | §3.4 "Each copy keeps the source fields and Derives From the first." [D-80] |
| WO-08 | Bulk modify: fields, assignee, iteration, tags, type, project, parent, position, links, template [ADO3] | S no, F no | none | Gap: absent. Per-item revision checks exist [D-31] | N | none |

### 3.2 Structure, order and place

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-09 | Re-parent a User Story or Spike to another Feature [ADO9] | S no, F no | none | Gap: no actor, no rule for a Closed source or target, no word on Feature suites [C13] or Feature criteria. The field never measured it | N | none |
| WO-10 | Re-parent a Feature to another Epic. Split or merge Epics | S no, F no | none | Gap: as WO-09. Epic go/no-go reads the children at close. A Feature's approved Execution Plan has no approval code in §4 | N | none |
| WO-11 | Re-parent fix Tasks or a Bug when the cause changes | S partly, F partly | T: VE or OP confirm the cause. A: AP-CR for the new story. E: SV, journaled | Gap: C and Br. Fix Tasks run under the parent's claim and branch [C44] [C52]. Nothing says what happens to commits on the old branch | P | §7.2 "A change to requirement gap during the fix re-parents the open fix Tasks to the new story, journaled." [C33] |
| WO-12 | Re-parent a Task or Bug filed under the wrong parent | S no, F no | none | Gap: a following Bug changes sprint with its parent [D-90]. Its commits sit on the old parent's branch [C52] | N | none |
| WO-13 | Reorder the backlog or a group by Stack Rank [ADO21] | S partly, F partly | none | Gap: Stack Rank exists on Epic and Feature only. User Story, Bug, Production Bug and Spike have none, yet the seal baseline holds ranks [C29]. Nobody is named to rank. The Scrum Master never sets priority [D-117] | P | §3.2, §3.3, §6.3, §6.1 [D-75] |
| WO-14 | Change Area Path, which moves an item to another repo | S no, F no | none | Gap: the branch stays in the old repo. The hard block wants "its Area Path is the repo" [C43], worded for Sprint mode only. A Production Bug's release must be deployed in its repo [D-88]. Release repo rows follow Area Paths [C28] | N | none |
| WO-15 | Move to another project. ADO: children stay behind, State resets, a special permission [ADO1] | S no, F no | none | Gap: absent. Tenant isolation [F-02], one project per token [D-15], ids per project [C23] | N | none |

### 3.3 Type and kind

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-16 | Change work item type. ADO: State resets to the initial value, never for test types [ADO1] | S partly, F partly | Bug to story (requirement gap): VE or OP close the Bug as Converted, a CR Adds the story. Bug to Task or Issue (environment): VE or OP | Gap: no other path. No rule for a claimed or sealed item | P | §4.5 Closed (Converted) [D-64] [C34], §7.2 [C33], §10 [C39] |
| WO-17 | Change kind inside a merged type (Story Kind, Issue Kind, Spike Kind, Tier) | S partly, F partly | Tier only: frozen once approved | Gap: a Story Kind change after approval drops the criteria rule and the G-TRACE population | P | §3.15 "Tier freezes once the Decision is approved." [D-114] |

### 3.4 Links

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-18 | Add a link [ADO10] | S partly, F partly | T, E: not named. A: none | Gap: who adds a link. A new unmerged predecessor on a claimed item, because claimability is checked at claim [D-106] | P | §5 "A kind-aware endpoint is checked at write and swept by G-REL." [D-61] |
| WO-19 | Remove a wrong link, a wrong evidence link or a stale dependency (field input). ADO: Remove link [ADO10] | S no, F no | none | Gap: absent. Links feed rule T, G-TRACE, Found In [D-112], Spike close [D-95] and Risk states [D-93] | N | none |
| WO-20 | Change a link's type. ADO: Edit link [ADO10] | S no, F no | none | Gap: absent | N | none |

### 3.5 End, recover, delete

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-21 | Remove (state Removed) an unclaimed item [ADO2] | S: a sealed member needs a CR. F: PL alone | T, E: PL. A: AP-CR for a sealed member only | Gap: an approved story outside a sealed sprint, and every story in Flow mode, is removed with no approval. An Epic needs a CR for any approved descendant. Open children are not covered | P | §4.3 "A sealed member needs a Change Request that Removes it (Cut)" [C29]. §4.1 "An Approved descendant needs a Change Request that Removes it" [C1] |
| WO-22 | Remove a claimed item | S partly, F partly | as WO-21 | Gap: the claim, the open pull request and the branch. D-119 covers leaving the sprint, not Removed | P | §4.3 [C29], §6.3 [D-119] |
| WO-23 | Withdraw a wrongly filed item (wrong Bug, Production Bug, Risk, Issue) | S partly, F partly | Test Case and criterion: the author voids from Design. Issue: PL or OP withdraw. Bug: PL or VE close as Duplicate or Cannot reproduce | Gap: the agent that filed a wrong Bug cannot withdraw it. A Severity 1 Bug has already joined the sealed sprint [D-72] | P | §4.5, §4.8, §4.11, §4.14 [C1] |
| WO-24 | Restore a Removed item. ADO: Removed is an ordinary state | S partly, F partly | catch-all only: AP-FORCE | Gap: trigger, claim, membership | P | §4 "A move that a table does not list is a forced move." [D-83] |
| WO-25 | Reopen a Closed item | S partly, F partly | Story: OP with AP-FORCE. Other types: catch-all | Gap: the membership of the reopened item, the new claim | P | §4.3 Closed to Active [D-83] [C1] |
| WO-26 | Delete to a recycle bin. ADO: nonqueryable, restorable, links kept [ADO2] | refused in both | refused | none. The refusal message is not defined | H-C | §9 "Nothing is deleted. An item ends Closed and is superseded, never erased." [C1] |
| WO-27 | Restore from the recycle bin [ADO2] | not applicable | not applicable (WO-26) | none | H-C | §9 [C1] |
| WO-28 | Permanently destroy. ADO: unrecoverable, admin permission [ADO2] [ADO22] | refused in both | refused | none. Purging a pasted secret belongs to 02 category G | H-C | §9 [C1] |

### 3.6 Withdraw wrong records (field input)

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-29 | Withdraw an agent's wrong done-claim (Resolved) | S partly, F partly | only VE moves Resolved back to Active | Gap: the claimer cannot take back its own claim before the Verifier looks | P | §4.3 Resolved to Active: VE [C1] |
| WO-30 | Withdraw a wrong verdict or test result (wrong commit, wrong run) | S no, F no | none. Values are Met, Partial, Not-met, Pending, Pass and Fail. The latest counts | Gap: no void. A wrong Pass may already have closed a Task or a story | N | §3.12, §3.14 [C14] |
| WO-31 | Withdraw a wrong report snapshot (Scrum Master) | S partly, F partly | a snapshot needs AP-RPT | Gap: no correction path | P | §4 AP-RPT [D-83] [D-117] |
| WO-32 | Withdraw a wrong Feedback report | S yes, F yes | Proposed: OP rejects. Filed: OP closes as Withdrawn when the author closed the issue. AP-FILE came first, web only | C: none. The public text stays. D-68 accepts this by asking for web approval of the exact text | H-C | §4.23 [C18], §10 [D-68] |
| WO-33 | Revoke an approval that is not yet consumed | S partly, F partly | CR and Waiver: OP revokes. Lesson: AP-LES. Decision: Obsolete with AP-FORCE | Gap: no revoke for a requirement story, criteria, a seal, Risk Accepted or Go | P | §4.15, §4.18, §4.19, §4.20 [C1] [C21] |
| WO-34 | Revoke an approval that is already consumed | S no, F no | none | Gap: absent. A shipped Go belongs to 02 category B (rollback). A filed Feedback is public [D-68] | N | none |

### 3.7 Sprints, boards, capacity

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-35 | Move a sprint member to another sprint or back to the backlog, mid-sprint, under S1 [ADO8] | S yes, F n/a | T: SM proposes. A: OP, AP-SEAL. E: SV writes the membership event | C: pauses after push and handoff, hard block on. Br: stays. Sp: an event row, baseline unchanged. Tasks and criteria follow the parent | H-D | Trigger: §6.2 the Scrum Master "proposes each outcome with the Verifier. The main agent asks the operator." [D-117] [D-118]. Approval: §6.3 "The operator approves the whole set at the close gate, and a mid-sprint move under the seal level." [D-120]. Execution: "The server writes every event." [D-120]. Claim: "The claim becomes Paused, the hard block stops new edits on that branch, and the branch stays." [D-119] |
| WO-36 | The same move under S2 or S3 | S partly, F n/a | S2: "agent reason, journaled". S3: a CR | Gap: S2 names no agent, and consumer agents never move items [D-120] | P | §6.3 [D-72] [C29] |
| WO-37 | Plan items into a sprint before seal | S yes, F n/a | T: SM runs planning with PL. A: AP-SEAL at seal. E: SV writes the events | C: none. An item outside the Active sprint is not claimable [C43] | H-D | Trigger: §2.2 "The Scrum Master runs the events (standup report, planning with the Planner, ...)" [D-117]. Approval: §6.2 "Seal needs AP-SEAL, the Definition of Ready of each member, the capacity check" [D-83] [D-51]. Execution: "The server writes every event." [D-120] |
| WO-38 | Drag a card on a board or the taskboard [ADO15] | S yes, F yes | the same transition as the MCP call. A Task starts only under its parent's claim | as the transition | H-C | §4 "A board drag and an MCP call run the same server transition with the same rules." [C41] [C44] |
| WO-39 | Reassign (Assigned To) or hand a live claim to another agent | S partly, F partly | takeover only after the lease expires | Gap: how Assigned To relates to the claim. No way to release a live claim | P | §6.4 [D-102] [C50] |
| WO-40 | Edit capacity and days off [ADO14] | S partly, F n/a | none | Gap: who edits, days off, an edit after seal (the seal checked capacity) | P | §2.1 [D-51], §6.2 |
| WO-41 | Change sprint dates after seal | S partly, F n/a | A: AP-SEAL. T: not named | Gap: the trigger | P | §4 AP-SEAL "a sprint date change after seal" [D-109] |

### 3.8 Iterations and Area Paths

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-42 | Rename a sprint or a release [ADO7] | S no, F no | none | Gap: absent | N | none |
| WO-43 | Move a sprint to another Release [ADO7] | S no, F n/a | none | Gap: the release scope changes with no record or approval | N | none |
| WO-44 | Cancel a sprint that has members (the "delete" of a sprint) [ADO7] | S partly, F n/a | A: AP-CANCEL. Members end as Cancelled | Gap: claimed members, only by inference from D-119 | P | §6.2 "Cancel needs AP-CANCEL." [D-83], §6.3 outcomes [C29] |
| WO-45 | Abandon a Release that has child sprints | S partly, F partly | OP. Its Test Plan closes | Gap: its open child sprints and their scope | P | §6.5 Abandoned [C28], §4.9 [C12] |
| WO-46 | Retire an Area Path (unlink a repo) while items use it. ADO: a replacement path is required [ADO6] | S no, F no | none | Gap: absent. Also 02 category D | N | none |
| WO-47 | Rename an Area Path or an iteration node. ADO: items follow automatically [ADO6] [ADO7] | S no, F no | none | Gap: absent. Also 02 category D | N | none |

### 3.9 Process changes with live items

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-48 | Remove a field that holds data. ADO: off the layout keeps the data, deleted from the organization loses it [ADO16] | S partly, F partly | A: AP-PROC. A template upgrade is a reviewed migration | Gap: what happens to the values | P | §4 AP-PROC [D-83], §3.1 [D-39] |
| WO-49 | Hide or remove a state that items sit in. ADO: items keep the value and must change state before the next edit [ADO17] | S partly, F partly | A: AP-PROC | Gap: the items in that state, and claimed items | P | [D-83] [D-39] |
| WO-50 | Disable a type with live items. ADO: items stay editable, no create [ADO18] | S partly, F partly | A: AP-PROC | Gap: the live items, and G-SET required kinds | P | [D-83] [D-39] |
| WO-51 | Add a required field or rule to a type with live items | S partly, F partly | A: AP-PROC | Gap: whether old items become invalid | P | [D-83] |

### 3.10 Read, history, notify, tools

| ID | Operation (Azure DevOps source) | Sprint / Flow now | Trigger, approve, execute in 01 | Effects (H) or gap (P, N) | Class | Basis |
|---|---|---|---|---|---|---|
| WO-52 | Query and saved queries | S partly, F partly | none | Gap: no read tools or scope named. Lists are queryable | P | §3.1 [D-82] |
| WO-53 | As-of query, the state on a past date. ADO: the WIQL ASOF clause [ADO20] | S no, F no | none | Gap: absent, although revisions allow it. 02 category I names it | N | none |
| WO-54 | View history and revisions [ADO19] | S yes, F yes | a read. 01 names no reader rule (sub-agent access levels belong to the server core [F-05]) | every write is a revision | H-C | §9 "Every write creates a revision with actor, session, channel and time." [D-31] [C1] |
| WO-55 | Follow an item and get notified [ADO13] | S partly, F partly | SM writes notifications. Nudges reach agents through the brief | Gap: a claimer is not told when others change its item (parent, rank, a criterion successor, a new child Bug) | P | §2.2 [D-117] [D-118] |
| WO-56 | A project-local tool reads or exports data (field input) | S partly, F partly | a Local tool is a Feedback record the operator accepts | Gap: how the tool reaches data. Nothing stops a script from opening the database file [D-25] | P | §3.23, §10 [C18], §9 [D-38] |

## 4. Resolutions for P and N

| ID | Resolution | Effects after | Adds | Tag | Rank |
|---|---|---|---|---|---|
| WO-02 | An actor may edit the fields of an item it may move in §4. The claimer may edit its claimed item. Approved content follows Q-WO1 | none | nothing | BC | M x M |
| WO-03 | Each type names its approved content. For a requirement story: Title, Description, Story Kind, source fields, MVP and its criteria set. After approval it changes per Q-WO1. Rank, tags, estimates and Area Path stay ordinary fields. A sealed member's "scope change" = a change to approved content or Original Estimate | C: the claimer learns of an approved change through the brief. Sp: a scope change under the seal level | field | Q-WO1 | H x H |
| WO-04 | A Discussion field: append-only entries with actor and time. No rule reads it. An agent sees it in the brief for its claimed item only | none | field | BC | L x L |
| WO-05 | No rule, gate or check reads a tag. Anyone who may edit the item adds or removes tags, also on immutable items. A tag rename or retire across items is a bulk edit by OP | none | nothing | BC | L x L |
| WO-06 | Refused in v1 with: "Work item templates are not in v1. Copy an item, or create it with field values." | none | nothing | BC | L x L |
| WO-07 | A copy is a new item: a create-only write, the initial state, the source fields. Never copied: approvals, verdicts, results, membership, claim, branch, history. The copy Derives From the source where §5 allows it, otherwise Related. No child copy in v1. A copy into another project is OP only and keeps a text reference | L: one new link | tool | FR-1, FR-3, BC | M x L |
| WO-08 | A bulk tool takes a list of single operations. List fields take add and remove per value | per item, as the single operation | tool | FR-6 | H x M |
| WO-09 | Actor per Q-WO2. The target Feature must be New, Approved or Active. Closed and Removed items never move. The source Feature may then be ready to Resolve | C, Br, Sp: none. V: the Feature suites are derived, so the story's Test Cases move with it. Criteria that Test the old Feature keep their verdicts, and the Verifier gets a re-check notice | nothing | Q-WO2, FR-9 | H x M |
| WO-10 | As WO-09, one level up. A Closed Epic is frozen. Merge = move all children, then Remove the empty Epic. Split = a new Epic plus moves. AP-EPIC reads the children at close | as WO-09 | nothing | Q-WO2, FR-9 | M x M |
| WO-11 | Only To Do Tasks move. An In Progress fix Task goes back to To Do first. The new story needs its own claim and branch [D-101]. The Bug closes as Converted | C: the old claim keeps the Bug until it closes. Br: commits stay on the old branch | nothing | FR-4 | M x M |
| WO-12 | A Task moves only in To Do. A Bug moves only in New or Deferred, with no commits yet. Otherwise void it (WO-23) and file a new one | Sp: a following Bug changes membership with its new parent [D-90], written as an event | nothing | FR-4, Q-WO2 | M x M |
| WO-13 | Add Stack Rank to User Story, Bug, Production Bug and Spike. The actor follows Q-WO2. In a sealed sprint a rank change needs no seal approval | Sp: the baseline keeps the sealed rank. The D-120 proposals read the live rank | field | Q-WO2 | H x M |
| WO-14 | Refused while the item has an Active or Paused claim or a bound branch, with: "Split the item per repo, or close it and create one in the other repo." Otherwise allowed per Q-WO2. A Production Bug still needs its release deployed in the new repo. C43 is reworded so the Area Path check holds in Flow mode too | Rel: the item counts in the new repo's row | nothing | FR-4, Q-WO2 | M x H |
| WO-15 | Refused in v1 with: "Items cannot move between projects. The operator can copy it to the other project. Then close this one with a reference." | none | nothing | FR-3 | L x M |
| WO-16 | Conversion: the old item closes as Converted, and a new item Derives From it. Each step uses the actors that may close and create those types | C: the claim Ends. The new item may take over the same branch [D-101]. Sp: the old membership ends with outcome Converted, and the new item joins under the seal level. V: verdicts stay on the old item. L: open links are copied where §5 allows | field | FR-3 | M x M |
| WO-17 | Kind may change until approval, by the actor that creates that kind. After approval a kind change is a conversion | as WO-16 | nothing | FR-3, BC | L x H |
| WO-18 | The actor that may edit the source item adds its links. A new unmerged predecessor on a claimed item shows in the brief and does not pause the claim | C: none | nothing | BC | M x L |
| WO-19 | A link is ended, never deleted. Who: the actor that may edit the source item, or OP. Refused when the source is immutable (use a successor). Refused when the item already passed a move that read the link and would now fail. Then only with AP-FORCE, which this call extends from state moves to a link end. Commit and pull request links end the same way. The Branch link is never ended by hand, because it binds the claim [C50] | V: rules that read the link run again. X: the link row gets end fields | field | FR-1, FR-2, BC | H x H |
| WO-20 | One write ends the old link and adds the new one, under both checks | as WO-19 | nothing | FR-1, BC | M x M |
| WO-21 | Removing an item that holds an approval follows Q-WO1. Open children are Removed, moved or closed first. Test Cases and criteria then Retire by their own rows | Rel: leaves the scope | nothing | Q-WO1, FR-5 | M x H |
| WO-22 | The main agent asks for push and handoff. The claim Ends with reason "removed". The connector closes the pull request without a merge | C: Ended. Br: stays with its pinned commits [D-107]. Sp: outcome Cut | nothing | FR-4 | M x H |
| WO-23 | The author may close its own item as Void from the initial state when nothing depends on it: no child, verdict, result, claim or membership. Otherwise PL or VE as today. Bug and Production Bug gain the Disposition Void | Sp: a voided Severity 1 member ends as Cancelled | field | BC | H x M |
| WO-24 | A new transition Removed to New, by PL, with a reason. A requirement story returns to New and needs AP-REQ again | C: the next claim reuses the branch [D-101]. Sp: back on the backlog | state | BC | L x M |
| WO-25 | A reopened item joins the backlog, or the current sprint under the seal level, as a Bug under a Closed story does [D-89]. It needs a new claim | C: new claim, same branch. Sp: the Closed sprint stays untouched. V: old verdicts stay | nothing | FR-9 | M x M |
| WO-29 | The claimer may move its item from Resolved back to Active until the Verifier's PR check passes. Journaled | C: stays Active. Br: the pull request stays open | state | BC | M x M |
| WO-30 | VE or OP appends a void record that names the wrong verdict or result and a reason. The latest non-void record counts | V: an item already moved on it keeps its state, gets a "voided evidence" flag, and the Verifier re-checks | field | FR-2, BC | M x H |
| WO-31 | A new snapshot Supersedes the wrong one, with AP-RPT. A Closed sprint's report is corrected by a compensating event | none | nothing | FR-2 | L x M |
| WO-33 | OP may revoke an approval whose effect is not consumed. A revocation record is written, and the item returns to its state before the approval | C: a claimed item pauses | field | FR-2, FR-4, BC | M x H |
| WO-34 | Refused. The operator uses the type's own reverse move, or AP-FORCE. A shipped release goes to 02 category B. A public filing stays public [D-68] | none | nothing | FR-2 | L x H |
| WO-36 | In S2 the reason comes from SM or PL, and MA applies the move | as WO-35 | nothing | BC | L x M |
| WO-39 | Assigned To shows the claimer and is read-only while a claim is Active or Paused. OP may release a live claim as a forced move (AP-FORCE). The D-119 steps run, the claim Ends, and another agent takes over the branch and the last handoff | C: Ended, then a takeover. Br: stays | tool, screen | BC | M x M |
| WO-40 | PL proposes capacity from past actual hours, and OP edits it, as for estimates [D-116]. Days off per member and per project, in the project time zone. An edit after seal needs no approval, is journaled, and SM flags over-capacity as drift | Sp: the baseline keeps the sealed capacity | table, screen | BC | M x L |
| WO-41 | PL proposes, OP approves with AP-SEAL, SV applies | none | nothing | BC | L x L |
| WO-42 | A rename changes the label only, in any state, by PL or OP, journaled. A release version never changes | none | nothing | FR-5, BC | L x L |
| WO-43 | Only a Planned or Planning sprint moves, by PL, to a Planned or Active Release. A sealed sprint moves with AP-SEAL. A Closed sprint never moves | Rel: scope recomputes and shows in the release view | nothing | FR-5, FR-9, BC | L x M |
| WO-44 | State it: a cancel is "leaving the Active sprint" for every member, so the D-119 steps run | C: pauses. Sp: members return to the backlog | nothing | FR-4 | L x M |
| WO-45 | Abandon needs a target Release for the open child sprints, or it is refused. Closed child sprints stay as history | Rel: merged work ships with the next release by the tag cross-check [C28] | nothing | FR-5 | L x M |
| WO-46 | Refused while live items use the path, with: "Move or close these items first." The path is marked retired and refuses new items. Closed items keep it | none | field | FR-5 | L x M |
| WO-47 | Paths are referenced by id. A rename changes the label only. Branch names keep the item id | none | nothing | FR-5 | L x L |
| WO-48 | The field is retired: values stay in history and the export, read-only, off the forms. The AP-PROC request shows how many items hold a value | X: the column stays | field | FR-8 | M x H |
| WO-49 | The AP-PROC request carries a migration plan with a target state per item. The server applies journaled moves. No new item enters the state | C: kept if the target state is claimable, else paused | nothing | FR-8, FR-4 | L x H |
| WO-50 | Create is refused. Live items run to Closed by their own rows. A required kind needs a recorded omission, which is a process change [C22] | none | field | FR-8 | L x M |
| WO-51 | A new requirement applies at the next move that the rule names, never backwards. The gates report the population that lacks it | none | nothing | FR-8 | M x M |
| WO-52 | A read tool with filters on fields, links, kind and membership, scoped to the token's project [D-15]. Saved queries belong to an actor | none | tool | BC | M x L |
| WO-53 | An as_of parameter on the read and query tools. The server rebuilds items, links, membership and records from revisions. Ended links and void records show as they were at that time | none | tool | BC | M x M |
| WO-55 | Claimer, creator and assignee follow automatically. OP follows from the web UI. Agents get changes in the session brief through MA [D-118]. OP gets them in the control plane | none | table, screen | BC | H x M |
| WO-56 | The tool never opens the database file. It reads through the read tools with its own token, or reads the git export. Writes follow Q-WO3 | none | field (token kind) | FR-7, Q-WO3 | M x H |

H-C refusals WO-26 to WO-28 need only a message: "Items are never deleted. Remove the item, or close it with a Disposition."

## 5. Top gaps (likelihood x damage)

1. WO-03: an approved requirement can change with no approval outside a sealed sprint and in Flow mode (H x H).
2. WO-19, WO-20: no way to end or retype a wrong link, though links drive gates and rule T (H x H).
3. WO-21, WO-22: Remove has no approval for approved stories outside the seal, and no claim, pull request or branch effect (M x H).
4. WO-30: a wrong Pass or Met cannot be withdrawn, and it may already have closed items (M x H).
5. WO-33: most approvals cannot be revoked, even before their effect happens (M x H).
6. WO-14: an Area Path change strands the branch in the old repo, and the Flow-mode hard block skips the repo check (M x H).
7. WO-48, WO-49: a process change says nothing about the values, states and claims of live items (M x H).
8. WO-56: a local tool can bypass the server and its journal by opening the database file (M x H).
9. WO-13: stories, bugs and spikes have no rank field, yet D-75, the seal baseline and D-120 read a rank (H x M).
10. WO-09, WO-10: nobody may re-parent across Features or Epics, and no rule protects Closed containers (H x M).

## 6. Operator questions

**Q-WO1. Approved content outside a sealed sprint.** Today nothing stops an edit to a requirement story that you approved. The Planner can also Remove it with no approval, whenever it is not in a sealed sprint, and always in Flow mode. Only Epics already need a Change Request for an approved descendant. What should protect approved content?
- (a) Recommended: any change to the approved content of an item that holds your approval, and any removal of such an item, needs a Change Request that you approve. This holds in both modes. In a sealed sprint, that one approval also covers the seal level. Rank, tags and estimates stay free.
- (b) The Planner may edit or remove. Each change is journaled and shown as drift in the brief and the sprint report.
- (c) Only you edit or remove items that hold your approval, directly in the web UI.

**Q-WO2. Who restructures the backlog.** Nobody is named today who may move a story to another Feature, a Feature to another Epic, or an item to another repo, or who may change the backlog rank. The field never measured these moves. Who should?
- (a) Recommended: the Planner proposes and the main agent applies, with no approval. Items in a sealed sprint keep their membership. Closed and Removed items and containers never move. A claimed item never changes repo. You see every change in the daily report.
- (b) As (a), but a move across Epics or across repos needs a Change Request that you approve.
- (c) Only you restructure and rank. Agents only propose.

**Q-WO3. What a project-local tool may do.** A local tool (a script you confirm) needs project data. It must never open the database file. What else may it do?
- (a) Recommended: read only. It reads through the read tools with its own read-only token, or it reads the git export. It never writes.
- (b) Read and write as its own connector actor, with consumer-agent rights and no approvals (D-48).
- (c) Export only. It reads the git export and gets no token.

## 7. Counts

56 operations: H-D 2, H-C 7, P 30, N 17. Counted by script from the Class column.

## 8. Sources

Every page was read on 2026-12-03 through an extraction query, not as full text. "Not confirmed from docs" marks what the extraction did not find. No gap was filled from memory.

| Key | Page | Note |
|---|---|---|
| ADO1 | https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/move-change-type | read |
| ADO2 | https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/remove-delete-work-items | read |
| ADO3 | https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/bulk-modify-work-items | read. How bulk failures are reported: not confirmed from docs |
| ADO4 | https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/copy-clone-work-items | read |
| ADO5 | https://learn.microsoft.com/en-us/azure/devops/organizations/settings/delete-area-iteration | NOT READ: 404. ADO6 and ADO7 replace it |
| ADO6 | https://learn.microsoft.com/en-us/azure/devops/organizations/settings/set-area-paths | read |
| ADO7 | https://learn.microsoft.com/en-us/azure/devops/organizations/settings/set-iteration-paths-sprints | read |
| ADO8 | https://learn.microsoft.com/en-us/azure/devops/boards/sprints/assign-work-sprint | read. Sprint-to-sprint moves and the end of a sprint: not confirmed from docs |
| ADO9 | https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/organize-backlog | read. Whether a re-parent changes area or iteration: not confirmed from docs |
| ADO10 | https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/add-link | read. Whether link changes write history: not confirmed from docs |
| ADO11 | https://learn.microsoft.com/en-us/azure/devops/boards/queries/add-tags-to-work-items | read. Tag rename: not confirmed from docs |
| ADO12 | https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/work-item-template | read. Whether a template can change State: not confirmed from docs |
| ADO13 | https://learn.microsoft.com/en-us/azure/devops/boards/work-items/follow-work-items | read |
| ADO14 | https://learn.microsoft.com/en-us/azure/devops/boards/sprints/set-capacity | read. Capacity history and mid-sprint effect: not confirmed from docs |
| ADO15 | https://learn.microsoft.com/en-us/azure/devops/boards/sprints/task-board | read. Reassign and re-parent on the taskboard: not confirmed from docs |
| ADO16 | https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/customize-process-field | read |
| ADO17 | https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/customize-process-workflow | read |
| ADO18 | https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/customize-process-work-item-type | read |
| ADO19 | https://learn.microsoft.com/en-us/azure/devops/boards/queries/history-and-auditing | read. As-of view in the history page: not confirmed from docs |
| ADO20 | https://learn.microsoft.com/en-us/azure/devops/boards/queries/wiql-syntax | read (ASOF clause). Deleted items in as-of results: not confirmed from docs |
| ADO21 | https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/create-your-backlog | read |
| ADO22 | https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/delete-test-artifacts | read |
| — | https://learn.microsoft.com/en-us/azure/devops/test/copy-clone-test-items | NOT READ (named by ADO4) |
| — | Azure DevOps notification subscriptions and the work item REST API | NOT READ |
