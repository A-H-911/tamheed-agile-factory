# Step 3: six sub-project designs (roadmap H.6 row 3)

Approved approach (operator, 2026-12-04):

- Rulings in three bins:
  - Traced: cites a section or decision. No question.
  - Operator's: visible across sub-projects, to the operator, in stored data or at a security boundary. Goes in the design's unresolved table with options and a recommendation, ruled in one batch on a generated page (as Gate A).
  - Builder's: internal to one sub-project, or settled by a named H.4 spike. Listed, not asked.
  - Nothing moves from a design into the process model or product design without a ruling.
- SP1 first: flow register, then SP1 in full, then the operator's ruling on SP1's open decisions. Then SP2 to SP6.
- SP2 to SP6 drafted by five parallel subagents. Each writes only its own file, edits no spec, marks each sentence traced or new, decides nothing. One cross-design reviewer that wrote none of them.

## Files

All under `.claude/specs/design/08-subprojects/`:

- `00-flow-register.md`: every cross-project flow. Columns: id, producer, consumer, owner, contract section, failure behaviour, exit test. Owner = the sub-project that defines and versions the contract and answers for its tests.
- `00-template.md`: the design template.
- `sp1-server-core.md` to `sp6-distribution.md`.
- `00-completeness.md`: per sub-project, the matrix decisions, capability rows, H.5 rows, milestone exit test and G.3 threat rows it must cover. A script checks that coverage.

## Template (fixed by H.6 row 3)

Scope; dependencies (sub-projects, spikes); data owned; flows (by register id); failure behaviour per boundary; security boundary; acceptance tests (named tests and expected outcomes only, case specs are step 5); unresolved decisions (bin, options, recommendation).

## Rules for authors

- Cite, never restate a rule: point to PM §x or PD y.
- Step 2 contract gaps to check in `04-interfaces.md`: "claim unknown after restore", "Go lost in restore" at AP-GO, promotion row states.
- Name the owner of the second-machine process (reservations, purge records, revocations, hourly manifest, heartbeat watch, weekly check).
- No product code. No case specs (step 5), spikes (step 4) or file-level plans (step 6).
- The SP5 author never reads `tamheed-analysis/05` or `10`. Subagents send no fleet messages.
- Docs follow controlled English (STE lint).
- The public-repo rule: no secrets, absolute paths, host names or personal data.
