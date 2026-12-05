# Sub-project completeness lists (step 3)

Status: DRAFT. For each sub-project: the decisions that the coverage matrix (PD I, `../06-product-design/07-coverage-matrix.md`) assigns to it, its capability-map rows (PD D), its H.5 rows, its H.2 milestone exit test and its G.3 threat rows.
`completeness.py` in this folder checks the decision ids and H.5 rows against each `spN-*.md` that exists. Run it with `uv run completeness.py`. It prints a summary and exits 1 on a gap.
The decision lists and H.5 lists below are the output of `uv run completeness.py --lists`. Run it again after a matrix change and paste the output.

## Reading rules

| Matrix Sub-project cell | Reading |
|---|---|
| Names SP1 to SP7 | Each named SP. `PD` beside an SP is ignored: `PD, SP2` reads SP2 |
| Holds the word `all` (also `SP4, all docs` for D-19) | SP1 to SP6. `all` was written before SP7 existed (D-246) |
| "no build" (D-238), or no SP named | No build work. D-238 left no row without a reading |

- Ids match on word boundaries, so D-18 never matches D-180. F- rows count as decisions.
- H.5 rows have no ids in the source. This folder keys them H5-01 to H5-16 in table order. D-248 added the feedback server row as H5-15, so the stalled `Verifying` claim row moved from H5-15 to H5-16.
- G.3 rows have no ids and no sub-project column. This folder keys them T-01 to T-28 in table order. Newer rows go to the end of the G.3 table so that the keys stay stable [D-250]. The mapping of threat rows to sub-projects below is this author's reading of who builds each control. It is not in the product design.

## H.5 keys

| Key | Sub-projects | Exit test |
|---|---|---|
| H5-01 | SP1, SP2 | Authenticated queueing and verdict authority |
| H5-02 | SP1, SP6 | Restore from a backup older than a purge and an approval revocation |
| H5-03 | SP5 | Import map that is package-qualified and one-to-many |
| H5-04 | SP3, SP4 | Connector silence |
| H5-05 | SP2 | Worker restart during paid calls |
| H5-06 | SP1, SP2, SP6 | Release candidate walk-through: a version override and a two-repo partial deploy |
| H5-07 | SP1, SP2, SP3 | Diverged main at promotion |
| H5-08 | SP1, SP3 | Parallel merge failure: two pull requests pass at their heads, both merge, and the post-merge run on the second merge commit fails |
| H5-09 | SP1, SP2 | Partial promotion: repo A tagged, repo B diverged, with a lost acknowledgment after the tag |
| H5-10 | SP1, SP2, SP6 | Restore between repo A's tag and repo B's, with AP-GO answered in the lost window |
| H5-11 | SP1, SP6 | Home-server-loss drill run by the G.6.1 standby runbook, the exit test of the standby add-on |
| H5-12 | SP1, SP3 | Worktree setup fails after the claim is granted |
| H5-13 | SP2 | Duplicate event and a crash after an external effect |
| H5-14 | SP1, SP6 | Restore after an issue created in the lost window |
| H5-15 | SP7, SP1, SP2, SP4 | Feedback server end to end (D-248, F6) |
| H5-16 | SP1, SP2, SP3 | A `Verifying` claim with no merge, or no chore Task close, for the stall time (default 24 hours) |

## G.3 keys and this author's mapping

| Key | Threat | Sub-projects |
|---|---|---|
| T-01 | Untrusted text steers an agent | SP2, SP1 |
| T-02 | Prompt injection into consumers | SP2, SP1 |
| T-03 | Approval forgery in chat | SP3, SP1, SP2 |
| T-04 | Question swap | SP3, SP1, SP2 |
| T-05 | Undocumented host behaviour changes | SP3, SP6 |
| T-06 | Pre-filled or timeout answers | SP3 |
| T-07 | High-impact approval by chat | SP1, SP2, SP4 |
| T-08 | Web rendering attack | SP4, SP1 (minimal approval page) |
| T-09 | Agent worker stall | SP2, SP1, SP6 |
| T-10 | Absent connector | SP1, SP3, SP4 |
| T-11 | Cost race | SP2 |
| T-12 | Hook bypass | SP3, SP1 |
| T-13 | Forged or hollow test results | SP1, SP2 |
| T-14 | Unapproved tag | SP1, SP2 |
| T-15 | Returning former home server | SP1, SP3 |
| T-16 | Tampered release artifact | SP6 |
| T-17 | Untested bytes ship | SP1, SP2 |
| T-18 | History rewrite hides proof | SP1 |
| T-19 | Sandbox escape or data reach | SP1, SP6 |
| T-20 | Secret in the record | SP1, SP4 |
| T-21 | Spoofed feedback status | SP7 (SP5 until D-246) |
| T-22 | Network exposure | SP1, SP6 |
| T-23 | Cloud data exposure | SP2 |
| T-24 | Runaway agent cost | SP2 |
| T-25 | Supply chain | SP6 |
| T-26 | Revoked machine identity | SP1, SP3 |
| T-27 | Feedback server flood | SP7 |
| T-28 | Copied backup takes the feedback history | SP7, SP1 |

## Per sub-project

### SP1 server core

- Decisions (164): F-02, F-04, F-05, F-07, F-17, D-03, D-05, D-07, D-09, D-15, D-19, D-22, D-23, D-24, D-25, D-26, D-30, D-31, D-32, D-36, D-37, D-38, D-39, D-42, D-44, D-45, D-46, D-47, D-48, D-49, D-50, D-51, D-52, D-56, D-61, D-62, D-63, D-64, D-71, D-72, D-73, D-75, D-76, D-77, D-78, D-79, D-81, D-82, D-83, D-84, D-85, D-86, D-87, D-88, D-89, D-90, D-91, D-92, D-93, D-94, D-95, D-96, D-97, D-101, D-102, D-103, D-106, D-107, D-108, D-109, D-110, D-111, D-112, D-113, D-114, D-115, D-119, D-121, D-123, D-124, D-126, D-127, D-128, D-129, D-130, D-134, D-135, D-137, D-140, D-141, D-143, D-144, D-145, D-146, D-148, D-149, D-151, D-152, D-153, D-155, D-160, D-167, D-168, D-169, D-171, D-172, D-173, D-175, D-176, D-177, D-178, D-179, D-180, D-181, D-182, D-183, D-184, D-185, D-186, D-187, D-189, D-191, D-192, D-193, D-194, D-195, D-198, D-199, D-200, D-201, D-202, D-203, D-204, D-207, D-209, D-210, D-211, D-213, D-215, D-218, D-220, D-226, D-227, D-228, D-229, D-230, D-231, D-232, D-233, D-234, D-235, D-236, D-237, D-240, D-241, D-242, D-245, D-246, D-247, D-248, D-249, D-250, D-251, D-252
- Capability rows: CA-01 (project mode), CA-02, CA-03, CA-04, CA-05, CA-06, CA-07 (rule T), CA-08, CA-09, CA-10, CA-12 (brief and journal), CA-13 (records), CA-14 (git export and read tools; "will not do" row), CA-16, CA-17, CA-18, CA-19 (write scan), CA-20, CA-21 (upgrades). D.2.1: multi-tenant server, A2A edge, claims and leases, sprints and releases, trusted runs, Chore enabler, Product Goal, flow advice, restructuring guard.
- H.5 rows: H5-01, H5-02, H5-06, H5-07, H5-08, H5-09, H5-10, H5-11, H5-12, H5-14, H5-15, H5-16.
- H.2 exit test: M1 Core skeleton. Gate C is part of it: a same-machine restore into isolated staging, with the original fenced. The two-machine drill is the exit test of the standby add-on (D-245, M5).
- G.3 rows: T-01, T-02, T-03, T-04, T-07, T-08, T-09, T-10, T-12, T-13, T-14, T-15, T-17, T-18, T-19, T-20, T-22, T-26, T-28.

### SP2 agents

- Decisions (94): F-01, F-07, F-10, D-06, D-07, D-08, D-12, D-16, D-19, D-24, D-27, D-28, D-32, D-34, D-35, D-37, D-41, D-43, D-47, D-52, D-53, D-64, D-74, D-80, D-81, D-91, D-97, D-103, D-105, D-111, D-115, D-116, D-117, D-118, D-120, D-121, D-122, D-125, D-131, D-133, D-136, D-137, D-138, D-142, D-147, D-153, D-156, D-158, D-162, D-163, D-164, D-165, D-166, D-167, D-169, D-171, D-172, D-173, D-174, D-175, D-178, D-179, D-180, D-186, D-187, D-189, D-192, D-197, D-198, D-199, D-200, D-201, D-203, D-209, D-211, D-213, D-217, D-218, D-219, D-220, D-226, D-227, D-228, D-231, D-235, D-236, D-237, D-240, D-241, D-242, D-245, D-247, D-248, D-250
- Capability rows: CA-01, CA-03, CA-04, CA-05, CA-07, CA-11, CA-13, CA-15, CA-19, CA-24. D.2.1: A2A conversation, LLM abstraction and budgets, Chore enabler (Scrum Master), restructuring guard.
- H.5 rows: H5-01, H5-05, H5-06, H5-07, H5-09, H5-10, H5-13, H5-15, H5-16.
- H.2 exit test: M2 Agents.
- G.3 rows: T-01, T-02, T-03, T-04, T-07, T-09, T-11, T-13, T-14, T-17, T-23, T-24.

### SP3 connectors

- Decisions (60): F-03, F-07, F-13, D-07, D-10, D-11, D-12, D-14, D-15, D-16, D-19, D-24, D-26, D-29, D-30, D-32, D-34, D-37, D-41, D-42, D-48, D-53, D-57, D-58, D-59, D-70, D-71, D-74, D-78, D-98, D-101, D-104, D-105, D-107, D-119, D-121, D-132, D-139, D-171, D-178, D-179, D-185, D-187, D-192, D-203, D-208, D-210, D-218, D-227, D-234, D-236, D-239, D-240, D-241, D-242, D-245, D-248, D-249, D-250, D-252
- Capability rows: CA-06 (hooks), CA-12, CA-13 (capture), CA-23, CA-24. D.2.1: claims, branches, worktrees; Chore enabler (`connect`).
- H.5 rows: H5-04, H5-07, H5-08, H5-12, H5-16.
- H.2 exit test: M3 Connectors. M3 repeats the one-machine restore drill with real connectors (D-248, C2). Both hosts pass it (D-245, N5).
- G.3 rows: T-03, T-04, T-05, T-06, T-10, T-12, T-15, T-26.

### SP4 web control plane and observability

- Decisions (53): F-06, F-07, F-09, D-12, D-18, D-19, D-24, D-32, D-39, D-53, D-54, D-68, D-77, D-121, D-128, D-131, D-136, D-143, D-162, D-171, D-178, D-181, D-185, D-192, D-193, D-194, D-195, D-199, D-200, D-201, D-202, D-203, D-207, D-209, D-211, D-212, D-213, D-218, D-219, D-220, D-226, D-227, D-237, D-239, D-240, D-242, D-245, D-246, D-248, D-249, D-250, D-251, D-252
- Capability rows: CA-13 (inbox), CA-14 (views), CA-15. D.2.1: web control plane, observability, Product Goal, flow advice, Definition of Done view, restructuring guard.
- H.5 rows: H5-04, H5-15.
- H.2 exit test: M4 Control plane.
- G.3 rows: T-07, T-08, T-10, T-20.

### SP5 tamheed import tool (the separate tool of D-245 S8. Feedback moved to SP7 by D-246)

- Decisions (33): F-07, F-12, D-04, D-19, D-24, D-32, D-40, D-41, D-60, D-63, D-65, D-66, D-67, D-69, D-80, D-121, D-171, D-178, D-192, D-203, D-208, D-215, D-216, D-218, D-227, D-237, D-240, D-241, D-242, D-245, D-247, D-248, D-250
- Capability rows: CA-21 (importer). CA-10 (feedback) and the D.2.1 public feedback channel moved to SP7 (D-246).
- H.5 rows: H5-03.
- H.2 exit test: M5 Migration and feedback.
- G.3 rows: none after D-246. T-21 moved to SP7.

### SP6 distribution

- Decisions (51): F-07, F-14, F-15, F-16, F-17, D-13, D-17, D-19, D-20, D-24, D-32, D-33, D-74, D-121, D-127, D-130, D-151, D-154, D-155, D-157, D-159, D-161, D-162, D-167, D-168, D-171, D-175, D-177, D-178, D-182, D-184, D-191, D-192, D-203, D-206, D-218, D-227, D-234, D-236, D-237, D-239, D-240, D-241, D-242, D-245, D-247, D-248, D-249, D-250, D-252, D-253
- Capability rows: CA-21 (upgrades), CA-25 (tests also in every sub-project).
- H.5 rows: H5-02, H5-06, H5-10, H5-11, H5-14.
- H.2 exit test: M6 Distribution and v1.0. SP6 also owns the one-machine free-path exit test (D-245, S12) at M3, with every sub-project contributing (D-248, G14).
- G.3 rows: T-05, T-09, T-16, T-19, T-22, T-25.

### SP7 feedback server

- Decisions (9): D-68, D-242, D-245, D-246, D-248, D-249, D-250, D-251, D-253
- Capability rows: CA-10 (feedback) and the D.2.1 public feedback channel, by this author's reading of D-246.
- H.5 rows: H5-15.
- H.2 exit test: built in M5, with its own end-to-end exit test, H5-15 (D-248, F6).
- G.3 rows: T-21, T-27, T-28.

### Cross-cutting

- H.2 Pilot (Gate B) and v1 acceptance span SP1, SP2 and SP3. No single design owns them.
- CA-22 (brownfield adoption) is deferred and has no sub-project.
- The one-machine, free-path exit test (D-245, S12) runs at M3, owned by SP6, with every sub-project contributing (D-248, G14).

## Unassigned matrix rows

None. D-238 assigned every row that named no sub-project. Product and plan rows read "no build" in the matrix, and `completeness.py` accepts that mark.

## Other findings

- Resolved: the matrix check-result section (PD I.6) now reads F-01 to F-18 and D-01 to D-253, 271 rows. The last row is D-253 (D-250, H9) [D-251] [D-253].
- The matrix assigns 164 decisions to SP1, about half of the log. Many are process-model rows that SP1 implements as engine rules and that the SP1 design cites in one scope row each.
