# Consumer agent: flows and sequence diagrams

Status: DRAFT, 2026-12-05. These diagrams feed the LLD (D-244) and the review page (D-243).
They draw only what the design rules. They decide nothing. Where no ruled text says what happens, a note reads "OPEN On" and the item is listed under "Open points" at the end.
Update 2026-12-05: D-252 (batch 5, `batch5.md`) is applied. Each OPEN note that a ruling settles is now the ruled step, cited (D-252, Pn) or (D-252, Xn). The open points that stay go to the LLD (D-252 Part C).

## How to read the diagrams

A consumer agent is the coding agent (Claude Code or OpenCode) that works in a linked repo on a consumer machine, with the product's connector installed.

| Participant | What it is |
|---|---|
| Operator | The one operator of the installation (G.2.1) |
| Host | Claude Code or OpenCode: it runs the model, the hooks, the question dialog and the MCP client |
| Agent | The model inside the host session |
| Connector | The plugin (Claude Code `taf`, or the OpenCode npm package), its hooks, and the local connector command. `connect` and `connect --reauth` are one module of it, shipped in the CLI (SP3 U1). The connector command, the upgrade command and the trusted CLI are one program: the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240 Q22, D-252) |
| Local state | Connector state and the local journal on the consumer machine, and the OS credential store that holds the approval token (SP3 3.1) |
| Keycloak | The identity provider. Every identity is a Keycloak identity (D-245 K1) |
| Server | SP1 on the home server: hook API, MCP tools, claims, approvals records, web UI API |
| Agents | SP2: main agent, approval service, Verifier, Scrum Master, Release Manager, Screener |
| Forge | The git forge that holds the repo and the pull requests |
| Other session, Next session | A second agent session, on this machine or another, that races, takes over or continues |
| Loop driver | The SP3 loop driver of the unattended loop (SP3 U12) |

Rules that hold in every diagram:
- Two paths. An arrow from Agent to Server whose label starts with "MCP" is a tool call that the host sends straight to the server over remote HTTP. It never passes through the connector (C.2.9, SP3 X5). Hook messages go Host to Connector to Server (F.4).
- Two credentials. The host MCP config holds no token. The connector command refreshes tokens and keeps its refresh credential in the OS credential store (D-252, P11). The approval credential sits in the OS credential store and travels only on `approval_capture` (G.2, D-248 C8).
- The server checks tokens offline. No diagram draws a Server to Keycloak arrow per call (D-245 K1).
- Deny texts and notices are controlled English with rule codes (SP3 U14).

Marks in message text:
- `[spike Sn]`: the step depends on host behaviour that spike Sn of H.4 must prove.
- `[hands-on test]`: `host-facts.md` says the docs do not settle it.
- `OPEN On`: no ruled text says what happens.

Short source names: PD = `../06-product-design/` (C = `01-architecture.md`, D = `02-capability-map.md`, E = `03-agents-and-access.md`, F = `04-interfaces.md`, G = `05-quality-security-ops.md`, H = `06-roadmap.md`). PM = `../01-process-model/`. SP3 = `../08-subprojects/sp3-connectors.md`. FL = `../08-subprojects/00-flow-register.md`. Evidence (never a ruling): `host-facts.md`, `views-blind.md`, `../11-constraints/consumer-mechanics-tamheed.md`.

## Flow 1: Install and connect

Purpose: put the connector on a consumer machine, enrol its two credentials, and link the repo to a project with its intake. Covers the five entry paths of D-59.

```mermaid
sequenceDiagram
    participant OP as Operator
    participant HO as Host
    participant CN as Connector
    participant LS as Local state
    participant KC as Keycloak
    participant SV as Server
    OP->>SV: open the add a machine screen in the web UI
    SV-->>OP: the connect command
    OP->>CN: run connect in the repo
    CN->>CN: detect hosts and frameworks
    CN->>KC: device code request, MCP client [spike S17]
    KC-->>CN: device code and one-time user code
    CN-->>OP: show the one-time code, no token text
    OP->>SV: approve the code on the signed-in web page
    CN->>KC: poll for the token
    KC-->>CN: MCP credential
    CN->>KC: device code request, approval client [spike S17]
    Note over CN,KC: Same steps for the approval client. Two separate Keycloak clients (D-248 C8)
    KC-->>CN: approval credential
    opt one client fails to enrol
        Note over CN,SV: The machine stays not linked until both clients enrol. Cancel or expiry revokes the clients that did enrol (D-252, P15)
    end
    Note over CN,SV: Enrolment also returns the server epoch (D-248 C8)
    Note over CN,SV: OPEN O1: which answer carries the epoch at enrolment
    CN->>LS: approval credential into the OS credential store
    CN->>LS: refresh credential into the OS credential store (D-252, P11)
    Note over CN,HO: The host MCP config holds no token (D-252, P11)
    CN->>LS: server address, highest epoch
    CN->>CN: propose detected intake values
    Note over CN: Builder's SP3 U29
    CN-->>OP: test command, platform, adapter, report paths
    OP-->>CN: confirm values, path lists, trust choice
    CN->>LS: keep the pending link operation id
    CN->>SV: repo link request with intake and operation id
    SV-->>OP: link approval request in the web inbox
    OP->>SV: approve the link
    SV->>SV: create the repo's standing Chore enabler
    SV-->>CN: link approved
    alt Claude Code
        CN->>HO: pointer of 3-5 lines in CLAUDE.md
        CN->>HO: enable plugin taf at project scope
    else OpenCode
        CN->>HO: pointer of 3-5 lines in AGENTS.md
        CN->>HO: npm plugin with an exact version
    end
    Note over CN,HO: Host memory that the connector writes is the pointer, the promoted lesson files and one rules file per host. Never auto memory, other instruction files, global files or user text. It never reads or scans private host memory (D-252, P4)
    Note over CN,HO: The rules file is committed beside the pointer and protected, D-132 class one: every change needs the operator's approval and rides in the upgrade approval. A user edit stops and shows the drift (D-252, L2)
    CN->>SV: acknowledge the applied protected-file change
    CN->>LS: repo-to-project map, clear the pending link
    opt link interrupted
        CN->>SV: same request with the same operation id
        SV-->>CN: one approved link, one Chore enabler
    end
    opt intake has no test command, platform, adapter or paths
        SV-->>OP: repo linked, its items cannot close
    end
    opt machine cannot run the repo test platform
        SV-->>OP: linked, verification blocked until a runner registers
    end
    opt link denied, code expired, or server unreachable
        Note over CN,SV: OPEN O2: no ruled outcome for these cases
    end
    Note over OP,SV: Entry paths greenfield, adopt, tamheed import, extra repo, second machine
    Note over OP,SV: OPEN O3: which steps each entry path skips
```

Notes:
- Adopt is deferred: the Analyst runs a normal intake on the repo instead (D.3.5 M-28). The tamheed import path continues in flow 17.
- The committed footprint is only the pointer and the plugin enable. Tokens and the server address stay per machine, with no absolute paths in committed files (D-59, D.3.5 P-24).
- The connector reaches the server on localhost by default, and on the private network address only when remote access is on (D-248 C9).

Sources: SP3 1.1 (`connect` and onboarding, MCP and A2A reach), SP3 6.1, SP3 U2, U29; C.2.9; F.8 Tokens, F.8 Projects and repos, F.8 Connectors; G.2 rules; FL-28, FL-72; D-59, D-134, D-187, D-203, D-218, D-240 (Q8, Q22), D-241 (R1), D-245 (K1, S5, U3), D-248 (C8, C9), D-252 (X2, P4, P11, P15).

## Flow 2: Start or resume a session

Purpose: orient the agent. Each host session start runs the contract test, checks the epoch and the floors, and injects the brief.

```mermaid
sequenceDiagram
    participant HO as Host
    participant AG as Agent
    participant CN as Connector
    participant LS as Local state
    participant SV as Server
    alt Claude Code
        HO->>CN: SessionStart hook, startup resume clear compact fork
    else OpenCode
        HO->>CN: plugin setup at session start [hands-on test]
        Note over HO,CN: OpenCode has no start or resume hook
        Note over HO,CN: The first tracked action of each new session waits until it is initialized: brief, contract test, epoch read (D-252, P10) [spike S22]
    end
    CN->>LS: read repo map, cached levels, highest epoch
    CN->>CN: map worktree by git common dir, else remote URL
    opt repo not linked
        Note over CN: OPEN O4: what the connector does in an unlinked repo
    end
    CN->>CN: trusted CLI checks the connector package against the signed list, when the start hook runs it. On OpenCode it runs in the P10 initialization of each session (D-252, P9, P10)
    opt package mismatch or signed data missing
        SV-->>CN: session quarantined until a repair (D-252, P9, P8)
    end
    CN->>SV: contract_report: scope, connector and host version
    alt user-scope install
        SV-->>CN: refused, user-scope install
    else enforcement-hook self-check failed, or no report before the first tracked write
        SV-->>CN: session quarantined: claims and writes refused, reads, repair, handoff and rescue push open (D-252, P8)
    else host version not in the floor table, host build older than its floor, or a rollback to an old build
        SV-->>CN: session quarantined on the server, not soft enforced (D-252, L1, P6, P8)
    else contract test failed or unclear
        SV-->>CN: chat approval off for this session, web stays
    else contract test passed
        SV-->>CN: chat approval on for this session
    end
    CN->>SV: drift_report with the drift hash
    opt protected files changed without approval
        SV-->>CN: drift event, brief shows the drift
    end
    opt OpenCode change the connector cannot block [spike S3]
        SV-->>CN: tracked work stops until the operator approves
    end
    opt config outside the repo changed
        SV-->>CN: drift shows in the brief and on the health screen
    end
    CN->>SV: session_start with connector version
    alt server answers
        SV-->>CN: brief, levels, contract status, settings, epoch
        alt epoch lower than highest seen
            CN->>CN: refuse this server before any write
        else epoch equal or higher
            CN->>LS: store highest epoch, levels, last good contact
        end
        CN->>LS: apply connector and repo settings
        Note over CN,SV: OPEN O5: message that reports settings applied
    else server unreachable
        CN->>LS: read cached unreachable level
        Note over CN,LS: No cache means block. Then flow 12
    end
    alt Claude Code
        CN-->>HO: brief on stdout, at most 10,000 chars [spike S25]
    else OpenCode
        CN-->>HO: brief into session instructions [hands-on test]
    end
    HO->>AG: brief in context
    AG->>HO: first MCP tool call
    HO->>SV: MCP call with session id and version headers [spike S14]
    alt headers reach the server
        SV->>SV: bind call to host session and connector version
    else probe failed on this host
        AG->>SV: MCP claim tools carry the session id from the brief
        SV-->>AG: refused if no open session of this token has it
    end
    opt connector below the project floor
        SV-->>AG: claims, writes, chat approvals refused. Reads open
    end
    opt call from an older tool listing [hands-on test]
        SV-->>AG: tools changed, restart the host session
    end
    opt no report from this connector
        SV->>SV: enforcement unknown since last contact
    end
```

Notes:
- F.4 rules no order between `contract_report`, `drift_report` and `session_start`. D-250 B4-6 only needs the contract result before the brief, because the brief says whether chat approval is on. The diagram draws no more order than that.
- The brief holds the current item, obligations, approved lessons, notices, the last handoff, sub-agent nudges, the quarantine reason, repair and local-write limit (D-252, L1, P8), "chat approval off", drift, worktrees kept for unpushed commits, repos that show "blocked", and rescue refs for a new owner (F.2.1 `brief_read`, FL-45, PM 6.4.2, SP3 5).
- A quarantined session's Active claim is paused. The brief says why, how to repair, and that SP1 cannot stop local file and git writes on that machine. A failed chat-capture check alone only turns chat approval off (D-252, P8).
- Quarantine is per session id: a new session that passes its checks starts clean. Missing or unverifiable proof keeps the quarantine, also under a new session id. SP1 takes the package check result from the trusted CLI's own check, bound to the session, not from the connector's report (D-252, P8, P9).
- The output form of the brief and the install-scope precedence are hands-on tests on the pinned host versions. The user-scope refusal holds whichever wins (D-252, X6, spike S25).
- The 10,000-character cap and "no start hook on OpenCode" are host facts (host-facts 2). The tamheed field saw JSON `additionalContext` fail where plain stdout worked (consumer-mechanics-tamheed 3). Evidence only.
- On OpenCode, the S3 fallback applies: when the connector cannot block a protected-file change, the drift hash catches it at session start and before a commit, and tracked work stops until the operator approves (D-250 B4-3).
- A session that resumes in Claude Code may use the tool descriptions in its transcript (host-facts 4, Needs a hands-on test).

Sources: F.4 (`session_start`, `contract_report`, `drift_report`), F.2 common contract, F.11; C.2.9; PM 9.2; SP3 1.1 (Contract checks, Client-side fencing, Protected files), SP3 5, SP3 U4, U5, U8; FL-13, FL-35, FL-45, FL-54; H.4 S3, S14, S22, S25; D-121 R8, D-171, D-178, D-240 (Q1, U4, U8), D-241 (U4), D-245 (U3), D-248 (G29), D-250 (B4-3, B4-6), D-252 (X6, P6, P8, P9, P10, L1).

## Flow 3: Compaction and handoff

Purpose: keep the work going across a compaction. The connector asks for a handoff, and the next brief shows it.

```mermaid
sequenceDiagram
    participant HO as Host
    participant AG as Agent
    participant CN as Connector
    participant SV as Server
    alt Claude Code
        HO->>CN: PreCompact hook, auto or manual
    else OpenCode
        HO->>CN: compaction hook
    end
    CN->>SV: handoff message with claim id
    alt a handoff is stored
        SV-->>CN: stored
    else none stored
        SV-->>CN: request to write one
        opt host lets the hook ask the agent [hands-on test]
            CN-->>HO: ask the agent for a handoff
            HO->>AG: write a handoff now
            AG->>SV: MCP handoff_write
            SV-->>AG: stored
        end
    end
    HO->>HO: compact the context
    opt no handoff arrived
        SV->>SV: write a handoff from the event journal
    end
    alt Claude Code
        HO->>CN: SessionStart hook with source compact
        CN->>SV: session_start
        SV-->>CN: brief with the latest handoff
        CN-->>HO: brief on stdout
    else OpenCode
        Note over HO,CN: OPEN O6: how the new brief arrives after compaction
    end
    HO->>AG: brief and handoff in the new context
```

Notes:
- Claude Code: `PreCompact` stdout becomes instructions for the summary, and context that hooks added is summarized with the rest. OpenCode keeps the system prompt, the summary and about 15k recent tokens (host-facts 3). These facts are why the brief comes again after compaction.
- Evidence only: tamheed capped a handoff at 25 lines and 4,000 characters, and saw lines carried word for word through eight handoffs (consumer-mechanics-tamheed 6).

Sources: F.4 (`handoff`, `session_start`), F.2.5 `handoff_write`; C.2.9 Handoff row; D.3.3 P-09; SP3 1.1 Handoff; SP3 5 (Session ends with no handoff); SP3 7 Handoff test; D-42; host-facts 2, 3.

## Flow 4: Pick and claim, with worktree setup

Purpose: take one item with one atomic claim, then bind its branch and worktree on this machine.

```mermaid
sequenceDiagram
    participant AG as Agent
    participant AG2 as Other session
    participant CN as Connector
    participant LS as Local state
    participant SV as Server
    AG->>SV: MCP whats_next
    SV-->>AG: next workable item with the reason
    opt verification queue older than its target
        SV-->>AG: advice to wait or help clear the queue
    end
    AG->>SV: MCP claim_take the item
    AG2->>SV: MCP claim_take the same item
    SV->>SV: one active claimer per item, atomic
    SV-->>AG2: refused, the item is claimed
    alt refused
        SV-->>AG: refused with the rule and a next step
        Note over AG,SV: Active claim held, predecessor open, switch not passed, or floor
    else granted
        SV-->>AG: claim id, lease, bound branch, worktree name
        Note over AG,CN: OPEN O7: what starts the worktree setup after claim_take
        CN->>CN: create or reuse the bound branch
        CN->>CN: create the worktree for the item [spike S6]
        alt setup done
            CN->>SV: worktree setup ack, claim id, worktree id, machine
            SV-->>CN: acknowledged
            CN->>LS: store claim id and worktree
            Note over AG,CN: Tracked writes wait until the session works in that worktree and its write targets are checked (D-252, P18)
            opt host cannot move the session into the worktree
                Note over AG,CN: The operator starts a new session in the worktree folder. It takes over the claim by P12. In the loop a failed restart parks the work (D-252, P18)
            end
        else setup fails or the ack is lost
            CN->>SV: retry with the same claim id
            SV-->>CN: same claim, never a second claim
            Note over CN,SV: Incomplete setup shows and is reconciled before a takeover
        end
    end
    opt a hook check names a lost-window claim
        SV-->>CN: claim unknown after restore, claim again
        AG->>SV: MCP claim_take the same item
        SV-->>AG: new claim binds the existing branch
        Note over CN: Worktree reuse is Builder's SP3 U20
    end
```

Notes:
- The refusal reasons in the note are the ruled ones: one active claim per session, an open predecessor that merges code, a connector switch that has not passed, and a connector below the project floor (PM 6.4.1, SP3 5, F.2).
- At the first claim the claimer may name an existing branch, which becomes the bound branch (PM 6.4.3).
- The worktree setup acknowledgment is the only way the connector learns the claim id (D-240 U6, D-250 B4-2). Windows worktrees and long paths are spike S6.
- Several host sessions on one machine: each is recorded under the machine actor and holds at most one code claim, and each code claim binds its own worktree. Assignment claims have no branch or worktree and never block a session (D-49, PM 6.4.1). A write from a session that does not hold the claim is refused by the session id. Where no trustworthy session id exists, tracked writes are refused (D-252, X8, read with D-192 B3).
- A missing or broken worktree is repaired without switching the main checkout (D-252, P18).

Sources: F.2.2, F.2.4, F.4 (worktree setup acknowledgment); PM 6.4.1, 6.4.3; C.2.9 worktree bullets; SP3 1.1 (Worktrees, Lost-window claims); SP3 5 (Worktree setup fails, Lost-window claim, Connector switch not yet passed); SP3 U6, U20, U21; H.5 H5-12; H.4 S6; FL-02, FL-04, FL-34; D-102, D-104, D-106, D-202, D-218, D-234, D-240 (U6), D-250 (B4-2), D-252 (X8, P18).

## Flow 5: Edit or run a shell tool under the hooks

Purpose: the hard block. Every edit, write, commit, push, merge or tag asks the server first, and the result is recorded after the tool runs.

```mermaid
sequenceDiagram
    participant AG as Agent
    participant HO as Host
    participant CN as Connector
    participant SV as Server
    AG->>HO: edit, write or shell tool call
    alt Claude Code
        HO->>CN: PreToolUse hook
    else OpenCode
        HO->>CN: permission evaluate or execute.before [spike S3]
    end
    CN->>CN: classify paths with the repo path lists
    Note over CN: OPEN O8: how a shell command is classified
    opt compound shell command that the classifier cannot read
        CN-->>HO: refused in a tracked session (D-252, P13)
    end
    opt host path that hooks cannot see and that can write files or git refs
        Note over HO,CN: Turned off where the host allows it and checked at each session start. Else the session is read-only for tracked work (D-252, P13) [spike S26]
        Note over CN,SV: The classifier is the connector's pre_tool. Where the path cannot be turned off, SP1 refuses the session's tracked server operations. The brief says local file and git writes on that path are not stopped (D-252, P13)
    end
    CN->>SV: pre_tool with claim id, paths, branch, worktree
    alt docs, specs or plans
        SV-->>CN: allow, no active item needed
    else source path, Active claim, bound branch and worktree
        SV-->>CN: allow
    else no active item
        SV-->>CN: deny, no active work item
    else unbound branch, integration branch, main, other worktree
        SV-->>CN: deny with the rule and a next step
    else hook script, connector setting or MCP file
        SV-->>CN: deny unless the operator approved the change
    else pointer section with an active item
        SV-->>CN: allow
    else claim not Active
        SV-->>CN: allow only the four listed writes
    else claim paused for membership
        SV-->>CN: deny new edits, a merge waits
    else bound branch renamed
        SV-->>CN: deny, rename the branch back to #lt;name#gt;
    end
    opt bound branch removed by hand
        CN->>CN: recreate it from the worktree or pinned commits
    end
    opt commit on OpenCode when the connector cannot block [spike S3]
        CN->>SV: drift_report before the commit
        SV-->>CN: tracked work stops until the operator approves
    end
    alt allow
        CN-->>HO: allow
        HO->>HO: run the tool
    else deny
        CN-->>HO: deny text in controlled English
        HO->>AG: refusal with rule code and next step
    end
    opt hook crashes or times out on a fail-closed host
        alt Claude Code
            HO->>HO: blocks, onFailure block on every enforcement hook (D-252, X3) [spike S24]
        else OpenCode
            HO->>HO: blocks only if spike S3 passes [spike S3]
        end
        Note over CN,HO: The deny names the boundary and the last good contact
    end
    opt host build not proved fail-closed, older than its floor, or not in the floor table
        SV-->>CN: session quarantined on the server, claims and tracked writes refused (D-252, L1, P6, P8)
        Note over CN,HO: The brief gives the reason, the repair and the local-write limit
    end
    HO->>CN: post-tool event with the result
    CN->>SV: post_tool
    SV-->>CN: progress facts and active hours
```

Notes:
- The four writes a non-Active claim allows: the merge of the head that passed (`Verifying`), the claimer's close of a chore Task after the post-merge pass, the handoff write, and for a Paused or Expired claim docs plus one push to the rescue ref (PM 6.4.2).
- A Claude Code hook fails open unless it sets `onFailure: "block"` (host-facts 1). The connector sets it on every Claude Code enforcement hook. A per-host contract test proves denial, timeout, crash and a missing registration on each supported version. A version that fails is left out of the published floor table (D-252, X3).
- On both hosts a host deny rule wins over a hook allow (host-facts 9). On OpenCode, if S3 fails, the failing version is left out of the floor table and its sessions are quarantined on the server (D-252, L1, P6), and the drift hash catches protected-file changes at session start and before a commit (D-250 B4-3).
- Agent hours are the sum of gaps between hook events, each gap capped at 5 minutes, booked to the session's active claim. Hours after the lease ran out count for nobody (F.4, PM 6.4.2).

Sources: F.4 (`pre_tool`, `post_tool`, contract bullets); PM 6.4.2, 6.4.3; C.2.9 Hard block row; SP3 1.1 (Hard block, Protected files and drift, Bound-branch repair); SP3 5 (Hook on a fail-closed host, Host version whose enforcement hooks are not proved fail-closed, Non-Active claim, Claim paused for membership, Bound branch removed or renamed, Protected file changed); SP3 U9, U10, U14; H.4 S3; FL-11; D-10, D-29, D-57, D-70, D-101, D-104, D-119, D-121 (R4, R8), D-132, D-240 (U9, U10, U14), D-250 (B4-3), D-252 (X3, P13); H.4 S24, S26; host-facts 1, 9.

## Flow 6: Record work and evidence

Purpose: write items and evidence with revision checks and request ids, push at each progress event, and let the mirror pin the commits.

```mermaid
sequenceDiagram
    participant AG as Agent
    participant HO as Host
    participant CN as Connector
    participant SV as Server
    participant FG as Forge
    AG->>SV: MCP item_update with read revision, claim id and the client's high-water epoch (D-252, P5)
    alt server epoch lower than the high-water epoch
        SV-->>AG: refused, fenced (D-252, P5)
    else session does not hold the claim
        SV-->>AG: refused by the session id (D-252, X8, read with D-192 B3)
    else item changed since the read
        SV-->>AG: refused, stale revision
        AG->>SV: MCP item_get, then write again
    else claim not Active
        SV-->>AG: refused, not one of the four listed writes
    else accepted
        SV-->>AG: marker updated or unchanged
    end
    AG->>SV: MCP item_create with a request id
    alt repeat of the same request id
        SV-->>AG: the first item again
    else reserved id range used up
        SV-->>AG: id reservation needs the backup destination
    else created
        SV-->>AG: marker inserted
    end
    opt reply of an MCP write lost
        AG->>SV: next call with the same request id
        SV-->>AG: reconciled, never reported as not sent (D-252, P5)
    end
    AG->>HO: git push of the bound branch
    Note over AG,CN: The push passes the flow 5 pre_tool check first
    HO->>FG: push
    alt push fails
        Note over HO,FG: OPEN O9: what is recorded for a failed push
    else push done
        HO->>CN: post-tool event
        CN->>SV: git_ping pushed
        SV-->>CN: fetch scheduled
        SV->>FG: mirror fetch, pin the evidence commit
    end
    AG->>SV: MCP evidence_add, progress, commit, PR or doc
    AG->>SV: MCP verdict_report
    SV-->>AG: stored as agent-reported, never counts for Closed
    opt host exposes its model spend
        CN->>SV: host-spend observation with a version
    end
    opt Superpowers or ECC output
        CN->>SV: write tools under the connector actor
        Note over CN,SV: Adapter triggers are Builder's SP3 U25
    end
```

Notes:
- The server sees only pushed commits. A worktree breach stays unknown to it (C.6 notes).
- MCP writes go around the connector, so the server is the wall: it fences by the epoch and the session id and enforces each tool's claim rules. Hooks also see MCP tool calls where the host fires them, as a second wall (D-252, P5, spike S23).
- With no spend from the host, cost reads "Tamheed Agile Factory only". Spend that fits no single item shows as "unattributed host spend" (F.4, D-241 R13).

Sources: F.2 common contract, F.2.3, F.2.5, F.4 (`git_ping`, host-spend observation); PM 6.4.2, 6.4.3; C.6; SP3 1.1 (Progress, hours and host cost, Framework adapters); SP3 4 (FL-03, FL-05); SP3 U25, U26; FL-03, FL-05, FL-59; D-31, D-56, D-59, D-107, D-141, D-236, D-240 (Q19), D-241 (R13), D-252 (X8, P5); H.4 S23; call C73.

## Flow 7: Wait, heartbeat, pause and takeover

Purpose: keep an Active claim alive, also while the session waits for the operator, and show what happens when it pauses, expires or is taken over.

```mermaid
sequenceDiagram
    participant OP as Operator
    participant AG as Agent
    participant HO as Host
    participant CN as Connector
    participant SV as Server
    participant AG2 as Other session
    loop every 5 minutes while the claim is Active
        CN->>SV: heartbeat with claim id
        SV-->>CN: new lease of 30 minutes
    end
    Note over CN,SV: Heartbeats go on while the session waits for the operator
    Note over CN: A helper process per host session sends it. It renews only while it can prove its session owns the claim, else it stops and the lease runs out (D-252, P16) [spike S27]
    opt claim is Verifying
        Note over CN,SV: No heartbeat. A Verifying claim never expires
    end
    alt server outage
        SV->>SV: leases freeze
    else client outage, no heartbeat in the lease
        SV->>SV: claim Expired, it never revives
    end
    opt claim Paused
        AG->>SV: MCP claim_resume when the item is workable
        SV-->>AG: Active with one fresh lease
    end
    opt claim Paused or Expired
        AG->>SV: MCP handoff_write, allowed
        AG->>HO: docs edits and one rescue push
        HO->>CN: pre-tool
        CN->>SV: pre_tool for rescue/#lt;ID#gt;/#lt;claim id#gt;
        SV-->>CN: allow this one push and docs
    end
    alt takeover after expiry
        AG2->>SV: MCP claim_take the same item
        SV-->>AG2: new claim, same branch, last handoff
        Note over AG2,SV: The new owner's brief lists the rescue ref
    else loop picker meets an Expired claim
        SV->>SV: the picker waits one more lease first
    else operator ends the claim with a reason
        OP->>SV: stop the claim, the branch stays
        SV-->>AG2: takeover allowed at once
    end
    opt operator revokes the connector token
        OP->>SV: revoke the token
        SV->>SV: actor claims Ended, reason Revoked
        CN->>SV: next hook check
        SV-->>CN: refused, fenced work
    end
    AG->>HO: push the branch before the release
    AG->>SV: MCP claim_release
    SV-->>AG: handoff stored, claim released
```

Notes:
- A claim pauses when its item is Resolved (until the PR check reports), for membership, or when a revoke takes away its basis (PM 6.4.1, PM 9.1). A Paused claim with no heartbeat in its fresh lease expires.
- Lease 30 minutes and heartbeat every 5 minutes (D-237 SP1 U11). A small helper process per host session sends the heartbeat and runs the drift timer, with no machine-wide daemon. Fallback if the helper fails: no timer, and the lease runs out during a long idle time (D-252, P16, spike S27).
- After a revoke the items stay open for takeover with the journal handoff (PM 6.4.1).

Sources: F.2.4, F.4 `heartbeat`; PM 6.4.1, 6.4.2, 9.1; SP3 1.1 Heartbeat; SP3 5 (Non-Active claim, Claim paused for membership, Token revoked); SP3 U22; G.2 rules; FL-04, FL-11; D-102, D-119, D-121 (R4, R5, R6), D-192, D-203, D-237 (SP1 U11), D-250 (B4-23), D-252 (P16); H.4 S27; call C65, C109.

## Flow 8: Ask the main agent or propose feedback

Purpose: the agent talks to the main agent through the one bridge tool, and proposes product feedback that only the operator can file.

```mermaid
sequenceDiagram
    participant OP as Operator
    participant AG as Agent
    participant SV as Server
    participant AGS as Agents
    AG->>SV: MCP ask_main_agent, task type and text
    SV->>AGS: create the same task an A2A client creates
    alt agent queue full
        AGS-->>AG: agent queue full, retry time, last good contact
    else reply at once
        AGS-->>AG: text, item ids or proposed actions
    else longer task
        AGS-->>AG: task id
        loop until completed, failed, canceled or rejected
            AG->>SV: MCP task_status with the task id
            SV->>AGS: tenant and actor checked again
            AGS-->>AG: state and output
            opt input-required
                AG->>SV: MCP task_reply with text
                Note over AG,AGS: A task reply is never an approval
            end
        end
    end
    Note over AG,AGS: OPEN O10: how long a session waits on a bridge task
    AG->>SV: MCP feedback_propose
    SV-->>AG: Outbound Feedback item in Proposed
    AGS->>AGS: Screener screens the text, builds the bundle
    OP->>SV: AP-FILE in the web UI with a fresh sign-in
    SV->>SV: send the approved exact text with a request id
```

Notes:
- Task types are `converse`, `intake`, `plan` and `explain`. Approvals go only through F.4 capture or the web (F.3).
- AP-FILE is web only and binds a hash of the exact text (PM 9.1). The feedback server flow itself belongs to SP7 (F.9).

Sources: F.2.6, F.2.7, F.2.8 (`screen_text`, `bundle_build`), F.3; F.9 Report; PM 9.1; G.2.1 Fresh sign-in; FL-06, FL-07; D-07, D-16, D-26, D-37, D-63, D-68, D-121 (R8, R14), D-171, D-237, D-246.

## Flow 9: Approve in chat with the 12-hour machine delegation

Purpose: the operator answers an approval in the host dialog. The hook captures the answer. The server accepts it only with the operator's live delegation for this machine and an exact match of the question.

```mermaid
sequenceDiagram
    participant OP as Operator
    participant HO as Host
    participant AG as Agent
    participant CN as Connector
    participant LS as Local state
    participant KC as Keycloak
    participant SV as Server
    participant AGS as Agents
    Note over CN,SV: Flow 2 set chat approval on or off for this session
    OP->>SV: grant the 12-hour delegation for this machine in the web UI, after a fresh sign-in (D-252, P2)
    Note over OP,SV: The server keeps it. Nothing on the machine holds it. It ends at 12 hours, at sign-out in the web UI, or by a revoke on the machine's screen (D-252, P2)
    AGS->>SV: approval_request, code, items, hashes, question
    SV->>SV: store the request and the text hash
    SV-->>OP: the request shows in the web inbox
    alt chat approval off for this host or session
        SV-->>AG: brief says use the web inbox
    else chat approval on
        AGS-->>AG: question text by the brief or the bridge reply
        AG->>HO: host question tool with the question
        HO->>CN: pre-tool on the question tool [spike S4]
        CN->>SV: pre_tool with request id and text hash
        alt answers already filled in
            SV-->>CN: deny
        else no live delegation, a web-only request type, or the pre-check fails or times out
            SV-->>CN: deny, the question goes to the web inbox (D-252, P2)
        else id, text or choices differ from the request
            SV-->>CN: deny, the request goes to web approval
        else match
            SV-->>CN: allow
            HO->>OP: question dialog
            OP-->>HO: answer
            alt Claude Code
                HO->>CN: PostToolUse with the answer [spike S4]
            else OpenCode
                HO->>CN: form reply event [spike S4]
            end
            alt timeout answer or unknown answer shape
                CN->>CN: refuse the capture
            else known shape
                CN->>LS: read approval token from the OS store
                CN->>SV: approval_capture, id, answer, hash, token
                alt no live delegation for this machine
                    SV-->>CN: refused, approval waits in the web inbox
                else sign-out, revocation or text mismatch
                    SV-->>CN: refused, question goes to the web inbox
                else request Stale, Void or Late
                    SV-->>CN: recorded, never applied
                else no request id
                    SV-->>CN: refused
                else live request and first answer
                    SV-->>CN: Accepted
                    SV->>AGS: apply the approved move
                end
            end
        end
    end
    opt operator answers in the web inbox first
        OP->>SV: answer with the web session
        SV->>SV: web answer wins, a later chat answer is Late
    end
```

Notes:
- Chat approval is off when the contract test failed or was unclear in this session, on a host build below its floor (its sessions are quarantined, D-252 L1), with a connector below the project floor, or when spike S4 fails for that host (F.4, F.11, SP3 5, H.4 S4). It is also off on a host and operating system where a model-run command can read the approval credential or call the capture path without the operator, or where that is unproved (web approval only). If it fails everywhere, chat approval returns to the operator for a redesign (D-252, P14, spike S4).
- The pre-check is not the authorization. At capture the server checks again the machine, the request, its type, the choices, the revision and the delegation (D-252, P2).
- A Stale answer is re-asked with a diff. A Late answer shows with a revoke action. Approvals never queue offline, never time out and are never auto-answered (PM 9.1).
- The delegation carries only the operator's own answers. It never lets an agent approve, and an agent-sent "approved" flag is never proof (D-248 C4, SP3 6.1).
- Claude Code capture rests on PostToolUse behaviour that is observed, not documented. OpenCode capture is inferred (C.2.9, D-74).

Sources: C.2.7, C.7; F.4 (`approval_capture`, `pre_tool`, contract bullets); PM 9.1; G.2, G.2.1 Chat delegation; SP3 1.1 Chat approval capture; SP3 5 (capture rows); SP3 6.2 (T-03 to T-06); SP3 U3, U7, U18; H.4 S4; FL-12, FL-73; D-12, D-16, D-26, D-34, D-74, D-121 R6, D-171, D-240 (U7, B4), D-245 (K6), D-248 (C4, C8), D-250 (B4-6), D-252 (P2, P14).

## Flow 10: Verify and merge, seen from the consumer

Purpose: the consumer side of PD C.6. The agent opens the PR and merges its own PR only when the head has a PR pass.

```mermaid
sequenceDiagram
    participant AG as Agent
    participant HO as Host
    participant CN as Connector
    participant SV as Server
    participant AGS as Agents
    participant FG as Forge
    AG->>SV: MCP run_request at the branch head
    SV-->>AG: trusted run result
    AG->>SV: MCP item_move Task to Closed under rule T
    AG->>FG: open the pull request
    AG->>SV: MCP item_move story to Resolved
    SV->>SV: claim Paused, reason resolved
    SV->>AGS: PR check request to the Verifier
    alt PR check fails
        AGS->>SV: fail
        SV->>SV: claim back to Active
    else Verifier cannot run
        Note over SV: Operator-verified PR check counts. Inspection record never
    else PR check passes
        AGS->>SV: pass bound to the head commit
        SV->>SV: claim to Verifying
    end
    opt agent must push again before the merge
        AG->>SV: MCP claim_resume
        SV-->>AG: Active again, the PR check is void
    end
    AG->>HO: merge the pull request
    HO->>CN: pre-tool merge
    CN->>SV: pre_tool merge with claim id and head
    alt head has a PR pass
        SV-->>CN: allow
        HO->>FG: merge into the merge target
        HO->>CN: post-tool merge
        CN->>SV: git_ping merged
        SV->>FG: fetch the merge commit
        SV->>AGS: post-merge run request
        alt post-merge run fails
            SV->>SV: owner claim back to Active
            Note over SV: A later failing merge waits, blocked by the first failure
        else run passes, story
            AGS->>SV: Verifier moves the story to Closed
            SV->>SV: claim Ended at Closed
        else run passes, chore Task
            AG->>SV: MCP item_move chore Task to Closed
            Note over AG,SV: The one more write a Verifying chore claim allows
        end
    else head without a PR pass
        SV-->>CN: deny the merge
    end
    opt Verifying claim stalls for 24 hours
        AGS->>SV: Scrum Master lists it as waiting
        Note over AGS,SV: The operator ends it. A takeover binds the same branch
    end
```

Notes:
- Parallel merge failure (H5-08): the item of the first failed merge commit owns the fix under its own claim. If the owner's session holds another Active claim, the returned claim stays Paused until the owner resumes it (PM 6.4.1).
- A stalled takeover starts `Verifying` while the head keeps its PR pass, else Active. The merge hook still refuses a head with no PR pass (H5-16).
- A `Verifying` claim is not the session's active claim, so the session may claim a new item at once (PM 6.4.1).

Sources: C.6; F.2.4, F.2.5, F.4 (`pre_tool`, `git_ping`); F.2.8 (`pr_check_record`, `inspection_record`); PM 6.4.1, 6.4.3; SP3 1.1 Merge gate; SP3 7 (H5-08, H5-16); H.5; FL-04, FL-05, FL-11; D-103, D-105, D-108, D-121 (R5, R7), D-185, D-187, D-192, D-203, D-210; call C94, C107, C109, C122.

## Flow 11: Stop, crash and recover

Purpose: end a session cleanly when possible. Otherwise the server writes the handoff, the lease runs out, and the next session continues from the journal.

```mermaid
sequenceDiagram
    participant AG as Agent
    participant HO as Host
    participant CN as Connector
    participant LS as Local state
    participant SV as Server
    participant AG2 as Next session
    alt clean stop with release
        AG->>HO: push the branch before the release
        AG->>SV: MCP claim_release
        SV-->>AG: handoff stored, claim released
    else stop with the claim kept
        alt Claude Code
            HO->>CN: Stop hook
            CN->>SV: handoff message
            SV-->>CN: stored, or request to write one
            CN-->>HO: ask the agent for a handoff
            AG->>SV: MCP handoff_write
        else OpenCode
            Note over HO,CN: No stop event in the docs [hands-on test]
        end
    else crash or kill
        Note over HO,CN: No hook runs, heartbeats stop, the lease runs out
    end
    opt no handoff arrived
        SV->>SV: write a handoff from the event journal
    end
    opt an MCP write was cut off
        AG2->>SV: same write with the same request id
        SV-->>AG2: the first result, no second effect
    end
    opt records not yet acknowledged
        CN->>LS: keep them in the local journal
        Note over CN,LS: They replay at the next contact, flow 12
    end
    alt old session ended or its claim expired
        AG2->>SV: MCP claim_take the item
        SV-->>AG2: claim on the same branch
    else claim still Active, proof that the old session ended, or its handoff
        AG2->>SV: take over the Active claim
        SV->>SV: atomic move from the expected owner (D-252, P12)
        SV-->>AG: later writes and heartbeats of the old session id refused (D-252, P12)
    else claim still Active, no such proof
        Note over AG2,SV: The claim waits for its lease to end or for the operator's forced takeover in the web UI. The worktree is reconciled (D-252, P12)
    end
    Note over AG2,SV: The next brief shows the handoff, rescue ref, kept worktrees
```

Notes:
- Claude Code gives `SessionEnd` a 1.5-second total budget (host-facts 1), so the handoff request sits on `Stop`, not `SessionEnd`. The `Stop` path is the C.2.9 [call]; OpenCode asks "where the host allows it".
- A worktree with unpushed commits stays at cleanup, and the brief reports it (C.2.9, SP3 5).
- Proof that the old session ended is its session-end event, or the connector's check that its process is gone. On another machine the ruled takeover and rescue rules apply (D-252, P12). Re-orientation on resume goes to the LLD (D-252, X5).

Sources: F.2 common contract (request id), F.2.4 `claim_release`, F.4 (`handoff`, `heartbeat`, `replay`); PM 6.4.1 (second session of the same actor), 6.4.2; C.2.9 Handoff row; SP3 1.1 Handoff; SP3 5 (Session ends with no handoff, Worktree with unpushed commits); D-42, D-121 (R4, R15), D-252 (X5, P12); call C65, C73; host-facts 1, 2.

## Flow 12: Disconnect and offline replay

Purpose: what the connector does while the server cannot be reached, and how it replays once per record, per repo, with epoch fencing.

```mermaid
sequenceDiagram
    participant OP as Operator
    participant HO as Host
    participant CN as Connector
    participant LS as Local state
    participant SV as Server
    HO->>CN: pre-tool on a tracked path
    CN->>SV: pre_tool, no answer
    CN->>LS: read the cached unreachable level
    alt no cache, or level block tracked work
        CN-->>HO: deny, names boundary and last good contact
    else level queue facts and replay
        CN-->>HO: allow
        Note over CN,LS: OPEN O13: which local checks the hook makes here
        HO->>CN: post-tool event
        CN->>LS: queue the fact with the epoch last seen
    end
    opt claim_take or approval capture while offline
        Note over HO,SV: Claims and approvals never queue
    end
    opt MCP write while the server is down
        Note over HO,SV: MCP writes never queue. The next brief lists what is unsent or unknown (D-252, P5)
    end
    opt journal at its age cap or size cap
        CN-->>HO: no new tracked work on this machine
    end
    opt operator repairs the connector
        OP->>CN: local repair screen, served by the CLI
    end
    CN->>SV: heartbeat or session_start on reconnect
    alt token refused after a restore
        SV-->>CN: refused, names the boundary
        OP->>CN: connect --reauth, flow 15
        CN->>SV: replay the records of the lower epoch
        SV-->>CN: all go to the replay inbox, facts too
    else epoch lower than the highest seen
        CN->>CN: refuse this server before any write
        Note over CN,SV: A returning former home server is fenced
    else epoch accepted
        loop per repo, in local write order
            CN->>SV: replay one record
            alt fact
                SV-->>CN: applied
            else state write
                SV-->>CN: sent to the replay inbox
            else refused or stuck
                SV-->>CN: this repo stops and shows blocked
            end
        end
    end
    opt acknowledgment lost, record sent again
        SV-->>CN: no second effect
    end
    Note over CN,LS: Unacknowledged records stay until a purge or a recorded discard
```

Notes:
- Tracked work follows the per-repo path lists captured at repo intake (D-240 U9). The level is a server setting per connector actor, sent in the `session_start` answer and cached (D-240 U8). Default and no-cache: block (D-11, D-14).
- Facts are progress, evidence, hours, handoffs and cost (PM 9.2). Offline replay covers only the facts that the connector records (D-252, P5). A blocked repo shows "blocked" in the brief and on the health screen. Other repos replay on (D-250 B4-11).
- Age cap default 7 days. The size cap default comes from an LLD measurement. Both are settings (F.4).
- After a restore, a lost-window claim is claimed again on its branch (flow 4), and a merged PR of the lost window waits in Resolved for current evidence (PM 9.2).

Sources: F.4 (`replay`, contract bullets); PM 9.2; C.2.9 journal bullets; G.6.1 steps 6 to 8; SP3 1.1 (Unreachable server and local journal, Client-side fencing); SP3 5 (Server unreachable, replay rows, Local journal at its cap, Server with a lower epoch, Token refused after a restore, Lost acknowledgment); SP3 U8, U9, U16; FL-14, FL-35, FL-55; D-11, D-14, D-121 (R9, R15), D-231, D-240 (Q1, U8, U9), D-245 (U3, K5), D-249 (H9), D-250 (B4-11), D-252 (P5); call C125.

## Flow 13: Unattended loop

Purpose: the v1 loop. A loop driver of SP3 starts one host session per item. SP1 picks and claims atomically. SP2 gives the brakes and the parking notice. Each session picks and claims for itself through the SP1 picker, once it is initialized (D-252, P17).

```mermaid
sequenceDiagram
    participant OP as Operator
    participant LD as Loop driver
    participant HO as Host
    participant AG as Agent
    participant SV as Server
    participant AGS as Agents
    OP->>LD: start the loop driver
    loop one host session per dispatch
        LD->>SV: check the brakes before the dispatch (D-252, P17)
        alt brake on
            SV-->>LD: the brake stops the next dispatch (D-252, P17)
        else no brake
            LD->>HO: start a host session
            HO->>AG: brief through flow 2
            AG->>SV: MCP pick and claim through the SP1 picker, atomic, after initialization (D-252, P17)
            alt no workable item
                Note over AG,SV: OPEN O14: what the loop does with no workable item
            else item claimed
                AG->>AG: work through flows 4 to 10
                alt item waits for an approval
                    Note over AG,SV: A headless session never answers an approval. It waits in the web inbox (D-252, P17)
                    LD->>LD: park the item, take the next one
                    AGS-->>OP: parking notice
                else operator stops the loop
                    OP->>LD: a stop word typed by the operator, or stop in the web UI (D-252, P17)
                    Note over LD: OPEN O16: the spelling of the stop words
                    AG->>SV: MCP handoff_write, then the session ends (D-252, P17)
                else host exits mid-item
                    Note over HO,SV: Flow 11. The picker waits one more lease
                end
            end
        end
    end
```

Notes:
- The loop is proven with stop words, brakes and parking before M6 (H.2). The settings inventory lists the stop words as "not stated" (`../11-constraints/inv-settings.md` C60).
- Brakes on write, refusal and cost rate run server side, per sub-agent (E.5.2, PM 9.2). The loop checks them before each dispatch (D-252, P17).
- Only the operator stops the loop. The current headless session then hands off and ends (D-252, P17).

Sources: SP3 1.1 Unattended loop, SP3 2.1, SP3 U12; PM 6.4.1 (loop picker, parking); D.3.5 M-27; `../08-subprojects/sp2-agents.md` 1 (loop bullet); E.5.2; H.2; D-41, D-102, D-147, D-240 (Q21), D-252 (P17).

## Flow 14: Upgrade, purge and unlink

Purpose: keep tool lists and versions in step after an upgrade, scrub the local journal on a purge, clean up worktrees, and unlink a repo or uninstall the connector.

```mermaid
sequenceDiagram
    participant OP as Operator
    participant HO as Host
    participant AG as Agent
    participant CN as Connector
    participant LS as Local state
    participant SV as Server
    Note over OP,SV: A. Server upgrade
    SV->>HO: MCP list_changed after the upgrade
    alt Claude Code
        HO->>HO: honours list_changed
    else OpenCode
        HO->>HO: list_changed handling [hands-on test]
    end
    opt agent calls from an older listing
        AG->>SV: MCP call with an old schema
        SV-->>AG: tools changed, restart the host session
    end
    opt tool renamed
        SV-->>AG: renamed to X, for one minor version
    end
    Note over OP,SV: B. Connector upgrade
    OP->>SV: approve one upgrade, the signed package digest and the protected-file edits in each affected repo, the rules file included, in the web UI or at the upgrade command (D-252, P6, L2)
    Note over OP,CN: Floating auto-update is off. Versions are pinned (D-252, P6)
    CN->>CN: trusted CLI checks the package at upgrade (D-252, P9)
    HO->>CN: next session start, flow 2
    CN->>CN: recheck the loaded version (D-252, P6)
    opt upgrade failed
        CN->>CN: restore the last compatible signed version and report it (D-252, P6)
    end
    opt host version not in the floor table, older than its floor, failing its enforcement-hook checks, or rolled back to an old build
        SV-->>CN: its sessions quarantined until a supported host or a compatible signed connector passes (D-252, L1, P6, P8)
    end
    CN->>SV: contract_report and drift_report, new version
    alt connector below the project floor
        SV-->>CN: reads only, update the connector
    else hook path older than the previous major
        SV-->>CN: not served
    else accepted
        SV-->>CN: contract status for this host version
    end
    Note over OP,SV: C. Purge of a project
    OP->>SV: purge, web only, AP-OPS
    CN->>SV: next call after being offline
    SV-->>CN: purge command for the local journal
    CN->>LS: scrub the project records
    CN->>SV: confirm
    Note over CN,SV: OPEN O19: how a purge command reaches an online connector
    opt machine lost
        OP->>SV: mark holder lost or destroyed, fresh sign-in
        SV->>SV: revoke its token, the purge completes
    end
    Note over OP,SV: D. Worktree cleanup and unlink
    CN->>CN: remove a worktree after Closed plus retention
    opt unpushed commits
        CN->>CN: keep the worktree, the brief reports it
    end
    OP->>SV: approve unlink of one repo, or uninstall of the machine, in the web UI (D-252, P7)
    CN->>SV: drain the journal, or record the operator's discard
    CN->>SV: release or hand off an Active claim
    CN->>CN: remove only the entries the connector manages, keep user settings, committed history and a worktree with unpushed commits (D-252, P7)
    opt uninstall
        CN->>HO: disable the plugin
        SV->>SV: revoke the machine's Keycloak clients (D-252, P7)
    end
    opt machine cannot reach the web UI
        CN->>LS: uninstall after a local confirmation, wipe the credentials
        Note over CN,SV: Revocation and the purge confirmation wait for the next contact, or are done from the web UI (D-252, P7)
    end
    opt lost machine
        OP->>SV: remove the machine in the web UI, its clients revoked there, no claim of a local scrub (D-252, P7)
    end
```

Notes:
- The server keeps tool names stable. Within a major only additive changes (F.11). Tamheed field evidence: a reload or a resume kept old tool descriptions (consumer-mechanics-tamheed 4, 8).
- The host-floor table is in the signed release bundle, owned by SP3 (D-250 B4-4). Each project sets its minimum connector version (G.7).
- The purge completes only when every holder confirms. An offline holder confirms before the server accepts its next call (G.8).
- Worktree retention is a project setting, default 7 days. Branches stay. On Windows the connector clears read-only flags first (C.2.9, D-245 X5, spike S6).

Sources: F.11; F.4 (`contract_report`, `drift_report`); G.7; G.8; C.2.9 (worktree cleanup, protected files); PM 6.4.3, 9.2; SP3 1.1 (Worktrees, Protected files and drift, Enforcement levels and host floors); SP3 3.1 (local journal as a purge holder); SP3 5 (Connector below the project floor, Older tool listing, Hook path version, Worktree with unpushed commits); SP3 U24; FL-54; `../03-scenarios-b-operations.md` WO-46 (unlink listed as a gap); D-87, D-121 R8, D-128, D-132, D-192, D-240 (Q3, Q23), D-241, D-245 (X5), D-250 (B4-3, B4-4), D-252 (P6, P7, P8, P9); call C76, C101.

## Flow 15: Token refresh, and Keycloak or server down

Purpose: machine tokens live 5 minutes. The flow shows the refresh, the offline token check, revocation, re-enrolment after a restore, and what stops when Keycloak or the server is down.

```mermaid
sequenceDiagram
    participant OP as Operator
    participant HO as Host
    participant CN as Connector
    participant LS as Local state
    participant KC as Keycloak
    participant SV as Server
    loop machine tokens live 5 minutes
        CN->>LS: read the refresh credential from the OS credential store (D-252, P11)
        CN->>KC: refresh the token
        KC-->>CN: fresh 5-minute token
    end
    opt a refresh cannot run, credential store or connector failure
        CN-->>HO: tracked work stops, the screen shows the repair, no long-lived token in the host config (D-252, P11)
    end
    alt Claude Code
        HO->>CN: headersHelper asks for a fresh token on each connection [spike S17]
        CN-->>HO: fresh token, the host MCP config holds none (D-252, P11)
    else OpenCode
        HO->>KC: MCP sign-in by OAuth [spike S17]
    end
    opt S17 fails on one host
        HO->>SV: that host's MCP path uses a server-issued token
        Note over HO,SV: Its approval hook and the other host keep Keycloak. Only D-248 C7 applies, no new token issuer (D-252, P11)
    end
    CN->>SV: hook message with the token
    SV->>SV: check the token offline and the deny list
    alt token valid
        SV-->>CN: answer
    else token on the SP1 deny list
        SV-->>CN: refused at once
        SV->>SV: actor claims Ended, reason Revoked
    else revoked only in Keycloak
        SV-->>CN: accepted until the token expires
    else token refused after a restore
        SV-->>CN: refused, names the boundary
        OP->>CN: connect --reauth on this machine
        CN->>KC: device code for both clients [spike S17]
        CN-->>OP: one-time code
        OP->>SV: approve on the signed-in web page
        KC-->>CN: new credentials
        Note over CN,SV: Enrolment returns the current epoch, see O1
        Note over CN,SV: The machine stays not linked until both clients enrol (D-252, P15)
        CN->>LS: store the epoch, the address stays
    end
    alt Keycloak down, token not expired
        SV-->>CN: the token keeps working, SP1 checks it offline (D-252, P1)
    else Keycloak down, token expired
        CN-->>HO: session fail-closed, no claim, no write, no tracked work (D-252, P1)
        CN->>SV: unauthenticated health read
        SV-->>CN: sign-in service down, for the brief (D-252, P1)
        Note over CN,SV: Claims and approvals never queue. A chat answer that cannot be captured waits in the web inbox. The heartbeat stops and the lease runs out (D-252, P1)
    else server down
        Note over CN,SV: Flow 12
    end
```

Notes:
- A deny that SP1 commits is immediate. A revoke made only in Keycloak lasts until the token expires (D-245 K3).
- After a restore every machine client enrols again. The address stays, because the restored server takes the same stable name (G.6.1 step 6, G.2.1 Host name).
- The approval credential is its own Keycloak client and never goes on an MCP call (D-248 C8).
- Keycloak down while the server is up: the "queue facts" level is not used, because the server is reachable. The health screen also shows the message (D-252, P1).

Sources: G.2 rules, G.2.1 (Machine tokens, Restore, Host name); G.6.1 step 6; F.8 Tokens; C.2.9 MCP row; SP3 1.1 (MCP and A2A reach, `connect --reauth`); SP3 5 (Token refused after a restore, Keycloak down, MCP sign-in spike fails, Token revoked); SP3 6.1; H.4 S17; FL-41, FL-72; D-240 (Q8), D-241 (R1), D-245 (K1, K3, K5), D-248 (C7, C8), D-252 (P1, P11, P15); call C65; host-facts 8.

## Flow 16: Release finish under a consumer claim

Purpose: the finish story runs under a consumer agent's claim. The release-finish hook guards the tag and the promotion push. The mirror stays the record.

```mermaid
sequenceDiagram
    participant AG as Agent
    participant HO as Host
    participant CN as Connector
    participant SV as Server
    participant AGS as Agents
    participant FG as Forge
    AG->>SV: MCP claim_take the finish story
    AGS->>SV: Release Manager prepares candidate and Go
    AG->>HO: promotion push to main, or a release tag
    HO->>CN: pre-tool push or tag
    CN->>SV: release-finish pre_tool
    alt Go void
        SV-->>CN: deny the tag
    else remote main not at the expected head
        SV-->>CN: deny the push to main
    else version already tagged on another commit
        SV-->>CN: deny the re-tag
    else checks pass
        SV-->>CN: allow
        HO->>FG: push or tag
        HO->>CN: post-tool
        CN->>SV: git_ping push or tag
        SV->>FG: mirror observes the repo row
    end
    Note over SV,FG: The mirror is the record. The hook report is a hint only
```

Notes:
- Diverged main means a new candidate is built, run and approved (H5-07). A partly promoted release is final, and its version is never used again (C.2.8).
- The operator may also claim and work the finish story (C.2.8, call C116).

Sources: F.4 contract bullet (release-finish `pre_tool`); C.2.8 (finish story, promotion, partial promotion); PM 6.5; SP3 1.1 Release finish hooks; SP3 5 (Go void, Promotion push, Re-tag); SP3 7 H5-07; SP3 U13; H.5; D-123, D-179, D-180, D-235, D-240 (U13); call C71, C116.

## Flow 17: Connector switch from tamheed

Purpose: move a repo from the tamheed plugin to this connector. The switch is one AP-PROC change of protected files, made by `connect` in switch mode after the final import.

```mermaid
sequenceDiagram
    participant OP as Operator
    participant HO as Host
    participant CN as Connector
    participant SV as Server
    OP->>SV: final import, AP-OPS with a fresh sign-in
    OP->>CN: repo link with AP-PROC through connect, flow 1
    OP->>CN: connect in switch mode
    CN->>SV: one AP-PROC change for every repo edit
    OP->>SV: approve the change
    CN->>HO: disable the tamheed plugin under the AP-PROC approval, the freeze (D-252, X4)
    CN->>HO: remove the tamheed note span, write the pointer
    CN->>SV: acknowledge the applied change
    HO->>CN: session start, flow 2
    CN->>SV: drift_report and contract_report
    alt approved files and tamheed plugin disabled
        Note over CN,SV: Claims stay blocked until a fresh session shows that the old note does not come back (D-252, X4)
        SV->>SV: switch passed, claims on repo items open
    else reports do not show it yet
        SV-->>CN: claims on the repo items refused
    else switch failed
        SV-->>OP: switch failed
        OP->>HO: restore the old plugin state: the operator enables the tamheed plugin again (D-252, X4, D-203)
        Note over OP,SV: tamheed writes again. A new final import comes first
    end
    Note over CN,HO: The connector never writes the tamheed heading or span markers
```

Notes:
- The switch mode disables the tamheed plugin under the AP-PROC approval (D-252, X4). The diagram draws the disable inside the one approved change.
- A test opens a new legacy session after the switch and checks that the note does not come back (D-241 R14). The archive is made only after the switch passes (H.3.1 phase 4a).

Sources: C.2.9 switch bullets; D.3.5 (P-16, P-17); F.9 `import_final`; H.3.1 phases 3, 4, 4a; H.3.2; SP3 1.1 Connector switch from tamheed; SP3 5 (switch not yet passed, switch failed); SP3 7 (Connector switch, Coexistence with tamheed); SP3 U11; FL-52; D-132, D-203, D-208, D-237 (SP1 U9), D-240 (Q10, Q25), D-241 (R14), D-245 (S8), D-252 (X4).

## Open points

Each line names the flow where the note sits. Items that the design gives to the Builder (SP3 U15, U16, U20, U22, U23, U25, U27, U29) are not listed here. After D-252 each line ends with how it closes: settled by a ruling (the diagram now draws the ruled step), or LLD (D-252 Part C) where the OPEN note stays.

- O1 (flow 1): Which answer carries the server epoch at enrolment. F.8 says the client gets it "with its token", but the token now comes from Keycloak's device grant (D-248 C8), not from SP1. LLD (D-252 Part C). Enrolment also returns the server epoch (D-252, X2). Which answer carries it stays for the LLD.
- O2 (flow 1): The outcome when the operator denies the link approval, the device code expires, or the server is unreachable during `connect`. LLD (D-252 Part C).
- O3 (flow 1): Which steps each of the five entry paths of D-59 runs or skips, for example whether a second machine needs its own link. LLD (D-252 Part C).
- O4 (flow 2): What the connector does at session start in a repo that is not linked. LLD (D-252 Part C).
- O5 (flow 2): The message that tells the server that a connector applied its settings. The UI shows it (D-248 G29), but no ruling names the message (SP3 3.1). LLD (D-252 Part C, G-19).
- O6 (flow 3): How the new brief and handoff reach the agent after a compaction on OpenCode, which has no start hook. LLD (D-252 Part C, G-06). OpenCode's per-session gate is spike S22 (D-252, P10).
- O7 (flow 4): What starts the worktree setup after `claim_take`, an MCP call that does not pass the connector, and how the host session moves into the worktree. Partly settled. The move into the worktree: tracked writes wait until the session works there, else a new session in the worktree folder takes over (D-252, P18). The setup trigger stays: LLD (D-252 Part C, G-14).
- O8 (flow 5): How `pre_tool` classifies a shell command: compound commands, scripts that run git, and paths named inside a command. Partly settled. A compound shell command that the classifier cannot read is refused in a tracked session (D-252, P13). The rest of the classification: LLD (D-252 Part C).
- O9 (flow 6): What the connector records, and what the agent sees, when a push fails. LLD (D-252 Part C).
- O10 (flow 8): How long a session waits on a bridge task, and what happens on a timeout. LLD (D-252 Part C).
- O11 (flow 9): How the operator grants the 12-hour delegation for one machine, and how the server checks it at capture. Settled by D-252 P2: granted in the web UI after a fresh sign-in, kept by the server, a pre-check before the dialog, and the server checks again at capture.
- O12 (flow 11): Which call lets a new session of the same actor take a still-Active claim of an ended session. PM 6.4.1 says "an explicit resume call". F.2.4 `claim_resume` names only Paused and `Verifying` claims. Settled by D-252 P12: a takeover at once only with proof that the old session ended, or its handoff, else the lease or a forced takeover. The name of the call that makes the move is not ruled: LLD.
- O13 (flow 12): Which local checks `pre_tool` makes when the server is unreachable and the level is "queue facts and replay". LLD (D-252 Part C).
- O14 (flow 13): What the loop does when `whats_next` returns no workable item. LLD (D-252 Part C).
- O15 (flow 13): Whether the loop driver or the agent in the new host session calls `claim_take`, given one active claim per session. Settled by D-252 P17: the session claims for itself through the SP1 picker after it is initialized.
- O16 (flow 13): What the stop words are and who says them (inv-settings C60: "not stated"). Partly settled. Only the operator stops the loop, by a typed stop word or stop in the web UI (D-252, P17). The spelling of the stop words: LLD (D-252 Part C, G-27).
- O17 (flow 13): How a brake reaches the loop driver. Brakes are per sub-agent on the server (E.5.2). Settled by D-252 P17: brakes are checked before each dispatch, and a brake stops the next dispatch.
- O18 (flow 14): How a connector upgrade is approved on each host, and the outcome of a failed upgrade. Claude Code plugin files sit outside the repo, so a change there shows only as drift. OpenCode's exact version sits in a protected `opencode.json`. Settled by D-252 P6: the operator approves the signed digest and the protected-file edits, versions are pinned, and a failed upgrade restores the last compatible signed version.
- O19 (flow 14): How a purge command reaches a connector that is online. G.8 rules only the holder that was offline. LLD (D-252 Part C, G-25).
- O20 (flow 14): Unlink a repo or uninstall a connector: removal of the pointer, the plugin enable, the credentials, the local state and the journal. Scenario WO-46 lists unlink as a gap. Settled by D-252 P7: `unlink` and `uninstall`, approved in the web UI, with an offline uninstall and a lost machine removed from the web UI.
- O21 (flow 15): The token refresh grant of a machine client (service account or refresh token), where each fresh token is kept, and how the host MCP config gets a 5-minute token. Settled by D-252 P11: the connector command refreshes tokens with a refresh credential in the OS credential store, and the host MCP config holds no token. The host paths are spike S17.

## Tensions between sources

- T1 (flow 5): D-29 says Claude Code documents fail-closed hooks. host-facts 1 says a Claude Code hook fails open unless it sets `onFailure: "block"`. The flow draws the ruled outcome with that setting. Settled by D-252 X3: the connector sets `onFailure: "block"` on every Claude Code enforcement hook, and D-29's premise reads "fail-closed when configured and proved" (spike S24).
- T2 (flows 2, 3): D-250 B4-6 runs the contract test and the brief at each host session start. OpenCode has no session start or resume hook (host-facts 2). C.2.9 uses plugin setup. No listed spike covers whether plugin setup runs at each session start, so only a hands-on test can show it. Settled by D-252 P10: the first tracked action of each OpenCode session waits until it is initialized (spike S22, first in the spike plan).
- T3 (flow 15): G.2 puts the MCP token in the host MCP config. D-245 K3 makes machine tokens live 5 minutes. A static header cannot hold such a token (host-facts 8). Spike S17 decides. Settled by D-252 P11: the host MCP config holds no token.
- T4 (flow 1): F.8 Tokens and D-240 Q8 say the server hands the token to the waiting client. D-248 C8 enrols by Keycloak's device grant (O1). Settled by D-252 X2: for connectors the D-248 C8 wording holds. Other clients keep Q8.
- T5 (flow 1): SP3 2.2 and the SP1 spike table say no ruling names the device-code enrolment spike. H.4 S17 (D-248) names it for both credential flows. Settled by D-252 X1: cite S17. S14 stays for session and version binding.
- T6 (flow 17): D.3.5 P-16 says the operator disables the tamheed plugin. D-240 Q10 and H.3.1 phase 4 put every repo edit in the `connect` switch mode. Settled by D-252 X4: the switch mode disables the plugin under AP-PROC.
- T7 (flow 11): PM 6.4.1 "explicit resume call" against the F.2.4 scope of `claim_resume` (O12). Settled by D-252 X5 and P12.
- T8 (flow 1): D-245 U3 says the "add a machine" screen shows the command and the one-time code. D-240 Q8 and D-248 C8 say the client shows the code and the operator approves it on the web page. The flow draws the code on the client side. Settled by D-252 X2: the client keeps the device code, the screen shows the user code, the operator approves on the signed-in page.
- T9 (evidence, flow 2): the tamheed field saw a user-scope install record win the load over the repo's own record. host-facts 7 says project scope beats user scope. The refusal of a user-scope install (PM 9.2) must hold either way. Settled by D-252 X6: hands-on tests decide (spike S25). The user-scope refusal holds whichever wins.
