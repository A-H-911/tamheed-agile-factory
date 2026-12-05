# Gaps reported while applying D-245 and D-246

Recorded 2026-12-05. Each writer lists here what it could not apply without a sentence that no ruling states. Each item goes to the operator as a question. None is decided.

## From the decision log writer

| Id | Gap | Source |
|---|---|---|
| G1 | N2: how the tap, the Chocolatey package and the OpenCode package reach the pilot machines with no paid channel | N2 ruling, open line |
| G2 | M2: with no backup destination, does D-236 (6) still hold? It refuses new items when the reserved id range runs out | M2 against D-236 |
| G3 | K1: does the two-token split of D-26 (an MCP token and an approval token per connector) survive under Keycloak? How does the one-time code of U3 relate to the device grant of D-240 Q8? | K1, U3, D-26, D-240 Q8 |
| G4 | D-246: no line names the owner of the sender inside each installation (the component that files a report and polls its status). D-237 U6 gave filing to SP5 | D-246, D-237 U6 |
| G5 | S8: which of D-240 Q17, Q18 and D-241 R8, R9, R11, R12 stay in the product and which move to the separate import tool | S8 follow-up |
| G6 | Conflict: M1 says the server waits for a durable acknowledgment before it issues ids, while its option text keeps D-234's unreachable case, which issues ids from a range reserved ahead | M1, D-234 |

## From the SP7 draft (`design/08-subprojects/sp7-feedback-server.md`)

The SP7 draft holds 24 Operator's rows (U1 to U17, U19 to U24, U27) with options and a recommendation each, and 14 conflicts (X1 to X14). They are a separate SP7 ruling set, not part of this list. Two of them overlap gaps above: SP7 U1 is G4, and SP7 X3 (the flow register still gives FL-26, FL-53, FL-56 to SP5) goes to the register writer. Conflicts that need the operator before the SP7 rows: X2 (pulling accepted reports clashes with "intake after v1", call C39), X5 (PM §4.23 bars a security report from filing), X7 (a release tag cannot name a report), X8 ("kept for good" against removing a secret), X10 (a public address on the operator's machine against D-160).

## From the designs and register writer

| Id | Gap | Source |
|---|---|---|
| G7 | Who builds the M1 slice of the web app: SP1 or SP4 | S10 |
| G8 | Who owns the settings catalog itself | U5 |
| G9 | Who ships the separate import tool (SP5 designs it; packaging is SP6's kind of work) | S8, N6 owner |
| G10 | Do the server-side preview projects (D-240 Q17, PD F.9) still exist, now that the separate tool handles previews | S8 follow-up |
| G11 | With no backup destination: how id ranges and purges behave (overlaps G2) | M2 |
| G12 | The refusal text "id reservation needs the second machine" after M1 | M1 |
| G13 | Does the ledger at the backup destination still hold the used recovery codes | M1, K5 |
| G14 | Which sub-project owns the S12 one-machine free-path exit test | S12 |
| G15 | Feedback "off by default" was never ruled (it was the recommendation of the replaced N6 options) | N6 |
| G16 | The H5-11 drill at M3 with real connectors (D-236) against M5 (Gate C is a same-machine restore) | M5, D-236 |

Conflicts between rulings found by this writer:
- C1. M1 "durable acknowledgment before ids" against the D-234 reserved range (same as G6).
- C2. K1 device grant against D-240 Q8 "the server hands the token to the waiting client" (overlaps G3).
- C3. K7 step-up against the 5-minute fresh-sign-in window (does a step-up start a new 5-minute window?).
- C4. S2 (the standby add-on does not gate the one-machine M1) against SP6 U3 (the M1 slice lists the second-machine package).
- C5. S8 "the tool handles previews" against PD F.9 (G10).
- C6. U2 single-use code from `up` against the old bootstrap code of PD G.2.1.

## From the product design and process model writer

| Id | Gap | Source |
|---|---|---|
| G17 | Feedback states: how the feedback server's statuses map to the Feedback states Filed, Received, Accepted, Released; what replaces "maintainer-only signals", "the issue author verifies or reopens" and the 14-day silence notice; what happens to the Issue Number and Advisory Id fields | D-246, PM §4.23 |
| G18 | Which identity the maintainers' installation uses to pull accepted reports; SP7's place in the build order and its milestone | D-246 |
| G19 | Which identities of the PD G.2 inventory become Keycloak clients, and which grant each one uses | K1 |
| G20 | Session lifetimes, the fresh sign-in window, lockout limits. The writer removed the old values of PD G.2.1 (idle 12 h, absolute 7 d, fresh sign-in 5 min, lock after 10 failures in one hour for 15 min, 15-character password, 15-minute setup code) because K rulings replace the custom sign-in, and no ruling restates them | K7, K8 |
| G21 | How a passkey made on localhost moves when remote access is turned on (a passkey binds to its host name) | M8 merit point |
| G22 | How the K6 delegation fits the PM §9.1 rule "approvals are never delegated" | K6 |
| G23 | Whether "No LAN listener" (D-160) stays, now that M8 allows the user's own private DNS name | M8 |
| G24 | How the backup destination relates to the private snapshot repo and to the standby receiver | M1, S1 |
| G25 | What the record of the one-machine Gate C drill holds | M5 |
| G26 | Whether the private marketplace stays, and the fallback of spike S10 (bundled Python for the CLI) | N2, S3 |
| G27 | Who owns the preview project, the phase 2 review and the final import (with G10) | S8 |
| G28 | Where the technology batch, the LLD and the D-243 page sit beside plan step 5, and where the S12 test runs | L1, L2, S12 |
| G29 | Merit points not in a ruling: the UI shows when each connector last applied its settings (U3); the token profile that carries `auth_time` (K7); the M3 re-drill of the one-machine restore (M5); the warning that a second disk in the same machine does not protect against machine loss (M1) | merit pass |
| G30 | How long captured prompt and completion text is kept when capture is on (L7 says it expires) | L7 |

The process definition yaml changes (AP-FILE text, the §4.23 Feedback moves) wait for G17.
