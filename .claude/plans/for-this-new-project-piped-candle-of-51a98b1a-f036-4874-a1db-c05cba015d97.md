# Plan (rev 2, after devil's-advocate review): keep Tamheed Agile Factory's Claude artifacts in `.claude/`

Source tags: **[bin]** Claude Code 2.1.330 binary strings · **[docs]** code.claude.com · **[src]** installed plugin
source · **[gh]** anthropics/claude-code GitHub issues · **[obs]** local observation · **[inf]** my inference.
Research method: primary sources + targeted searches (docs, GitHub issues). The `/deep-research` skill was not run:
the question is version-specific config behaviour, where the binary and docs outrank general web consensus.

## Context

New repo, no commits yet, **public** on GitHub [obs]. The owner wants every Claude artifact *for this project*
(memory, agents, skills, plans — this one included — rules, settings, …) under `.claude/` in the repo.

Owner decisions: commit everything incl. memory · disable `remember` here · memory path per machine in
`settings.local.json` · scope = this project's artifacts only · ECC observer logs stay where they are (app data).

## 1. Weaknesses found in rev 1

1. **Over-trusted the memory redirect.** `autoMemoryDirectory` in `settings.local.json` has a documented history of
   being silently ignored (#49995, #55801, #60089, v2.1.121–126) [gh], and `~/` failed when loaded from a file [gh].
   Rev 1 used `~/` and had no stop condition.
2. **Wrong "nothing else lives outside" claim.** A time-based sweep found ECC's observer writing per-project raw
   tool logs to `~/.local/share/ecc-homunculus/projects/<id>/` [obs]; rev 1 only searched `~/.claude`.
3. **`plansDirectory` only covers native plan mode.** Superpowers saves to `docs/superpowers/plans|specs/` [src];
   ECC saves learned skills / sessions under `~/.claude/` [src]. Rev 1 would have scattered plans anyway.
4. **Worktree gap.** `settings.local.json` is gitignored, so Claude-created worktrees lack it and their sessions
   silently fall back to the default memory path [docs + inf].
5. **"Plans folder must exist" was inference**; the config check actually walks up to an existing ancestor, and an
   invalid value logs an error and **silently falls back** to `~/.claude/plans` [bin]. So verification must observe
   the path, not assume it.
6. **Verification relied on model self-report** and was confounded for `remember` (this session's hooks keep writing
   `.remember/`).
7. **Missing:** `MEMORY.md` merge-conflict mitigation; `/init`/`CLAUDE.md` placement; first-run trust on fresh
   clones; public-repo attack surface (committed hooks/rules/memory are executable config and injected instructions).

## 2. Assumptions

**Confirmed**
- `plansDirectory`: resolved relative to the project root, must stay inside it; invalid → error + default fallback [bin][docs].
- `autoMemoryDirectory`: absolute or `~/` only [docs]; resolver order policy → flag → *(local, project only when the
  trust predicate passes)* → user [bin]; this folder's trust is accepted [obs].
- `enabledPlugins` follows scope precedence; a higher scope's `false` disables a plugin enabled lower [docs].
- Rules without `paths:` load at launch like `.claude/CLAUDE.md`, recursively [docs]; `$schema` key is supported [docs].
- `.worktreeinclude` must be at the **repo root**; worktrees live in `.claude/worktrees/` and should be ignored [docs].
- `remember`'s `data_dir` is read only from user-global/bundled config; `REMEMBER_DIR` is unconditionally reassigned [src].
- Superpowers honours user preferences for plan/spec location, and CLAUDE.md-level instructions outrank it [src].

**Rejected**
- "Only transcripts + memory live outside the repo" → ECC observer store too [obs].
- "Settings alone route all plans" → only native plan mode [src].
- "`~/` is safe in a settings file" → reported failing from file layers [gh]; use absolute paths.

**Unresolved — settled by gates below**
- Whether 2.1.330 honours `autoMemoryDirectory` from `settings.local.json` (code suggests yes when trusted) [bin, partial].
- Binary schema text says the key is "ignored if set in projectSettings" while docs say honoured under trust [bin vs docs] — moot, we use local.
- Whether the `enabledPlugins` change applies mid-session; whether a custom memory dir is auto-created.
- Behaviour on the Windows machine (untested here).

## 3. Risks → mitigations

| Risk | Mitigation |
|---|---|
| Memory redirect silently ignored | Step 1 is a hard gate (canary test); on failure **stop and report**, no improvised fallback |
| Plans silently fall back to `~/.claude/plans` | Observe the plan path in a fresh plan-mode session |
| Public leak via committed memory/plans/rules | Rule forbids secrets/personal data/user-specific paths in `.claude/`; this plan is written public-safe |
| PRs inject hooks/instructions via `.claude/` or memory | Rule: treat PRs touching `.claude/` / `.worktreeinclude` as code; review before merge |
| `MEMORY.md` conflicts across machines | `.claude/.gitattributes`: `memory/MEMORY.md merge=union` |
| Worktree sessions lose memory routing | Root `.worktreeinclude` copies `.claude/settings.local.json` (flagged default) |
| Fresh clone: memory unrouted / `-p` fails "Workspace not trusted" | Rule documents per-clone setup: create local settings, launch interactively once, run canary |
| Tool defaults write elsewhere (Superpowers, ECC) | Rule's redirect table; where a script hard-codes a path, tell the owner instead of guessing |
| `remember` hooks persist until restart | Delete `.remember/` at the start of the next session; verify via child-session IDs |

## 4. Changes vs rev 1

Absolute path instead of `~/` · memory gate first with stop condition · canary + path-observation verification ·
`.gitattributes` union merge · root `.worktreeinclude` · rule gains tool-redirect table, `CLAUDE.md` placement,
PR-review note, fresh-clone procedure · `remember` cleanup moved to next session · ECC observer data documented as an
accepted exception (owner decision).

**Flagged defaults (say so at approval to change):** (a) add root `.worktreeinclude`; (b) Superpowers specs →
`.claude/specs/` (plans → `.claude/plans/`); (c) ECC learned skills → `.claude/skills/`, ECC session saves →
`.claude/session-data/` (committed, under the public-data guard).

## 5. Execution plan

**Gate A — memory redirect (first; stop on failure)**
1. Write `.claude/settings.local.json`: `{ "autoMemoryDirectory": "<absolute path of this clone>/.claude/memory" }`.
2. Write `.claude/memory/MEMORY.md` containing one canary line with a random token.
3. Fresh headless session from repo root, no tool calls needed:
   `claude -p --output-format json "Reply with exactly two lines: your auto memory directory path; the canary token from MEMORY.md or NONE."`
   ✅ path = `<clone>/.claude/memory/` **and** token echoed → continue. ❌ otherwise → stop, report, ask.
4. Remove the canary line (keep an empty tracked `MEMORY.md` so the folder exists in clones).

**B — shared config**
5. `.claude/settings.json`: `$schema`, `"plansDirectory": ".claude/plans"`, `"enabledPlugins": {"remember@claude-plugins-official": false}`.
6. `.claude/.gitignore`: `settings.local.json`, `agent-memory-local/`, `worktrees/`.
7. `.claude/.gitattributes`: `memory/MEMORY.md merge=union`.
8. Root `.worktreeinclude`: `.claude/settings.local.json`.
9. `.claude/rules/claude-artifacts.md` (no `paths:`): placement table (agents, skills, rules, hooks, output-styles,
   plans, specs, memory, `memory: project` agents, project instructions in `.claude/CLAUDE.md` — move it there if
   `/init` writes root); tool-default redirects; fixed exceptions (`.mcp.json`, `.worktreeinclude`, `CLAUDE.local.md`
   root-only, `~/.claude` app data incl. transcripts, `~/.claude.json` project entry, ECC observer store;
   `CLAUDE_CONFIG_DIR` ruled out); public-data guard; PR-review note; fresh-clone procedure.
10. Move this plan into `.claude/plans/` (same filename).

**C — verification (fresh sessions)**
11. `jq empty` on both settings files → no output.
12. `git check-ignore -v .claude/settings.local.json .claude/worktrees/x .claude/agent-memory-local/x` → all matched;
    `git check-ignore .claude/memory/MEMORY.md .claude/plans/x.md .claude/settings.json` → exit 1;
    `git check-attr merge .claude/memory/MEMORY.md` → `union`.
13. `claude -p --permission-mode plan --output-format json "Reply with only your plan file path."` →
    `<clone>/.claude/plans/…`; record its `session_id`.
14. `ls .remember/tmp | grep <that session_id>` → nothing (plugin off for new sessions).
15. `git status --short` → only `.worktreeinclude` and `.claude/{settings.json,.gitignore,.gitattributes,rules/,plans/,memory/MEMORY.md}`.
16. Next interactive session: delete `.remember/` first; confirm no `=== REMEMBER ===` banner and `/memory` lists `.claude/memory`.

**D — no commit or push** (pushing publishes; ask first).

**Expected end state:** the files in step 15, memory and plans routed into `.claude/`, `remember` off for this
project, routing rule loaded every session, nothing published.
