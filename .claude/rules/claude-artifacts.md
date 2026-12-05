# Claude artifacts live in this repo's `.claude/`

Everything Claude creates or configures **for this project** goes under `.claude/` in this repo, never `~/.claude/`.
This overrides any skill's or plugin's default output location.

## Where things go

| Artifact | Location |
|---|---|
| Project instructions | `.claude/CLAUDE.md` (if `/init` writes `./CLAUDE.md`, move it there) |
| Rules | `.claude/rules/<topic>.md` |
| Subagents | `.claude/agents/<name>.md`; persistent agent memory via `memory: project` (`.claude/agent-memory/`) |
| Skills / commands | `.claude/skills/<name>/SKILL.md` / `.claude/commands/` |
| Hooks | scripts in `.claude/hooks/`, wired in `.claude/settings.json` |
| Output styles | `.claude/output-styles/` |
| Plans | `.claude/plans/` (native plan mode routes here via `plansDirectory`) |
| Specs / design docs from Claude workflows | `.claude/specs/` |
| Auto memory | `.claude/memory/` (via `autoMemoryDirectory` in `.claude/settings.local.json`) |
| Settings | shared: `.claude/settings.json`; machine-specific: `.claude/settings.local.json` (gitignored) |

## Tool defaults to redirect

- Superpowers `writing-plans`: save to `.claude/plans/YYYY-MM-DD-<feature>.md`, not `docs/superpowers/plans/`.
- Superpowers `brainstorming` specs: save to `.claude/specs/YYYY-MM-DD-<topic>-design.md`, not `docs/superpowers/specs/`.
- ECC learned skills: `.claude/skills/`, not `~/.claude/skills/learned/`.
- ECC saved sessions: `.claude/session-data/`, not `~/.claude/session-data/`.
- Any other skill or plugin that writes project artifacts elsewhere: use the matching `.claude/` folder. If a script
  hard-codes its path and can't be redirected, tell the owner instead of guessing.

## Fixed exceptions (location decided by Claude Code or a plugin)

- `.mcp.json` and `.worktreeinclude` must sit at the repo root. `CLAUDE.local.md` is root-only; don't use it, put
  personal settings in `.claude/settings.local.json` instead.
- Claude Code app data stays in `~/.claude/`: session transcripts, file-history, tasks, caches, and this project's
  entry in `~/.claude.json`. `CLAUDE_CONFIG_DIR` is not an option: it would drag credentials and all global config in.
- ECC's continuous-learning observer logs stay in ECC's own data directory (raw tool I/O; treated as app data).
- The `remember` plugin is disabled for this project (`enabledPlugins` in `settings.json`); native auto memory
  in `.claude/memory/` replaces it.

## This repo is PUBLIC: everything under `.claude/` is committed (except what `.claude/.gitignore` lists)

- Never write secrets, tokens, emails, phone numbers, personal details, or user-specific absolute paths into any
  committed `.claude/` file. That includes memory, plans and specs. Use repo-relative paths.
- The one place for machine-specific absolute paths is the gitignored `.claude/settings.local.json`. Its absolute
  memory path is intentional; don't "fix" it.
- Treat pull requests that touch `.claude/` or `.worktreeinclude` as code changes: settings can run hooks, and
  rules or memory inject instructions. Review them before merging.

## New clone setup (once per machine)

1. Create `.claude/settings.local.json` with this clone's **absolute** path (not `~/`):
   `{ "autoMemoryDirectory": "<absolute path of this clone>/.claude/memory" }`
   (Windows, untested: use forward slashes, e.g. `C:/Users/<you>/Repos/tamheed-agile-factory/.claude/memory`.)
2. Run `claude` interactively in the repo once and accept the folder-trust prompt. The memory redirect only applies
   to trusted folders.
3. Check it: `claude -p "Reply with only your auto memory directory path."` must end in `/.claude/memory/`.
   Without step 1, memory silently goes to `~/.claude/projects/` instead.
