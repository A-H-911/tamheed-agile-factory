# Gaps from the D-250 apply

Date: 2026-12-05

Status: J1 to J4 and K1 RULED on 2026-12-05 (D-251). The other rows are fixed or carried.

Two writers applied D-250: W1 to `08-subprojects/sp1` to `sp6`, W2 to `sp7`, `06-product-design/` and `01-process-model`. Each listed the places where a ruling was unclear. This file sorts them.

## W1 (SP1 to SP6)

| Id | Gap | Bin | What happens |
|---|---|---|---|
| J1 | SP7 U17 (D-250) says a queued report goes only to the destination and security key it was approved for. D-249 (H12) lets waiting reports go to a changed address after a confirmation that shows both addresses and the count | Operator | Asked below |
| J2 | SP7 U10 (D-250): a report refused for a revoked key is encrypted again under a new request id. D-248 (F7) asks for a new AP-FILE approval only when the text changes. No ruling says whether the new encryption needs a new approval | Operator | Asked below |
| W1-3 | B4-20 against "the data volume mounts on `server` only" (PD C.5, D-168). Who runs the dumps and the Keycloak export | Carried | Read as: the server's own subfolder mounts on `server` only, and each other service's subfolder on that service only. The owner of the dump job is an LLD item under D-245 (M1, K4) |
| W1-4 | B4-20's SP1 limits were written in SP6 only | Fixed | A health bullet added to SP1 §1.1 [D-250] |
| W1-5 | SP7 U4: where an installation enters an invitation code | Fixed | The same Feedback settings screen that starts registration (SP1 §6.1) |
| W1-6 | B4-16 and B4-8 text left out | Fixed | SP2 U31: hashes only, the count is a project setting set again after the pilot (both in the question the operator answered). SP4: the F.8 CSRF token still guards the main origin (part of B4-8 (a)) |
| W1-7 | B4-13 names the SP4 exporter as a consumer, and SP4 had no position text | Fixed | SP4 telemetry export row |
| W1-8 | B4-3: "agents, commands and skills under `.opencode/` stay free" | Confirmed | It was in the question the operator answered |
| W1-9 | B4-15: who refuses a paid call that cannot be bounded | Carried | SP2, which owns budget admission. The writer placed it in SP2 §5 |
| W1-10 | N1b: does the installation keep the recovery code | Fixed | It does not, or a copy of the backup could recover. Added to SP1 §6.1. This is the purpose of N1b (a) |
| W1-11 | Builder's remainders (bus mechanism, journal format, drift timer, phone layout, census output, Compose layout, binding mechanism) | Carried | Stay Builder's, as D-250 confirms |

## W2 (SP7, product design, process model)

| Id | Gap | Bin | What happens |
|---|---|---|---|
| W2-1 | The quota refusal text: "feedback server full, retry after <date>" (D-246) against "server busy, try after <date>" (D-250 U15, the exact text in the question the operator answered) | Fixed | Replaced in SP7, PD, PM and the register |
| W2-2 | J1 again (U17 against H12) | Operator | J1 |
| W2-3 | The U4 registration spike has no id | Fixed | S21 in PD H.4 (fidelity fix) |
| W2-4 | What SP7 stores to check the recovery code | Fixed | Its hash only, as N1 (a) said; N1b moved the code out of the backup and kept the check. SP7 §6 |
| W2-5 | The 51st report of a day: kept and retried? | Operator | J3 |
| W2-6 | A failed key-file check on the installation | Operator | J4. The old U11 text "an unverified key holds the report" went out with the corrected U11 |
| W2-7 | Where the installation stores its client credential; the check that keeps a security report off the ordinary route; the health-screen part of U17 | Carried | LLD (D-245 U4 for the credential); a test for the route check |
| W2-8 | PM §9.2 kept the pre-D-250 wording of the contract check, replay order and brakes | Fixed | `01-process-model/05-bugs-gates-journal.md` [D-250] |
| W2-9 | SP7 U5 keeps option (a)'s factors (D-245 K8) and the pull-only service client | Confirmed | Option (a) was taken; the batch text added to it |

## Rows for the operator

Merit pass by Codex and OpenCode before the ruling.

### J1. A waiting report and a changed server address (U17 against H12)

- (a) [mine] A new address first needs a new registration (U17). Then the H12 confirmation, which shows both addresses and the count, is the new approval of the destination for the waiting ordinary reports. A waiting security report also goes: its encryption is to the keys of the pinned key file, which do not depend on the server address, so its stored bytes stay valid.
- (b) Each waiting report needs a new AP-FILE approval.
- (c) Waiting reports are withdrawn and filed again.

### J2. A security report encrypted again after a key revocation (U10 against F7)

- (a) [mine] No new AP-FILE approval: the text and the destination are unchanged. A new request id, as U10 says. The report's history records it.
- (b) A new AP-FILE approval each time.

### J3. The 51st report of one day (D-246 limit)

- (a) [mine] The installation keeps it and sends it the next day, as for the quota refusal (U15).
- (b) The installation refuses to queue it and tells the operator.

### J4. The pinned key-file check fails on the installation

- (a) [mine] The security report stays on the installation, unsent, with "security key check failed". The health screen shows it. It goes when a release with a valid key file is installed.
- (b) As (a), and the operator may also export the encrypted file to send by another way.

### Merit pass on J1 to J4 (before the ruling)

- J1. Codex prefers (b): even unchanged ciphertext shows the reporter's identity and timing to the new server, so each report needs a fresh AP-FILE. OpenCode amends (a): ordinary reports move after the new registration and H12; a security report moves only if the approved key fingerprint is unchanged; a report whose send to the old server had a lost reply is checked with the old server first, or the history can split.
- J2. Codex prefers (b): U17 binds the approval to the security key as well as the destination. OpenCode agrees with (a): the approved text and destination do not change; record the old and new fingerprints; use only a verified pinned key file; never send plaintext or use the old key.
- J3. Both amend (a): retry with the same request id at the reset time that SP7 gives, not at local midnight; show the backlog; no retry when sending is off or the report is withdrawn.
- J4. Both agree with (a). OpenCode: tell a damaged key file (repair from the signed bundle) from a bad or revoked release key (needs a new release). Codex: without a trusted key there is no safe export, so (b) is unsafe.

## Rulings (operator, 2026-12-05)

The operator took every marked recommendation, with the reviewers' amendments. Recorded as D-251.

- J1: (a) as amended. After the new registration (U17), the H12 confirmation approves the move of the waiting ordinary reports to the new address. A waiting security report moves only if the key fingerprint is unchanged. A report whose send to the old server had a lost reply is first checked with the old server, so its history does not split.
- J2: (a). Encrypting a security report again after a key revocation needs no new AP-FILE approval. It uses only a verified pinned key file. The report's history records the old and the new key fingerprints. Never plaintext, never the old key. The "approved key" of U17 is the approved key file of the release.
- J3: (a) as amended. The installation keeps the refused 51st report and retries with the same request id at the reset time that the server gives, not at local midnight. The backlog shows. No retry when sending is off or the report is withdrawn.
- J4: (a) as amended. The report stays unsent with "security key check failed", shown on the health screen. A damaged key file is repaired from the signed bundle. A bad or revoked release key needs a new release. A report is never sent with an untrusted key, and there is no manual export.

## Row from the fidelity check

### K1. Withdrawal from Filing Pending while sending is on (OpenCode, fidelity check)

D-249 (H5) allows the withdrawal from Filing Pending only while feedback sending is off. D-250 (U8 with H5) rules the case of a send whose reply was lost, but does not say whether sending must be off. The YAML move keeps "feedback sending is off".

- (a) [mine] Allowed at any time in Filing Pending, sending on or off. Dispatch of that report stops at once. When a send was tried and its reply was lost, the check by request id at the next contact decides whether the server also gets the withdrawal.
- (b) Only while sending is off, as D-249 (H5). With sending on, the operator first turns sending off, or waits for Filed and withdraws through the server.

Merit pass on K1 (before the ruling): both reviewers choose (a) and reject (b), because turning sending off stops every other report and does not recall a send in flight. Amendments: the local withdrawal cancels the report's queued dispatch and retries in the same step; a send already in flight is checked by request id once it settles; a later status poll never reopens the withdrawn item; when the server refuses the withdrawal (a maintainer changed the status first), the screen shows "withdrawn here; server withdrawal refused" with a way to resolve it, never a full withdrawal.

K1 RULED (operator, 2026-12-05): (a) with the reviewers' amendments. Recorded in D-251.
