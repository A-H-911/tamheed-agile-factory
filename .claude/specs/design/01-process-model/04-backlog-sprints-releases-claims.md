# Tamheed Agile Factory process v1: backlog, sprints, claims and releases

Part of the process model. Read `00-index.md` first for status, precedence and tags.
Update 2026-12-03: Gate A cuts applied in this part (D-227): M-5, M-7, M-8, M-13a, M-14, M-17, M-22, M-29 and M-30. The C122 rule of D-227 is in §6.4.1.
Rules R1 to R15 are the family rules that D-121 approved. Their text is in `../03-scenario-catalog.md`. A rule wins over an earlier decision it narrows. [D-121]

## 6. Backlog, iterations and releases

### 6.1 Backlog, mode and cadence

- One ranked product backlog per project. Each linked repo is an Area Path. A per-repo backlog is a filtered view. [D-75] [D-09]
- Stack Rank orders the backlog. Epic, Feature, User Story, Bug, Production Bug and Spike carry it. [call C57]
- The backlog board shows the current Product Goal: the Objective of the Epic that the operator marks (§3.2). [D-201] [call C103]
- Each project runs in Flow mode (no sprints) or Sprint mode. [D-73]
- Imported tamheed projects start in Flow mode. A switch is a process change and needs AP-PROC. A switch back to Flow needs no Active sprint. [D-73] [call C29] [D-227]
- A switch from Flow to Sprint lists the claimed items in its request. They pause unless the first sprint is sealed in the same approval. A switch back to Flow resumes Paused claims whose items are Approved or Active. [D-121 R5] [call C67]
- One fixed sprint length per project. Sprints run back to back. All dates use the project time zone. [D-76] [call C29]
- No named teams in v1. One implicit team per project. [D-50]

### 6.2 Sprint lifecycle

- States: Planned, Planning, Active (sealed), Review, Closed, Cancelled. Iterations are not work items, so their end states keep these names. [call C29]
- Seal needs AP-SEAL, the Definition of Ready of each member, the capacity check, and a parent Release in Sprint mode. [D-83] [D-51] [D-145]
- A sprint is sealed only under a Release that is Planned or Active. [call C67]
- Definition of Ready default: source fields set, at least one Ready Acceptance Criterion for a requirement story, an Original Estimate in hours. [call C48] [D-77]
- The server moves Active to Review at the end date. After downtime it catches up at start and journals both times. [call C29]
- Review never stalls work. Late work is marked late. Sprint N+1 may be sealed while N is in Review. [call C29]
- Close needs AP-CLOSE, an outcome for every member, and the sprint report. Cancel also needs AP-CLOSE. A sprint whose members are all Done is the exception (below). [D-83] [call C29] [D-227]
- When every member's outcome is Done, the server closes the sprint with no AP-CLOSE and freezes its report. Before the end date it first moves the sprint to Review. The next sprint keeps its dates. AP-CLOSE stays for every other outcome and for a cancel. [call C29] [D-76] [D-227]
- A cancel is "leaving the Active sprint" for every member. Their claims pause. [D-121 R5] [D-119]
- The Scrum Master prepares the seal and close approvals, flags unplanned work and drift, writes the sprint report and proposes each outcome with the Verifier. The main agent asks the operator. [D-117] [D-118]
- A sprint has a Sprint Goal: one short text. The Planner proposes it with the members, and AP-SEAL approves it with them. The sprint report says whether the goal was met. [D-192 M19] [call C98]
- Each sprint plan and its AP-SEAL request show the current Product Goal above the Sprint Goal. [D-201] [call C103]
- Members: User Story, Spike and Production Bug. A Bug is a member per §7.1. Tasks and criteria follow their parent. [D-89] [D-90] [call C29]
- The standing Chore enabler and its chore Tasks are never members, and they need no seal (§6.4.3). [D-187]
- Never members: Epic, Feature and every off-backlog type. [call C29]
- The Planner proposes capacity from past actual hours, and the operator edits it, as for estimates. Days off are kept per member and per project. An edit after seal needs no approval, is journaled, and the Scrum Master flags over-capacity as drift. [D-116] [call C67]
- A sealed sprint's dates never change. A disruption shows as late or carried work. [D-76] [D-227]
- Only a Planned or Planning sprint moves to another Release, by the Planner. A sealed sprint moves with AP-SEAL. A Closed sprint never moves. [D-121 R11] [call C67]
- A sprint or release rename changes a label only. A release version never changes. [D-121 R11]

#### 6.2.1 Away mode

- Before an absence the operator approves an away plan with AP-AWAY. It names a ranked batch of ready items, and up to N sprints sealed in advance from that batch. [D-131]
- During the plan, the server checks each Scrum Master close outcome at sprint end. It applies the outcome automatically only when it matches the away plan and the D-120 default rule (§6.3). The server writes it as a membership event that cites the away plan. [D-131] [D-120] [D-198]
- Any other proposal applies as Returned: the item goes back to the backlog, and its claim pauses. The waiting list names it for the operator's return. [D-198] [D-119]
- No Split runs while the operator is away. Where the D-120 rule gives Split, the outcome is Returned, and the waiting list proposes the Split. [D-198]
- The away plan pre-answers only the seals and the close outcomes it names. It is a bounded exception to R6. [D-131] [D-121 R6]
- Anything else that needs the operator waits for the return: requirement approvals, Change Requests, release Go, and any item outside the batch. The Scrum Master keeps the waiting list ranked by age and blocked hours. [D-131] [D-117]
- An away plan sets no looser seal level and delegates nothing. A Severity 1 Bug or Production Bug still joins at once and waits for approval afterwards. [D-131] [D-72]
- A pre-sealed sprint whose members, capacity or Definition of Ready change before its start loses its pre-answer. Its seal then waits for the operator. [D-121 R6] [call C67]
- The operator approves from a phone-friendly inbox, reached through remote access, with push notifications when push is on (§11). Away mode is optional. [D-131] [D-245]

### 6.3 Seal levels and membership

| Level | Add a member | Remove a member | Change a member's scope | Tag |
|---|---|---|---|---|
| S1 Strict (default) | AP-SEAL | AP-SEAL | AP-SEAL | [D-72] [D-142] |
| S2 By reason | Scrum Master or Planner reason, applied by the main agent, flagged unplanned | the same, journaled | the same, reported as drift | [D-72] [call C29] [call C67] |
| S3 Change control | Change Request Adds | Change Request Removes | Change Request Modifies | [D-72] [call C29] |

- A member's scope is its approved content (§3.1). A change to approved content needs a Change Request in every mode, and in a sealed sprint that one approval also covers the seal. [D-124]
- Rank, tags, estimates, Tasks, Test Cases, hours and editorial edits are not scope. The baseline keeps the sealed values, and the report shows the drift. [D-124] [call C29]
- The Scrum Master batches pending S1 changes into one daily approval set. [D-142] [D-136]
- A mid-sprint removal ends with outcome Returned. A Cut needs a Change Request. [call C29]
- A Severity 1 Bug or Production Bug joins at once as "unplanned urgent". The operator approves it afterwards. [D-72]
- A rejection of an urgent add returns the item to the backlog. Its claim pauses. [call C29] [D-119]
- The seal writes a baseline once: member ids and revisions, Original Estimates, ranks, and criterion ids and revisions. [call C29]
- A membership event is one row per change: added, removed, carried in, or dispositioned. It holds actor, channel and approval reference. Current membership is derived. The server writes every event. Consumer agents never move items between sprints. [call C29] [D-120]
- Outcomes: Done (Closed as delivered while a member), Carried, Returned, Split, Cut, Cancelled. Each membership ends with exactly one. Cancelled places the item like Returned. [call C29] [call C67]
- At close the Scrum Master, with the Verifier, proposes Carried when the item is still high on the backlog and has fewer than 3 carries. Otherwise it proposes Returned, or Split when part is done. The Planner fits carried items into the next sprint's hours. The operator approves the whole set at the close gate, and a mid-sprint move under the seal level. [D-120]
- A carry into a sprint that is already sealed is listed in the close approval. That approval counts as AP-SEAL for the next sprint, and its baseline receives an amendment event. [call C67]
- Split: the original keeps the merged part and its branch. The rest is a new item that Derives From it, unclaimed, with a new branch. [call C67] [D-227]
- Cut needs a Change Request that Removes the item, in every seal level. [call C29] [D-124]
- When a claimed item leaves the Active sprint, the main agent asks its agent to push and write a handoff. The claim becomes Paused, the hard block stops new edits on that branch, and the branch stays. Work resumes when the item is in an active sprint again. [D-119]
- Some moves take a sealed member out of workable states: Deferred, outcome Cancelled, release Abandoned, a mode switch. Each is a removal under the seal level, and its claim pauses. [D-121 R5]
- An AP-SEAL request for an unplanned add becomes Void when its sprint leaves Active. The item stays on the backlog. [D-121 R6]

### 6.4 Claims

#### 6.4.1 Claim life

- One active claimer per item, server-wide across machines. The server enforces one active claim per agent session. Column limits are advisory. [D-102] [D-49]
- Several host sessions on one machine are each recorded under the machine actor. Each holds at most one code claim, and each code claim binds its own worktree. Assignment claims have no branch or worktree and never block a session (D-49, §6.4.1). A write from a session that does not hold the claim is refused by the session id. Where no trustworthy session id exists, tracked writes are refused (D-252, X8, read with D-192 B3). [D-252]
- No project WIP limit exists. When the verification queue is older than its target, `whats_next` tells consumer agents to wait, or to help clear the queue, before they claim new work. This is advice. The server refuses no claim for it. [D-202] [D-49] [call C106]
- The queue age is the wait of the oldest item that waits for a PR check or a post-merge run. The target defaults to 45 minutes, below the 1-hour verification bar of D-181, so the advice starts before the bar fails. The project can change it. [D-202] [D-218] [call C106] [call C119]
- Two claim kinds exist: the code claim and the assignment claim. [D-192 B3]
- A code claim sits on a User Story, Spike with code (every Experiment and PoC), Bug, Production Bug or chore Task (§6.4.3). It binds a branch and a worktree. [D-101] [D-187] [D-192 B3]
- Tracked writes of a claim that needs a worktree stay blocked until the session works in that worktree and its write targets are checked. If the host cannot move the session there, the operator starts a new session in the worktree folder, and it takes over the claim by the resume rule below. In the unattended loop a failed restart parks the work. [D-252]
- One agent owns a story and does its Tasks on its branch. Parallel work inside a story means a split. [D-101]
- An assignment claim is for sub-agent work without code. It sits on an Issue, a Research Spike without code, or a Lesson. It has no branch, no worktree and no hook fencing. [D-192 B3]
- The agent worker renews the lease of an assignment claim on the server. After expiry another sub-agent of the same role may take over. [D-192 B3] [call C92]
- An assignment claim ends when its item leaves the working state: Active for an Issue or Spike, Proposed for a Lesson. [call C92]
- The rule of one active claim per session applies to code claims. An assignment claim never blocks a consumer session. [call C92]
- Code claims keep every rule below. [D-192 B3]
- Only a predecessor that merges code blocks a claim: a User Story, Bug, Production Bug, or a Spike with code. It blocks until it is merged into the integration branch. Other predecessors show in the brief and never block a claim. [D-106] [call C64]
- The operator may allow stacking per item through Stacking Allowed (bool, operator only). [D-106] [call C51]
- A predecessor that ends without delivery (Closed as Removed, Won't fix or Superseded) stops blocking. The link stays as history, and the Planner receives a notice. A predecessor added to a claimed item shows in the brief and does not pause the claim. [call C64]
- Claim states: Active, `Verifying`, Paused, Expired, Ended. A claim record holds kind, item, actor, session, machine, branch, worktree id, start and heartbeat. It also holds lease end, end, end reason, the claim it took over, its state, and the process-definition version (§9). [D-102] [D-104] [D-119] [D-192 M2] [D-218] [call C50]
- The session keeps the claim alive by heartbeat. After expiry another agent may take over the same branch and the last handoff. [D-102]
- While no hook fires, a helper process per host session sends the heartbeat. It renews only while it can prove that its session still owns the claim. When ownership or liveness is unknown, it stops and the lease runs out. Fallback: no timer, and the lease runs out during a long idle time. [D-252]
- An Active claim of a quarantined session is paused (§9.2). [D-252]
- An Expired claim never revives. A Paused claim resumes with one fresh lease when its item is workable again. With no heartbeat in that lease it expires, and anyone may take over. [D-121 R4]
- A server-side outage freezes leases. A client-side outage lets them expire. [D-121 R4]
- A Resolved item parks its claim (Paused, reason resolved, owner kept) until the PR check reports. A failed check returns the claim to Active, so the owner can rebase or fix. [D-121 R5] [call C65]
- A PR pass moves the claim to `Verifying`. A `Verifying` claim allows only the merge of the head that passed. It refuses edits, commits and pushes, and it needs no heartbeat. The writes of a non-Active claim are listed in §6.4.2. [D-192 M2] [call C94] [call C117]
- One more write is allowed for a chore Task: after the post-merge run passes, its claimer closes the Task (§4.4). A chore Task has no Resolved state, so its claim goes from Active straight to `Verifying` at the PR pass. [D-203] [call C107]
- A `Verifying` claim is not the session's active claim, so the session may claim a new item at once. [D-192 M2]
- The claim ends at Closed. A failed post-merge run returns it to Active, under the resume rule for a claim paused for membership (below). A claim blocked by an earlier failure is the exception (next bullets). [D-192 M2] [D-227]
- Parallel merges stay. Each merge commit receives its own post-merge run, in merge order. Two pull requests can pass at their heads, both merge, and then the run on the second merge commit fails. The item of the first failed merge commit owns the fix, under its own claim. Only its claim returns to Active. The first item keeps its own post-merge result. No Bug and no second claim opens for the fix. When the owner's session holds another Active claim, the returned claim stays Paused until the owner resumes it (same resume rule). The pilot and the field measure how often this happens. [D-210] [call C122] [D-227]
- A later merge commit whose post-merge run also fails waits as "blocked by the first failure". The claim of its item stays unchanged. When the first fix merges, the run on that fix's merge commit decides. A pass clears every waiting failure. A fail makes the item of the earliest still-failing merge commit the one owner. [D-227] [call C122]
- Exit test: two pull requests pass at their heads, both merge, and the run on the second merge commit fails. The fix has one owner, the item of the second merge, and no item has two claims. A third merge whose run also fails waits as "blocked by the first failure", with its claim unchanged. [D-210] [D-227]
- To push again before the merge, the owner returns the claim to Active. The PR check is then void. [call C94]
- A claim paused for membership (D-119) resumes only with membership. When a claim would return to Active while its session holds another Active claim, it stays Paused until the owner calls resume. [D-119] [D-49] [call C65]
- The operator may end any claim, with a reason. The branch always stays. [D-121 R4]
- A `Verifying` claim never expires, because it has no heartbeat. When it shows no merge, or no chore Task close, for the stall time, the Scrum Master puts it in the waiting list. The stall time defaults to 24 hours. [D-203] [call C109]
- The operator ends the stalled claim with a reason. Another agent may then take over on the same branch. The takeover claim starts `Verifying` while the head keeps its PR pass, otherwise Active. A new push needs a new check. [D-121 R4] [D-203] [call C109]
- Exit test: a `Verifying` claim with no merge for the stall time shows in the waiting list. The operator ends it. A takeover claim on the item succeeds and binds the same branch. The merge hook still refuses a head with no PR pass. [D-203] [call C109]
- Revoking a connector token ends its actor's claims with end reason Revoked. The items stay open for takeover with the journal handoff. [D-121 R4] [call C65]
- A second session of the same actor receives the claim only after the old session ended or expired, or through an explicit resume call. A release call pushes, writes a handoff and ends the claim (reason released), so another machine can claim normally. [call C65]
- Resume of an Active claim: a new session on the same machine takes it over at once only with positive evidence that the old session ended (its session-end event, or the connector's check that its process is gone), or with the old session's explicit handoff. The move is atomic from the expected owner. From then on the server refuses writes and heartbeats from the old session id. With no such evidence, the claim waits for its lease to end or for the operator's forced takeover in the web UI, and the worktree is reconciled. On another machine the takeover and rescue rules apply. Re-orientation on resume is in the LLD. [D-252]
- In the unattended loop, the loop driver starts a host session. Once the session is initialized, it picks and claims for itself through the picker, atomically. Brakes are checked before each dispatch, and a brake stops the next dispatch. Only the operator stops the loop (a stop word typed by the operator, or stop in the web UI); the current headless session then hands off and ends. A headless session never answers an approval; approvals wait in the web inbox. [D-252]
- The loop's picker claims atomically, so parallel loops never take the same item. It waits one more lease before it takes an Expired claim. The operator or a named agent may take over at once. A loop parks an item that waits for an approval. [D-102] [D-41] [call C65]
- Assigned To shows the claimer and is read-only while a claim is Active, `Verifying` or Paused. After a takeover the current claimer owns the open pull request. [call C65]
- A forced reopen of a Closed item names a claimer, or it lands in Approved. It joins the backlog, or the current sprint under the seal level, and old verdicts stay. [call C62]
- A criterion superseded while its story is Resolved: the claim continues. Closed waits for a verdict on the successor, and the Verifier re-checks the pull request. [call C85] [D-61]

#### 6.4.2 Claim fencing

- The mirror is read-only. Consumer hooks enforce claim fencing, push rules, the rescue ref and tag refusal. The server only detects a breach afterwards, from the mirror. [D-134]
- Every write, hook check, commit, push and merge names its claim id. The server accepts a store write only while that claim is Active. The hook refuses a commit, push or merge on a claim that is not Active. The next bullet lists the exceptions. [D-121 R4] [D-134]
- A claim that is not Active allows these writes only. (1) A `Verifying` claim allows the merge of the head that passed. (2) A `Verifying` claim on a chore Task allows the claimer's close of that Task after the post-merge pass. (3) Any non-Active claim allows the handoff write. (4) A Paused or Expired claim also allows docs and one push to the rescue ref `rescue/<ID>/<claim id>`. [D-192 M2] [D-203] [call C107] [D-119] [D-121 R4] [D-134] [call C65] [call C117]
- Reads stay open on every claim. The hook enforces the rescue push. The new owner's brief lists the rescue ref, and the new owner decides what to keep. [D-121 R4] [D-134] [call C65]
- A merge waits while the claim is Paused for membership. [D-121 R4] [D-119]
- Hours a session spends after its lease end count for nobody. [call C65]
- Below the project's minimum connector version, claims, writes and chat approvals are refused with "update the connector". [D-121 R8]

#### 6.4.3 Branches and the hard block

- Claiming creates or reuses one branch per item: `feature/<ID>-<slug>` for a story or spike, `bugfix/` for a Bug, `hotfix/` for work on a Hotfix or Patch. A chore Task uses `chore/`. [D-101] [call C49] [call C91]
- The merge target is the branch the item ships from. By default it is the integration branch (develop, or main in tag-only repos). A stabilization-list item merges into the release branch, except the finish story (§6.5). A Hotfix or Patch item merges into the hotfix branch. Closed follows the merge into that target and a passing run on its merge commit. [D-121 R7] [D-114] [D-103]
- At the first claim the claimer may name an existing branch. That branch becomes the bound branch in place of a new name. [D-101] [call C50]
- On one machine the connector creates one git worktree per claimed item. [D-104]
- The connector removes a worktree when its item is Closed and a retention period has passed. Worktree retention is a project setting, default 7 days. The branch stays. [D-192 m2] [call C101] [D-245]
- Agents push the branch at every progress event. The mirror pins every evidence commit under its own refs. [D-107]
- The Verifier's PR check binds the head commit. A later push needs a new check. The PR check includes the trusted run at the PR head (§7.3). A branch-head run at the same commit counts as that run. A hook blocks the merge until the current head has a pass. The consumer agent then merges its own pull request. [D-121 R7] [D-105]
- When the Verifier cannot run, the operator may record the PR check in the web UI. The journal and the reports mark it "operator-verified". This head-bound PR check is the only operator record that satisfies the merge hook. An operator inspection record (§7.3) never does. [D-185] [D-203]
- The operator never records a PR check on an item it claimed. An operator PR check binds the head commit and still needs a trusted run pass at that head. [D-47] [call C89]
- The claimer may move its own item from Resolved back to Active until the PR check passes. [call C63]
- Without an active work item, source edits and commits are blocked. Docs, specs and plans stay free. [D-57]
- Each linked repo has one standing Chore enabler. Chores, such as dependency bumps and CI fixes, use it. [D-187]
- A chore needs no Feature, no seal and no approval. It still needs a claim, a branch, a PR check and rule T. Chores show in the daily report. [D-187]
- A chore is a Task under the Chore enabler. The chore Task takes its own code claim and branch, and it merges into the integration branch. [call C91]
- The claimer closes a chore Task under rule T, with a trusted run pass at its merge commit. Its claim is then `Verifying`, which allows this one close (§6.4.1). [D-187] [D-108] [D-203] [call C91] [call C107]
- Hook scripts, connector settings and MCP files always need the operator's approval to change, even with an active item. The pointer section stays unlocked by an active item. A drift hash reports every change. [D-132] The per-host rules file of the connector is in the first list: it always needs the operator's approval. [D-252]
- The hard block refuses commits on a branch not bound to the session's item. It refuses direct commits to the integration branch and main. It also refuses work outside the bound worktree. [D-101] [D-104]
- Sprint mode: the active item is a member of the Active or Review sprint, or on a stabilization list. Flow mode: it is Approved or Active. In both modes its Area Path is the repo. [call C43] [call C83]
- A claimed chore Task is a valid active item in both modes, with no sprint membership. [D-187]
- A bound branch removed by hand while its claim is Active raises a git event, an Impediment and a brief line. The connector recreates it from the worktree or from a bundle of pinned commits. The hook refuses work on a renamed bound branch with "rename the branch back to <name>". [call C66]

### 6.5 Release iterations

- A release is a group of sprints that deploys to production. It is an iteration of kind Release, parent of its sprints. [D-45] [D-145]
- In Flow mode a Release has no child sprints. Its scope is an explicit list of items. [D-73] [D-145] [D-192 M11]
- At the branch cut the server snapshots that list. AP-GO shows the snapshot. [D-192 M11]
- The default list holds each backlog item that is independently verified, has its merge commit on the cut point, and is in no earlier release. The Planner may propose changes before the cut. [D-165] [call C96]
- Kind Hotfix: no sprints, for a Severity 1 Production Bug at once. Kind Patch: no sprints, for planned fixes of Production Bugs that cannot wait for the next release [D-228]. Routine accepted feedback opens no Patch. It ships in the next scheduled release (§10). [D-145] [D-227]
- One repo row per Area Path in scope: version, branch, base tag, tag, tag commit and deployed time. A version is never reused. [D-145]
- Under the finish story's claim, a consumer agent commits the version and changelog on the release branch before the candidate is built. The Release Manager coordinates the candidate build. [D-175] [D-179]
- A release candidate has an immutable manifest: each repo's source commit and artifact digest. [D-175]
- The combined run, the verdicts, AP-GO and the deploy receipt all bind to that manifest. [D-175]
- Any change (version override, rebuild, new commit) makes a new candidate. It needs a new combined run and a new Go. [D-175]
- Every release, a bug-only Hotfix included, records a manifest-bound release result from the combined run. A criterion verdict is written only when a Ready end-to-end criterion is in scope, and it names that criterion's revision. [D-169] [D-178] [call C85]
- Before Go, a trusted run tests the candidate's artifacts from all repos together, every release included. The runner reports the result. The Verifier writes the criterion verdict, naming the criterion revision and the manifest. [D-169] [D-173] [D-178] [D-47]
- Sprint mode scope: the Done members of the child sprints plus the stabilization list, except the finish story. It is cross-checked with the pushed commits between the tags. [D-56] [D-145]
- The stabilization list holds Bugs found by the regression run and Production Bugs that the Release Manager schedules on a Hotfix or Patch. Scheduling one needs AP-SEAL. [D-164] A listed item needs no sprint membership. [D-45] [D-145]
- The release branch cut freezes scope. Items Done after the cut move to the next release, unless AP-SEAL allows non-bug feature work on the release branch. [D-109] [D-145] [D-149]

| State | Entered when | Who | Tag |
|---|---|---|---|
| Planned | created with dates, goal and kind | RM, OP | [D-145] [D-164] |
| Active | the first child sprint is sealed. Flow mode: the start date. A Hotfix or Patch skips Active and goes from Planned to Stabilizing in both modes | SV | [D-145] |
| Stabilizing | a release or hotfix branch is reported. Tag-only: the Release Manager starts stabilization on main | SV, RM | [D-78] [call C31] [D-164] |
| Ready | every blocking release check passes, including rel-combined-e2e. It returns to Stabilizing when one fails again | SV | [D-145] [D-169] |
| Go | AP-GO: version accepted, notes in both languages approved in the same answer. The Release Manager prepares it for one candidate manifest, and the main agent asks the operator | RM, MA | [D-83] [D-52] [D-81] [D-164] [D-175] |
| Shipped | the tag is reported on main for every repo row. Shipped In rows are written | SV | [D-78] [D-145] |
| Deployed | a production deployment is reported for every repo row. The Release Manager records it | CA, OP, RM | [D-145] [D-164] |
| Abandoned | branch removed without a tag, or cancel, while no repo row is Tagged | OP | [D-145] [D-236] |
| Partially promoted | at least one repo row is Tagged, and another is Diverged, or Go goes void, or the release is cancelled. A final state, like Abandoned | SV | [D-180] [D-235] [D-236] |

- Go becomes void when a blocking check fails, or scope or version changes, before the tag. The release returns to Stabilizing and needs a new Go. The release-finish hook refuses the tag meanwhile. The server detects a tag pushed anyway. [D-123]
- A tag pushed without a valid Go records the release as Shipped, because git is fact, and marks it "unapproved tag". The one exception is a tag that reads "Go lost in restore" (below). While the mark stays, the server refuses a deploy record for that release and refuses the next Go in the same repos. The operator clears the mark: it accepts the tag, or it rolls the release back. The server refuses the acceptance while rel-combined-e2e or rel-unverified-merge fails on the tagged commit, so a rollback is then the only way out. The server holds no forge write token, so it detects and blocks, and it never removes the tag. [D-209] [D-56] [call C121]
- A rollback of an unapproved tag keeps the tag as a git fact. The release reads "rolled back, not deployed", and its version is never used again. Its scope items count as not shipped, so the next release can hold them. [D-209] [call C121]
- An AP-GO answer that arrives after the release left Ready is Void. [D-121 R6]
- Before Ready is computed, the Release Manager may drop open Severity 3 and 4 items from the stabilization list. The AP-GO request lists them. Their claims pause. [D-145] [D-121 R5] [D-164]
- Release checks freeze at the tag. A later Waiver expiry or a later event never turns a shipped release's checks to fail. [D-121 R3]
- Abandon needs a named Release that adopts the open child sprints. An Active child sprint keeps running. Closed child sprints stay as history. Claimed stabilization items return to the backlog, and their claims pause. [D-121 R11] [D-121 R5]
- A deployment reported before the tag is refused with "tag the release first". [D-145]
- For each repo row, the Release Manager opens one Enabler story "Finish release X.Y.Z" before candidate preparation. A consumer agent works it under its claim. [D-164] [D-179]
- It needs no parent Feature and is a stabilization-list item. It is not release scope, so it never changes the candidate's scope. It binds the release or hotfix branch as its branch. [D-145] [D-121 R7]
- After Go the shipped candidate receives no new commits. Promotion fast-forwards main from the expected head to the exact tested commit and tags it. [D-175] [D-179]
- The deployed artifact is the candidate's recorded build, named by its manifest digest. The Release Manager records the deployment. The deploy receipt is operator-attested, or observed. [D-192 M23] [D-164]
- If main has diverged from the expected head, the Release Manager builds a new candidate. It needs a new combined run and a new Go. [D-179]
- If one repo is already tagged when another repo's main diverges, the release stays recorded as partially promoted, and the existing tag is kept. Recovery is a new candidate with a new version, a fresh combined run and a new Go. [D-180]
- Promotion records, per repo, the expected and observed refs, the tag and the outcome. [D-180] [call C85]
- Each repo row moves only on what the mirror observes. A connector's report is a hint, so a lost acknowledgment is a late observation, never a stuck state. The row states are in the next table. A Tag elsewhere row follows the unapproved-tag rule (above), whatever the other rows show. [D-180] [D-171] [call C71] [D-235] [D-236]

| Row state | What the mirror shows | Tag |
|---|---|---|
| Waiting | Go is valid and main is at the expected head. The release tag can already sit on the tested commit | [D-235] [D-236] |
| Main advanced | Main is at the tested commit or later on main. No release tag yet | [D-235] [D-236] |
| Tagged | The release tag is on the tested commit, and main is at that commit or later on main | [D-235] [D-236] |
| Diverged | Main is at neither the expected head nor the tested commit or later | [D-235] [D-236] |
| Tag elsewhere | The release tag is on another commit | [D-235] [D-236] |
| Unknown | The mirror cannot observe the repo. This is never proof | [D-171] [D-235] |

- Every row Tagged makes the release Shipped. A row in Main advanced for the stall time goes on the Scrum Master's waiting list. [D-235]
- That stall time is the project stall time of §6.4.1 (call C109). [D-237]
- A partially promoted release never deploys: the server refuses a deploy record for it. Its scope counts as not shipped, so the replacement candidate holds it. Its tags stay as git facts, and its version is never used again. [D-180] [D-235]
- A restore can lose an AP-GO answer. Then a release tag can sit on the exact tested commit of a candidate whose AP-GO was pending at the backup point. That tag reads "Go lost in restore", not "unapproved tag". The main agent asks AP-GO again for the same manifest. An approval lets the tag count and the other repos' promotion go on. A refusal makes it an unapproved tag (above). [D-178] [D-209] [D-235]
- Later merge-backs into the integration branch and every open release branch proceed, because the rule binds only the shipped candidate. [D-179] [D-121 R7]
- In tag-only mode a `release/X.Y.Z` branch is cut from main before the candidate is built. Only the version and changelog commits land on it. Its pull request into main plus the tag finish the release. [D-172] [D-175]
- The finish story closes on the fast-forward of main plus the tag. The merge-backs are checked by rel-hotfix-merged and the merge-back rule. [D-145] [D-179] [D-121 R7]
- An import creates one baseline Release per repo in state Deployed, with the current production tag or "unversioned". Production Bugs can then name it. Imported legacy states never satisfy a gate or count as verified delivery. [D-40] [D-145] [D-171]
- An item that was settled in tamheed imports as "legacy-settled". The flag is set only at import (§3.1). A legacy-settled item never blocks a gate, never counts as verified delivery, and shows a legacy badge. Every gate and check population leaves it out (§8). New work in its scope goes through the normal gates. [D-215] [D-171] [call C124]
- An imported Closed item stays Closed and is legacy-settled. [D-203] [D-171] [D-215]
- An imported item that is in flight (not Closed) resumes by type and state. Its imported legacy state never satisfies a gate. [D-192 M17] [D-203]
- A code item is a User Story, Bug, Production Bug, Spike with code or chore Task. Before Closed it needs a new claim, a PR check, the merge, a post-merge run and current criterion evidence. [D-192 M17] [D-203] [D-218]
- An imported ordinary Task resumes In Progress under its parent's claim, as in §4.4. It needs no claim, branch or merge of its own. Until its parent has a new claim, it accepts no write. [D-218] [call C124]
- An imported code item whose commit is already merged into its merge target uses that merge commit. It needs no new pull request or merge. The Verifier runs current evidence on that commit: a trusted run and current criterion evidence (§7.3). The item waits in Resolved with no claim. A pass lets the Verifier close it, with its imported ordinary Tasks in the same move. The pass counts as the Verifier's check of the merged range (§6.7). A fail returns it to Active, and the fix needs a new code claim. [D-218] [call C124]
- A Decision, Issue, Test Plan or other non-code item needs re-approval or re-review by its normal owner before it counts. The normal owner is the actor of the item's next move in §4. A move that needs an approval asks the operator again. [D-203] [call C110]
- Legacy id markers in imported text resolve through Source Alias (§9). [D-218] [call C23]
- No tamheed release is built for the migration. tamheed writes stop when the `connect` switch mode disables the tamheed plugin under the AP-PROC approval at the connector switch [D-252]. That disable is the freeze. [D-208]
- The switch runs right after the final import, at a slice boundary: no work item is in progress or in review. [D-208]
- Every re-import compares against the previous final import, so no write between the two is lost silently. [D-208]
- A tamheed store lives in one repo. It is archived only after the connector switch of that repo passes. Until then tamheed stays the writer of record for that repo. [D-203] [call C111]
- The archive is a tagged commit plus a zip. Nothing reopens it through tamheed. [D-208]
- If the switch of a repo fails, the repo reads "switch failed". The operator enables the plugin again, and tamheed writes again. The server refuses claims on that repo's items. A new final import runs before the next switch, and it compares against the previous final import. The operator owns the recovery, with the main agent. [D-203] [D-208] [call C111]
- After the archive there is no way back through a tool. To return a repo to tamheed, the operator reopens its archive commit and enters new work by hand. No reverse export exists. [D-216]
- Git flow first: release and hotfix branches, tags on main. A repo without git flow uses tag-only mode: a tag on main marks a release. [D-78] [F-16]
- In tag-only mode a tag made without Go still records the release as Shipped, with the checks run after the fact. The release is in "unapproved tag" until the operator accepts the tag or rolls the release back (above). [D-123] [D-209] [call C121] [D-227]
- A hotfix not merged back blocks the next release (rel-hotfix-merged). The merge-back names the integration branch and every open release branch. [D-121 R7] [D-114]
- Version proposal: any Breaking Change = major, any requirement story = minor, otherwise patch. Hotfix and Patch are always patch. The Release Manager proposes it before the candidate is built. An operator override makes a new candidate. [D-164] [D-52] [D-175] [call C32]
- Release notes come in English and Arabic. Both are required and approved at Go. The Release Manager drafts them from scope items. [D-81] [D-145] [D-164]

#### 6.5.1 Deployments and rollback

- The project lists its environments and marks one as production. The Release Manager records each deployment event with its repo row, environment, tag and outcome. The deploy receipt names the manifest's artifact digest. [D-164] [D-175]
- The receipt says how the digest is known. "Observed" needs evidence from the deployment target itself: the server read the running digest there. A registry digest alone never makes a receipt observed. Otherwise the receipt reads "operator-attested". [D-192 M23] [D-218] [D-227]
- For the product's own release, the release channels are the environments of the product's own project. Production is the home server that runs the release. The CLI on the home server reads the running digest as the server's probe. It sends one receipt per deployment attempt with a local-tool token. The receipt lists the running digest of every required service. The release reads "observed" only when all of them match the manifest. [D-240] [D-241] [D-247]
- A deployment event names its repo row, environment, tag and outcome. Only production moves a release to Deployed and admits Production Bugs. [D-129] [D-145]
- A bug found in a non-production environment is a normal Bug on the stabilization list. [D-45] [D-145]
- A failed deployment keeps the release Shipped. A retry uses the same tag. A code fix ships under a new patch version. [D-145]
- A repo row that stays undeployed shows "deployed n of m". The operator may close it as Not deployed with a reason. [D-145]
- A production rollback keeps Deployed. The Release Manager adds a rolled-back event per repo and environment, which the operator accepts. [D-164]
- After a rollback, scope items receive a "not in production" badge. A Production Bug explains the rollback, and the fix ships under a new version. [D-129]
- Deploy reports carry a request id and are checked before a retry. [D-121 R15]

### 6.6 Release checks

| Check | Population | Fails when | Tag |
|---|---|---|---|
| rel-scope-verified | items in scope | any is not Closed as delivered, or is regressed. Resolved counts as open | [D-145] [D-121 R3] |
| rel-defects-closed | Severity 1 and 2 Bugs whose parent is in scope, and Production Bugs whose Found In story is in scope | any is not Closed | [D-45] [D-145] |
| rel-crs-merged | Approved Change Requests whose targets include an item in scope, or a criterion that Tests one. Rejected ones do not count. A revoked one counts only when it reads "partly applied, revoked" | an Approved one is not Closed as Merged, or no Merged Change Request Compensates a partly applied revoked one | [D-145] [D-183] [D-231] |
| rel-acs-met | live Acceptance Criteria that Test an item in scope. Also each split requirement in scope, with its named end-to-end criterion and its expected story per repo | a latest verdict is not Met, or its evidence is not current (§7.3). Or an expected story of a split requirement is missing from scope. Or the latest verdict of the end-to-end criterion names another candidate's manifest (§6.5) | [D-61] [D-122] [D-135] [D-145] [D-186] [call C85] [D-227] [D-232] |
| rel-combined-e2e | the release candidate manifest | the last combined trusted run did not pass on exactly this manifest. It can never be waived or forced | [D-169] [D-173] [D-175] [D-176] |
| rel-regression-passed | the regression suite in the Area Paths in scope | a case has no Pass in the last run on the release ref before the finish merges. A Skipped case is never a Pass. Or the suite holds no Ready e2e Test Case | [D-45] [D-91] [D-145] [D-171] |
| rel-sprints-closed | child sprints (Release kind only) | a child sprint is not Closed or Cancelled | [D-145] [call C67] |
| rel-production-bugs | open Severity 1 and 2 Production Bugs in the release's Area Paths | any is open, unless an approved Waiver names this release | [D-113] [D-96] |
| rel-untracked | commits on the release ref that no item, no accepted chore and no entry of the repo's bot allowlist covers (§6.7) | any exists | [D-121 R7] [D-146] [D-232] |
| rel-unverified-merge | commits on the release ref that came from an unverified merge (§6.7), in scope or not | the Verifier has not checked one, and the operator has not accepted it | [D-189] [D-121 R7] [call C97] |
| rel-hotfix-merged | Hotfix and Patch releases shipped after the release's branch point | one is not an ancestor of the release ref | [D-121 R7] |
| rel-scope-in-tag | scope items | an item's merge commit is not an ancestor of the release ref | [call C69] |

- An absence check passes when empty. A coverage check that is empty and applicable blocks Go (§8). [D-135] [D-22]
- The regression run is a test run under the Release's Test Plan, against the regression suite. [D-84] [D-91]
- Two release checks are never waived: rel-combined-e2e and rel-unverified-merge. Any other release check can be waived only through an approved Waiver that names the release and the check. [D-96] [D-176] [D-189] [D-203]
- rel-unverified-merge clears only by the Verifier's check of the merged range or the operator's acceptance of it. A Waiver never clears it, and AP-FORCE never clears it. [D-189] [D-203] [call C97] [D-227]
- rel-combined-e2e is never waived or forced. A failed or missing run means fix and re-run. [D-176]

### 6.7 Git events

- Git is fact, and Closed is frozen. A git event never edits a verdict and never reopens a Closed item. [D-121 R3]
- Four git events open a Bug (Severity 2, normal placement) and mark the item "regressed". They are a revert of a verified merge, a lost merge commit, a moved tag and a production rollback. Regressed counts as not delivered for release checks. [D-121 R3]
- After a release shipped, such a Bug joins the next release, and its notes say "reverted". [D-121 R3] [call C71]
- Every git event the server did not cause is journaled as a git event. [D-121 R3] [call C71]
- A git fact the mirror cannot observe (worktree identity, a ref that changed twice between fetches) is recorded as "unknown", never as proof. [D-171]
- A force-push or rewrite that drops many merge commits raises one Impediment for the operator. Per-item Bugs open after the operator triages it. The operator may import a commit map, and the server appends remap events without touching verdicts. [D-121 R3] [call C71]
- A tag removed or moved after Shipped: the release keeps its recorded tag commit. A tag-moved event and an advisory go to the operator. The hook refuses a re-tag of a used version on another commit. The server detects one and keeps the recorded commit. [D-121 R3] [call C71]
- Shared branches change only through an item's PR. [D-121 R7]
- A merge without a PR check pass is flagged "unverified merge". An operator-verified PR check is a pass. Closed then needs a Verifier check of the merged range. Nothing is reverted automatically. [D-121 R7] [D-185] [call C71]
- Go is blocked while any commit on the release ref came from an unverified merge, in scope or not (rel-unverified-merge). The block ends when the Verifier checks the merged range or the operator accepts it. [D-189]
- The server holds no forge write token. It detects and blocks Go, and it never prevents a merge. [D-189] [D-56] [D-134]
- The mirror detects a release tag pushed without a valid Go. The server marks the release "unapproved tag", except a tag that reads "Go lost in restore" (§6.5). The mark blocks its deploy record and the next Go in the same repos. The operator clears it: it accepts the tag or rolls the release back (§6.5). [D-209] [D-123] [call C121]
- An untracked commit on a shared branch blocks Go until the operator accepts it as a chore with a reason, or an item claims it. The Scrum Master reports it and the Planner proposes a match. A per-repo bot allowlist accepts bot commits. [D-121 R7] [D-146]
- A chore Task (§6.4.3) is an item, so its commits are tracked. An accepted chore (D-146) is a record for an untracked commit after the fact. [D-187] [D-146]
- The mirror also fetches on a timer. A connector ping only speeds it up. [call C71]
- When the mirror sees a new merge commit on a merge target, the server asks the Verifier for the trusted run (§7.3) on that commit. That run is the post-merge run of every item merged in it. [D-134] [call C71]
- A removed pull request branch closes the pull request, and the Verifier moves the item back to Active. A removed release branch is never abandoned by the server. It asks the operator to abandon or restore it. [call C66]
- A failed fetch, an expired deploy key, a forge API error or a down CI runner fails closed. Moves that read git or CI wait. The refusal names the boundary and the time of the last good contact. [D-121 R8] [call C71]
- The server reads pull request state from the forge API with a read-only token per repo. Connector events are hints only. [call C71]

### 6.8 Structure changes

- The Planner proposes backlog restructuring, and the main agent applies it, with no approval up to a daily cap. The operator sees every change in the daily report. [D-125] [D-199]
- The daily report shows each applied batch with a one-tap undo. The undo runs the inverse moves, each under its own rules. An inverse move that now fails is refused with a reason, as in a bulk edit. [D-199] [call C104]
- Each project has a daily cap on restructuring moves, 10 by default. One move is one item whose parent or Area Path changes. Rank and tag edits do not count. Above the cap, further moves wait for the operator's approval (AP-MOVE). [D-199] [call C104]
- Sealed members keep their membership. Closed items never move. A claimed item never changes repo. [D-125]
- Moving a story or Spike to another Feature, or a Feature to another Epic, changes only the parent link. Claim, branch, membership and scope stay. Feature suites and roll-ups recompute. [D-121 R11]
- The target container must be New, Approved or Active. A criterion that would lose its subject refuses the move. Merging Epics moves all children, then the empty Epic closes as Superseded. [D-121 R11] [call C83]
- Bulk edits are many single writes, each with its own rules and revision check. The result has one marker per item, including "refused" with a reason. [D-121 R11] [call C73]
- A container with live contents (parent, sprint, release, Area Path) retires only with a named target. An Area Path with live items is refused with "move or close these items first". [D-121 R11]
- Paths and iterations are referenced by id, so a rename changes a label. Branch names keep the item id. [D-121 R11]
- The server refuses an Area Path change while the item has an Active or Paused claim or a bound branch. The message says "split the item per repo, or close it and create one in the other repo". [D-125] [call C83]
- A story that needs two repos is split into one requirement story per repo, as D-80 splits per slice. The split record names its end-to-end criterion and the expected story per repo. [call C85]
- An end-to-end Acceptance Criterion on the Feature and rel-acs-met (§6.6) stop half a requirement from shipping. The combined trusted run on the candidate (§6.5) supplies its evidence. [D-122] [D-169] [D-175] [D-227]
- Items never move between projects. The operator may copy an item into another project, and the source closes with a reference. [D-121 R2] [call C83]
- Only To Do Tasks move to another parent. A Bug moves only in New or Deferred with no commits. Otherwise it is voided and filed again. A following Bug changes membership with its new parent. [D-121 R11] [call C83] [D-90]

### 6.9 First week: from an empty project to the first Closed story

1. The operator creates the project and links its repos. Each repo becomes an Area Path. It declares its test command, its test platform, the declared result adapter and the report paths (`../06-product-design/04-interfaces.md` F.5.1). The operator picks Flow or Sprint mode. [D-09] [D-73] [D-134] [D-151] [D-203]
2. The Analyst turns the brief into requirement stories with Acceptance Criteria, and opens an Issue[Question] for each gap. The Planner slices them into Epics and Features. [D-06] [call C85]
3. The operator approves the requirement stories of each Feature with their criteria in one AP-REQ. [D-83] [D-227]
4. The Planner sets estimates from per-kind defaults. The operator sets capacity in hours per member per day. [D-138] [D-51]
5. Sprint mode: the Release Manager creates the first Release, and the Planner creates the first sprint (Planned, at the project's sprint length). It moves the sprint to Planning when it proposes members. The operator seals it (AP-SEAL), and the Release becomes Active. Flow mode skips this step. [D-76] [D-83] [call C29] [D-164]
6. A consumer agent claims a story. The connector creates the branch and the worktree. The agent adds Tasks, each with a Test Case. [D-101] [D-104] [D-86]
7. The Verifier's trusted runs write Pass results. The agent opens a pull request and moves the story to Resolved. The Verifier checks the pull request, and the agent merges. [D-103] [D-105]
8. The post-merge run passes, and the Verifier moves the story to Closed. [D-103] [D-47]
