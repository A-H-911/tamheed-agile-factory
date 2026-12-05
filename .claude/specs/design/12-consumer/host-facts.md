# Claude Code and OpenCode: extension points (looked up 2026-12-05)

A research agent read the official documentation of both hosts. Versions read: Claude Code 2.1.337 and OpenCode v2.4.5, both released 2026-12-04. The OpenCode docs cover V2 only, and V1 plugins do not run in V2. Source prefixes: CC = code.claude.com/docs/en/, OC = opencode.ai/docs/. Facts only. Nothing here is a decision.

## 1. Hooks and plugin events

| Item | Claude Code | OpenCode | Sources |
|---|---|---|---|
| Events | 34 hook events, among them `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PermissionRequest`, `PermissionDenied`, `PostToolUse`, `PostToolUseFailure`, `Stop`, `SubagentStart` and `SubagentStop`, `InstructionsLoaded`, `ConfigChange`, `FileChanged`, `WorktreeCreate` and `WorktreeRemove`, `PreCompact`, `PostCompact`, `Elicitation`, `SessionEnd` | Hooks are registered in a plugin's `setup(ctx)`: session hooks (`prompt`, `context`, `compaction`, `generate`, `title`, `model.request`, `retry`, and others), permission `evaluate`, shell `create.before`, tool `execute.before` and `execute.after`. `ctx.event.subscribe()` only observes, and the docs do not list its event types | CC/hooks, OC/build/plugins/server |
| Input and output | JSON on stdin or as an HTTP body. Exit 2 or a `decision` blocks. Allow, deny, ask or defer, plus `updatedInput`, `updatedToolOutput`, `additionalContext`. Handler types: command, http, mcp_tool, prompt, agent | Each hook gets one event object that it can change: the prompt, system text, messages, tools, headers, tool input and result, and the permission effect. Plugins run in order | Same |
| Timeout | 600 s by default for command, http and mcp_tool hooks. 30 s on `UserPromptSubmit`. A 1.5 s total budget on `SessionEnd` | Not documented | CC/hooks |
| Failure | A hook FAILS OPEN ("Claude Code still carries out the action") unless the hook sets `onFailure: "block"` | A prompt hook that fails stops the prompt. Other hooks: not settled by docs | CC/hooks, OC/build/plugins/server |

## 2. Context at start, resume, clear and compaction

| Item | Claude Code | OpenCode | Sources |
|---|---|---|---|
| Injection | `SessionStart` fires with `source` = `startup`, `resume`, `clear`, `compact` or `fork`. Plain stdout or `additionalContext` reaches the model, capped at 10,000 characters | No start or resume hook. `session.created` only shows in the event stream. Text reaches the model by the `context` hook (each request, not kept), by `ctx.session.instructions.entry.put`, or by `session.synthetic` | CC/hooks#sessionstart, OC/build/plugins/server |

## 3. Compaction

| Item | Claude Code | OpenCode | Sources |
|---|---|---|---|
| Trigger | Automatic, manual `/compact [focus]`, idle compaction | Automatic (buffer 15%), or through the compact API or `ctx.session.compact` | CC/context-window, OC/compaction |
| Events | `PreCompact`: exit 2 blocks, and stdout becomes instructions for the summary. `PostCompact` gets the summary. `SessionStart` then fires with `compact` | The `compaction` hook can change the messages or set the result | CC/hooks#precompact, OC/build/plugins/server |
| Kept | Root CLAUDE.md, rules with no `paths:`, auto memory, 5 recent files and the invoked skills are put back. Context that hooks added is summarized with the rest | The system prompt, the summary and about 15k recent tokens. Instruction files become the new baseline | CC/context-window, OC/compaction |

## 4. Resume

| Claude Code | OpenCode | Sources |
|---|---|---|
| History from the last compaction, the model and the permission mode are restored. If an MCP server is still connecting at the first request, that request sends the tool definitions recorded in the transcript. `SessionStart` runs with `resume` | `run --continue` or `--session <id>`. The tool set is captured again for each model request. A changed AGENTS.md is announced before the next request | CC/sessions, OC/cli/commands, OC/instructions |

## 5. Memory files

| Claude Code | OpenCode | Sources |
|---|---|---|
| Managed, user, project, then `CLAUDE.local.md`. Subfolder files load on demand. `.claude/rules` files load at launch, or on demand with `paths:`. `@` imports, at most four hops. AGENTS.md is read only when there is no CLAUDE.md. Files over 4 MiB are skipped. The root file is read again after `/compact` | The global AGENTS.md, then from the workspace up to the project root, with CLAUDE.md as a fallback. Nested files load when the agent reads that area. The `instructions` setting adds files, globs and URLs. Edits to ambient AGENTS.md files are seen before each request | CC/memory, OC/instructions |

## 6. Skills and commands

| Item | Claude Code | OpenCode | Sources |
|---|---|---|---|
| Skills | `SKILL.md` with frontmatter, in user, project or plugin folders. `disable-model-invocation: true` keeps the description out of the context. `description` plus `when_to_use` is cut at 1,536 characters | `SKILL.md` in `.opencode/skills`, `.claude/skills`, `.agents/skills` and others. The model calls a `skill` tool. `opencode/autoinvoke: false` or `disable-model-invocation` hides a skill from the model | CC/skills, OC/skills |
| Commands | Custom commands are merged into skills. A plugin's command `x` becomes `/plugin:x`. MCP prompts appear as `/server:prompt` | `.opencode/commands` or JSON `commands`, with `$ARGUMENTS` and shell output. Plugins add commands. MCP prompts appear as `/server:prompt` | CC/skills, OC/commands |

## 7. Plugins

| Claude Code | OpenCode | Sources |
|---|---|---|
| `.claude-plugin/plugin.json`. Skills, commands, agents, hooks, MCP and LSP servers, output styles and more. Scopes user, project and local: local beats project, project beats user. Marketplace file `.claude-plugin/marketplace.json`. `/reload-plugins` applies changes | An npm or Git package, or a folder, defined with `Plugin.define`. No marketplace. Floating versions are checked at startup and every 24 hours, then reloaded | CC/plugins, OC/plugins |

## 8. MCP

| Item | Claude Code | OpenCode | Sources |
|---|---|---|---|
| Auth | OAuth, static `headers`, or `headersHelper` (runs on each connection, 10 s limit) | OAuth by default for remote servers, or static `headers` | CC/mcp, OC/mcp-servers |
| Tool names | `mcp__<server>__<tool>`, plugin servers `mcp__plugin_<p>_<s>__<t>`. A full name over 128 characters is left out | `<server>_<tool>`. Length limit: not settled by docs | Same |
| Descriptions | Tool search defers loading the definitions. `list_changed` is honoured | "Code Mode" is the default. `codemode: false` puts a server's tools on the normal list. Server instructions go into the system prompt | Same |
| Output | 25,000 tokens by default | Not settled by docs | Same |

## 9. Subagents, status line, permissions, session id

| Item | Claude Code | OpenCode | Sources |
|---|---|---|---|
| Subagents | Started by the Agent tool, with a fresh context. Hooks fire inside it with `agent_id` | A child session through the `subagent` tool. Whether hooks fire there: not settled by docs | CC/sub-agents, OC/agents |
| Status and notices | A `statusLine` command (not a plugin field), output styles, the `Notification` hook | TUI slots, toasts, push hooks | CC/statusline, OC/build/plugins/cli |
| Permissions | Deny, then ask, then allow. Modes include `plan`, `auto` and `bypassPermissions`. A hook's allow cannot override a deny or ask rule. "Deny rules block in every mode" | The last matching rule wins. An explicit deny is final and skips the hook | CC/permissions, OC/permissions |
| Session id | `session_id` in every hook input. As an HTTP MCP header: not settled by docs | Sent to the MCP server in `_meta["ai.opencode/sessionID"]` on each tool call | CC/hooks, OC/mcp-servers#context |

## Needs a hands-on test

- OpenCode: hook timeout, and what happens when `execute.before`, `context` or `evaluate` throws.
- OpenCode: whether hooks fire in subagent sessions, `list_changed`, tool-name length, output size.
- Claude Code: whether the session id can reach an HTTP MCP server as a header; which tool descriptions a resumed session uses when its servers come back with changed tools; whether `/resume` re-reads CLAUDE.md.
