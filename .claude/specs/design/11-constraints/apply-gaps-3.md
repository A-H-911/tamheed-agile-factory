# Gaps reported while applying D-248

Recorded 2026-12-05. Each item goes to the operator as a question. None is decided.

| Id | Gap | Source |
|---|---|---|
| H1 | F1 adds a Report Id field. It does not say what happens to the Issue Number field of PM §3.23 | D-248 F1 |
| H2 | G1 (one bundle built and signed once, copied to each pilot machine) does not say whether it also replaces the D-245 N2 fallback wording "a signed bundle built on the machine" | D-248 G1, D-245 N2 |
| H3 | G20 does not cover the old minimum password length of 15 characters | D-248 G20 |
| H4 | The names and moves of the security route's "own states" (F1, C11) | D-248 F1, C11 |
| H5 | Can a report in Filing Pending be withdrawn or closed while feedback sending is off (F5) | D-248 F1, F5 |
| H6 | Who may read a private report and its status. The merit pass said: only the reporting installation and the maintainers read a private report, and anyone reads a published title and status. The F1 ruling line does not state it | D-248 F1, merit pass |

H2 is confirmed by the product design writer: D-245 N2's fallback ("a signed bundle built on the machine") and D-248 G1 ("built and signed once by the maintainer") are both kept in PD C.2.14 and F.10.

## From the designs and register writer

| Id | Gap | Source |
|---|---|---|
| H7 | How the feedback server reads the release notes, and from which repo host (GitHub, Forgejo, or both) | SP7 U13, D-248 C12 |
| H8 | Does the feedback server image join the signed bundle, and when does the quota spike (S19) run | SP7 U21 |
| H9 | What serves the setup and the local repair screens while SP1 is down | D-248 G8 |
| H10 | Who runs the expiry of captured prompt text | D-248 G30 |
| H11 | Who configures TLS for the chosen private address | D-248 C9 |
| H12 | The form of the confirmation before sending to a changed destination | D-248 F5 |
| H13 | Who owns the F8 load test (two Keycloak servers on one machine) | D-248 F8 |

H6 (who reads a private report) is also SP7 U7. H4 (security states) is also the designs writer's item. The spike ids for C8 and G20 are mechanical: S17 and S20 already exist in PD H.4.

## Rulings (operator, 2026-12-05)

The operator accepted every recommendation, in four groups.

| Row | Ruling |
|---|---|
| H1 | The Issue Number field of PM §3.23 is dropped. The Report Id replaces it |
| H2 | G1 replaces the D-245 N2 fallback wording: the fallback is the one signed bundle that the maintainer builds once and copies to each pilot machine |
| H3 | The minimum password length of 15 characters becomes a Keycloak password policy. Spike S20 checks it with the lockout values. Fallback: Keycloak's default |
| H4 | A security report uses the same states as an ordinary report, with its own move on the encrypted route. Only maintainers with the security role see it. Released is set through the maintainer-only record, never through public release notes |
| H5 | A report in Filing Pending can be withdrawn while sending is off. It then never leaves the installation |
| H6 | Only the reporting installation and the maintainers read a private report and its full status. Anyone reads a published title and status |
| H7 | The feedback server reads release notes from the product repo's host that the maintainers configure (GitHub or Forgejo), through that host's release API |
| H8 | The feedback server image ships in the same signed bundle. Spike S19 runs with the other spikes, before the LLD |
| H9 | The CLI serves the setup wizard and the local repair screen as a small local page on the machine, so they work while SP1 is down. SP4 builds the screens, SP6 the CLI side |
| H10 | SP1 runs a daily job that deletes expired captured prompt and completion text |
| H11 | Setup configures TLS for the chosen private address: with Tailscale it fetches the certificate itself, with the user's own name the user supplies the certificate files. SP6 owns it |
| H12 | Before sending to a changed feedback destination, a confirmation shows the old and the new address and the number of reports waiting |
| H13 | SP7 owns the load test of two Keycloak servers on one machine (D-248 F8), with SP6 |

## Left after the D-249 apply (for the next batch or the LLD)

All six were ruled or confirmed in batch 4 (D-250, `batch4.md`): H5 with SP7 U8, H8, H7, H3, H4 and H9 in confirmations A3 and the C-group.

- H5: the Withdrawn move from Filing Pending copies the actor (OP) and approval ("no") of the existing Withdrawn move. Confirm.
- H8: "the same signed bundle" does not say whether it is the release bundle or the pilot bundle.
- H7: the release-notes reader's behaviour when the repo host is unreachable, and its credential.
- H3: the exact Keycloak default for the password length (S20 measures it).
- H4: the name of the security route's move (mechanical under D-245 L2).
- H9: register FL-71 and FL-43 still name the old place of the setup and repair screens. `00-completeness.md` still says 266 matrix rows (now 267). Both are mechanical fixes.
