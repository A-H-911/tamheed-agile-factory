# Sub-project design template (step 3)

Status: DRAFT. Fixed by roadmap H.6 row 3 and the step-3 plan (`../../../plans/2026-12-04-step3-subproject-designs.md`).
Every sub-project design `spN-<name>.md` uses the eight sections below, in this order.

## Sources and citation form

| Short form | Source |
|---|---|
| PM §n | Process model, `../01-process-model/` |
| PD x.y | Product design, `../06-product-design/` (C = architecture, D = capability map, E = agents, F = interfaces, G = quality, security and operations, H = roadmap, I = coverage matrix) |
| D-nn, F-nn, D-121 Rn | Decision log, `../../decisions-log.md`. A later row wins over an earlier row (its "Precedence and supersessions" section) |
| [call Cn], [call Kn] | A design call that Gate A accepted (D-227) |
| FL-nn | A flow of `00-flow-register.md` |
| H5-nn | A row of PD H.5, numbered in table order. `00-completeness.md` lists the keys |
| T-nn | A row of PD G.3, numbered in table order. `00-completeness.md` lists the keys |
| S1 to S11 | A spike of PD H.4 |

## Author rules

- Cite a rule. Do not restate it. One short clause of context is enough: "the lease freezes in a server outage (D-121 R4)".
- Where the design implements a rule, name the rule and the section that holds it.
- Each sentence that no section or decision supports carries a tag `[new Un]`. `Un` is the id of its row in section 8. One row can serve many sentences. Each `Un` id in the body has exactly one row in section 8, and each row has at least one use in the body.
- Decide nothing. A value that no source sets is written as "unset" in the body. Its options go in section 8.
- Controlled English: short sentences, one instruction per sentence, active voice. No "should", no "might", no metaphors. Tables preferred.
- The repo is public: no secrets, no absolute paths, no host names, no personal data. Use repo-relative paths and role names ("the second fleet machine").
- Out of scope for step 3: product code, case specs (step 5), spike plans (step 4), file-level plans (step 6).

## The three bins

Each statement of a design falls in one bin.

| Bin | Test | What the design does |
|---|---|---|
| Traced | It cites a PM or PD section, or a decision | Cite it. No question |
| Operator's | It is not traced, and it is visible across sub-projects, to the operator, in stored data, or at a security boundary | Tag it `[new Un]`. Row in section 8 with 2 or 3 options and one option marked "recommended", with a one-line reason. The operator rules in one batch |
| Builder's | It is not traced, and it is internal to one sub-project, or a named H.4 spike settles it | Tag it `[new Un]`. Row in section 8 that names it and, where one applies, the spike. No options |

- A Builder's item that later proves visible across sub-projects moves to Operator's.
- Nothing moves from a design into the process model or the product design without a ruling.

## Sections

### 1. Scope

- What the sub-project builds, as a table: part, where the rule lives, decision ids.
- What it does not build, and which sub-project does.

### 2. Dependencies

- Sub-projects: what this one needs from each, and what it gives each. Cite the flow ids.
- Spikes: each H.4 spike by id, with what it settles here and the milestone it gates.

### 3. Data owned

- Tables and files this sub-project owns: it defines, writes and versions them.
- Data it only reads, with the owner.
- Records that no source places are `[new Un]`.

### 4. Flows

- One row per flow of `00-flow-register.md` that the sub-project is in, by FL id: its role (owner, producer or consumer) and a short note.
- A flow that the register lacks is a register finding first. Do not define it here.

### 5. Failure behaviour per boundary

- One row per flow or boundary. Cite the failure rule (for example PM §9.2, D-121 R8). A boundary with no cited rule is `[new Un]`.

### 6. Security boundary

- The PD G.1 walls, G.2 tokens and G.3 threat rows (T-nn) that this sub-project enforces. Cite them.
- Gaps are `[new Un]`.

### 7. Acceptance tests

- Named tests with their expected outcome only. Case specs are step 5.
- Reuse H.5 rows (H5-nn) and the H.2 milestone exit test by citation.
- Add a `[new Un]` test where a boundary has no test.

### 8. Unresolved decisions

Two tables. 8.1 holds the Operator's rows. 8.2 holds the Builder's rows. Ids run across both tables.

8.1 Operator's:

| Id | Item | Options | Recommendation |
|---|---|---|---|
| U1 | what is open | (a) ... (b) ... (c) ... | (a): reason in one line |

8.2 Builder's:

| Id | Item | Settled by |
|---|---|---|
| U2 | what is open | S11, or internal |

### 9. Review dispositions (only after a review)

- One row per review finding: accepted with the change, or rejected with the reason and its citation.
