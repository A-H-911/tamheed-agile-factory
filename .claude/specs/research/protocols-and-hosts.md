# Protocols and consumer hosts: feasibility research for Tamheed Agile Factory

Date: 2026-12-02. Sources are primary docs fetched on this date unless marked. `[Sn]` points to the source list at the end.
Status words: **yes** = documented. **partial** = works with gaps or only some surfaces. **no** = no documented way.
**unverified** = I could not confirm it in a primary source.

## Summary

1. A2A is at spec 1.0.0 (March 2026). The latest repo release is v1.0.1 (May 2026). It is an Agentic AI Foundation project under the Linux Foundation.
2. A2A has three bindings: JSON-RPC, gRPC and HTTP+JSON. Streaming uses SSE. Push uses webhooks.
3. No consumer host documents a native A2A client. Consumers reach A2A only through a bridge (an MCP tool or a CLI).
4. MCP is at `2026-07-28`. It is stateless. It has no `initialize` handshake and no session id. List results carry cache hints.
5. All four hosts can call a remote Streamable HTTP MCP server with a static header token.
6. Claude Code can hard-block tools with `PreToolUse` (deny or exit 2). `onFailure: "block"` makes a failed hook block too.
7. Claude Code hooks can be `command`, `http`, `mcp_tool`, `prompt` or `agent`. A plugin bundles hooks, skills, agents and MCP servers.
8. A `PostToolUse` hook on `AskUserQuestion` receives the operator's answers in `tool_response`. This is observed, not documented.
9. "The model cannot forge the answer" holds only if the model cannot read the connector token. This is the main design risk.
10. OpenCode 2 has a new plugin API (`Plugin.define`). V1 plugins must be ported. A permission `evaluate` hook can deny an action.
11. OpenCode 2 emits `form.replied` with the user's answer. The link to the `question` tool is inferred, not documented.
12. Codex has Claude-style hooks (`PreToolUse` covers shell, `apply_patch` and MCP). It has no HTTP hook type. Some failures fail open.
13. Cursor was renamed Grok Build on 2026-11-30. It has two hook surfaces. Both read Claude Code hook files.
14. The D-11 offline queue is connector-side only. It is feasible on every host with command hooks. Approvals must never be queued.
15. Recommended shape: MCP for all consumers, A2A on the server for peers, and hooks as the enforcement layer.

## 1. A2A protocol

**Version.** The spec page states version `1.0.0` [S1]. v1.0 shipped on 2026-03-12 [S2]. The latest release is v1.0.1 (2026-05-26). It holds spec bug fixes, for example it prefers `application/a2a+json` in the HTTP binding [S3].

**Governance.** Google donated A2A to the Linux Foundation in June 2025 [S5]. A2A joined the Agentic AI Foundation (AAIF) as a Growth Stage project. The A2A blog post is dated 2026-08-27 [S4]. Secondary sources give 17 or 19 August as the join date (unverified). A technical steering committee has eight companies: AWS, Cisco, Google, IBM Research, Microsoft, Salesforce, SAP and ServiceNow [S2]. Secondary sources say MCP is also an AAIF project (unverified in a primary source).

**Transports (protocol bindings).** `JSONRPC`, `GRPC` and `HTTP+JSON` (REST) [S1].

**Auth schemes declared in the Agent Card.** API key, HTTP auth (for example Bearer or Basic), OAuth 2.0, OpenID Connect and mutual TLS [S1]. v1.0 adds Signed Agent Cards for identity checks [S2].

**Task lifecycle.** States: `SUBMITTED`, `WORKING`, `INPUT_REQUIRED`, `AUTH_REQUIRED`, `COMPLETED`, `FAILED`, `CANCELED`, `REJECTED` (all prefixed `TASK_STATE_`) [S1].
`INPUT_REQUIRED` fits our "ask the operator" flow.

**Streaming.** `SendStreamingMessage` and `SubscribeToTask`. SSE for JSON-RPC and HTTP+JSON. Server streaming for gRPC [S1].

**Push notifications.** `Create/Get/List/DeleteTaskPushNotificationConfig`. The webhook auth goes in `TaskPushNotificationConfig.authentication` [S1].
Clients can poll, stream or use webhooks [S2].

**SDKs.** Official: Python, JavaScript, Java. Also Go, .NET and Rust SDKs, plus `a2a-inspector` and `a2a-tck` (conformance kit) [S6].
Which SDKs already conform to 1.0 is unverified. The v1.0 post says multi-language 1.0 support is still in progress [S2].

**Native A2A in consumer hosts.** I searched the docs of Claude Code, OpenCode, Codex and Grok Build (Cursor). I found no documented A2A client in any of them [S9][S10][S17][S24][S28].
Claude Code documents its own cross-session messaging, which is not A2A (unverified detail).

**Practical bridge.**
- **MCP forwarding tool (recommended).** The server exposes an MCP tool such as `tamheed_converse(message, task_id?)`. The server runs the A2A task internally and returns the reply or a task id. Every host already speaks MCP.
- **CLI in a skill.** A small CLI posts an A2A message and prints the result. A skill tells the agent to call it through the shell. This costs one shell permission per call and output is plain text.
- Long tasks: return a task id from the MCP tool and offer a `tamheed_task_status(task_id)` tool. This maps to A2A polling.

## 2. MCP

**Version.** `2026-07-28` is current [S7]. Main changes:
- No `initialize`/`initialized` exchange and no `Mcp-Session-Id`. Each request carries version, client info and capabilities in `_meta`. `server/discover` is optional [S7].
- Streamable HTTP requests must carry `Mcp-Method` and `Mcp-Name` headers [S7].
- Server-to-client requests (elicitation, sampling) move to Multi Round-Trip Requests. The server returns `input_required` and the client retries with `inputResponses` [S7].
- `tools/list` and other list results carry `ttlMs` and `cacheScope` [S7].
- Roots, Sampling and Logging are deprecated. Legacy HTTP+SSE is deprecated with a one-year offramp [S7].
- Tier 1 SDKs (TypeScript, Python, Go, C#) speak `2026-07-28`. Rust is in beta [S7].

**Remote transport.** Streamable HTTP. Server state across calls should use explicit handles that the model passes back [S7]. This fits our work-item ids.

**Authorization.** Authorization is OPTIONAL [S8]. HTTP transports SHOULD follow the OAuth 2.1 profile. stdio servers take credentials from the environment [S8].
Servers MUST implement Protected Resource Metadata (RFC 9728) when they use the OAuth profile. Tokens MUST be audience-bound (RFC 8707). Servers MUST NOT pass tokens through [S8].
The spec does not define static API tokens. A static bearer header is outside the OAuth profile but allowed because auth is optional. All four hosts support it (below).
2026-07-28 also deprecates Dynamic Client Registration in favour of Client ID Metadata Documents [S7].

**Which revision each host speaks.** Unverified for all four hosts. Claude Code docs mention a "newer protocol revision" that receives `list_changed` over a held-open stream [S10]. The server should accept both the `2026-07-28` stateless form and the older `initialize` form until this is confirmed.

**Configure a remote server with a header token.**

| Host | Mechanism | Source |
|---|---|---|
| Claude Code | `claude mcp add --transport http <name> <url> --header "Authorization: Bearer <token>"`. In `.mcp.json`: `"type": "http"`, `"headers": {"Authorization": "Bearer ${API_KEY}"}`. Also `headersHelper` (a command that prints headers). Scopes: local, project, user. | [S10] |
| Claude Code plugin | `.mcp.json` in the plugin root. `${user_config.KEY}` is substituted in MCP config. A `sensitive` userConfig value is stored in secure storage, not in `settings.json`. | [S11] |
| OpenCode | `"mcp": {"servers": {"x": {"type": "remote", "url": "...", "oauth": false, "headers": {"Authorization": "Bearer {env:TOKEN}"}}}}` in `opencode.json(c)` | [S19] |
| Codex | `[mcp_servers.x]` with `url` and `bearer_token_env_var`. Also `http_headers`, `env_http_headers`, `http_headers_helper`. CLI: `codex mcp add x --url ... --bearer-token-env-var VAR` | [S25][S26] |
| Grok Build (Cursor) | `.cursor/mcp.json` or `~/.cursor/mcp.json`: `"url"` and `"headers": {"Authorization": "Bearer ${env:NAME}"}` | [S31] |

**Tool description caching (stale descriptions after a server upgrade).**
- Claude Code can show a remote server as `cached`. It loads the tool list from a discovery cache saved in an earlier session and connects on the first tool call [S10]. So a session can start with old descriptions.
- In an interactive session Claude Code refetches lists on `list_changed`. In `-p` mode and the Agent SDK it refreshes only the tool list [S10].
- The exact rule that clears the discovery cache is unverified.
- The protocol now gives the server control through `ttlMs` and `cacheScope` [S7]. Host support for these fields is unverified.
- Mitigation: keep tool names and schemas stable. Put changing rules in tool results, not in descriptions. Send `list_changed` after an upgrade. Return a "connector outdated" error when a client sends an old schema.

**Limits.** Claude Code caps MCP tool output at 25,000 tokens by default (`MAX_MCP_OUTPUT_TOKENS`) and warns at 10,000 [S10].

## 3. Claude Code hooks

**Events** [S9]: `SessionStart`, `Setup`, `UserPromptSubmit`, `UserPromptExpansion`, `PreSkillShellCommand`, `PreToolUse`, `PermissionRequest`, `PermissionDenied`, `PostToolUse`, `PostToolUseFailure`, `PostToolBatch`, `Notification`, `MessageDisplay`, `SubagentStart`, `SubagentStop`, `TaskCreated`, `TaskCompleted`, `Stop`, `StopFailure`, `TeammateIdle`, `InstructionsLoaded`, `ConfigChange`, `CwdChanged`, `DirectoryAdded`, `FileChanged`, `WorktreeCreate`, `WorktreeRemove`, `PreCompact`, `PostCompact`, `PreModelSwitch`, `PostModelSwitch`, `Elicitation`, `ElicitationResult`, `SessionEnd`.

**Blocking** [S9]:
- Exit 2 blocks on `PreToolUse`, `UserPromptSubmit`, `UserPromptExpansion`, `PreSkillShellCommand`, `Stop`, `SubagentStop`, `TeammateIdle`, `TaskCreated`, `TaskCompleted`, `ConfigChange`, `PostToolBatch`, `PreCompact`, `PreModelSwitch`, `Elicitation`, `ElicitationResult`, `WorktreeCreate`, `WorktreeRemove`.
- `PreToolUse` JSON: `hookSpecificOutput.permissionDecision` = `allow`, `deny`, `ask` or `defer`. Precedence is deny > defer > ask > allow. Exit 2 wins even over a JSON `allow`.
- `PostToolUse` cannot block. The tool already ran. It can add context or replace the output with `updatedToolOutput`.
- Fail-open is the default. A crash, wrong path, timeout or exit 1 lets the action run. `onFailure: "block"` on `command`, `http` or `mcp_tool` hooks makes failure block. It needs v2.1.295 (v2.1.328 for `mcp_tool`).
- `if` takes one permission rule, for example `Bash(git commit*)` or `Edit(src/**)`. It works only on tool events.

**Nudge (level 1).** `additionalContext` is added as a system reminder on `SessionStart`, `SubagentStart`, `UserPromptSubmit`, `UserPromptExpansion`, `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PostToolBatch`, `Stop`, `SubagentStop` and `PostModelSwitch` [S9].
Write it as facts, not commands. Command-style text can trigger prompt-injection defences [S9].

**AskUserQuestion and the operator's answer.**
- `PreToolUse` input has `questions`. The input schema also has an optional `answers` map. The docs say Claude does not set it. A hook can set it with `updatedInput` plus `allow`, which answers without the dialog [S9].
- `PostToolUse` receives `tool_input` and `tool_response`. The docs do not show the `AskUserQuestion` response shape [S9].
- Observed in v2.1.296: `tool_response` has `questions`, `answers` and `annotations`. `answers` maps question text to the chosen label [S13]. A third-party hook parses the same `{answers, annotations}` shape [S34].
- Remote Control answers arrive in a different shape. `metadata` and `annotations` are missing [S13].
- `askUserQuestionTimeout` (60s, 5m or 10m) can auto-submit partial selections and tell Claude the user is away [S12]. That is not an operator answer.
- Older releases had bugs where a `PreToolUse` hook emptied the answers [S14].
- Conclusion: capture is **yes (observed)**. To trust it, the connector must (a) deny any `AskUserQuestion` call whose input already has `answers`, (b) reject answers that came from the timeout, and (c) keep the connector token away from the model.

**HTTP hooks.** `type: "http"` POSTs the hook input as JSON. The response body uses the same JSON output schema [S9].
Headers interpolate `$VAR` only for names in `allowedEnvVars`. Admins can restrict URLs with `allowedHttpHookUrls` [S9].
A non-2xx status or a connection failure is a non-blocking error unless `onFailure: "block"` is set [S9].
`${user_config.KEY}` is substituted in MCP config and exec-form hook `args`. It is not listed for HTTP hook headers [S11]. So a keychain-held token needs an exec-form command hook, not an HTTP hook.
Command hooks also get `CLAUDE_PLUGIN_OPTION_<KEY>` in their environment [S11].

**MCP tool hooks.** `type: "mcp_tool"` calls a tool on a configured MCP server [S9]. They are skipped on `SessionStart` at launch and on `Setup`, because MCP is not ready yet [S9]. Use a command hook for launch-time work.
Do not route approvals through an MCP tool. The model drives that channel.

**Plugin packaging** [S11]: `.claude-plugin/plugin.json`, `skills/`, `commands/`, `agents/`, `hooks/hooks.json`, `.mcp.json`, `.lsp.json`, `output-styles/`, `monitors/monitors.json`, `bin/` (added to the Bash `PATH`) and more.
`${CLAUDE_PLUGIN_ROOT}` is the install path. `${CLAUDE_PLUGIN_DATA}` is a per-plugin data directory that survives updates. It is a good place for the D-11 journal.
Plugins are installed from marketplaces. A `command` plugin source needs v2.1.229 [S9]. Managed settings can block non-managed plugin hooks (`allowManagedHooksOnly`) [S9].

**Output limits.** `additionalContext`, `systemMessage`, `initialUserMessage` and plain stdout are capped at 10,000 characters each. Above that, Claude Code saves a file and shows a 2,000-character preview. The cap cannot be raised [S9].
Default timeouts: 600 s for `command`, `http` and `mcp_tool`, 30 s on `UserPromptSubmit` [S9].

## 4. OpenCode

**Version.** OpenCode 2 is current (changelog shows v2.4.3). V1 plugins "need an update for OpenCode 2.0" [S23]. The repo is now `anomalyco/opencode` [S15].

**Plugin API (V2)** [S16][S17]:
- A plugin is `Plugin.define({ id, setup(ctx) })` from `@opencode/plugin`. One package can have server, TUI, GUI and RPC parts.
- Server context: `ctx.tool`, `ctx.permission`, `ctx.session`, `ctx.mcp`, `ctx.event`, `ctx.storage`, `ctx.shell` and more.
- Tool hooks: `ctx.tool.hook("execute.before")` can inspect or replace input. `ctx.tool.hook("execute.after")` sees the result or the error.
- Permission hook: `ctx.permission.hook("evaluate")` runs after configured rules. It can set `effect` to `allow`, `ask` or `deny`. `message` becomes the denial reason. A configured `deny` is final [S17].
- `ctx.permission.assert(...)` lets a custom tool ask for approval [S17].
- Session hooks: `prompt` (prompt admission), `fork`, model request hooks [S17]. Prompt hooks cannot reject a prompt [S17].
- Events: `ctx.event.subscribe({ types })` streams server events [S17].
- Custom tools: `ctx.tool.transform(editor => editor.add({...}))` [S17].
- V1 to V2 map: `tool.execute.before` becomes `ctx.tool.hook("execute.before")`. `permission.ask` becomes `ctx.permission.hook("evaluate")`. `chat.message` becomes `ctx.session.hook("prompt")` [S18].

**Can a plugin block a tool?** Yes. The documented path is the `evaluate` hook with `effect = "deny"` [S17]. The migration guide shows a throw inside `execute.before` as a block. I saw that only through a page summary (unverified detail) [S18].

**Context injection (level 1).** `ctx.session.instructions.entry.put({ sessionID, key, value })` adds a keyed `<context>` block to the session instructions. `ctx.session.synthetic(...)` adds a synthetic message [S17].

**AGENTS.md.** OpenCode loads the global `~/.config/opencode/AGENTS.md` and every `AGENTS.md` from the workspace up to the project root. It falls back to `CLAUDE.md` where no `AGENTS.md` exists [S20].

**MCP.** Remote servers with `headers` and `{env:VAR}` substitution. OAuth is supported. `"oauth": false` turns it off [S19]. Plugins can add or edit MCP servers with `ctx.mcp.transform` [S17].
`list_changed` support is unverified.

**Capture of the user's answer.** The built-in `question` tool asks one or more questions with choices and free text [S21].
The V2 API has `form.created`, `form.replied` and `form.cancelled` events. `Form.Reply` carries `answer` [S22].
That `question` uses forms is inferred. The push schema lists a `form` notification type [S17]. A V1-era third-party source names `question.asked` and `question.replied` (unverified for V2).
The API also has `POST /api/session/{sessionID}/form`. A plugin might open its own form for the operator (unverified from plugin context).
Verdict: **partial**. Test on a pinned OpenCode version before relying on it.

**Packaging and distribution.** A published plugin is an npm package (`npm publish`). Install with `opencode plugin add <pkg>` or list it in `plugins` in `opencode.json(c)`. Git sources work too [S15][S16].
Local plugins in `.opencode/plugins/` load automatically [S15]. Ranges such as `@^1.2.0` auto-update every 24 h. Exact versions stay pinned [S15].

## 5. Codex CLI and Cursor (Grok Build), in short

**Codex CLI** [S24][S25][S26][S27]
- Hooks: `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PreCompact`, `PostCompact`, `UserPromptSubmit`, `SubagentStart`, `SubagentStop`, `Stop`, `PreModelRequest`, `PostModelRequest`, `Interrupt`, `SessionStart`, `SessionEnd`.
- Blocking: `PreToolUse` deny (`permissionDecision: "deny"`, old `decision: "block"`, or exit 2). It covers Bash, `apply_patch` file edits, MCP calls and other local tools.
- Handler types: `command` and `mcp_tool`. `prompt` and `agent` are parsed but skipped. There is no HTTP type, so use a command hook with curl.
- Failure: MCP tool hook errors do not block. In cloud runs a `PreToolUse` error or timeout can let the tool run. Treat Codex hooks as fail-open.
- Context: `additionalContext` on `SessionStart`, `SubagentStart`, `UserPromptSubmit`, `PreToolUse` and `PostToolUse`.
- Config: `hooks.json` or `config.toml`. Turn off with `[features] hooks = false`.
- MCP: Streamable HTTP with bearer token, OAuth (CIMD and DCR) or headers.
- AGENTS.md: yes. Global `~/.codex/AGENTS.md`, then each directory from the project root to the current directory.
- A question tool and hook access to its answer: unverified.

**Cursor, now Grok Build** [S28][S29][S30][S31][S32][S33]
- SpaceX bought Anysphere in August 2026. The Cursor app was renamed Grok Build on 2026-11-30 [S33] (secondary source). `cursor.com/docs` now redirects to `docs.grok.com`.
- Two surfaces with separate hook systems. A hook for one surface does not run on the other as-is [S28].
- Agents Window: `preToolUse`, `beforeShellExecution`, `beforeMCPExecution`, `beforeReadFile`, `afterFileEdit` and more. Permission hooks block with `permission: "deny"` or exit 2. Invalid JSON also blocks (fail-closed). `sessionStart` and `postToolUse` accept `additional_context` [S28].
- There is no before-edit event. Claude `Edit` and `Write` matchers map to Grok `Write` under `preToolUse` [S29]. That edits are blocked before they land is unverified.
- Terminal UI (`grok` CLI): Claude-style events, `command` and `http` hooks. Exit 2 or `decision: "deny"` blocks. It is fail-open unless `failClosed: true` (Claude `onFailure: "block"` is honoured). `PreToolUse` default timeout is 5 s [S30].
- Both surfaces read Claude Code hook files (`.claude/settings.json`). The Agents Window import is on by default [S29][S30]. One Claude hook set can serve both hosts.
- MCP: `.cursor/mcp.json` with `url` and `headers` [S31]. AGENTS.md: yes, read by both surfaces [S32].
- A question tool and hook access to its answer: no documented mechanism found.

## 6. Feasibility matrix

| Requirement | Claude Code | OpenCode 2 | Codex CLI | Grok Build (Cursor) |
|---|---|---|---|---|
| D-10 level 1: server refuses, hooks nudge | **yes**. `additionalContext` on SessionStart, UserPromptSubmit, Pre/PostToolUse [S9] | **yes**. `session.instructions.entry.put` or `session.synthetic` [S17] | **yes**. `additionalContext` on SessionStart, UserPromptSubmit, Pre/PostToolUse [S24] | **partial**. Agents Window `additional_context` on sessionStart and postToolUse. Terminal UI not documented [S28][S30] |
| D-10 level 2: hooks hard-block edits and commits | **yes**. PreToolUse deny or exit 2 on `Edit\|Write\|NotebookEdit\|Bash`, `if: "Bash(git commit*)"`. Fail-closed with `onFailure: "block"` from v2.1.295 [S9] | **yes**. Permission `evaluate` sets `effect: "deny"` [S17]. Fail-closed behaviour unverified | **partial**. PreToolUse deny covers Bash and `apply_patch` [S24]. Errors can fail open | **partial**. Agents Window `preToolUse` deny, fail-closed on bad JSON [S28]. Terminal UI needs `failClosed` [S30]. Edit-before-write unverified |
| D-11 local queue and replay | **yes**. Command hook writes a journal in `${CLAUDE_PLUGIN_DATA}`. Replay from a command hook on SessionStart [S9][S11] | **yes**. Plugin keeps a journal with `ctx.storage` and replays in `setup` [S17] | **yes**. Command hooks write and replay a file [S24] | **yes**. Command hooks on either surface [S28][S30] |
| D-16 host-captured operator answer | **yes (observed)**. PostToolUse on `AskUserQuestion` reads `tool_response.answers` [S13]. Shape undocumented. Needs guards (section 3) | **partial**. `form.replied` event carries `answer` [S22]. Link to `question` tool inferred | **unverified**. No documented question tool hook | **no**. No documented mechanism |
| Remote MCP with token | **yes**. `--header`, `.mcp.json` `${VAR}`, `headersHelper`, plugin `${user_config.KEY}` [S10][S11] | **yes**. `type: remote`, `headers`, `{env:VAR}` [S19] | **yes**. `bearer_token_env_var`, `http_headers` [S25][S26] | **yes**. `.cursor/mcp.json` `headers` with `${env:NAME}` [S31] |
| A2A | **no native support found**. Bridge with an MCP tool or a CLI | same | same | same |

## Risks

1. **Host changes between releases.** OpenCode 2 replaced the plugin API [S23]. Cursor changed name and docs host [S33]. Claude Code features have version floors (v2.1.295 for `onFailure`) [S9]. Pin tested host versions per connector and run a smoke test in CI.
2. **Undocumented answer shape.** The `AskUserQuestion` `tool_response` shape is not in the docs and differs under Remote Control [S13]. Older releases lost answers when a PreToolUse hook ran [S14]. Validate the shape and fail closed on an unknown shape.
3. **Model reach to the token.** If the model can read the connector token (env var, file, keychain CLI), it can call the server and fake an approval. HTTP hook headers come from env vars, which Bash can read [S9]. Keep the approval token in a store only the hook process reads. Deny Bash commands that touch that store.
4. **Hook-made answers.** A `PreToolUse` hook can supply `answers` with `updatedInput` [S9]. Another installed plugin could do this. The connector must deny `AskUserQuestion` input that already carries `answers`. Deny outranks allow [S9].
5. **Timeout answers.** `askUserQuestionTimeout` submits partial answers without the operator [S12]. The server must reject them.
6. **Fail-open defaults.** Claude Code without `onFailure`, Codex and the Grok Build Terminal UI let the tool run when a hook fails [S9][S24][S30]. Level 2 is only as strong as the fail-closed setting.
7. **Shell bypass.** Blocking `Edit` and `Write` does not stop `sed -i` or `git commit` through Bash. Bash matching is pattern-based and can be evaded. Treat level 2 as a guard rail, not a sandbox. Back it with server-side refusal (level 1) at all times.
8. **Stale tool descriptions.** Claude Code may start from a cached tool list from an earlier session [S10].
9. **Output caps.** Hook context over 10,000 characters is moved to a file Claude is not told to read [S9]. MCP output over 25,000 tokens is cut [S10]. Keep nudges short.
10. **Spec drift.** MCP went stateless in 2026-07-28 [S7]. Host client revisions are unverified. Support both forms for now.
11. **Short timeouts.** Grok Build Terminal UI gives `PreToolUse` 5 s by default [S30]. A slow server turns into fail-open or fail-closed depending on config. Set explicit timeouts and keep the hook check local-first.

## Open questions for the operator

**Q1. How is approval proven (D-16)?**
- A. Hook capture of the host question dialog. Claude Code first, OpenCode `form.replied` second. **Recommended**, with the guards in risks 3 to 5.
- B. MCP elicitation. The server asks, the host shows a dialog and returns the answer over MCP [S7][S10]. The model is not in the path. Per-host support is unverified, and a model that holds the MCP token could still forge a retry.
- C. Out-of-band approval in a server web page or phone app. Strongest, but it leaves the chat.
- D. A for Claude Code, C as the fallback for hosts without capture.

**Q2. Which token may approve?**
- A. One token per project for MCP and hooks. Simple, but the model can reach it.
- B. Two tokens. A low-privilege MCP token that cannot approve, and an approval token that only hook scripts read. **Recommended.**
- C. B plus binding each approval to a server-issued nonce shown in the question text.

**Q3. Default enforcement where fail-closed is weak (Codex, Grok Build Terminal UI)?**
- A. Level 2 only where the host documents fail-closed. Level 1 elsewhere. **Recommended.**
- B. Level 2 everywhere, with the gaps documented.
- C. Refuse to support hosts without fail-closed hooks.

**Q4. How do consumers reach A2A?**
- A. Server speaks A2A 1.0 (JSON-RPC binding, SSE). Connectors expose one MCP forwarding tool. **Recommended.**
- B. MCP only now. Add A2A later for agent peers.
- C. A CLI bridge called from a skill.

**Q5. Which MCP revision does the server accept?**
- A. `2026-07-28` only.
- B. `2026-07-28` and the previous `initialize`-based revision, through the SDK. **Recommended** until host revisions are confirmed.
- C. The previous revision only.

**Q6. Auth on the tailnet and LAN listener (D-15)?**
- A. Static bearer token per project. Tailnet only, no plain LAN. **Recommended** for the first release.
- B. Static token plus TLS on the LAN interface.
- C. Full OAuth 2.1 per the MCP profile [S8].

**Q7. How to avoid stale tool descriptions after a server upgrade?**
- A. Stable names and schemas, rules in tool results, `list_changed` on upgrade. **Recommended.**
- B. Put a version in the server or tool names.
- C. Short `ttlMs` on list results and hope hosts honour it.

## Sources

- S1 A2A specification (latest): https://a2a-protocol.org/latest/specification/
- S2 A2A v1.0 announcement: https://a2a-protocol.org/latest/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/
- S3 A2A release v1.0.1: https://github.com/a2aproject/A2A/releases/tag/v1.0.1
- S4 A2A joins the Agentic AI Foundation: https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/
- S5 Linux Foundation launches the A2A project: https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents
- S6 A2A GitHub organisation (SDKs): https://github.com/a2aproject
- S7 MCP 2026-07-28 release post: https://blog.modelcontextprotocol.io/posts/2026-07-28/
- S8 MCP authorization (2026-07-28): https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
- S9 Claude Code hooks reference: https://code.claude.com/docs/en/hooks
- S10 Claude Code MCP: https://code.claude.com/docs/en/mcp
- S11 Claude Code plugin manifest reference: https://code.claude.com/docs/en/plugins/manifest-reference
- S12 Claude Code tools reference (AskUserQuestion): https://code.claude.com/docs/en/tools-reference
- S13 Claude Code issue 101418 (AskUserQuestion hook payload): https://github.com/anthropics/claude-code/issues/101418
- S14 Claude Code issues 13439 and 12031 (answers lost with PreToolUse hooks): https://github.com/anthropics/claude-code/issues/13439 and https://github.com/anthropics/claude-code/issues/12031
- S15 OpenCode configure plugins: https://opencode.ai/docs/plugins/
- S16 OpenCode build plugins: https://opencode.ai/docs/build/plugins
- S17 OpenCode server plugin API: https://opencode.ai/docs/build/plugins/server
- S18 OpenCode migrate plugins from V1: https://opencode.ai/docs/build/plugins/migrate-v1
- S19 OpenCode MCP servers: https://opencode.ai/docs/mcp-servers/
- S20 OpenCode instructions (AGENTS.md): https://opencode.ai/docs/rules/
- S21 OpenCode tools: https://opencode.ai/docs/tools/
- S22 OpenCode HTTP API (form events): https://opencode.ai/docs/api
- S23 OpenCode changelog: https://opencode.ai/changelog
- S24 Codex hooks: https://learn.chatgpt.com/docs/hooks
- S25 Codex MCP: https://learn.chatgpt.com/docs/extend/mcp
- S26 Codex configuration reference: https://learn.chatgpt.com/docs/config-file/config-reference
- S27 Codex AGENTS.md: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- S28 Grok Build Agents Window hooks (was Cursor hooks): https://docs.grok.com/build/agents-window/hooks
- S29 Grok Build third-party hooks: https://docs.grok.com/build/agents-window/reference/third-party-hooks
- S30 Grok Build Terminal UI hooks: https://docs.grok.com/build/features/hooks
- S31 Grok Build MCP: https://docs.grok.com/build/agents-window/mcp
- S32 Grok Build rules (AGENTS.md): https://docs.grok.com/build/agents-window/rules
- S33 Cursor renamed Grok Build (secondary): https://en.wikipedia.org/wiki/Cursor_(company)
- S34 Third-party AskUserQuestion hook parser (secondary): https://github.com/garrytan/gstack/blob/f514dba9917c9f8e4f771f41779bb1d0b8a24935/hosts/claude/hooks/question-log-hook.ts
