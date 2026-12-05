# Gap bugs and the feedback protocol (draft, rev 2)

Status: DRAFT for the operator. Rev 2 applies an advisor review: the cause is confirmed late and by an independent
actor, the "accepted means a release" rule is kept as stated, and the cross-tenant bridge has explicit controls.
Builds on `09-workflows-and-links.md` (§1.1 hierarchy, §1.2 closed stories, §1.3 rule T, §1.4 releases) and D-61 to D-63.

## A. Bugs that come from a gap

### A1. The problem

D-45 makes a sprint bug a child of the User Story it breaks. That fits a bug that violates an acceptance criterion the
story already has. It does not fit a bug that no criterion and no story covered. The tamheed field found defects against
slices, phases and criteria, not always against one story (`10-mapping-review.md`). Calling a gap a defect hides an
incomplete plan. Calling every gap new scope lets a shallow specification go unowned.

### A2. Cause: proposed at triage, confirmed at Resolved

Every Bug and Production Bug carries a **Cause**. The cause is usually unknown at triage, so it has two steps:
- **Proposed cause** at triage, by the reporter or the Analyst. It decides the first placement.
- **Confirmed cause** at Resolved, by the Verifier or the operator. A specification or requirement gap is a miss in the
  intake that the Analyst produced, and the cause moves work between rework and new scope. So the Analyst never
  confirms its own gap (the D-47 separation).

| Cause | Meaning | Where it lives | What verifies it | Counts as |
|---|---|---|---|---|
| Implementation | The code violates an existing acceptance criterion | Bug, child of that story (D-45) | That criterion Met again, plus rule T | Rework |
| Specification gap | The story exists, its criteria missed this case | Bug, child of that story, plus a new Acceptance Criterion (see A3) | The new criterion Met, plus rule T | Rework, spec-gap count on the story |
| Requirement gap | No story covers this behaviour | A new User Story (Requirement), source = the report, through a Change Request (Adds) under the seal level. The Bug closes as Converted, linked Derives From | The new story's criteria | New scope |
| Integration gap | Each story passes alone, they fail together | OPEN, see A5 question 1 | An integration criterion, plus a regression E2E test | Rework at Feature level |
| Design gap | A decision was wrong or missing | Issue (Question) plus a Change Request that Amends or Supersedes the Decision. Code fixes are Bugs under the affected stories | The amended decision approved, then the Bugs verified | Rework, decision-quality count |
| Environment | Not product behaviour (CI, config, data, infra) | Task or Issue (Impediment), not a Bug | The Task's rule T | Neither |

### A3. A new criterion on a story that is already Closed

- The new Acceptance Criterion needs the operator's approval (06 §3.8).
- While the story is Closed, the criterion's subject is the **Bug** (it Tests the Bug). So a closed Feature or Epic does not fail `acs-met` on an unmet live criterion.
- When the Bug is verified, the criterion also gets a Tests link to the story and stays as a regression criterion.
- The story stays Closed (09 §1.2). The change is recorded as a Change Request and raises the project's Plan Revision.

### A4. Reclassification during the fix

When the cause changes after work started:
- **To requirement gap:** the Bug closes as Converted. The new story enters the sprint under the seal level (S1: operator approval). The open fix Tasks re-parent to the new story, journaled. The connector's active item becomes the new story, so the hard block keeps the agent working without a gap.
- **Points:** a Bug that followed its parent had no points, and the new story gets an estimate. A Bug with its own points hands them to the new story.
- **Production:** a requirement gap found after deployment stays a **Production Bug** until the new story is approved. It keeps the Severity 1 fast path and the defect checks. Its Found In link must point at the new story by Resolved.

### A5. Questions for the operator

1. An integration gap has no single story. Its Bug parent: (a) the Feature where the stories meet, allowed only for Cause = Integration (recommended), or (b) an Enabler story "integrate X and Y" created at triage, so every Bug keeps a story parent.
2. Do you approve the six causes, and the Verifier or you confirming the cause at Resolved?

## B. The feedback protocol (rev 4: public channel, hardened)

### B1. Rules (operator, fixed)

- Each feedback that the operator accepts as the Tamheed Agile Factory owner leads to a new release. Feedback accepted on the same day ships together (D-65).
- Feedback reaches the product through a **public component**, GitHub for example (D-67). Each report carries sufficient context.
- The Tamheed Agile Factory repo is notified of feedback, and its team analyzes, approves, fixes, releases and informs the clients.
- A released fix that nobody can re-run stays open on the client until confirmed (D-66).
- There is no tenant-to-tenant path any more. The F-02 exception of rev 2 is gone. The operator's own fleet also reports through the public channel.

### B2. Actors

| Actor | Where | Role |
|---|---|---|
| Client server | Any Tamheed Agile Factory server (the operator's fleet in v1, other operators later) | Builds the report, files it after its operator approves the exact text, tracks it, upgrades, verifies |
| Public inbox | GitHub Issues on `A-H-911/tamheed-agile-factory`, through an issue form | Receives reports. Maintainer-only signals carry the status |
| Private inbox | GitHub private vulnerability reporting on the same repo | Security reports. Never a public issue |
| Product team | This repo: the operator plus its agents. After v1 also the operator's own Tamheed Agile Factory server tracking the product project | Notified, triages, accepts or declines, fixes, releases, informs |

### B3. Client-side lifecycle (before and after filing)

```text
Proposed ─operator approves exact text─▶ Filed ─maintainer label─▶ Received ─▶ Accepted ─▶ Released ─author verifies─▶ Verified
   │                                        │                              └─▶ Declined            └─ author reopens ─▶ Filed
   ├─ Rejected / Duplicate (operator)       └─ Withdrawn (operator, the author closes the issue)
   └─ Local tool (stays local, never filed)
```

### B4. Sufficient context, safely

- The client server assembles a **report bundle**: kind (Defect, Friction, Feature request, Docs), versions (server, connector, host, OS), the failing request by type and id, the work item types and states involved (never their content), a redacted log excerpt, trace ids, repro steps, expected and actual result.
- The Screener redacts tenant data, paths, tokens and personal data. It only suggests. **The operator approves the exact public text.** A public issue cannot be made private, so this approval is the control.
- Security defects go to private vulnerability reporting.

### B5. Trust: who can move a report

Anyone can open an issue or comment on a public repo. So:
- **Clients act only on maintainer-only signals:** labels, the milestone, a published GitHub Release, or a comment by a maintainer account. Comments by anyone else never change a client's state.
- A status message names a version only. The upgrade itself always comes through the release channels (D-20), never from a link in a comment.
- **"Verified" and "reopened" count only from the issue's author** (the account that filed it).
- A client tracks a report by the **issue number returned at filing**, not by a footer that anyone can copy.
- The client server checks the maintainer list at each poll (the repo's collaborators with write access).

### B6. How this repo is notified (no GitHub CI, F-15)

- It starts with the first public release (no client exists before). After v1, the operator's own Tamheed Agile Factory server tracks the product project. Its GitHub intake adapter polls new issues and creates Proposed intake items there.
- **Issue text never enters an agent that can commit or release.** The session brief shows only a count and issue numbers. Triage runs in an agent with read-only tools (no edit, no shell writes, no git). Its output is a proposal (Cause, duplicate, product item type) for the operator.
- Detection must not rely only on a label: an issue filed through the API by an account without write access may lose the form's label. The adapter also matches the issue form's fields. To verify on GitHub with a non-maintainer account.

### B7. Release kind per feedback kind

| Feedback becomes | Release | Version bump (D-52) | Checks |
|---|---|---|---|
| Defect (Production Bug) | Patch release, no sprints | patch | rule T, regression suite, upgrade rehearsal on copies of tenant stores |
| Severity 1 Defect | Hotfix release at once, never waits for the day's batch | patch | as above |
| Docs, Friction | Patch release | patch | rule T where code changed, regression suite |
| Feature request (requirement gap) | Planned into a normal Release (sprints, regression E2E, D-45) | minor | full release checks |

- The **same-day batch** ships when every item in it is verified. An item that is not ready by the end of its day moves to the next day's batch. Severity 1 never waits.
- Release notes in English and Arabic, approved by the operator at Go (D-19). Notes cite issue numbers only.
- After the Release is published, the public issue closes with a maintainer comment `released vX.Y.Z`. The client's own item stays open until its author verifies (D-66). A later author comment `reopened` reopens the issue.

### B8. Questions for the operator

1. **Filing approval.** Filing publishes project details and cannot be undone. D-34 accepted chat approvals that an agent could forge. Options:
   - (a) **Browser submit (recommended):** the server opens the prefilled issue form, and you press Submit. A human action is built in. No token is stored. The issue number reaches the client when it finds the issue by its random install id at the next poll. A very long bundle may not fit a URL, so a long log excerpt goes in as a second comment by you.
   - (b) **Token filing:** the server files with your GitHub token (issues scope, stored per machine) after a web UI approval behind your login. A chat approval alone is not enough. The client gets the issue number at once.
2. **Other operators later:** the same public issues on the code repo for everyone (recommended for v1), or a separate public feedback repo so the code repo's issues stay clean.
