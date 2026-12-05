# Tamheed plugin surface and consumer footprint

Source: tamheed@24e3ed1

All paths are relative to the tamheed repository root. Short forms that start with `server/`, `skills/`, `hooks/`, `db/`, `prompts/` or `scripts/`, and bare `resume_hook.py`, live under `plugins/tamheed/`.
"Doc says" marks a claim made in tamheed's own docs (often the maintainer's measurement). I did not re-run those measurements.

## Summary

1. Tamheed ships as one Claude Code plugin (`plugins/tamheed`, v6.9.0) from a repo that is its own marketplace. Install is per repository at project scope.
2. The plugin has four surfaces: one stdio MCP server (22 tools, Python and `uv`), one hook (SessionStart only), 28 skills, and a marker-managed note in the consumer's `CLAUDE.md`.
3. The skills are 1 front door, 9 model-invoked discipline skills, and 18 operator-invoked scenario skills (`/tamheed:<name>`).
4. The only hook prints a "resume block" (latest handoff, lock state, open slices, next step) on startup, resume, clear, compact and fork. It caps at 40 lines and always exits 0.
5. There is no PreToolUse, PreCompact, Stop or UserPromptSubmit hook. Nothing mechanically blocks direct edits of package files or forces a handoff before compaction.
6. Mechanical control lives in the MCP server: a single-writer lock file, schema constraints, refusals, an injection regex, and required boolean flags.
7. The operator's authority (`operator_confirm`, `force`, `confirm=true`, STOP interviews) is a boolean the agent sends. The tool checks the flag. Only prompt text makes the agent honest about it.
8. The consumer footprint is large: a package folder with `data/*.jsonl`, `README.md`, `CLAUDE.md`, `review.html`, `csv/`, `exports/`, `slates/`, `reports/`, plus edits to the root `CLAUDE.md` and `.claude/settings.json`.
9. Always-loaded context in a wired repo is roughly: 10 skill descriptions (847 words), 22 tool definitions, the note (about 790 words of static text plus lessons and prompt roster), and the hook block (up to 40 lines).
10. The hook finds the package by a regex over an English sentence in `CLAUDE.md`. The note wording is therefore a parser contract.
11. The note and the standalone `.mcp.json` embed resolved absolute paths. These land in committed files.
12. Host neutrality is low at the edges and high at the core. The MCP server, the JSONL store and the SKILL.md bodies are portable. The hook, plugin manifest, skill frontmatter keys, `CLAUDE.md` location and `/tamheed:` namespace are Claude Code specific.
13. Upgrade is the main friction. Docs describe two-step updates, restarts, stale tool listings, one marketplace record per machine, and store migrations that block `package_open`.

## 1. Distribution

### Marketplace and manifest

- `.claude-plugin/marketplace.json:1-13` declares marketplace `tamheed` with one plugin, `source: ./plugins/tamheed`. The entry carries no version or ref.
- `plugins/tamheed/.claude-plugin/plugin.json:4` holds the version (`6.9.0`). It is the single version source. The hook reads it for its trace line (`server/resume_hook.py:48`).
- `plugins/tamheed/.mcp.json:1-13` registers server `tamheed` as `uv run ${CLAUDE_PLUGIN_ROOT}/server/tamheed_server.py --package-dir ${CLAUDE_PROJECT_DIR}`.
- The server declares its one dependency inline (PEP 723): Python 3.10 or later and `mcp>=1.2,<2` (`server/tamheed_server.py:1-4`). `uv` resolves it on first start.
- `server/resume_hook.py` is stdlib only and runs with `uv run --no-project`.
- `scripts/scratch_diff.py` is a stdlib, read-only diff of two `data/` folders for migration checks. The operator runs it by hand. No hook or skill calls it.
- The repo's own `CLAUDE.md` makes the bundle self-contained a hard rule: Claude Code copies only `plugins/tamheed/` on install, so nothing in it may link outward. `check.py` lint 8 keeps every version surface in sync (front door line 24, `index.html`).

### Install commands (docs/install.md:35-36)

```text
claude plugin marketplace add <owner>/tamheed --scope project
claude plugin install tamheed@tamheed --scope project
```

- The first command writes `extraKnownMarketplaces.tamheed` into the repo's `.claude/settings.json`. The second writes `enabledPlugins: {"tamheed@tamheed": true}` there and adds a record to `~/.claude/plugins/installed_plugins.json` (doc says, `docs/install.md:50-56`).
- The tamheed repo dogfoods this exact shape in its own `.claude/settings.json:1-13`.
- Claude Code then asks to approve the `tamheed` MCP server. The doc says to accept, because it is "the only write path" (`docs/install.md:65-66`).
- Try without install: `claude --plugin-dir ./plugins/tamheed` (`docs/install.md:83`).
- Manual route: copy the bundle into `.claude/skills/tamheed/`. The doc says nested skill discovery on that route "was not measured" (`docs/install.md:425-428`).
- Generic MCP host: point the agent at `skills/tamheed/SKILL.md` and register the server yourself (`docs/install.md:444-450`).

### Scope rules (doc says, docs/install.md:56-78)

- Project scope is the supported posture. Each repo moves on its own, and two repos on one machine can run two versions.
- A user-scope record wins the load over a project record. One user install therefore pins every repo. The doc says "Keep no user-scope record".
- `enabledPlugins` merges key by key across scopes (user < project < local).
- A collaborator's clone carries the enable but no install record. Claude Code shows "enabled but not installed". Each collaborator runs the project install once.
- On a machine with a user record, the `/plugin` panel refuses a project install. The CLI succeeds, but the user record still wins.

### Update flow (docs/install.md:172-186, 228-290)

1. Write a handoff, `package_close()`, commit the package.
2. `claude plugin marketplace update tamheed`, then `claude plugin update tamheed@tamheed --scope project`.
3. Start a new client process. The doc says `/reload-plugins` restarts the MCP server but does not refresh the tool descriptions the session already lists (`docs/install.md:228-242`). It also says a reload does not fire SessionStart (`docs/install.md:254-270`).
4. Check `server_info()` for the version. Run `package_migrate` preview and confirm if the CHANGELOG names it. Since 6.5.0 `package_open` refuses a store written by an earlier release until migration runs (`docs/install.md:183-184`).
5. `handoff_emit(<repo root>, refresh_stock=true)`, `export_html()`, `package_verify()`, then a new handoff.

### The version pinning problem

- Rollback pins the marketplace record to a tag: `claude plugin marketplace add <owner>/tamheed#v6.4.0 --scope project` writes `"ref": "v6.4.0"` into the repo's settings (`docs/install.md:211-221`).
- One machine keeps ONE marketplace record named `tamheed` for all repos. A pin in repo A moves repo B to the pinned version on B's next `plugin update` (doc says, `docs/install.md:222-226`).
- Data and plugin must move together. An older release refuses a store a newer release migrated (`docs/install.md:190-196`).
- Three things can run three versions at once: the MCP server (`server_info`), the hook (trace `version=`), and the session's recorded tool listing (doc says, `docs/install.md:276-282`).
- The old version folder stays 14 days with an `.orphaned_at` marker (`docs/install.md:62-63`).

## 2. Hooks

### Events used

Only one: `SessionStart` (`plugins/tamheed/hooks/hooks.json:3-15`).

| Field | Value | Line |
|---|---|---|
| matcher | `startup\|resume\|clear\|compact\|fork` | `hooks/hooks.json:5` |
| command | `uv run --no-project "${CLAUDE_PLUGIN_ROOT}/server/resume_hook.py"` followed by a forced `exit 0` | `hooks/hooks.json:9` |
| commandWindows | the same through `$env:CLAUDE_PLUGIN_ROOT`, with no forced exit | `hooks/hooks.json:10` |
| timeout | 10 seconds | `hooks/hooks.json:11` |
| statusMessage | "tamheed: reading the package's resume state..." | `hooks/hooks.json:12` |

Not used: PreToolUse, PostToolUse, PreCompact, Stop, SubagentStop, UserPromptSubmit, SessionEnd, Notification.

### What `server/resume_hook.py` does

1. Reads the event JSON from stdin. It uses `source` and `session_id` only. Any parse failure gives `{}` (`resume_hook.py:56-69`).
2. Resolves the project from `argv[1]`, else `CLAUDE_PROJECT_DIR`, else `.` (`resume_hook.py:198`).
3. Looks for the note span in `<project>/CLAUDE.md`, else behind ONE level of `@path` import (`resume_hook.py:77-91`). No note means silence and exit 0.
4. Extracts the package name with a regex over the sentence "The Tamheed package for this project is `<name>`" (`resume_hook.py:51`, `104-107`).
5. Refuses politely when `<name>/data` is missing or the store is a pre-v4 version (`resume_hook.py:109-116`).
6. Loads the store lockless into in-memory SQLite (`store.load`, `db/store.py:448`) and builds the same `resume` block that `package_open` and `server_info` return (`resume_hook.py:117-122`). It imports the whole server module to do so (`resume_hook.py:113`).
7. Prints plain text to stdout. The docstring says plain stdout is deliberate because the JSON `additionalContext` path had bugs (`resume_hook.py:3-6`).

Output lines, in order (`resume_hook.py:123-185`):

- Header with package name, schema number and lock state. The lock state names what the store observed about the holder and the remedy (`package_unlock(confirm=true) on the operator's word`).
- A "BEHIND THIS ENGINE" line when a data file lacks a column of this engine.
- On `source=compact`, a line saying this is state re-injection and not a session start.
- The latest handoff entry (up to 25 lines and 4,000 characters), or a "withheld (G-INJECT)" line when the injection regex matches.
- Correction ids, open feedback ids, open slices, the 3 latest journal ids, the last standup id.
- `Next: <imperative step>` and `Skill: tamheed:package-writes — invoke it by name before your first write.`
- Hard cap of 40 lines (`resume_hook.py:43-45`, `185`).

### Environment variables

| Variable | Used by | Effect |
|---|---|---|
| `TAMHEED_HOOK_LOG` | hook | If it names an EXISTING file, append one trace line: `<utc> version= source= lines= chars= status= session=` (`resume_hook.py:242-267`). Never the entry text. |
| `CLAUDE_PLUGIN_ROOT` | hooks.json, .mcp.json, skills | Bundle path. Substituted by the host. |
| `CLAUDE_PROJECT_DIR` | hook, server | Project root. The server treats an unexpanded `${...}` literal as unset (`server/tamheed_server.py:7990-7993`). |

`TAMHEED_HOOK_LOG` is the only `TAMHEED_*` variable in the bundle.

### Failure behavior

- Any exception prints ONE line, `tamheed: resume unavailable (<Class>: <message>)`, and exits 0 (`resume_hook.py:206-210`). The message passes the injection screen first, else it is withheld (`resume_hook.py:213-223`).
- The trace write swallows its own errors (`resume_hook.py:266-267`).
- On POSIX the hook command forces exit 0, so a missing `uv` also cannot fail the session. The Windows command has no such guard (observed in config, effect not tested).
- Opt-out is disabling the plugin for the project. `disableAllHooks` kills every hook of every tool (`docs/install.md:154-156`).

## 3. Skills

Invocation legend. "model" = auto, hidden from the `/` menu (`user-invocable: false`). "both" = model and `/tamheed:<name>`. "slash" = operator only (`disable-model-invocation: true`, `argument-hint: "[package]"`).

| Skill | Kind | Invocation | Purpose | When the agent must load it |
|---|---|---|---|---|
| tamheed | front door | both | 22-stage planning method, modes, tool usage per stage (328 lines) | Planning, scoping, spec, charter, or a long brief (description trigger phrases) |
| package-writes | discipline | model | How to write, read and cross git safely (339 lines) | Before any store write, `export_html`, `handoff_emit`, or git op touching package data |
| reading-the-record | discipline | model | Read the row before citing it | Before asserting what a row says, offering options, or calling a figure stale |
| written-claims | discipline | model | Prose that states mechanisms or counts | Before progress entries, verdict evidence, findings, comments, done-claims |
| plain-english | discipline | model | STE-style writing rules | Before tool descriptions, rows, lessons, handoffs, prompts, READMEs |
| operator-interview | discipline | model | How to run a STOP and ask the operator | At every decision, approval or action that is the operator's |
| test-evidence | discipline | model | What a passing test must prove | Before writing a refusal or guard test, or a Met verdict on a test |
| measurement-evidence | discipline | model | Trust in scans, counts, reproductions | Before trusting or reporting any measurement |
| ci-evidence | discipline | model | CI and deploy claims | Before stating CI is green or recording a verdict that rests on CI |
| session-handoff | discipline | both | Write the `handoff` journal entry LAST | Before compaction, at session end, on handover, when the handoff is behind |
| orient-resume | scenario | slash | Re-orient after clear, compaction or handover | Operator runs it at session start |
| package-onboarding | scenario | slash | Deep onboarding for a new agent | First contact with a package |
| slice-kickoff | scenario | slash | Start next slice, plan first, STOP for approval | Start of a slice |
| progress-sync | scenario | slash | Record finished work | After implementation work |
| defect-triage | scenario | slash | Register defect first, then fix | A bug is found |
| drift-register | scenario | slash | Record unrecorded work | Work happened without recording |
| slice-review | scenario | slash | Per-criterion verdicts, Review to Implemented | Slice believed complete |
| phase-close | scenario | slash | Close a phase with readiness and waivers | Phase believed complete |
| release-close-out | scenario | slash | Release close at package scope | Release close |
| replan-deferred | scenario | slash | Activate deferred work after STOP | Deferred triggers may have fired |
| register-liveness | scenario | slash | Work the advisory list on a cadence | Advisories pile up |
| skill-promote | scenario | slash | Distil Approved lessons into a SKILL.md | Operator asks |
| integrity-check | scenario | slash | Read-only trust audit | Operator asks |
| generate-report | scenario | slash | Refresh and read `review.html` | Operator asks |
| standup | scenario | slash | Draft a standup report | Operator asks |
| loop-iteration | scenario | slash | One unattended pass, ends with an `ITERATION:` line | Each loop iteration |
| loop-guard | scenario | slash | Stop conditions for unattended loops | Read before each iteration |
| ste-rewrite | scenario | slash | Rewrite package prose in batches | `prose-plain-english` names texts |

Facts behind the table:

- Frontmatter of every skill: `plugins/tamheed/skills/<name>/SKILL.md:1-10`.
- Every scenario skill opens with the same preamble: `<package>` is the package the `CLAUDE.md` note names, and `$ARGUMENTS` names another (for example `skills/loop-guard/SKILL.md:18-19`).
- Most skills then read "the prompt rows bound to this skill" (`entity_query("prompt", plugin_skill="<name>")`). Projects customize ceremonies through rows, not by editing skills.
- Loading discipline skills is cued by tool results. The server adds a `skill` key: `package_open` and `server_info` name `package-writes` (`server/tamheed_server.py:1886`). `entity_query` names `reading-the-record` (`:3505`). `readiness_check` blocking names `operator-interview` (`:4594`). A handoff write names `session-handoff` (`:4659`). `audit_record` maps `verification_method` to evidence skills (`:4665-4672`). `handoff_emit` findings name `written-claims` (`:5849`).
- `prompts/README.md:72-79` says why: "In a crowded host their descriptions may reach the model name-only. The tool results name the one to invoke".
- `prompts/stock-history.json` (773 KB) holds every release's stock text, used to detect customized versus stale copies of the package README.

## 4. The CLAUDE.md note

### Marker span

```text
## Tamheed progress tracking
<!-- tamheed:note v7 -->
...tool-owned content...
<!-- /tamheed:note -->
```

- Heading constant: `server/tamheed_server.py:1459`. Span regex (any version): `:5250`. Hook regex: `server/resume_hook.py:50`.
- A second managed block may sit beside it: `<!-- tamheed:stale-warning -->` to `<!-- /tamheed:stale-warning -->` (`server/tamheed_server.py:5227-5236`). It appears while `handoff_emit` finds stale references and removes itself when the scan is clean.

### Two placements

- **Pointer pattern (default since v6.2).** The root `CLAUDE.md` holds only the heading and `@<package>/CLAUDE.md`. The span lives in `<package>/CLAUDE.md` (`server/tamheed_server.py:1446-1522`, `5759-5823`).
- **Inline.** The span sits in the root `CLAUDE.md` directly. Used when the root has no heading at emit time.

### Life cycle

1. **Birth.** `package_create`, `package_open` (on an unwired root) and `package_adopt` call `_wire_project` (`server/tamheed_server.py:1440`, `1487-1522`).
   - No root `CLAUDE.md`: create a stub with a title, an ownership comment, `@AGENTS.md` if that file exists, and the pointer (`:1474-1484`).
   - Root without the heading: append the heading and pointer (`:1506-1510`).
   - Root with the heading: untouched.
   - `<package>/CLAUDE.md` gets a "planning note": one paragraph naming the package and telling the agent to `package_open` and read the resume block (`:1463-1471`).
   - Symlinks at either path are skipped (`:1494-1495`). Only a served process writes (`_WIRE_ROOT`, `:1458`, `:7997`).
2. **Stage 20.** `handoff_emit(target_dir)` replaces the planning note with the operating note in silence, and rebuilds the span on every later run (`:5763-5783`).
3. **Hand edits inside the markers** are overwritten with a warning. A v1 note (heading, no markers) is warned about and never touched (`:5824-5829`).
4. A root that is only the Tamheed section gets a "note-only" warning and is never rewritten (`:5742-5749`).

### Preconditions on `handoff_emit`

- The package header's `entry_point` must name a `kickoff` prompt row that is `Approved` (`:5413-5431`).
- G-INJECT runs over every Approved prompt row, rendered lesson and skill row. A match blocks emission (`:5446-5459`).
- Prompt rows over 300 lines or 24,576 bytes get an "oversized, carries state" warning (`:1740-1741`, `:5436-5445`).

### Content of the v7 span (`server/tamheed_server.py:5656-5738`)

1. One paragraph: the package name and its **resolved absolute package root** (`:5658-5659`). Then "The package is the record". Then data-in-git warnings (commit `data/` before branch operations, run `git status --porcelain -uall` right before one). Then the list of tools that flush `data/*.jsonl`. Then where the MCP server comes from (plugin or `.mcp.json`). Then "all reads and writes go through the tools". Then the roster of the 9 discipline skills with their triggers. Then the scenario slash skills, the `README.md` guide, prompts-as-rows, and `review.html`.
2. **Recording obligations table** (`:5692-5733`), 12 rows of "when you X, record Y BEFORE moving on":
   new row needs `create: true`, defect, out-of-scope work, deviation needs a scope change FIRST, ambiguity, lesson, missing tool capability needs a feedback row, finished work, believed-complete goes to Review, verified criterion, commit or PR needs `work_bind`, declaring done needs `readiness_check`.
3. "If you cannot record (lock held, package missing), STOP and tell the operator" (`:5734-5735`).
4. **Lessons** (`:5290-5349`). Only `Approved` lessons. All pinned ones, then up to 10 unpinned by id descending (`:5253`, `:5267-5280`). Each flattened to one line, cut at 180 characters (`:5263-5264`). A footer counts unrendered Approved lessons. One line lists Approved distilled skills with their level. A `lessons-note-budget` advisory measures against a ceiling of 20 lines (`:5258`).
5. **Prompts** (`:5352-5377`). One line per Approved prompt row with a tag (kickoff, bound skill, or phase). Titles only, never bodies.

Rendering rules: no timestamps, so unchanged data gives a byte-identical note. HTML comment delimiters in row text are defused (`:5283-5287`).

## 5. Consumer footprint

### In the consumer repo

| Path | Written by | When | Committed? |
|---|---|---|---|
| `.claude/settings.json` (`extraKnownMarketplaces`, `enabledPlugins`) | `claude plugin` CLI | install | yes |
| `CLAUDE.md` (root) | server `_wire_project`, `handoff_emit` | package birth or open, stage 20 | yes |
| `<pkg>/CLAUDE.md` | server | birth (planning note), `handoff_emit` (operating note) | yes |
| `.mcp.json` | `handoff_emit` | only when the server is NOT under `/.claude/plugins/` (`server/tamheed_server.py:5473-5483`). Holds absolute paths. | operator's choice |
| `<pkg>/data/*.jsonl` | store | every write and `package_close` | yes (the record) |
| `<pkg>/data/.lock` | store, O_EXCL create (`db/store.py:643`) | while a package is open | must not be. I found no ignore rule for it in `server/` or `db/`. |
| `<pkg>/data/*.jsonl.unflushed`, `*.writing` | store | partial flush, atomic write staging | no |
| `<pkg>/README.md` | `package_create`, `handoff_emit(refresh_stock)` | birth, refresh | yes |
| `<pkg>/review.html`, `<pkg>/csv/*.csv` | `export_html` (`:6687`, `:6709`) | on demand | yes by default |
| `<pkg>/exports/<name>.json` | `entity_export` (`:2208`) | on demand | optional |
| `<pkg>/slates/*.html`, `*.slate.json`, `*.answers.json`, hand-outs | `slate_export`, the operator's browser | interviews | optional |
| `<pkg>/reports/RPT-NNN.html`, `draft.html`, `.gitignore` | `standup_report` (`:6881-6922`) | standups | yes, except draft |
| `<pkg>/data-v3-backup/`, `<pkg>/prompts-v5-backup/`, `<pkg>/prompts/` | `package_migrate` | old-store migration | leftovers |
| `.claude/skills/<name>/SKILL.md` | the AGENT, by `skill-promote` text (`skills/skill-promote/SKILL.md:35-37`, `48-49`) | promotion ceremony | yes, operator-owned |

### On the machine

- `~/.claude/plugins/marketplaces/` (one clone named `tamheed`), `~/.claude/plugins/cache/tamheed/tamheed/<version>/`, `~/.claude/plugins/installed_plugins.json` (doc says).
- The `uv` cache environment holding the MCP SDK.
- `~/.claude/skills/<name>/SKILL.md` when the operator picks user level in `skill-promote`.
- The `TAMHEED_HOOK_LOG` file, only if the operator creates it.

### Always loaded into context

Three tiers. The split between tiers depends on host behavior and is inferred for tier 1.

| Tier | What | Size |
|---|---|---|
| 1. Plugin enabled, any repo | descriptions of the 10 model-invocable skills | 847 words, 5,063 characters (front door alone 183 words) |
| 1 | 22 MCP tool definitions (`server/tamheed_server.py:7844-7881`) | not measured. Several descriptions are long generated strings. |
| 1 | descriptions of the 18 slash-only skills | inferred NOT in model context (`disable-model-invocation`) |
| 2. Wired repo | the note span, static text | about 790 words, 5,600 characters (static text only, approximate) |
| 2 | the note's lessons and prompts | up to 10 unpinned plus all pinned lessons at 180 characters or less each, plus 1 line per Approved prompt row |
| 2 | hook block, per start, resume, clear, compact and fork | up to 40 lines, handoff entry up to 25 lines and 4,000 characters |
| 3. On demand | 28 skill bodies | about 33,600 words total. The 9 discipline bodies are about 17,300. `package-writes` 3,985 words, front door 3,426. |
| 3 | `references/*.md`, `server/README.md` | loaded by the front door's reference index |

## 6. Lifecycle interception and control

| Moment | What tamheed does | Enforced by |
|---|---|---|
| Session start, resume, clear, fork | Hook prints the resume block. | hook (injection is mechanical, obeying it is prompt) |
| Compaction | No PreCompact hook. "Write the handoff before a compaction" is skill and note text (`skills/session-handoff/SKILL.md:26-28`). After compaction the hook re-injects the last handoff with a "this is re-injection" line (`resume_hook.py:143-146`). Docs say the MCP server and lock survive a compaction. | prompt (before), hook (after) |
| Plugin reload | Docs say no SessionStart fires. The block reaches the agent only through `package_open` or `server_info`. | doc only |
| Handoff | A `progress_update` with `event_type: "handoff"`. Advisories `handoff-current` and `handoff-repeated` flag stale handoffs. The hook withholds an instruction-shaped handoff. | tool code (typing, screen), skill text (shape, "write LAST") |
| Single writer | `data/.lock` created with O_EXCL. A second opener gets `StoreLockedError` (`db/store.py:31`, `643-645`). | tool code |
| Dead lock | `package_unlock` reports the holder (not-running, reused, alive, unobservable). `confirm=true` removes it and journals it. It refuses on `alive` and `unobservable`. | tool code. "Operator's word only" is prompt. |
| STOP interviews | 20 `STOP` markers across 11 skill files. `operator-interview` defines the procedure. `slate_export` builds an HTML interview page, `slate_read` reads saved answers. | skill text. The slate tools are tool code. |
| Operator gates | `operator_confirm: true` for lessons, feedback, `go_no_go`, local tools. `force: true` for Implemented transitions. `confirm=true` for unlock, migrate, adopt. `WVR-` waiver rows. The server checks the flag is literally `True` (`server/tamheed_server.py:822`, `2619-2620`) and journals forced transitions itself. | tool code checks presence. That a human said it is prompt only. |
| Kickoff approval | `handoff_emit` refuses without an Approved kickoff row. | tool code |
| Injection | `_INJECT_RE` has 5 patterns (`server/tamheed_server.py:768-775`). It screens prompts, lessons, skills, handoffs and hook error text. | tool code (regex only) |
| Skill loading | The `skill` key in tool results names the discipline skill. | tool code emits the cue, the model decides |
| Unattended loops | `loop-guard` lists 7 stop conditions and "never send `operator_confirm`". | skill text, plus store refusals |
| Direct file edits | The note says never read or write `data/*.jsonl` by hand. No hook blocks it. `package_verify` detects non-canonical bytes after the fact. | prompt, detected later by tool code |
| Readiness | Blocking rules guard phase and slice `Implemented`. | tool code |

Mechanical: lock, schema and readiness refusals, required flags, kickoff precondition, injection regex, hook injection, tool-result cues.
Prompt only: when to hand off, when to STOP, honesty of operator flags, loop brakes, the obligations table, skill loading.

## 7. Host neutrality today

| Part | Claude Code specific? | Notes |
|---|---|---|
| MCP stdio server, 22 tools | no | Any MCP host can run `uv run server/tamheed_server.py --package-dir <root>`. |
| JSONL store, lock, migrations | no | Plain files plus Python. |
| Resume block via `server_info` and `package_open` | no | The portable fallback for the hook. |
| SKILL.md bodies and `references/` | mostly no | Bodies name `${CLAUDE_PLUGIN_ROOT}` in 4 skill files and `$ARGUMENTS` in all 18 scenario skills. |
| Skill frontmatter keys `user-invocable`, `disable-model-invocation`, `argument-hint` | yes | Claude Code semantics. |
| `/tamheed:<name>` namespace | yes | Plugin namespace. Text in the note, README and skills hard-codes it. |
| `.claude-plugin/` manifests, `hooks/hooks.json`, `.mcp.json` with `${CLAUDE_*}` | yes | Claude Code plugin format. |
| SessionStart hook | yes | Matchers and stdout-to-context are Claude Code behavior. The script is portable if given the project dir. |
| Note in `CLAUDE.md` with `@` import | yes | The hook reads `CLAUDE.md` only (`resume_hook.py:79`). `AGENTS.md` is only imported from a stub (`server/tamheed_server.py:1483`). |
| Plugin-hosted detection | yes | Substring `/.claude/plugins/` in the server path (`server/tamheed_server.py:5474`). |
| `skill-promote` targets `.claude/skills/` and `~/.claude/skills/` | yes | |
| Front door text | partly | It says the package is "for Claude Code to implement". |

Inferred for other hosts (not in the source): OpenCode, Codex and Cursor can run the MCP server. The hook, note location, skill frontmatter and slash namespace each need a host-specific connector. The bundle has no mention of OpenCode, Codex or Cursor.

## 8. Weak points (my inference)

Context cost
- The always-loaded surface (descriptions, 22 tool definitions, note, hook block) is likely several thousand tokens before any work.
- The note restates rules that the skills also hold. It grows with pinned lessons and prompt rows.
- Discipline bodies are long (up to 3,985 words), and several may load in one turn.

Prompt fragility
- The hook parses an English sentence to find the package (`resume_hook.py:51`). A wording change breaks resume.
- Operator authority is a boolean the agent can send. The only guard is skill text.
- Skill loading depends on the model following tool-result cues. `prompts/README.md:72-79` admits descriptions may reach the model name-only.
- STOP, handoff-before-compaction and loop brakes are prose only.
- The injection screen is 5 regex patterns. It catches only crude injection.

Install friction
- Needs `uv`, Python 3.10 or later, an MCP approval click, a per-repo install, and a per-collaborator install.
- A user-scope install silently overrides project installs.

Upgrade friction
- Two-step update plus a client restart. Tool listings go stale after reload.
- One marketplace record per machine leaks pins across repos.
- Store migrations block `package_open` until the operator runs them.
- Hook, server and tool listing can run three different versions.
- `docs/install.md` is 460 lines, mostly measurement notes about these traps.

Footprint and hygiene
- The note (`server/tamheed_server.py:5658-5659`) and standalone `.mcp.json` (`:5481`) write absolute machine paths into committed files. In a public repo this leaks the local path.
- I found no ignore rule for `data/.lock` in the server or store code.
- `review.html` reached 14.7 MB in one field package (doc says, `docs/install.md:386-392`). That inflates git history.
- The hook imports the 8,002-line server and loads the whole store into SQLite at every session start, under a 10 second timeout. Cost grows with package size.
- The Windows hook command has no forced exit 0.
- The package README refresh logic plus a 773 KB stock history exists only to manage one customizable file.

## Capabilities

| ID | Capability | What it does | Where | Enforced by | Evidence |
|---|---|---|---|---|---|
| CAP-P-01 | Self-hosted marketplace | Repo is the marketplace, one plugin | `.claude-plugin/marketplace.json:1-13` | doc only | observed |
| CAP-P-02 | Project-scope install | Settings enable plus machine record | `docs/install.md:35-56` | doc only | observed |
| CAP-P-03 | Version rollback by ref | Marketplace pinned to a tag | `docs/install.md:211-226` | doc only | observed |
| CAP-P-04 | Bundled MCP server | `uv run` stdio server, package root from project dir | `plugins/tamheed/.mcp.json:1-13` | tool code | observed |
| CAP-P-05 | Inline dependency pin | PEP 723, `mcp>=1.2,<2` | `plugins/tamheed/server/tamheed_server.py:1-4` | tool code | observed |
| CAP-P-06 | SessionStart resume hook | Prints resume block on 5 sources | `plugins/tamheed/hooks/hooks.json:3-15` | hook | observed |
| CAP-P-07 | Note discovery | Finds note in `CLAUDE.md` or one `@` import | `plugins/tamheed/server/resume_hook.py:77-91` | hook | observed |
| CAP-P-08 | Hook output caps | 40 lines, entry 25 lines and 4,000 chars | `plugins/tamheed/server/resume_hook.py:43-45` | hook | observed |
| CAP-P-09 | Compaction re-injection line | Says "state re-injection" on compact | `plugins/tamheed/server/resume_hook.py:143-146` | hook | observed |
| CAP-P-10 | Hook fail-safe | One line, exit 0 on any error | `plugins/tamheed/server/resume_hook.py:206-210` | hook | observed |
| CAP-P-11 | Hook trace | Opt-in counts line via `TAMHEED_HOOK_LOG` | `plugins/tamheed/server/resume_hook.py:242-267` | hook | observed |
| CAP-P-12 | Front door skill | Planning method entry, auto and slash | `plugins/tamheed/skills/tamheed/SKILL.md:1-17` | skill/prompt text | observed |
| CAP-P-13 | Discipline skills | 9 model-invoked procedures | `plugins/tamheed/skills/package-writes/SKILL.md:1-10` | skill/prompt text | observed |
| CAP-P-14 | Scenario skills | 18 operator-only ceremonies | `plugins/tamheed/skills/slice-kickoff/SKILL.md:1-8` | skill/prompt text | observed |
| CAP-P-15 | Skill cues in results | `skill` key names the discipline to load | `plugins/tamheed/server/tamheed_server.py:1886` | tool code | observed |
| CAP-P-16 | Root wiring at birth | Stub, append or keep root `CLAUDE.md`, planning note | `plugins/tamheed/server/tamheed_server.py:1487-1522` | tool code | observed |
| CAP-P-17 | Managed note span | Rebuilt every emit, hand edits overwritten | `plugins/tamheed/server/tamheed_server.py:5763-5783` | tool code | observed |
| CAP-P-18 | Recording obligations | 12-row table in the note | `plugins/tamheed/server/tamheed_server.py:5692-5733` | skill/prompt text | observed |
| CAP-P-19 | Lessons in note | Approved lessons, pinned plus 10, 180 chars | `plugins/tamheed/server/tamheed_server.py:5253-5280` | tool code | observed |
| CAP-P-20 | Prompt roster in note | Approved prompt rows, titles only | `plugins/tamheed/server/tamheed_server.py:5352-5377` | tool code | observed |
| CAP-P-21 | Kickoff precondition | Emit refuses without Approved kickoff | `plugins/tamheed/server/tamheed_server.py:5413-5431` | tool code | observed |
| CAP-P-22 | Injection screen | 5-pattern regex blocks emission or withholds text | `plugins/tamheed/server/tamheed_server.py:768-775` | tool code | observed |
| CAP-P-23 | Stale-reference block | Self-removing warning block | `plugins/tamheed/server/tamheed_server.py:5227-5236` | tool code | observed |
| CAP-P-24 | Standalone `.mcp.json` | Written with absolute paths when not plugin-hosted | `plugins/tamheed/server/tamheed_server.py:5473-5483` | tool code | observed |
| CAP-P-25 | Single-writer lock | O_EXCL `data/.lock` | `plugins/tamheed/db/store.py:643-645` | tool code | observed |
| CAP-P-26 | Operator flags | `operator_confirm` must be literally true | `plugins/tamheed/server/tamheed_server.py:822` | tool code (presence), skill/prompt text (honesty) | observed |
| CAP-P-27 | STOP interviews | Procedure for operator decisions | `plugins/tamheed/skills/operator-interview/SKILL.md:21-33` | skill/prompt text | observed |
| CAP-P-28 | Loop brake | 7 stop conditions, ITERATION line | `plugins/tamheed/skills/loop-guard/SKILL.md:20-46` | skill/prompt text | observed |
| CAP-P-29 | Review surface | `review.html` plus `csv/` | `plugins/tamheed/server/tamheed_server.py:6687-6709` | tool code | observed |
| CAP-P-30 | Standup reports | `reports/` pages plus `.gitignore` | `plugins/tamheed/server/tamheed_server.py:6881-6922` | tool code | observed |
| CAP-P-31 | Skill promotion | Agent writes `.claude/skills/<name>/SKILL.md` | `plugins/tamheed/skills/skill-promote/SKILL.md:35-49` | skill/prompt text | observed |
| CAP-P-32 | Stock guide refresh | README classified stale or customized | `plugins/tamheed/server/tamheed_server.py:4946` | tool code | observed |
| CAP-P-33 | Reload behavior | Reload skips SessionStart, listing stays stale | `docs/install.md:228-270` | doc only | inferred (maintainer measurement, not re-run) |
| CAP-P-34 | Scenario descriptions out of context | `disable-model-invocation` hides them from the model | `plugins/tamheed/skills/standup/SKILL.md:6` | doc only | inferred |

## Open questions

1. Which resume signal does Tamheed Agile Factory need without a SessionStart hook (OpenCode, Codex, Cursor)? Is a `server_info` call in the AGENTS.md section enough?
2. Should the connector find the server by a config file instead of regex over note prose?
3. Should operator gates move out of the agent's tool call, for example a server-side approval the human gives through a page or a CLI?
4. Do we want PreCompact or Stop hooks to force a handoff, or keep handoff as prompt text?
5. Do we want a PreToolUse guard against direct edits of package files?
6. Where does package data live for a standalone server: inside the consumer repo (as today) or in the server's own store with an export?
7. Can the note shrink to a pointer plus 3 to 5 lines, with obligations served by the server on demand?
8. How many discipline skills survive? Can they merge into one or two, or move into tool descriptions?
9. How do we version the connector against the server, so the hook, the server and the tool listing cannot drift?
10. How do we avoid absolute paths in committed files?
11. Is project-scope install still the rule, or does a standalone server make user scope safe?
12. Do slash ceremonies stay as skills, or become MCP prompts that any host can list?
