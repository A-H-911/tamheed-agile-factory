---
name: final-design-review-page
description: "The deliverable the operator wants when the whole design is finished: one bilingual HLD and LLD web page with per-section feedback, used for study, feedback and approval"
metadata:
  node_type: memory
  type: project
  originSessionId: bdb447e5-2d97-42c7-93a0-13fd27228417
  modified: 2026-12-04T23:11:45.042Z
---

When the design as a whole is finished, the operator wants one web page (requested 2026-12-05) and wants to be told at that point. The page is how the operator studies the system, gives feedback and approves the design.

Requirements, in the operator's terms:

- Arabic and English: everything in both languages.
- Dark mode.
- HLD and LLD, showing everything: logical view, physical view, use cases, database, network, components, workflows, operations, and the rest.
- Feedback directly on the page, on any section. The operator does the review on the page itself, not in chat.
- Clear and simple English for non-native speakers.
- A glossary of terms.
- The reasoning for each section.
- Not overcomplicated and not overengineered.
- Diagrams more than words (operator, 2026-12-05: "I want diagrams more than words, I can understand better by diagrams"). This holds for the HLD and the LLD: lead each section with a diagram, and keep the text short.

- The LLD covers the consumer-agent side in full (operator, 2026-12-05, added to D-244): skills, slash commands, hooks, plugins, the MCP tools as the agent sees them (names and descriptions), pointer and memory files, handoff, compaction, resume, orientation at session start and every other session mechanic, for both Claude Code and OpenCode. Today the specs hold little of this: "at most three skills" and the pointer text are open (SP3 U27, from PD C.2.9 and call K6, a cap the operator may want to revisit), no slash commands, compaction only as "asked at compaction", no orientation design. Because spikes run first (D-245 L1), the spike plan must probe each host's mechanics (compaction and resume hooks, skill and command loading, plugin events) before this part of the LLD. The original tamheed is a plugin with skills, commands, hooks, handoff and a resume hook, so its field lessons are direct evidence: ask the tamheed agent.
- Sequence diagrams are a must (operator, 2026-12-05: "also sequence diagrams is a must"). Draw every flow as a sequence diagram: the main flows in the HLD, and every registered flow of `08-subprojects/00-flow-register.md` in the LLD.
- Follow the C4 model for the HLD and the LLD (operator, 2026-12-05: "it is a good idea to follow C4 model for LLD and HLD"). My plan, told to the operator and not objected to at the time of writing: C4 is the spine. HLD = level 1 (system context), level 2 (containers), deployment diagrams per install profile, and the main dynamic diagrams. LLD = level 3 (components, which are the modules and the unit of a builder packet) and level 4 as generated material (ER diagrams from the SQL schema, the interface catalog). C4 has no diagram for use cases, state machines, data models or runbooks, so those are extra views beside it. Sub-projects SP1 to SP6 are work packages, not C4 containers: show the mapping. One bilingual model source generates the diagrams in both languages. Checked in the Mermaid docs (2026-12-05): Mermaid has the five C4 chart types, but no legend, no tags and no automatic layout for them, so test the rendering before choosing between Mermaid's C4 charts and ordinary flowcharts drawn by the C4 rules.

**Why:** the operator reviews by reading something concrete and changes the design when they see it (see [[operator-working-style]]). This page replaces chat as the approval surface for the finished design.

**How to apply:** build it only when the design is finished (definition and remaining steps in [[tamheed-agile-factory-design-status]]), and it must reflect [[product-constraints-open-source]]. Per-section feedback needs stored data, so load the `artifact-capabilities` skill before writing the page (the Gate A sheet stored rulings the same way). It is separate from the running review page "Tamheed Agile Factory Process".
