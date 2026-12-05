---
name: operator-working-style
description: How this operator wants design work run: interview questions, advisor checks, devil's-advocate reviews, field evidence
metadata:
  type: feedback
---

The operator wants decisions gathered through AskUserQuestion with concrete options and one marked recommendation, never open typing. They often reply "ultrathink and check with advisor" on hard topics: do a real advisor call before presenting. They reject first plans that lack a devil's-advocate review, and they changed the design every time they saw something concrete (pages, traces), so show visuals and worked traces early.

**Why:** observed repeatedly in the 2026-12-02/03 design session; the original tamheed's memory records the same rules.

**Standing rule (operator, 2026-12-03):** after every model or design change, republish the review page (the "Tamheed Agile Factory Process" artifact, https://claude.ai/artifact/HLiCJHkknXe7DM7vQiakvm, built from a scratchpad HTML file) in the same turn, without being asked.

**Ask before adding any spec rule (operator, 2026-12-04):** a rule that I derive from existing text still goes to the operator as a question before it enters the spec. Never file it under a ruling the operator gave on a different question. Two such rules in D-232 were caught by a side agent and confirmed only afterwards.

**Use all three outside agents (operator, 2026-12-04):** "Always ask Codex, OpenCode and Tamheed whenever it fits." For reviews and blind reads, ask both Codex (w8:p4) and OpenCode (w8:p5, Plan mode), not Codex alone. Ask the tamheed agent (on the Windows fleet machine, pane w4:p1, query only) whenever a fact about the original tamheed matters, e.g. migration and importer work. Contacts are in [[tamheed-agile-factory-design-status]].

**Standing safety rules (operator, 2026-12-02 to 12-04, all still in force):** never commit or push without asking. The rule to sanitize `.claude/specs/tamheed-analysis/05*` and `10*` before any commit was superseded on 2026-12-05: the operator chose to commit both files as they are. Instead, the names of the two field projects are replaced everywhere with "Field project A" and "Field project B" before any commit; the mapping lives only in the gitignored file `.claude/local/field-names.md`. Never write the real names into a committed file again. The rule "never let a reviewer read 05 and 10" was set for privacy; it is probably moot now that they are public, but ask before relying on that. Codex and OpenCode only read files, never change them; keep OpenCode in Plan mode; never use /share for OpenCode. Never answer another agent's permission dialog. The tamheed agent is query only: never ask it to edit, and never modify the original tamheed. Snapshot `.claude` (tar to the scratchpad) before big edits. The repo is public: no secrets, absolute paths, host names or personal data in committed files.

**How to apply:** keep strict defaults but measure operator workload (a traced week) before fixing them. The operator is also the field operator of the original tamheed: weigh field evidence over earlier picks, and do not mark "keep my earlier pick" as recommended by default. Write docs in controlled English (the vendored `asd-ste100` skill, `ste-lint.py`). Related: [[tamheed-agile-factory-design-status]].

**No closing by silence, and mark own recommendations (side-agent notes the operator forwarded, 2026-12-04):** in a ruling batch, a row never closes because the operator did not object: each "already settled" row needs an explicit answer, and both reviewers check those rows first (my own source check missed 5 of 13). A recommendation that I wrote or altered while merging is marked as mine, shown apart from design or reviewer recommendations, and asked one row at a time, never inside an "accept all".
