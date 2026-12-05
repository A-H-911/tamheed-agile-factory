# Gaps from the D-252 apply

Date: 2026-12-05

Status: L1 and L2 RULED on 2026-12-05 (added to D-252). The other rows are mechanical or carried.

Two writers applied D-252: W1 to `08-subprojects/sp1`, `sp3`, `sp4`, `sp6`; W2 to `06-product-design/`, `01-process-model/`, the register and this folder. This file sorts their gaps.

## Mechanical (fixed by the consolidating agent or a fix writer, no ruling)

| Id | Gap | Fix |
|---|---|---|
| M1 | "Requests carry no epoch" (D-237 U3, D-240 Q1) against D-252 P5 (each MCP write carries the client's high-water epoch) | P5 is later and states it. A Precedence line records that P5 amends them for MCP writes |
| M2 | T-22 "tokens on every call" against D-252 P1 (an unauthenticated health read) | P1 states it. A Precedence line records it |
| M3 | Who restores the plugin after a failed switch: the operator (PD H.3.2) or the switch mode | Corrected after the merit pass: X4 says only that a failed switch restores the old plugin state, not who does it. D-203 stands: the operator restores it. H.3.2 stays |
| M4 | "The connector command" (P7, P11), "the upgrade command" (P6), "the trusted CLI" (P9) | One program: the product CLI that SP6 ships, with the connector parts that SP3 builds (D-240 Q22) |
| M5 | The P9 check on OpenCode, which has no start hook | It runs in the P10 initialization of each OpenCode session, which calls the trusted CLI for every session, read-only ones included |
| M6 | What ends a session quarantine; how SP1 learns of a P9 mismatch | Quarantine is per session id (P8): a new session that passes its checks starts clean. Corrected after the merit pass: the P9 result comes from the trusted CLI's own check, bound to the session, not from the connector's report. Missing or unverifiable proof keeps the quarantine, also under a new session id |
| M7 | P13: the classifier's owner; who enforces read-only | The classifier is the connector's `pre_tool` (SP3, PD F.4). Corrected after the merit pass: hooks cannot deny local writes on a path they cannot see. The path is closed by turning the feature off (P13). Where it cannot be turned off, SP1 refuses the session's tracked server operations, and the brief states that local file and git writes on that path are not stopped |
| M8 | PD C.7 keeps the D-34 "the operator accepts this" note beside P14 | P14 replaces the acceptance: C.7 follows G.3 |
| M9 | PD F.8 Tokens row still names the Q8 hand-off for connectors | X2 narrows it for connectors |
| M10 | S23 to S28 have no milestone | All spikes run before the LLD (D-245 L1) |
| M11 | No register rows for the upgrade, unlink and uninstall exchanges | New rows FL-79 to FL-81, owner SP3 with SP6 (CLI) and SP1 (server side) |
| M12 | `00-completeness.md` lists after the D-252 matrix row | Regenerated |

## Carried to the LLD or the spike plan

How the high-water epoch reaches each MCP write on each host (S17, S23); how SP1 trusts the connector's "process is gone" report (P12); the P12 takeover call name; the screen names "the screen shows the repair" (P11) and "the machine's screen" (P2); the path of the rules file (after L2); S28 (slash commands on OpenCode) supports the LLD only, since P3 (c) left slash commands to the LLD; host subagents (G-22); open points O1 to O6, O9, O10, O13, O14, O19 and the rest of O7, O8, O12, O16.

## Rows for the operator

### L1. Older host builds: "soft enforced" (D-192) against quarantine (D-252 P6)

PD C.2.9 (D-192): on a host build older than the published floor, hard blocking and chat approval are off, and the host shows "soft enforced". D-252 (P6): a host version that is not in the floor table, or that fails its checks, quarantines its sessions.

- (a) [mine] P6 governs. A host build older than the floor, or not in the floor table, quarantines its sessions (P8): reads, repair and handoff stay; no tracked writes. "Soft enforced" is removed. This matches P13, where any unseen write path makes the session read-only.
- (b) Keep D-192 for builds older than the floor: they run soft enforced (hard blocking and chat approval off, shown on the health screen). Quarantine applies only to a version that fails its checks at runtime.

### L2. The per-host rules file of D-252 (P4)

- (a) [mine] Committed in the repo next to the pointer, managed by the connector, and protected: a change always needs the operator's approval (D-132 class one), because it holds the discipline text. The path per host is an LLD detail.
- (b) Committed, and unlocked by an active item like the pointer section (D-132 class two).
- (c) Not committed: local to each machine, outside git, managed by the connector.

## Merit pass on L1, L2 and the mechanical table (before the ruling)

- L1: both choose (a) and reject (b): an old build would do tracked work with no proved enforcement, and (b) invites a downgrade to escape P6. Amendments: the server holds the quarantine (an old host's hooks cannot be the wall); P8's rescue push and claim pause apply; a chat-capture-only failure turns chat approval off without quarantine; a rollback to an old build is quarantined the same way.
- L2: both choose (a). Amendments: the rules file edit is bundled into the upgrade approval (P6); on a user edit, stop and show the drift, never overwrite; a generated local cache of the approved committed file is acceptable. (b) is rejected: any active item could weaken discipline for later sessions. (c): Codex calls it a viable fallback, OpenCode rejects it (drift outside git review).
- Mechanical: M3, M6 and M7 were wrong as first written and are corrected above; M5 and M8 amended.

## Rulings (operator, 2026-12-05)

- L1: (a) quarantine, with the reviewers' amendments. "Soft enforced" is removed.
- L2: (a) committed, class one (always the operator's approval), with the reviewers' amendments.
