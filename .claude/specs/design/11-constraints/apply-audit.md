# Apply audit: second apply of D-245, D-246 and D-247

Date: 2026-12-05.

Audit of the second apply. It changes no spec file.

## Scope and method

- Input: the unified diffs of the 22 edited files, before and after the second apply. The rulings are the Rulings section of `batch.md` and the log rows D-242 to D-247. The "Later rows that override" bullets of the log are new text of this apply. This audit does not use them to justify a removal.
- Each removed line is paired with the most similar added line of the same hunk. Then the words that left the line are checked.
  - REWORDED: every word of the removed line is still in its paired added line, or the same meaning is elsewhere in the same file.
  - JUSTIFIED: the removed meaning is replaced or removed by a ruling.
  - UNJUSTIFIED: the meaning is gone and no ruling removes it.
- A ruling that replaces a mechanism does not remove its values. A value that left its line counts as UNJUSTIFIED unless a ruling removes or replaces that value.
- Paths are relative to `.claude/specs/`. "Pre line" is the line number in the tree before the apply. "Line" is the line number in the current tree.

Short names in this report:

| Short name | File |
|---|---|
| LOG | `decisions-log.md` |
| PM00, PM01, PM02, PM04, PM05, PM06 | `design/01-process-model/00-index.md`, `01-types.md`, `02-transitions.md`, `04-backlog-sprints-releases-claims.md`, `05-bugs-gates-journal.md`, `06-feedback-boards-metrics.md` |
| PD00 to PD07 | `design/06-product-design/00-overview.md` to `07-coverage-matrix.md` |
| REG, CMP, CMPY | `design/08-subprojects/00-flow-register.md`, `00-completeness.md`, `completeness.py` |
| SP1 to SP7 | `design/08-subprojects/sp1-server-core.md` to `sp7-feedback-server.md` |
| YAML | `design/process/process-definition.yaml` |

## Task 1: deleted or replaced text

### Counts per file

| File | Removed lines | REWORDED | JUSTIFIED | UNJUSTIFIED |
|---|---|---|---|---|
| LOG | 1 | 1 | 0 | 0 |
| PM00 | 2 | 1 | 1 | 0 |
| PM04 | 2 | 1 | 1 | 0 |
| PM05 | 14 | 2 | 12 | 0 |
| PM06 | 8 | 0 | 7 | 1 |
| PD00 | 22 | 4 | 17 | 1 |
| PD01 | 89 | 8 | 81 | 0 |
| PD02 | 8 | 1 | 7 | 0 |
| PD03 | 2 | 0 | 2 | 0 |
| PD04 | 37 | 7 | 29 | 1 |
| PD05 | 57 | 5 | 46 | 6 |
| PD06 | 25 | 7 | 17 | 1 |
| PD07 | 14 | 10 | 4 | 0 |
| CMP | 19 | 6 | 13 | 0 |
| REG | 36 | 23 | 13 | 0 |
| CMPY | 5 | 2 | 3 | 0 |
| SP1 | 94 | 64 | 30 | 0 |
| SP2 | 17 | 13 | 4 | 0 |
| SP3 | 27 | 24 | 3 | 0 |
| SP4 | 37 | 27 | 10 | 0 |
| SP5 | 102 | 96 | 6 | 0 |
| SP6 | 48 | 44 | 4 | 0 |
| Total | 666 | 346 | 310 | 10 |

Most JUSTIFIED lines fall under these rulings: S1, M1 to M5 and M9 (second machine to backup destination and standby add-on), M7 and M8 (tailnet to remote access, push optional), S3 (`--standalone`), S8 (importer to a separate tool), S10 (minimal page), N2, N5, K1 to K8, X1 to X6, L1, L8 and D-246 (GitHub filing to the feedback server).

### UNJUSTIFIED items

| # | File, pre line | Removed text (short) | Why no ruling covers it | Now |
|---|---|---|---|---|
| U-1 | PD05 70 (G.2.1 Session row) | "An HttpOnly, Secure, SameSite=Strict cookie. Idle expiry after 12 hours. Absolute expiry after 7 days. AP-FILE and AP-OPS need a sign-in in the last 5 minutes" | K2 and K8 move sign-in to Keycloak. No ruling sets or removes the web session's cookie flags or lifetimes. K7 as ruled (step-up) is silent on a time window. Option (a) of K7 (`max_age` 300) was not chosen | No session row in G.2.1. SP4 still cites the row (Task 2, rows 1 and 3) |
| U-2 | PD05 71 (Throttling row) | "Failed sign-ins back off per account and per source address. After 10 failures in one hour, sign-in locks for 15 minutes" | K8 (b) says "lockout on" and keeps the phone notice. It sets no values and does not remove the back-off | G.2.1 Lockout row has no values. SP1 and REG keep "10 failures in one hour" (Task 2, row 2) |
| U-3 | PD05 67 (Bootstrap row) | "valid for 15 minutes" (the setup code) | U2 makes the code single-use and closes setup after use. It sets no code life. "Works only from localhost" survives as "the setup wizard in the browser on localhost" | G.2.1 First administrator row has no code life |
| U-4 | PD05 68 (Factors row) | "a password of at least 15 characters" | K8 gives the factors to Keycloak. A minimum length is a policy value that Keycloak can hold. No ruling removes it | G.2.1 Factors row has no length |
| U-5 | PD05 72 (Recovery row) | "Ten one-time recovery codes at bootstrap, shown once. The operator keeps them offline" | K8 keeps recovery codes as a Keycloak factor. No ruling removes the count or "shown once" | G.2.1 names recovery codes with no count |
| U-6 | PD05 132 (G.4 Sign-in test row) | "Bootstrap, expiry, throttling" tests | Follows U-1 and U-2. The session expiry test and the throttling test left with their rules | Test row lists the first administrator code, step-up, lockout, lock notice, delegation, recovery codes |
| U-7 | PD04 409 (F.8 rule) | "SP1 owns this one versioned surface, operator sign-in, sessions and CSRF" | K2 justifies dropping "operator sign-in". No ruling removes SP1's ownership of the web sessions | Line 418 names the surface, the token check and CSRF. SP1 and SP4 still give sessions to SP1 (Task 2, row 3) |
| U-8 | PM06 18 (§10) | "Product side, after v1: an intake adapter ..." | D-246 (N6, to work) says the maintainers' installation pulls accepted reports. It does not say v1. SP7 U2 keeps this timing open, with option (c) "After v1, as PM §10 says" | Line 25 has no timing |
| U-9 | PD06 177 (H.6 Gate C row) | Drill record contents: "loss, notice, confirmation, first claim and last repo able to claim, lost window" | M4 removes only the outage notice on one machine. M5 changes where the restore runs. No ruling removes the other record fields | "The record contents wait for a ruling". PD04 F.8 still has "Restore drill record: the drill record of `05` G.6.1 step 9" |
| U-10 | PD00 240 (P3 row) | "Nightly copies" | M1 changes the destination, not the cadence | P3 says "Copies go to the optional backup destination". The nightly cadence stands in PM05 §9.2 and PD05 G.6 and G.8 |

### Every removed number or default value

A value is listed when it left its line, or when its line lost a condition.

| File, pre line | Value | Verdict |
|---|---|---|
| PD05 70 | 12 hours idle session expiry | UNJUSTIFIED (U-1) |
| PD05 70 | 7 days absolute session expiry | UNJUSTIFIED (U-1) |
| PD05 70 | 5 minutes fresh sign-in window | UNJUSTIFIED (U-1). K7 replaces the full sign-in with a step-up, but sets no window. SP4 and SP5 keep 5 minutes |
| PD05 71 | 10 failures in one hour | UNJUSTIFIED (U-2). Still in SP1 and REG |
| PD05 71 | 15-minute lock | UNJUSTIFIED (U-2) |
| PD05 67 | 15 minutes setup code life | UNJUSTIFIED (U-3) |
| PD05 68 | 15 characters minimum password | UNJUSTIFIED (U-4) |
| PD05 68 | Argon2id password hashes | JUSTIFIED (K8: Keycloak's own password factor stores the password) |
| PD05 72 | Ten recovery codes | UNJUSTIFIED (U-5) |
| PD05 "Recovery objectives" row | at most 1 hour of loss | REWORDED (PD05 line 199: "With a destination: lose at most 1 hour") |
| PD05, PD01, PM05 | 4 hours to claim again | JUSTIFIED (M3): the value stays, now only with a tested standby |
| PD04 F.9 Maintainer signals row | 14 days silence period | JUSTIFIED (D-246) for that forge row. The value stands in PM02 line 262, YAML line 1846, SP5 line 365 and SP7 lines 162 and 221 |
| PD00 240 | nightly (P3) | UNJUSTIFIED (U-10) |
| PD01 diagram (two labels) | nightly copies | REWORDED: PD01 C.2.13 keeps "every night" |
| PD01 "Monitors the recovery objectives" row | 1-hour loss limit | REWORDED (the promise text keeps "lose at most 1 hour") |
| PD01 C.2.9 | proposed 7 days worktree retention | JUSTIFIED (X5): now a project setting, default 7 days |
| SP3 Worktrees, Worktree cleanup | 7 days | JUSTIFIED (X5), same value as a default |
| PM05, PD01, PD04, SP1, SP4, SP6 | weekly readiness check | JUSTIFIED (S1): the value stays, standby add-on only |
| SP1, SP4, SP6 | "no second machine" daily | JUSTIFIED (S1): the value stays, standby add-on only |
| PM05 | three off-home records | JUSTIFIED (M1): the ledger now holds id high mark, purge records, revocations and the epoch. Used recovery codes left by K5 |
| PD03 | Claude models at all three levels until a local provider | JUSTIFIED (S9, N4) |
| PD00, PD06, CMP | six sub-projects | JUSTIFIED (D-246 adds SP7) |
| REG F1 | 64 flows | REWORDED (73 flows) |
| PD07 I.6 | 259 rows | REWORDED (264 rows) |
| SP1 U11, U13, U14, U16; SP4 U14 and health rows; SP4 2 minutes idle cut; SP3 U10 | 30 minutes, 5 minutes, 2 hours, 15 minutes, 24 hours, 90 days, 26 hours, 8 days, 2 minutes | REWORDED: each value is still in its added line. A column or a D-245 note was added |
| PD05 G.6.1 | 10 minutes, 3 hours 10 minutes budgets | REWORDED: still in G.6.1, now the standby runbook (M5) |

### Borderline JUSTIFIED items to check in the LLD

| File, pre line | Removed text | Ruling used |
|---|---|---|
| PD00 174, 245; PD05 G.3 | "No LAN listener" | M8 (b): a user's own private network is allowed. The LLD must say which interfaces may listen |
| PD01 C.3, PD04 F.10 | private tap repo, private Chocolatey feed, plugin marketplace in a private repo | N2 (c): "GHCR only". The open list of N2 names the tap, Chocolatey and OpenCode. The Claude Code plugin marketplace has no pilot path in any text |
| PD06 M3 row, PD05 G.6.1 | the real-connector drill again at M3 | M5: the two-machine drill is the standby exit test. A one-machine restore with real connectors has no milestone |

## Task 2: disagreements between files

### A. Sign-in values (PD G.2.1 against SP1, SP3, SP4)

| # | Topic | PD text | Other text | Disagreement |
|---|---|---|---|---|
| 1 | Fresh sign-in window | PD05 76: a step-up proves a fresh sign-in. No time window | SP4 157, 195, 226: "a sign-in in the last 5 minutes". Also SP5 272 | SP4 keeps a 5-minute window that PD no longer has |
| 2 | Lockout values | PD05 78: "Keycloak's lockout is on". No values | SP1 248: "Lock after 10 failures in one hour". REG 65 (FL-47): "Lock after 10 failures in one hour" | SP1 and REG keep values that PD dropped |
| 3 | Session lifetime and owner | PD05 G.2.1 has no Session row. PD04 418: SP1 owns the surface, the token check and CSRF (no sessions) | SP1 88 and 157: "operator sign-in, sessions and CSRF". SP4 21: "SP1 owns the mechanism, sessions and CSRF". SP4 159: "Session expired, sign-in again (PD G.2.1)". SP1 33: "session, throttling" | SP1 and SP4 cite a session rule and owner that PD no longer states |
| 4 | Setup code | PD05 73: "a single-use code from `up` creates the first administrator". No life. The word "bootstrap" is gone. FL-71 gives the wizard to SP4 | SP1 33, 90: "the bootstrap code (F.10, G.2.1)". SP1 345: "Bootstrap, expiry, throttling and lock". SP4 21: a "bootstrap" sign-in screen. SP6 19: "prints the one-time bootstrap code at first start" | Two names for one code, and SP1 still lists "expiry". No file gives the code a life |
| 5 | Recovery codes after a restore | PD05 82: recovery codes are void after a restore | REG 65 (FL-47): "used codes stay used after a restore ([call C125])", and later in the same row "recovery codes are void" | The FL-47 row contradicts itself and PD |

Checked, no disagreement: machine tokens live 5 minutes (PD05 79, SP1 246, SP3 198). The delegation lasts 12 hours (PD05 80, SP1 282, SP3 25 and 199). SP3 states no session, lockout or setup-code value.

### B. Owners of FL-65 to FL-73 against the final PD

| # | Flow | Register says | Final PD says | Disagreement |
|---|---|---|---|---|
| 6 | FL-65 to FL-68 | REG 83 to 86: producer "SP1 (PD F.1, D-246)". REG finding F36: "Resolved by PD F.1 and F.9: SP1 produces FL-65 to FL-68". SP1 FL-65 to FL-68 row and SP2 56 repeat it | PD04 F.1 (lines 9 to 31) gives SP1 only "the pull of accepted reports". It gives SP4 "the feedback screens of the installation". No F.1 or F.9 row names who registers, sends reports, encrypts security reports or checks status. PD01 C.8 names only "Installation server" | The cited source does not say what the register says. SP7 54 and U1 call this owner open |

Checked, no disagreement: FL-65 to FL-68 and FL-70 owner SP7 (PD04 F.9 heading and Feedback server row). FL-69 owner SP1 (F.1 last row, F.9 Accepted reports). FL-71 owner SP4 (F.1, F.8 Setup wizard). FL-72 owner SP1 (F.1 token check, offline check and deny list). FL-73 owner SP1 (F.4 contract). C.8 steps 7, 8, 11, 16 and 17 match FL-68, FL-65, FL-69, FL-70 and FL-66.

### C. SP7 citations against the final text

| # | SP7 line | SP7 says | Final text | Verdict |
|---|---|---|---|---|
| 7 | 19 | The log holds no row D-245 or D-246 | LOG 276, 277 hold both | Stale |
| 8 | 56, 235 (U2), 272 (X2) | PM §10 says "Product side, after v1". The owner of the pull is open | PM06 25 has no "after v1". PD04 F.1 and F.9 give the pull to SP1 | Stale |
| 9 | 120 (§4.1) | SP7 holds no role in the register | REG 83 to 88 name SP7 for FL-65 to FL-70 | Stale |
| 10 | 54, 72, 234 (U1), 273 (X3) | The register reads owner SP5 for FL-26, FL-53 and FL-56 | REG 44, 74: FL-26 and FL-56 are "Reversed by D-246". REG 71: FL-53 owner is the SP1 surface. REG gives SP1 FL-65 to FL-68 (row 6) | Stale |
| 11 | 271 (X1) | "PD G.2.1 Session row" | PD05 G.2.1 has no Session row | Cited row is gone |
| 12 | 274 (X4) | PD F.9 Forge adapter and Security report handoff rows, PM §10 bullet 2, the PD G.3 note on private vulnerability reporting | PD04 F.9 now has Registration, Report and Security report rows. PM06 10 (bullet 2) names the feedback server. PD05 119 names the encrypted route | Cited text is gone |
| 13 | 196 (§6.2), 279 (X9) | T-21 names forge signals and the issue author. CMP maps T-21 to SP5 | PD05 111 names the release tags and the triage sign-in. CMP 63 maps T-21 to SP7 | Stale |
| 14 | 280 (X10) | D-160 and T-22 allow only localhost and the tailnet | PD05 112: localhost by default, remote access is a setting | Stale |
| 15 | 278 (X8) | PM §10 and PD G.3 "Secret in the record" assume an edit on the forge | PM06 write-scan bullet, PD05 110 and PD05 287 (G.8) name the feedback server. No forge edit | Stale |
| 16 | 253 (U21) | "M5 already holds feedback filing (PD H.2)" | PD06 38: M5 is "Migration" with no feedback. PD06 48: the SP7 milestone waits for a ruling | Stale |
| 17 | 82 | The quota spike has no H.4 id | PD06 142: spike S19 | Stale |
| 18 | 276 (X6) | PD G.2: SP1 issues, verifies and revokes every identity from one inventory | PD05 56: SP1 checks tokens offline, keeps its deny list and the inventory. Keycloak issues (K1) | Partly stale |

Checked, correct in the final text: PD C.8 steps 5-6, 14 and 19. PD G.1 Feedback row. PD G.3 Screener rule (D-240) and "High-impact approval by chat". PM §4.23 (14 days, the Security bar on the filing move, Accepted to Released). PM §9.1 (AP-FILE binds the exact text). PM §3.23. PD F.2.7. PD F.8 rendering rule. PD H.6 step 3.

### D. Leftovers

| # | Leftover | Where | Finding |
|---|---|---|---|
| 19 | D-247 in the PD | PD07 229, 299 | No PD text cites D-247 or R20. The matrix has no D-247 row. I.5 reads "D-184 to D-246". I.6 reads "D-01 to D-246, 264 rows". The last matrix row is D-246 |
| 20 | D-247 in SP6 | SP6 244 (U17) | The R20 content is option (a) of U17 under Q12 and D-240. No D-247 or R20 citation |
| 21 | Matrix row D-245 and SP7 | PD07 294 | The row lists SP1 to SP6. SP7 cites D-245 (K1, K3, K7, K8, K9, L1, L2, M1, N3, S8, U1, U2, U4, X2). CMPY still exempts SP7 from its "assigned rows" check, with a comment whose condition has now landed |
| 22 | R18 and R19 "not yet in this log" | LOG 298, 305 | Row D-247 (LOG 278) holds R18, R19 and R20 |

### E. Generated tables that still describe GitHub filing

The prose that contradicts each line: PM06 §10 lines 10 ("No report goes to the forge"), 13 (client identity), 15 (security route) and 20 (the status mapping waits for a ruling). PD01 C.2.12 line 304 ("No feedback uses the public issue form, maintainer labels on the forge"). PD01 C.8 line 681. PD05 G.3 line 111.

| # | Generated line | Text | Contradicting prose |
|---|---|---|---|
| 23 | PM02 251, YAML 1746 | "Filed with the operator's token. An item of Feedback Kind Security never takes this move" | PM06 13 (client identity), PM06 15 (security report sent on its route) |
| 24 | PM02 252, YAML 1754 | Filed to Received: "a maintainer-only signal on the public issue" | PM06 10, PD01 304 |
| 25 | PM02 253, YAML 1762 | Filed to Accepted: "a maintainer-only signal on the public issue" | PM06 10, PD01 304 |
| 26 | PM02 257, YAML 1797 | "The issue author marks it verified" | PM06 10, PD01 304. SP7 U8 holds the reporter actions open |
| 27 | PM02 258, YAML 1805 | "the issue author reopens" | PM06 10, PD01 304 |
| 28 | PM02 260, YAML 1826 | "the operator closes the public issue as its author. The public issue stays" | PM06 10, PD01 304 |
| 29 | PM01 283 (§3.23 fields) | "Issue Number (int)" and "Advisory Id" | PM06 10, PD04 F.9 Security report row |

Not counted: PM02 254, 255 and 262 (YAML 1770, 1779, 1846) say "a maintainer-only signal" with no forge words. PM06 20 says the status mapping waits for a ruling.

### Other leftovers seen, not counted

| Where | Text | Conflicts with |
|---|---|---|
| PD05 43 | Import token: "The import command of the CLI on the consumer machine" | S8 (a separate tool outside the product) |
| PM05 192, PD04 77, PD04 431 | "id reservation needs the second machine" | M1 (backup destination) |
| SP6 20 | private tap repo, private Chocolatey feed, private npm scope | N2 (c) |
| SP6 93 | "One offline ed25519 key" | X3 (a file connected only to publish) |
| REG 44, REG 74 | FL-26 contract "F.9 Forge adapter", FL-56 contract "F.6 `feedback.signal`" | Both PD rows are gone. The flows are kept for traceability |

## Totals

- Task 1: 666 removed lines. 346 REWORDED, 310 JUSTIFIED, 10 UNJUSTIFIED (PD05 6, PD04 1, PM06 1, PD06 1, PD00 1).
- Task 2: 29 disagreements (A 5, B 1, C 12, D 4, E 7).
