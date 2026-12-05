# Brief for the SP2 to SP6 drafting agents (step 3)

You draft one sub-project design for Tamheed Agile Factory, a standalone multi-tenant agent server. This is a design phase: write no product code.

## Read first

1. `.claude/plans/2026-12-04-step3-subproject-designs.md` (the approach, the three bins, the author rules).
2. `.claude/specs/design/08-subprojects/00-template.md` (the sections you fill).
3. `.claude/specs/design/08-subprojects/00-flow-register.md` (every cross-project flow, with its owner).
4. `.claude/specs/design/08-subprojects/sp1-server-core.md` (the ruled SP1 design: your contracts with SP1 are settled there, D-237).
5. `.claude/specs/design/08-subprojects/00-completeness.md` (the decisions, H.5 rows, milestone and threat rows your design must cover).
6. `.claude/specs/decisions-log.md`: the "Precedence and supersessions" section first. Later rows override earlier ones.
7. The product design `.claude/specs/design/06-product-design/` (00-overview first) and the process model `.claude/specs/design/01-process-model/` (00-index first), for the sections your sub-project touches.

## Write

Only your own file: `.claude/specs/design/08-subprojects/spN-<name>.md`. Edit no other file.

## Rules

- Follow the template. Cite, never restate a rule: "PM §7.3", "PD F.2.4", "D-234". Name the rule and where it lives.
- Mark every sentence that no source states as [new Un], and list it in the Unresolved decisions table with its bin.
  - Operator's: visible across sub-projects, to the operator, in stored data or at a security boundary. Give two or three options and one recommendation with a one-line reason.
  - Builder's: internal to your sub-project, or settled by a named H.4 spike. List it.
  - Decide nothing. A rule that a decision or PD section already settles is traced, not an option.
- Your flows with SP1 follow the SP1 design and the register. If you find a conflict, keep your text, and add a "Conflicts with SP1 or the register" section that names it with evidence.
- Acceptance tests: names and expected outcomes only. Reuse H.5 and H.2 by citation.
- No case specs (step 5), spike plans (step 4) or file-level plans (step 6).
- Controlled English: short sentences, active voice, one instruction per sentence, no semicolons, no "should" or "might". Prefer tables.
- The repo is public: no secrets, no absolute paths, no host names, no personal data.
- Do not read files under `.claude/specs/tamheed-analysis/` named 05* or 10*.
- Send no messages to other agents. Run no git command that changes state.
- When done, run `uv run completeness.py` in `08-subprojects` and fix every gap it names for your sub-project.

## Final report (under 250 words)

File written and line count. Operator's and Builder's counts. Each Operator's decision (id and one line). Conflicts found with SP1 or the register. The completeness output line for your sub-project.
