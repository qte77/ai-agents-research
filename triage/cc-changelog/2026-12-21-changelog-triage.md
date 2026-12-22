# CC Changelog & Native Sources: New Uncovered Features Detected

## Changelog Monitor Report

Last scanned version: **2.1.346**
New versions detected: **7**

Release channels: latest **2.1.353**, stable **2.1.352**

### New Versions Summary

| Version | Features | Covered | Uncovered |
|---------|----------|---------|-----------|
| 2.1.353 | 137 | 16 | 121 |
| 2.1.352 | 112 | 19 | 93 |
| 2.1.351 | 1 | 0 | 1 |
| 2.1.350 | 1 | 0 | 1 |
| 2.1.349 | 87 | 23 | 64 |
| 2.1.348 | 104 | 19 | 85 |
| 2.1.347 | 109 | 22 | 87 |

### Feature Coverage Details

#### v2.1.353 — released 2026-12-18

- **[covered]** - Skills from MCP servers are now generally available
  - Covered by: `cc-native/plugins-ecosystem/CC-office-document-skills.md`
- **[covered]** - Mods: Added an `{ asApp: true }` option to `$.mcp.call`, to call MCP tools marked app-only (`_meta.ui.visibility: ["app"]`), which stay hidden from the model
  - Covered by: `cc-native/sandboxing/CC-permissions-bypass-analysis.md`
- **[covered]** - Fixed an invalid managed `sandbox` value, such as `false`, turning the sandbox on and blocking all sites on macOS (regression in 2.1.352)
  - Covered by: `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - Fixed `--teleport` refusing to switch to a cloud session's branch after a push from elsewhere, such as GitHub's Update branch: it now takes the session's own last commit (regression in 2.1.348)
  - Covered by: `cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`, `cc-native/ci-remote/CC-cloud-sessions-analysis.md`, `cc-native/configuration/CC-cli-reference.md`
- **[covered]** - Fixed Claude not using an MCP web search or fetch tool in auto mode when settings deny the built-in `WebSearch` or `WebFetch`
  - Covered by: `cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Fixed the saved login not being picked up at startup on macOS when `CLAUDE_CONFIG_DIR` is set in your own settings
  - Covered by: `cc-native/agents-skills/CC-cross-session-messaging-analysis.md`, `cc-native/configuration/CC-env-vars-reference.md`
- **[covered]** - Fixed Grep and Glob answering "No files found" when the session's folder, or a network or WSL folder given as `path`, doesn't exist
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`, `cc-native/sessions/CC-error-messages-reference.md`
- **[covered]** - Fixed `@` finding no files after running `/clear` while a large repository was being indexed, or when a folder in the project's `.claude` gives an I/O error
  - Covered by: `cc-native/configuration/CC-loop-cron-analysis.md`, `cc-native/sandboxing/CC-sandbox-bwrap-host-quirks.md`
- **[covered]** - Fixed `ultrathink` being ignored when the prompt starts with a file path
  - Covered by: `cc-native/agents-skills/CC-dynamic-workflows-analysis.md`, `cc-native/configuration/CC-fast-mode-analysis.md`, `cc-native/configuration/CC-model-provider-configuration.md`
- **[covered]** - Fixed `/run-skill-generator` missing an app's existing run skill when started from the root of a monorepo (anthropics/claude-code#81842)
  - Covered by: `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Fixed `/diff` counting an extra blank line for each file Claude created (anthropics/claude-code#93710), and cutting long repository names in its tabs so that they looked the same
  - Covered by: `cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md`
- **[covered]** - Agent teams: Fixed `TaskUpdate` not warning when an agent claims a task that is still blocked (anthropics/claude-code#101029)
  - Covered by: `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Improved the `/claude-api` skill: guides for Managed Agents in C# and for batches and files in Ruby and Rust, and code that fits the current Anthropic SDKs and uses their built-in helpers
  - Covered by: `cc-native/agents-skills/CC-agent-teams-orchestration.md`, `cc-native/agents-skills/CC-skills-adoption-analysis.md`, `cc-native/configuration/CC-changelog-feature-scan.md`
- **[covered]** - Changed `x-api-key` on requests with `ANTHROPIC_AUTH_TOKEN` and a custom `ANTHROPIC_BASE_URL`: only `ANTHROPIC_API_KEY`, `apiKeyHelper` or a custom header sets it; set one if your proxy answers 401
  - Covered by: `cc-native/configuration/CC-model-provider-configuration.md`
- **[covered]** - Changed `mcp_tool` hooks to block the action they guard in some cases when their server's connection or session is lost; set `"onFailure": "continue"` on the hook to let the action go ahead
  - Covered by: `cc-native/configuration/CC-hooks-system-analysis.md`, `cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md`
- **[covered]** - Changed Claude Code to ask for approval when a gateway's managed settings turn on `sandbox.autoAllowBashIfSandboxed`
  - Covered by: `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[UNCOVERED]** - Added `earlier_results` to `claude -p --output-format json`: the answers of earlier turns, when background work starts another turn
- **[UNCOVERED]** - Added `ctrl+x d` to deny a blocked site or command and go on to the next prompt
- **[UNCOVERED]** - Added image thumbnails to the fullscreen transcript in Ghostty and kitty, except on third-party providers; click to enlarge, or set `CLAUDE_CODE_IMAGE_THUMBNAILS=0` to turn them off
- **[UNCOVERED]** - Added tooltips that show a link's address on hover in fullscreen, except on third-party providers
- **[UNCOVERED]** - Added a hand pointer over buttons and links in fullscreen in Ghostty, kitty and foot, except on third-party providers
- **[UNCOVERED]** - Added retirement warnings for Claude Opus 4.1, which retires on Bedrock on January 8, 2027 and was retired on Vertex on September 14, 2026; use `/model` to switch
- **[UNCOVERED]** - Added a Claude in Chrome section to `claude doctor` that shows when your organization's policy disables it and names the policy key
- **[UNCOVERED]** - Added `claude doctor` warnings on macOS and Linux for Windows-style sandbox paths in your own settings, and for a managed `sandbox.enabled: false` that turns off your own sandbox setting
- **[UNCOVERED]** - Fixed a plugin's settings, secrets and data being deleted before managed `pluginRedirects` could move the plugin, when its old marketplace stopped listing it and `forceRemoveDeletedPlugins` was on
- **[UNCOVERED]** - Fixed subagents starting in an empty folder after the folder Claude Code was started in is renamed or removed (regression in 2.1.348)
- **[UNCOVERED]** - Fixed `find` commands in the Bash tool that use both `-prune` and `-delete` deleting files in the pruned folder (macOS and Linux); such commands are now refused
- **[UNCOVERED]** - Fixed `/rewind` overwriting or deleting files that only the previous conversation edited, after `/resume` into a conversation with no checkpoints
- **[UNCOVERED]** - Fixed `/rewind` restoring the wrong text on macOS and Windows after resuming a compacted session without a restart, and, in resumed sessions, skipping files changed by a prompt you had taken back
- **[UNCOVERED]** - Fixed Claude overwriting your saved edits to a small file after you @-mentioned other lines of it, and to a Jupyter notebook that you saved while Claude was reading it
- **[UNCOVERED]** - Fixed `claude purge` deleting memory and other files shared with a similarly named project (it now leaves and lists them), and skipping some subfolders' sessions
- **[UNCOVERED]** - Fixed sandboxed commands losing the end of an HTTPS download when the server closes the connection first, as it does for Python's `urllib` (anthropics/claude-code#99650)
- **[UNCOVERED]** - Fixed a queued message, a background task's report or an active `/goal` restarting work you had stopped, on Bedrock, Vertex and Foundry, or with telemetry off
- **[UNCOVERED]** - Fixed background commands being stopped when the terminal is closed while a session is still moving to the background
- **[UNCOVERED]** - Fixed Claude missing finished background commands and agent results when you stop background agents with Ctrl+X Ctrl+K
- **[UNCOVERED]** - Fixed `claude -p` and the SDK returning an empty result when a reply switched to a fallback model partway through
- **[UNCOVERED]** - Fixed `structured_output` missing from `claude -p --output-format json --json-schema` when background work or another session's message started a later turn
- **[UNCOVERED]** - Fixed every later message in a conversation failing with an API error after Claude made a tool call with very deeply nested input
- **[UNCOVERED]** - Fixed every turn failing with a 400 error when the system prompt was only whitespace
- **[UNCOVERED]** - Fixed Claude writing made-up tool calls and test results when all tools are turned off with `--tools ""`
- **[UNCOVERED]** - Fixed Claude being told you refused every queued tool call when you said No to one, and, in the desktop app and VS Code, that you refused a running call when you denied another
- **[UNCOVERED]** - Fixed tool calls that Claude put after a short `sleep` or Playwright's `browser_wait_for` running before the wait ended, which could show Claude a stale page or file
- **[UNCOVERED]** - Fixed auto mode denying some actions because its safety check failed when it ran on Opus 5
- **[UNCOVERED]** - Fixed file reads and searches that Claude had lined up but not started still asking for approval after you switch to auto mode
- **[UNCOVERED]** - Fixed auto mode refusing a tool call once, so that Claude had to send it again, after a hook changed that call or an earlier one in the same reply
- **[UNCOVERED]** - Fixed permission prompts not showing why auto mode asked about a file, Chrome or a workflow
- **[UNCOVERED]** - Fixed `SubagentStop` hooks being unable to block a subagent that reports through `SubagentHandback` (up to `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` times); `last_assistant_message` now holds that report
- **[UNCOVERED]** - Fixed `FileChanged` hooks no longer firing for their `matcher` files after a Bash command ended in a folder outside the project
- **[UNCOVERED]** - Fixed attached images and files being dropped ahead of newer tool screenshots in long sessions on Bedrock, Vertex, Foundry and gateways, and Claude saying you never attached a dropped image or PDF
- **[UNCOVERED]** - Fixed idle compaction repeating after every pause, while freeing almost nothing, in sessions with many tools or large instruction files
- **[UNCOVERED]** - Fixed Claude Desktop's Code tab and cloud sessions saying nothing when automatic compaction keeps failing
- **[UNCOVERED]** - Fixed MCP tool calls failing with "transport dropped mid-call" or "connection closed" when only an HTTP server's notification stream had dropped, or while waiting for you to answer its question
- **[UNCOVERED]** - Fixed Claude Code not reconnecting to HTTP MCP servers that answer with errors such as "Invalid session ID" after a restart
- **[UNCOVERED]** - Fixed a case where an MCP tool call could run twice after an HTTP server rejected another request's credentials
- **[UNCOVERED]** - Fixed the debug log missing stderr from connected local (stdio) MCP servers
- **[UNCOVERED]** - Fixed MCP tool list changes being missed while a tool call started just after the server connected was running, and new tools disappearing when an older tool list arrived late
- **[UNCOVERED]** - Fixed Stop not ending an MCP tool call waiting for its server to restart, or, in cloud, SDK and Remote Control sessions, a Bash command still running after a message interrupted the turn
- **[UNCOVERED]** - Fixed marketplace and plugin installs and updates failing when git is set up for Git LFS but `git-lfs` is missing; installs now say when files came as LFS pointers
- **[UNCOVERED]** - Fixed holding Enter after `/plugin`, `/plugin enable`, `/plugin disable` or Uninstall accidentally installing plugins or turning the wrong one on or off
- **[UNCOVERED]** - Fixed `claude plugin install --config` saying only "already installed" after it saved new option values (anthropics/claude-code#102304)
- **[UNCOVERED]** - Fixed `claude plugin validate --strict` passing a `commands`, `outputStyles` or `workflows` file in `plugin.json` that never loads because of its extension (anthropics/claude-code#114158)
- **[UNCOVERED]** - Fixed sometimes being signed out after pressing Ctrl+C at startup, or holding it to quit on macOS, while Claude Code was renewing your login
- **[UNCOVERED]** - Fixed Claude Code staying on the Team plan until the next `/login` after an organization moved to Enterprise
- **[UNCOVERED]** - Fixed organization policy and managed settings not loading behind proxies that reset connections sent with `Proxy-Connection: close` or without ALPN
- **[UNCOVERED]** - Fixed Bash commands never running where a login file such as `~/.bash_profile` starts another shell with `exec`, and `module load` and `spack load` failing with "command not found" errors
- **[UNCOVERED]** - Fixed every Bash command in the desktop app's Code tab waiting again for slow login files such as `~/.zprofile`
- **[UNCOVERED]** - Fixed web searches failing when Claude wrote an allowed or blocked site as a URL or with a leading wildcard, such as `*.example.com`
- **[UNCOVERED]** - Fixed WebFetch not saying that it had switched an `http://` address to HTTPS when the site refused the connection (anthropics/claude-code#100990)
- **[UNCOVERED]** - Fixed background sessions being unable to edit files in a git repository with no commits; they now edit the folder directly until the first commit
- **[UNCOVERED]** - Fixed `claude install` reporting success when interrupted with Ctrl+C (it now exits with code 130), and `claude doctor` reporting search as OK when the bundled ripgrep fails
- **[UNCOVERED]** - Fixed Claude missing cloud scheduled tasks past the first 20 when listing them
- **[UNCOVERED]** - Fixed the "bash output unavailable" notice blaming another Claude Code process for every failed read (anthropics/claude-code#89161)
- **[UNCOVERED]** - Fixed a subagent with `memory` and `isolation: worktree` leaving an empty memory folder in the parent session's directory (anthropics/claude-code#103308)
- **[UNCOVERED]** - Fixed the sandbox's network prompt going missing after a queued command or message, or a teammate's report, including when several sites were blocked
- **[UNCOVERED]** - Fixed a fullscreen crash when clicking the blocked command, resizing the window or opening a background session while a sandbox prompt was showing
- **[UNCOVERED]** - Fixed `claude agents` cutting long questions to one line, and a background session's second question disappearing after the first was answered
- **[UNCOVERED]** - Fixed instructions meant for Claude showing in the output of commands whose network access the sandbox blocked, and, in the Claude apps, in place of a nested subagent's report
- **[UNCOVERED]** - Fixed washed-out colors in WSL sessions started from Windows Terminal (anthropics/claude-code#96982)
- **[UNCOVERED]** - Fixed links such as `http://localhost:3000` breaking when Chinese, Japanese or Korean text follows the port, and non-English text that Claude copied with `pbcopy` in Claude Desktop pasting garbled
- **[UNCOVERED]** - Fixed vim mode treating a Latin word and the Japanese, Chinese or Korean text next to it as one word (anthropics/claude-code#103206)
- **[UNCOVERED]** - Fixed fullscreen mode scrolling on mouse moves in urxvt after the wheel was turned (anthropics/claude-code#110876), and a blank row under full-width tool summaries (anthropics/claude-code#105395)
- **[UNCOVERED]** - Fixed `/stats` bullets not matching the chart's colors (anthropics/claude-code#85473), and inline code in replies ignoring a custom theme's `permission` color (anthropics/claude-code#73837)
- **[UNCOVERED]** - Fixed VoiceOver skipping some short replies in screen reader mode in macOS Terminal
- **[UNCOVERED]** - Fixed VoiceOver reading only part of the first `/` or `@` suggestion you arrow to in screen reader mode in macOS Terminal
- **[UNCOVERED]** - Fixed VoiceOver not saying the new permission mode in screen reader mode in macOS Terminal, after Shift+Tab or approving a plan or all edits
- **[UNCOVERED]** - Fixed NVDA skipping parts of yes/no questions in screen reader mode on Windows
- **[UNCOVERED]** - Mods: Fixed a theme set with `$.config.set` not applying until restart, and not showing in the next `$.config.list()` (anthropics/claude-code#102379)
- **[UNCOVERED]** - Mods: Fixed `$.mcp.call` losing `structuredContent`, `_meta` and long results when no hook may redact them (anthropics/claude-code#115958)
- **[UNCOVERED]** - Remote Control: Fixed `/usage`, `/goal`, `/rename` and other commands sent to a terminal session while Claude is working showing their answer only after the turn ended
- **[UNCOVERED]** - Remote Control: Fixed replies appearing only once finished, not as Claude writes them, when telemetry is off (`DISABLE_TELEMETRY` or `DO_NOT_TRACK`)
- **[UNCOVERED]** - Remote Control: Fixed a prompt for a blocked site or command not reaching your other devices when Remote Control connected after it appeared, or staying there after you quit and resumed the session
- **[UNCOVERED]** - Windows: Fixed most cases of scripts failing to move files right after you stopped a command in a slow Git repository (regression in 2.1.348)
- **[UNCOVERED]** - Improved the Bash permission prompt: for an `rm -r` on its own with a relative path, such as `rm -rf build`, it shows the folder the command runs in
- **[UNCOVERED]** - Improved the prompt after auto mode blocks a command: it shows Claude's description of the command, and comes up only when auto mode gives a reason for the block
- **[UNCOVERED]** - Improved workflows: in cloud and Remote Control sessions they can continue by themselves after a restart, and a resumed one no longer reruns agents that had finished out of order
- **[UNCOVERED]** - Improved auto-compact on Bedrock, Vertex and Foundry, and with telemetry off: it no longer starts too late with code or non-English text, and Claude reads messages sent during it right after
- **[UNCOVERED]** - Improved `claude --resume` in sessions that you used in the desktop app: the app's notes to Claude are now one line, not shown as your own message
- **[UNCOVERED]** - Improved CPU usage during a turn, most of all with many permission rules
- **[UNCOVERED]** - Changed auto mode to show Claude the block rules from your settings (`permissions.deny`, `autoMode.soft_deny`, `autoMode.hard_deny`), on every provider, so it runs into them less often
- **[UNCOVERED]** - Changed MCP sign-ins from a link that Claude gives you: after you finish in your browser, Claude Code asks you to confirm, with No selected; sessions that can't ask are sent to `/mcp`
- **[UNCOVERED]** - Changed the folder trust dialog at launch to show only the folder or repository being trusted, one warning and a docs link, in place of lists of its rules, hooks and settings files
- **[UNCOVERED]** - Changed the prompt about a site that the sandbox blocked to two short lines under the blocked call; a green line confirms a site that you allowed
- **[UNCOVERED]** - Changed a sandbox site's "always allow" to end as soon as you delete its rule in `/permissions`, with no restart, in foreground sessions
- **[UNCOVERED]** - Changed `/background` to ask first when a running sandboxed command would lose its network access
- **[UNCOVERED]** - Changed web fetches to show as a single tool call, without a subagent row under the prompt or a separate "Message from @web-fetch" line
- **[UNCOVERED]** - Changed most animations to hold still when your Mac's Reduce Motion setting is on. To bring them back, turn off "Reduce motion" in `/config`
- **[UNCOVERED]** - Changed dialogs such as `/model` to dim the transcript in fullscreen, except on third-party providers; set `CLAUDE_CODE_DIM_BEHIND_DIALOGS=0` to turn this off
- **[UNCOVERED]** - Changed invisible characters to show as `U+` codes, which copied text includes, except on third-party providers; set `CLAUDE_CODE_SHOW_HIDDEN_CHARACTERS=0` to turn this off
- **[UNCOVERED]** - Changed desktop notifications on most claude.ai accounts to show the session's name and the start of Claude's reply; to hide them, turn off "Show previews in local notifications" in `/config`
- **[UNCOVERED]** - Changed `disableAllHooks`, `disableSkillShellExecution` and `"skipWebFetchPreflight": false` in user settings to win over a project's `.claude/settings.json`, but not over `settings.local.json`
- **[UNCOVERED]** - Changed `claude plugin disable --all` to leave built-in plugins that are on by default alone; if an earlier run turned one off, run `claude plugin enable cc-plugin-<name>@builtin`
- **[UNCOVERED]** - Changed native installs, from January 6, 2027, to stay on their version when a release channel moves back to a release before 2.1.353; `claude install <version>` still installs it
- **[UNCOVERED]** - Removed the long notice shown in the terminal the first time you switch to auto mode
- **[UNCOVERED]** - Self-hosted runner: Added support for Claude Tag configurations on self-hosted environments through `claude self-hosted-agent-proxy` (public beta, Linux)
- **[UNCOVERED]** - Self-hosted runner: Added `--hide-token-from-sandbox` (not on Windows), which gives commands in the Bash sandbox a stand-in for the session token
- **[UNCOVERED]** - Self-hosted runner: Fixed auto mode sessions moving to an older model behind a gateway that answers their safety check with a 403 (regression in 2.1.352)
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) git reads without workspace trust to fail on a split index, which `git update-index --no-split-index` undoes, and to refuse to search submodules
- **[UNCOVERED]** - [VSCode] Added `/plugin install <plugin>@<marketplace>` and `/plugin install <plugin> --marketplace <source>`, which open that plugin's install step
- **[UNCOVERED]** - [VSCode] Fixed an open window starting your MCP servers and running SessionStart hooks as often as once a minute after your login expired
- **[UNCOVERED]** - [VSCode] Fixed Claude on models before Opus 4.8 sometimes repeating an edit because of an editor error that the edit had already fixed (regression in 2.1.337)
- **[UNCOVERED]** - [VSCode] Fixed a rejected change in a proposed edit being written to the file when the rest was accepted right after, while the editor was busy
- **[UNCOVERED]** - [VSCode] Fixed a proposed diff appearing to undo the edit you had just accepted over a slow remote connection, and the permission prompt staying open after you accepted each change with its checkmark
- **[UNCOVERED]** - [VSCode] Fixed Claude trying again to delete a file that you had taken out of an `rm` command in the permission prompt
- **[UNCOVERED]** - [VSCode] Fixed Claude not knowing that a file it reads has unsaved changes when they could not be saved or Autosave is off
- **[UNCOVERED]** - [VSCode] Fixed Manual sessions reopening in another mode during planning or when they hold only slash commands, and quick Shift+Tab presses changing the mode that new sessions start in
- **[UNCOVERED]** - [VSCode] Fixed selected lines you had removed from the message box coming back after a reload, and a prompt Claude had already received coming back when a hook blocked another one
- **[UNCOVERED]** - [VSCode] Fixed dictation asking you to sign in after you signed in from another tab or a terminal, and the sign-in screen staying up after you sign in to the same account again from a terminal
- **[UNCOVERED]** - [VSCode] Fixed the new look ignoring `foreground` and `textPreformat.foreground` from your `workbench.colorCustomizations` (anthropics/claude-code#118110)
- **[UNCOVERED]** - [VSCode] Changed the sandbox's question about a blocked site to show under the command that was blocked, with short answers, in place of a card above the message box
- **[UNCOVERED]** - [VSCode] Changed Claude's tools for listing your open tabs and reading recent terminal commands to also work with telemetry off, and the first one also on Bedrock, Vertex and Foundry
- **[UNCOVERED]** - [VSCode] Changed the "Anthropic Console" sign-in to no longer create an API key on most setups. To create one, choose "Anthropic Console (API key)"
- **[UNCOVERED]** - [Claude Code on the web] Added `with-network-secrets` for cloud environment setup scripts: put it before a command to use the environment's network secrets, such as for your company's own registry
- **[UNCOVERED]** - [Claude Code on the web] Fixed an automatic check often telling Claude to commit and push while it waited for a subagent that was still working
- **[UNCOVERED]** - [Claude Code on the web] Improved scheduled task notifications: you can now also be told when a run starts but then fails (usage limits aside), usually once until a run works again
- **[UNCOVERED]** - [Claude Code on the web] Deprecated connections from cloud sessions to servers that support only DSA or the original Diffie-Hellman: they end on or after January 4, 2027; update such servers by then
- **[UNCOVERED]** - [Code Review] Added a "Pull request" choice to the cost CSV in Code Review admin settings: one row for each pull request reviewed in the dates you choose, with its review count and cost
- **[UNCOVERED]** - [Code Review] Changed Code Review to stop looking for errors your compiler or type checker would catch, so its comments focus on bugs that show up when the code runs

#### v2.1.352 — released 2026-12-17

- **[covered]** - Added `/code-review --stack` to review a branch and those it is stacked on in one run, with findings grouped by branch. With `--comment`, each finding goes to its own branch's pull request
  - Covered by: `cc-native/configuration/CC-tools-inventory.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`
- **[covered]** - Added fast mode (`/fast`) on Claude Models on Google Cloud (Anthropic managed), except in Claude Desktop, for Opus 5.5 and the newest Fable; it falls back to standard speed if refused
  - Covered by: `cc-native/configuration/CC-fast-mode-analysis.md`, `cc-native/configuration/CC-model-provider-configuration.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Added Rust to the `/claude-api` skill: in Rust projects, Claude now uses the Anthropic SDK for Rust instead of suggesting cURL
  - Covered by: `cc-native/agents-skills/CC-agent-teams-orchestration.md`, `cc-native/agents-skills/CC-skills-adoption-analysis.md`, `cc-native/configuration/CC-changelog-feature-scan.md`
- **[covered]** - Added a warning at startup when `CLAUDE_CONFIG_DIR` starts with `~`: it isn't expanded, so each project gets its own config folder
  - Covered by: `cc-native/agents-skills/CC-cross-session-messaging-analysis.md`, `cc-native/configuration/CC-env-vars-reference.md`
- **[covered]** - Added warnings to `/doctor` and `claude doctor` when macOS's file-watching service uses too much memory or your shell is slow to start even without its startup files
  - Covered by: `cc-native/configuration/CC-cli-reference.md`, `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`
- **[covered]** - Fixed the Default, `opus` and `sonnet` models failing every turn when an `ANTHROPIC_BASE_URL` gateway refuses the newest model; turns now move to the previous one
  - Covered by: `cc-native/configuration/CC-binary-architecture.md`, `cc-native/configuration/CC-cli-reference.md`, `cc-native/configuration/CC-env-vars-reference.md`
- **[covered]** - Fixed Remote Control messages going unanswered while the `/remote-control` dialog was open, and file links in Claude's replies not opening over Remote Control after Claude changed into a subfolder
  - Covered by: `cc-native/ci-remote/CC-remote-control-analysis.md`, `cc-native/configuration/CC-changelog-feature-scan.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Fixed built-in tool calls being refused when a `PreToolUse` hook in managed settings returned `updatedInput` with a field the tool doesn't have
  - Covered by: `cc-native/agents-skills/CC-output-verification-analysis.md`, `cc-native/configuration/CC-hooks-system-analysis.md`, `cc-native/sandboxing/CC-permissions-bypass-analysis.md`
- **[covered]** - Fixed server-managed `autoCompactWindow` being ignored in sessions that start without cached managed settings; running sessions now also follow changes to a managed window
  - Covered by: `cc-native/context-memory/CC-extended-context-analysis.md`
- **[covered]** - Fixed `/reload-plugins` not restarting a plugin's local MCP server that had failed to start, and mouse clicks not moving the cursor in a plugin's input field (anthropics/claude-code#116701)
  - Covered by: `cc-native/agents-skills/CC-skills-adoption-analysis.md`, `cc-native/configuration/CC-changelog-feature-scan.md`, `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`
- **[covered]** - Fixed `claude -p --input-format stream-json` failing with "This model does not support assistant message prefill" when a user message with empty `content` followed a reply
  - Covered by: `cc-native/sessions/CC-session-lifecycle-analysis.md`
- **[covered]** - Windows: Fixed programs such as `tail`, `grep` and dev servers running on after a Monitor or `npm run` was stopped
  - Covered by: `cc-native/sandboxing/CC-permissions-bypass-analysis.md`
- **[covered]** - Updated Claude apps gateway defaults: to stay on an older Opus or Sonnet, set `ANTHROPIC_DEFAULT_OPUS_MODEL` or `ANTHROPIC_DEFAULT_SONNET_MODEL`
  - Covered by: `cc-native/configuration/CC-model-provider-configuration.md`
- **[covered]** - Changed `/code-review` in `claude -p` and VS Code, on Opus 5.5 and Fable below max effort, to look for missed bugs and hide minor findings; `--include-nits` or `--include-pre-existing` shows them
  - Covered by: `cc-native/configuration/CC-cli-reference.md`
- **[covered]** - Changed `PostToolUse` hooks to see an empty success, with no output, for a command moved this way; `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` avoids this but turns off all background tasks
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/configuration/CC-hooks-system-analysis.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Changed Pro, Max and Ultra sessions with custom certificate or TLS settings: some model requests now use paths under `/v1/messages/`. Proxy rules should match the `/v1/messages` prefix
  - Covered by: `cc-native/ci-remote/CC-remote-control-analysis.md`
- **[covered]** - Changed soon (January 5, 2027 or later): all paid subscriptions behind a proxy or custom CA will send some requests to paths under `/v1/messages/`. Proxy rules should match the `/v1/messages` prefix
  - Covered by: `cc-native/ci-remote/CC-remote-control-analysis.md`
- **[covered]** - Changed auto-compact in Claude Desktop's Claude tab on third-party providers to a 500K window on Sonnet 5.5 and Haiku 5.5 (was 1M); admins can set `autoCompactWindow` to change it
  - Covered by: `cc-native/context-memory/CC-extended-context-analysis.md`
- **[covered]** - Self-hosted runner: Changed (breaking) `EnterWorktree`, with workspace trust, to refuse a submodule or a repository the session didn't start with; use `cd`, or add `--add-dir <path>` in your wrapper
  - Covered by: `cc-native/agents-skills/CC-agent-teams-orchestration.md`, `cc-native/configuration/CC-tools-inventory.md`, `cc-native/sandboxing/CC-sandbox-bwrap-host-quirks.md`
- **[UNCOVERED]** - Added support in settings files for deny and ask rules on one parameter of an MCP tool, such as `mcp__github__create_pull_request(repo:acme*)`
- **[UNCOVERED]** - Added `pluginRedirects` managed setting: organizations can move users from a plugin to a vetted copy in a marketplace they manage, keeping its enabled state and non-secret options
- **[UNCOVERED]** - Added tabs to `/diff` for your session's repositories, such as one added with `/add-dir`, and `/diff` support for sessions started in a folder that holds several repositories
- **[UNCOVERED]** - Added `sandbox.network.allowLocalPorts` to let sandboxed commands on macOS connect to specific localhost ports
- **[UNCOVERED]** - Added `OTEL_LOG_TOOL_NAMES` to log MCP, skill and plugin names, without tool inputs, in OpenTelemetry's tool, `skill_activated` and `plugin_loaded` events
- **[UNCOVERED]** - Fixed Claude in Chrome replacing a page you were filling in more often than before when you asked for another website after `/compact` (regression in 2.1.349)
- **[UNCOVERED]** - Fixed git commands asking every time below a home folder that is a git repository: the prompt now names a command that lets you trust that repository and end the questions (regression in 2.1.349)
- **[UNCOVERED]** - Fixed `builtin: not found` lines in Bash output when `CLAUDE_CODE_SHELL` is a wrapper script that starts a plain `sh` (regression in 2.1.348)
- **[UNCOVERED]** - Fixed Bash commands that set a shell variable, such as `X=1; ls`, briefly asking for permission (or being refused with `-p`) early in a session (regression in 2.1.333)
- **[UNCOVERED]** - Fixed npm updates replacing a working Claude Code with one that doesn't start when the download was cut off
- **[UNCOVERED]** - Fixed headless, SDK and cloud sessions losing their earlier conversation on resume, for example after an empty message or a background job's report
- **[UNCOVERED]** - Fixed a message being lost when you sent it after `/clear` while Claude was working
- **[UNCOVERED]** - Fixed Claude being told that a command or edit was rejected when you pressed Esc after it had started, which could make it do the work twice
- **[UNCOVERED]** - Fixed workflow agents starting over from the beginning after a usage limit reset, or when you resumed the workflow; they can now continue from where they stopped
- **[UNCOVERED]** - Fixed `claude -p` results holding only the last part of Claude's answer, or nothing when the reply ends in thinking (anthropics/claude-code#117290, anthropics/claude-code#117229)
- **[UNCOVERED]** - Fixed removing a worktree deleting the files of a disk or folder mounted inside it (Linux and WSL)
- **[UNCOVERED]** - Fixed `claude purge` deleting the sessions of another project with a similar path, such as `my_app` when purging `my-app`; any memory that the two share is still deleted
- **[UNCOVERED]** - Fixed moving a session to the background, with `←`, `/background` or the exit dialog, losing a conversation that was never saved to disk; the session now stays open and says why
- **[UNCOVERED]** - Fixed a background copy made with `claude --bg --resume <id>` losing its conversation when restarted before its first turn
- **[UNCOVERED]** - Fixed one very long message making every later message fail with "Prompt is too long" on Bedrock, Vertex, Foundry and gateways, and with telemetry off
- **[UNCOVERED]** - Fixed very long sessions' transcripts growing by gigabytes, and resuming slowly, because every compaction saved another list of all tool calls
- **[UNCOVERED]** - Fixed Claude Desktop sessions overwriting the signed-in account in `~/.claude.json`, which could switch a terminal or VS Code session on the same machine to another account or organization
- **[UNCOVERED]** - Fixed being signed out when another program starts Claude Code and stops it right after its first answer, while your login is being renewed
- **[UNCOVERED]** - Fixed skills synced from claude.ai failing with "Unknown skill" after another session renewed the login, and synced plugins disappearing on a computer signed in to two accounts or organizations
- **[UNCOVERED]** - Fixed claude.ai connectors still showing as needing authentication in new sessions after you signed in to them again on claude.ai
- **[UNCOVERED]** - Fixed an expired claude.ai login showing "This session belongs to another account" when a Console key or `ant auth login` profile is also saved
- **[UNCOVERED]** - Fixed an ended subscription being reported as "Your organization has disabled Claude subscription access", or by `/model` as a raw "OAuth authentication is currently not allowed" error
- **[UNCOVERED]** - Fixed some subscription logins showing as "Claude API", and messages blaming your organization for a spend limit or a usage credits setting that is your own
- **[UNCOVERED]** - Fixed Claude apps gateway sessions defaulting to Opus 4.7 and Sonnet 4.6 instead of the newest Opus and Sonnet that the gateway offers
- **[UNCOVERED]** - Fixed `claude --agent` failing on the Claude API, Bedrock, Vertex and Foundry when the agent's `model: opus` (or another family) isn't available; it now steps down to an older model
- **[UNCOVERED]** - Fixed tool calls failing with a missing parameter behind gateways that send a call's whole input at once instead of in pieces (anthropics/claude-code#117301)
- **[UNCOVERED]** - Fixed `CLAUDE_CODE_EXTRA_BODY` failing all prompts when it turns thinking off on a model that allows it, and WebFetch and prompt hooks on one that refuses its `thinking` (anthropics/claude-code#99832)
- **[UNCOVERED]** - Fixed background subagents in the desktop app, VS Code, `claude -p` and the SDK not resuming, after their command or Monitor finished, until the main conversation's first turn ended
- **[UNCOVERED]** - Fixed a subagent refusing to continue after Claude stopped it, because it was told you had rejected its command
- **[UNCOVERED]** - Fixed programs started by a stopped subagent staying alive, and a subagent's result getting lost after another agent messaged it, on Bedrock, Vertex and Foundry, or with telemetry off
- **[UNCOVERED]** - Fixed a stopped teammate still running its queued tool calls
- **[UNCOVERED]** - Fixed sessions still showing as needing input after you answered Claude's question while a background agent was running
- **[UNCOVERED]** - Fixed cloud sessions starting a turn by themselves right after you press Stop because a notification was waiting; it is now read after your next turn
- **[UNCOVERED]** - Fixed wake-ups that Claude schedules for itself often running as a `/loop` that nobody started
- **[UNCOVERED]** - Fixed `/goal` running past a turn limit such as "or stop after 20 turns", or stopping short of it
- **[UNCOVERED]** - Fixed plan mode asking you to approve a blank plan when Claude hadn't saved the plan to its file, and losing a picture pasted into the approval prompt when you approved the plan
- **[UNCOVERED]** - Fixed a plan approved with "clear context" starting without Claude being told its working directory, model, tools, agents and skills
- **[UNCOVERED]** - Fixed the first turn after `/goal`, a `!` command or an MCP prompt starting without plan mode's instructions
- **[UNCOVERED]** - Fixed `/compact` and auto-compaction erasing the messages on screen in the classic renderer; they now stay in scrollback, except in screen reader mode
- **[UNCOVERED]** - Fixed the spinner and elapsed time freezing in fullscreen on macOS and Linux after a file edit or after scrolling away and back
- **[UNCOVERED]** - Fixed the `/` menu closing when typing a command or skill name with accented, Japanese, Chinese, Korean or Cyrillic letters
- **[UNCOVERED]** - Fixed letters going missing after some emoji, and background sessions redrawing the whole pane at every small change, in tmux 3.7
- **[UNCOVERED]** - Fixed an unknown-command error repeating in a loop after `source ~/.zshrc` or `source ~/.bashrc` when mise is set up
- **[UNCOVERED]** - Fixed Grep on macOS repeating a finished search, and sometimes losing its matches, when a file in the folder is stored only online
- **[UNCOVERED]** - Fixed plugins enabled by server-managed settings loading without their MCP servers, skills or agents in VS Code and the desktop app when those settings weren't cached
- **[UNCOVERED]** - Fixed `/sandbox exclude` being refused when `--settings` turns the sandbox on (anthropics/claude-code#98592), and `claude doctor` printing nothing when a macOS sandbox blocks the Keychain
- **[UNCOVERED]** - Fixed Claude repeating a connector's action, such as sending an email, when a new message from you cut it off
- **[UNCOVERED]** - Fixed Claude still saving memories in a conversation resumed with auto-memory turned off by `CLAUDE_CODE_DISABLE_AUTO_MEMORY` or `--safe-mode`
- **[UNCOVERED]** - Fixed Claude not seeing why a command was flagged after you answer No to a dangerous `rm`, or to auto mode's prompt after repeated blocks, on Opus 5.5 and later models
- **[UNCOVERED]** - Fixed `claude setup-token` printing its token with a line break in narrow terminals, which made a copied token fail to sign in
- **[UNCOVERED]** - Windows: Fixed conversation history losing messages when antivirus, backup or sync software briefly locked the transcript file
- **[UNCOVERED]** - Windows: Fixed Glob and Grep finding nothing for a pattern such as `src/*.ts` when searching a folder below the working directory
- **[UNCOVERED]** - Windows: Fixed rows shifting one column further left on each line after opening a background session, until the window was resized
- **[UNCOVERED]** - Improved reliability on recent macOS versions, where pasting text into the terminal could make the system end a session
- **[UNCOVERED]** - Improved `/model` behind a Claude apps gateway: it now shows the Opus, Sonnet and Haiku versions that the gateway offers
- **[UNCOVERED]** - Improved `/mcp` to list a project's `.mcp.json` servers that are pending approval or were rejected, with what to do about each
- **[UNCOVERED]** - Improved auto mode on Bedrock, Vertex, Foundry and gateways: the safety check of a subagent's actions now reads your recent messages
- **[UNCOVERED]** - Improved Node's `fetch` and `https` in the macOS and Linux sandbox: when they can't reach an allowed host, Claude is told to retry with `NODE_USE_ENV_PROXY=1`, which sandbox auto-allow now accepts
- **[UNCOVERED]** - Windows: Improved Grep and Glob speed by reusing one search process, including on Bedrock, Vertex and Foundry; to opt out, set `USE_BUILTIN_RIPGREP=0` with `rg` on `PATH`
- **[UNCOVERED]** - Changed auto mode to block a recursive delete that its safety check flags even if an ask rule covers it, where you can allow a blocked command; the rule's prompt opens once you allow a retry
- **[UNCOVERED]** - Changed fullscreen scroll acceleration to be off by default in Terminal.app, Ghostty and Rex; set `wheelScrollAccelerationEnabled` to `true` to turn it back on
- **[UNCOVERED]** - Changed commands over a minute old to move to the background when a subagent has a message, on Bedrock, Vertex and Foundry, or with telemetry off (not in `claude -p` or on self-hosted runners)
- **[UNCOVERED]** - Changed subscriptions to events from MCP servers to no longer end after 30 minutes in Remote Control, VS Code and Claude Desktop sessions
- **[UNCOVERED]** - Changed the folder trust question in `claude remote-control` and `claude ultrareview` to a menu that starts on No
- **[UNCOVERED]** - Changed `claude plugin list --json` to show `${user_config.*}` placeholders for a plugin's `.mcpb` or `.dxt` server, as it does for other plugin servers
- **[UNCOVERED]** - Changed the Artifact tool to publish pages and files of up to 32 MiB, up from 23 MiB
- **[UNCOVERED]** - Removed the experimental `CLAUDE_CODE_ENABLE_XAA` sign-in for MCP servers (`claude mcp xaa`, `--xaa`, `oauth.xaa`, `xaaIdp`); these servers now use normal OAuth sign-in in `/mcp`
- **[UNCOVERED]** - Self-hosted runner: Added log warnings for a broken `managed-mcp.json`, invalid managed settings, `mcpServers` in `settings.json` (ignored there), and a host's MCP server that fails or needs a sign-in
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) log text, so update your alerts. `may be severed` and `NOT reaching the child` are gone; look for `WARNING` lines with `NOT delivered` or `never acked`
- **[UNCOVERED]** - [VSCode] Added a warning in the last 3 days before your sign-in expires, with a link to sign in again
- **[UNCOVERED]** - [VSCode] Fixed "string not found" after changing a proposed edit of text with direction marks, such as Hebrew or Arabic (regression in 2.1.349)
- **[UNCOVERED]** - [VSCode] Fixed a session leaving Manual mode when reloaded or reopened after another mode was picked in a different session
- **[UNCOVERED]** - [VSCode] Fixed code typed into a leftover tab of a proposed edit, such as one opened from Search, being lost when you saved it; that tab is now read-only
- **[UNCOVERED]** - [VSCode] Fixed a proposed edit being rejected and your own changes to it lost when you clicked Claude Code's terminal tab, then closed the diff tab and chose Save
- **[UNCOVERED]** - [VSCode] Fixed some prompts being lost when the window reloaded while Claude Code was starting, and the "stopped responding" notice hiding unsent text
- **[UNCOVERED]** - [VSCode] Fixed a chat that stopped at the usage limit starting a turn by itself after the window reloaded
- **[UNCOVERED]** - [VSCode] Fixed chats failing to start with "toUpperCase is not a function" when certain other extensions are installed (anthropics/claude-code#116393)
- **[UNCOVERED]** - [VSCode] Fixed a false "Diffs didn't load" warning, and a false plugin warning on tool calls, after a remote window was minimized
- **[UNCOVERED]** - [Claude Code on the web] Added a warning when the GitHub repository you pick for a cloud session is one your GitHub account may not be able to access or push to
- **[UNCOVERED]** - [Claude Code on the web] Added a "Skip for now" button to the GitHub step of cloud session setup for some Team and Enterprise members, who before couldn't continue without connecting GitHub
- **[UNCOVERED]** - [Claude Code on the web] Fixed editing a message, Rewind and side chats often failing in cloud sessions that had stopped while idle; they now usually start the session again
- **[UNCOVERED]** - [Claude Code on the web] Fixed some cloud sessions starting with repositories missing when the first clone was interrupted; the session now usually clones them again
- **[UNCOVERED]** - [Claude Code on the web] Fixed an MCP server's form, which asks for your input, disappearing when you reload a cloud session's page, or not showing if you open the session while it waits
- **[UNCOVERED]** - [Claude Code on the web] Fixed some cloud sessions looking idle in the sidebar while Claude waited for a build or test run it had started in the background
- **[UNCOVERED]** - [Claude Code on the web] Changed scheduled tasks whose model your organization turned off: a Sonnet task, for example, now usually runs on the newest allowed Sonnet instead of switching to Opus
- **[UNCOVERED]** - [Claude Tag] Added effort control in Slack: mention Claude with `!effort` and a level, such as `!effort xhigh`, to set how hard it works in that thread
- **[UNCOVERED]** - [Claude Tag] Added path patterns to allowed domains in access bundles, so admins can allow only some paths on a domain
- **[UNCOVERED]** - [Code Review] Fixed some new pull requests never getting a review when Claude didn't receive the notice that they opened; a label, reviewer or edit soon after can now start one

#### v2.1.351 — released 2026-12-16

- **[UNCOVERED]** - Bug fixes and reliability improvements

#### v2.1.350 — released 2026-12-16

- **[UNCOVERED]** - Bug fixes and reliability improvements

#### v2.1.349 — released 2026-12-16

- **[covered]** - Added `CLAUDE_CODE_WEB_SEARCH_MODEL` to choose the model that runs web searches and summarizes the results
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`
- **[covered]** - Fixed auto mode and plan mode asking about ordinary shell commands when `permissions.blockReadsOutsideWorkingDirectories` is on. Auto mode's classifier now decides; `Read` still refuses outside files
  - Covered by: `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - Fixed lines missing on screen outside fullscreen when a reply was retried after an API error, or arrived while `Ctrl+O` or a tall panel such as `/status` was open
  - Covered by: `cc-native/configuration/CC-advisor-tool-analysis.md`, `cc-native/sandboxing/CC-permissions-bypass-analysis.md`
- **[covered]** - Fixed skills and agents not loading from trusted folders listed in `permissions.additionalDirectories` in `.claude/settings.local.json`
  - Covered by: `cc-native/sandboxing/CC-sandboxing-analysis.md`, `cc-native/sessions/CC-print-mode-gotchas.md`
- **[covered]** - Fixed `--fork-session` copies working on the original session's `/goal` while the original is still open; the goal now stays with the original, and you can set one in the copy
  - Covered by: `cc-native/configuration/CC-changelog-feature-scan.md`, `cc-native/configuration/CC-cli-reference.md`, `cc-native/sessions/CC-session-lifecycle-analysis.md`
- **[covered]** - Fixed `claude plugin validate` not warning about marketplace entries whose `hooks` is a file path or array, which never load
  - Covered by: `cc-native/agents-skills/CC-skills-adoption-analysis.md`, `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`, `cc-native/sandboxing/CC-sandbox-bwrap-host-quirks.md`
- **[covered]** - Fixed sandboxed Monitor tool commands always asking for permission when `sandbox.autoAllowBashIfSandboxed` is on. They now follow Bash's permission rules, and can still ask in a few cases
  - Covered by: `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - Fixed `/web-setup` uploading an expiring GitHub CLI token that cloud sessions can't renew. It now opens the web page for connecting GitHub instead
  - Covered by: `cc-native/ci-remote/CC-cloud-sessions-analysis.md`, `cc-native/ci-remote/CC-web-auth-setup-analysis.md`, `cc-native/ci-remote/CC-web-scheduled-tasks-analysis.md`
- **[covered]** - Fixed OpenTelemetry `api_request` events missing for stopped and retried replies, billed auto mode checks, background requests and startup checks; `request_status` marks a reply that ended early
  - Covered by: `cc-native/configuration/CC-monitoring-telemetry-analysis.md`
- **[covered]** - Fixed `cost_usd` on an OpenTelemetry `api_request` event including earlier tries; each try now has its own event, so add up every event for a total
  - Covered by: `cc-native/configuration/CC-monitoring-telemetry-analysis.md`, `cc-native/sessions/CC-session-cost-analysis.md`
- **[covered]** - Fixed OpenTelemetry metrics leaving out background requests and replies cut off at a Claude apps gateway, and `llm_request` spans leaving out the tokens of retried, failed and stopped replies
  - Covered by: `cc-native/configuration/CC-monitoring-telemetry-analysis.md`
- **[covered]** - Fixed some Claude Desktop sessions sending telemetry without the `OTEL_RESOURCE_ATTRIBUTES` from managed settings
  - Covered by: `cc-native/agents-skills/CC-agent-teams-orchestration.md`, `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/configuration/CC-monitoring-telemetry-analysis.md`
- **[covered]** - Changed the default limit on subagents running at once in a session from 20 to 64, or 32 with 4 GB of memory or less; set `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` to choose another
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`
- **[covered]** - Changed commands with a long `sleep` to run instead of being blocked, now on every provider; they move to the background at their timeout, or when you send a message
  - Covered by: `cc-native/configuration/CC-hooks-system-analysis.md`
- **[covered]** - Changed `PostToolUse` hooks to get little or no output from a command with `sleep` that moves to the background; `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` avoids this but turns off all background tasks
  - Covered by: `cc-native/configuration/CC-hooks-system-analysis.md`
- **[covered]** - Changed interactive sessions to stop loading uninstalled plugins from a project's `enabledPlugins` when its `extraKnownMarketplaces` are set up. Install them, or run `/reload-plugins`
  - Covered by: `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`
- **[covered]** - Changed startup to stop downloading a plugin from your own `enabledPlugins` when only the project declares its marketplace or the project sets custom environment variables; run `claude plugin install`
  - Covered by: `cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md`, `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`
- **[covered]** - Changed sandboxed sessions to ask before a Bash command that sets a variable runs outside the sandbox, or refuse it in `claude -p`, if your shell reads a startup file like `.zshenv` for every command
  - Covered by: `cc-native/sandboxing/CC-permissions-bypass-analysis.md`
- **[covered]** - Changed `/design-sync` to publish only to Design System artifacts, now that standalone Claude Design has closed
  - Covered by: `cc-native/configuration/CC-cli-reference.md`
- **[covered]** - Changed Claude's `git status`, `diff` and `log` to ask first, except in auto mode, where you trust only a folder inside the repository; trust its top folder, or use `--add-dir ~` if it's your home
  - Covered by: `cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md`
- **[covered]** - Windows: Changed auto mode to assume you have uncommitted work when `git` comes from Cygwin or MSYS2. To let it check, put Git for Windows first on `PATH`
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`, `cc-native/sessions/CC-error-messages-reference.md`
- **[covered]** - Removed `/design-login`, `/design consent` and `/design revoke`, now that standalone Claude Design has closed
  - Covered by: `cc-native/configuration/CC-cli-reference.md`
- **[covered]** - Self-hosted runner: Changed (breaking) sessions without workspace trust to ignore a repository's agent named like a built-in one, such as `Explore`, along with its tool and turn limits; rename it
  - Covered by: `cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`, `cc-native/agents-skills/CC-skills-adoption-analysis.md`, `cc-native/sessions/CC-subagent-session-artifacts.md`
- **[UNCOVERED]** - Added subscribing to events from MCP servers (opt-in beta on Pro, Max and Ultra). See https://code.claude.com/docs/en/mcp, and share feedback at https://github.com/anthropics/claude-code/issues
- **[UNCOVERED]** - Added Claude Platform, a built-in plugin that searches the Claude API docs as you build, on Pro, Max and Ultra in interactive terminal sessions; turn it off in `/plugin`
- **[UNCOVERED]** - Added a sign-in prompt when an MCP server or a claude.ai connector asks for authentication during a tool call
- **[UNCOVERED]** - Fixed Bash commands over 10,000 characters being blocked or asked about because a quoted heredoc, such as a commit message, mentions a command in your `deny` or `ask` rules (regression in 2.1.347)
- **[UNCOVERED]** - Fixed messages failing on Amazon Bedrock and Google Cloud's Agent Platform when no Opus model was available and `deniedModels` blocked Sonnet (regression in 2.1.348)
- **[UNCOVERED]** - Fixed `$PWD` in double-quoted shell aliases expanding to `/` with the sandbox on (macOS and Linux). It's now an empty folder; for the current folder, use single quotes (regression in 2.1.348)
- **[UNCOVERED]** - Fixed a resumed session sometimes running a command or edit again after Claude Code was killed or crashed in the middle of a reply: Claude is now told that it may have run already
- **[UNCOVERED]** - Fixed Claude Code turning written unicode escapes such as `\u00e9` into characters in files, edits and commands
- **[UNCOVERED]** - Fixed Claude replacing a long conversation with a summary on your return after you had turned idle compaction off (anthropics/claude-code#108089)
- **[UNCOVERED]** - Fixed Claude overwriting an edit that you had saved in a small file when you @-mentioned other lines of that file, in a resumed session or after a formatter hook ran
- **[UNCOVERED]** - Fixed sessions forked in VS Code or with the Agent SDK's `forkSession()` losing earlier messages after a very long message
- **[UNCOVERED]** - Fixed text typed while the rewind menu is open getting lost or moving the menu's selection: it now closes the menu and goes into the prompt
- **[UNCOVERED]** - Fixed several lines pasted into an answer to Claude's question showing as one line with `�` between them
- **[UNCOVERED]** - Fixed the IDE's open file or selected lines disappearing from the prompt when MCP servers reloaded in the background
- **[UNCOVERED]** - Fixed Claude sometimes applying a queued request to a file that you opened in the IDE after sending the request
- **[UNCOVERED]** - Fixed Claude sometimes ignoring a request typed right after a pasted email that ends in a quoted line, in the desktop app and VS Code (regression in 2.1.347)
- **[UNCOVERED]** - Fixed Ctrl+C at an idle prompt stopping background agents for good: Claude can now resume them when you ask, also after `claude --resume`
- **[UNCOVERED]** - Fixed subagents losing a very large starting prompt to auto-compaction, and a `/login` to another account resetting a 400K auto-compact window to 1M
- **[UNCOVERED]** - Fixed subagents being unable to stop the background agents they started
- **[UNCOVERED]** - Fixed subagents mixing up facts between web pages that they fetched at the same time
- **[UNCOVERED]** - Fixed cloud session restarts leaving background agents stopped if you had written to Claude since they started, and making nested agents and forked skills start over
- **[UNCOVERED]** - Fixed a skill with `context: fork` sometimes returning "Skill execution completed" or "Command completed" instead of its last text in `-p`, SDK, VS Code, desktop app and cloud sessions
- **[UNCOVERED]** - Fixed an MCP server losing all its tools when one tool is malformed, on Bedrock, Vertex and Foundry, with API keys, and with servers on the newest MCP protocol
- **[UNCOVERED]** - Fixed MCP sign-in not asking for the scope that the server names, which could give a token that the server then refused
- **[UNCOVERED]** - Fixed a plugin's `.mcpb` or `.dxt` MCP server failing to start when its manifest leaves out `args`
- **[UNCOVERED]** - Fixed `claude plugin test` losing the end of a long report, which could hide the totals or show passing tests as failed (anthropics/claude-code#103055, anthropics/claude-code#109252)
- **[UNCOVERED]** - Fixed `-p` and SDK sessions losing a tool call when a `PreToolUse` hook deferred several in one response; the first stays deferred, and Claude is told to retry the others
- **[UNCOVERED]** - Fixed `claude -p --resume` running a tool call that a hook had deferred but giving Claude an error instead of its result, when the same reply had made other tool calls
- **[UNCOVERED]** - Fixed a scheduled task's cloud run being shown as failed after you cancelled it
- **[UNCOVERED]** - Fixed Team and Enterprise members with a payment past due, an ended plan or no Claude Code seat being told that their organization had disabled Claude Code
- **[UNCOVERED]** - Fixed `/code-review` saying nothing about a mistyped flag such as `--fixx`; it now names the flag and lists the valid ones
- **[UNCOVERED]** - Fixed background sessions and agent view suggesting a restart that doesn't apply an update; they now name the `claude respawn` command that does
- **[UNCOVERED]** - macOS: Fixed a repeated permission dialog about `rm` on managed Macs that block programs in the home folder (regression in 2.1.347)
- **[UNCOVERED]** - macOS: Fixed a MacBook with its lid closed sending the same long request again at each short wake, which used up usage overnight and then failed the turn
- **[UNCOVERED]** - Linux: Fixed dev servers and other programs stopping with "No space left on device" because Claude Code had used up the system's file watches
- **[UNCOVERED]** - Linux: Fixed `pgrep -f X` loops never ending, and `kill $(pgrep -f X)` ending Claude Code, in `claude -p "Run X"`, on systems whose `pgrep` has `--ignore-ancestors`
- **[UNCOVERED]** - Remote Control: Fixed slash commands sent from the web or mobile app while Claude is working being read as plain text instead of running when the turn ends
- **[UNCOVERED]** - Improved auto mode, when connected to Anthropic directly, to also ask you about a command it blocked in a subagent, once the subagent has finished
- **[UNCOVERED]** - Improved cloud, `-p` and Agent SDK sessions: when a background command reaches its two-hour limit, Claude can now keep waiting for a long job, or resume it
- **[UNCOVERED]** - Improved background commands that are stopped because memory runs low: Claude can now restart one to keep waiting for something or to resume a job
- **[UNCOVERED]** - Windows: Improved how fast Claude Code starts after the computer restarts (x64)
- **[UNCOVERED]** - Changed the sandbox's network prompt: a command to a site you haven't allowed now fails at once; a card asks after the turn. `Ctrl+X O` allows it this session, `Ctrl+X Y` always, and Claude retries
- **[UNCOVERED]** - Changed sandboxed sessions on macOS and Linux to run shell startup files in an empty folder: project-only aliases and functions don't load, nor variables in Claude Desktop (set `env` in settings)
- **[UNCOVERED]** - Changed sandbox paths that end in a space on macOS, Linux and WSL: `allowRead` and `allowWrite` open only that exact name, so remove stray spaces from them
- **[UNCOVERED]** - Changed prompt suggestions in cloud sessions, the desktop app and VS Code to appear less often after 8 turns in a row started by background tasks, saving usage until you're back
- **[UNCOVERED]** - Self-hosted runner: Changed `--release-idle-session-min` to also release a session that waits at a nested subagent's permission prompt; save uncommitted changes in a `post-session` hook
- **[UNCOVERED]** - [VSCode] Added a `full` option to the `claudeCode.transcriptWidth` setting, which lets the chat fill the panel in the new look
- **[UNCOVERED]** - [VSCode] Added a one-time notice when `~/.claude/CLAUDE.md` no longer loads because `CLAUDE_CONFIG_DIR` is set
- **[UNCOVERED]** - [VSCode] Fixed text pasted after a click in the chat being lost behind a permission prompt, where pressing Enter then approved the request
- **[UNCOVERED]** - [VSCode] Fixed a side bar chat without Remote Control coming back blank, and its task stopping, when the window reloaded or extensions restarted over 10 minutes into a task that Claude was working on
- **[UNCOVERED]** - [VSCode] Fixed a session not being reopened, and losing its draft, after its tab or side bar was hidden while it loaded
- **[UNCOVERED]** - [VSCode] Fixed a subagent's work being lost when you answer No to its permission request
- **[UNCOVERED]** - [VSCode] Fixed the sign-in page coming back at every message after an Anthropic Console sign-in with several chats open in the side bar
- **[UNCOVERED]** - [VSCode] Fixed the sign-in screen sometimes opening no browser after your sign-in was revoked, when your company requires a specific organization
- **[UNCOVERED]** - [VSCode] Fixed claude.ai connectors missing from the session you sign in from
- **[UNCOVERED]** - [VSCode] Fixed the MCP servers dialog giving no reason when a server didn't load because of a mistake in its config, such as a missing `type` or invalid JSON in `.mcp.json`
- **[UNCOVERED]** - [VSCode] Fixed the first skill or command added to a project or home folder missing from the slash menu of new side bar sessions
- **[UNCOVERED]** - [VSCode] Fixed the @-mention list hiding nested folders such as `src/lib` when only the top-level `lib` is excluded, and ignoring a folder's own `files.exclude` in multi-root workspaces
- **[UNCOVERED]** - [VSCode] Fixed extra tabs and duplicate copies when you click a cloud session again while it loads or after it failed to open
- **[UNCOVERED]** - [VSCode] Fixed the Plugins dialog offering no Install button for a plugin that is installed only for another project
- **[UNCOVERED]** - [VSCode] Improved Autosave to also save a file before Claude reads it with simple shell commands such as `cat` or `head`, and before some `sed` edits
- **[UNCOVERED]** - [VSCode] Changed Claude in Chrome, when it's enabled by default, to follow the session's permission mode: auto and bypass mode no longer ask before browser actions
- **[UNCOVERED]** - [VSCode] Changed the plan tab to follow the `claudeCode.transcriptWidth` setting in the new look, so plans can be wider than before
- **[UNCOVERED]** - [Claude Code on the web] Fixed Claude missing the end of a failed command's output when the command printed more than 30 KB

#### v2.1.348 — released 2026-12-15

- **[covered]** - Added `attachments` to the input of `UserPromptSubmit` hooks: the images and documents sent with the prompt, with a file path for each image
  - Covered by: `cc-native/configuration/CC-hooks-system-analysis.md`
- **[covered]** - Added `CLAUDE_CODE_RESTORE_CONFIG_FROM_BACKUP`: with it set, `claude -p` restores a damaged `~/.claude.json` from its newest good backup instead of exiting
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`
- **[covered]** - Fixed Claude Code signing you out of the GitHub CLI (`gh` 2.103+) by stopping a `gh` call while it renewed your token; with `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` on Linux, also update to `gh` 2.104+
  - Covered by: `cc-native/configuration/CC-bash-mode-analysis.md`, `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - Fixed a half-written prompt being lost when you pressed `↑` and then opened a dialog or `Ctrl+O`, and `↑` bringing back a stopped prompt without its image
  - Covered by: `cc-native/configuration/CC-advisor-tool-analysis.md`, `cc-native/sandboxing/CC-permissions-bypass-analysis.md`
- **[covered]** - Fixed `git-subdir` plugins in private repositories failing to install on macOS when Apple's git keeps the HTTPS login in the keychain
  - Covered by: `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`
- **[covered]** - Fixed custom agents, commands, and output styles in `~/.claude` disappearing from a running session when reloading them took longer than 3 seconds
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/sandboxing/CC-sandbox-codespaces-friction.md`, `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - Fixed "No transcript found for agent ID" when Claude messages an earlier subagent after `/branch` or after copying a session to another account
  - Covered by: `cc-native/configuration/CC-changelog-feature-scan.md`, `cc-native/configuration/CC-cli-reference.md`
- **[covered]** - Fixed subagents not getting the new folder's `CLAUDE.md` after a `/cd`, and `InstructionsLoaded` hooks not firing for that folder's `CLAUDE.md`, `AGENTS.md` and rules
  - Covered by: `cc-native/context-memory/CC-memory-system-analysis.md`
- **[covered]** - Fixed dated model IDs such as `claude-haiku-4-5-20251001` failing on Microsoft Foundry when the deployment has its default name
  - Covered by: `cc-native/configuration/CC-binary-architecture.md`
- **[covered]** - Fixed `CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY` not limiting how many of a reply's tool calls run at once
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`
- **[covered]** - Fixed Claude in Chrome setup waiting forever, and `/chrome` showing the installed extension as not detected, on macOS 27
  - Covered by: `cc-native/configuration/CC-tools-inventory.md`, `cc-native/plugins-ecosystem/CC-chrome-extension-analysis.md`
- **[covered]** - Fixed the timers on shell and agent pages in `/tasks` redrawing every second in screen reader mode
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/plugins-ecosystem/CC-channels-analysis.md`, `cc-native/plugins-ecosystem/CC-cowork-skills-api-workflows.md`
- **[covered]** - Improved `claude -p` and `dontAsk` mode: when a permission rule allows a program but not through `xargs`, Claude now runs the program directly instead of giving up
  - Covered by: `cc-native/sandboxing/CC-permissions-bypass-analysis.md`
- **[covered]** - Changed `/code-review` in the terminal and cloud, on Opus 5.5 and Fable below max effort, to look for missed bugs and hide minor findings; `--include-nits` or `--include-pre-existing` shows them
  - Covered by: `cc-native/configuration/CC-cli-reference.md`
- **[covered]** - Changed auto memory so that `MEMORY.md` is no longer presented to Claude as instructions it must follow exactly; put strict rules in `CLAUDE.md`
  - Covered by: `cc-native/configuration/CC-cli-reference.md`, `cc-native/context-memory/CC-memory-system-analysis.md`
- **[covered]** - Changed signing out in a container that mounts `.credentials.json` to also sign out the host and erase its saved plugin secrets
  - Covered by: `cc-native/configuration/CC-binary-architecture.md`
- **[covered]** - Self-hosted runner: Added orchestrator metrics that show when every `spawn-runner` hook slot is busy, and failures that could not be reported to Anthropic
  - Covered by: `cc-native/ci-remote/CC-cloud-sessions-analysis.md`
- **[covered]** - [VSCode] Changed signing out to also turn off Remote Control in open chats; `/remote-control` turns it back on after you sign in
  - Covered by: `cc-native/ci-remote/CC-remote-control-analysis.md`, `cc-native/configuration/CC-changelog-feature-scan.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - [Claude Code on the web] Added `/memory` to some cloud sessions, where it shows the `CLAUDE.md` files that the session loaded
  - Covered by: `cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`, `cc-native/agents-skills/CC-output-verification-analysis.md`, `cc-native/context-memory/CC-memory-system-analysis.md`
- **[UNCOVERED]** - Added keys to select text and open links in fullscreen mode: `Shift+Left` at an empty prompt shows a cursor to select from, and `Ctrl+]` opens the link under it
- **[UNCOVERED]** - Added a warning on stderr when `claude -p` continues although a managed hook couldn't run, timed out or returned invalid JSON (on Windows, only with text output in a terminal)
- **[UNCOVERED]** - Added a note field to permission prompts in screen reader mode. Select an option, then press Tab
- **[UNCOVERED]** - Windows: Added a check that refuses an `rm` of your home folder typed directly in a Git Bash command, though not one in a script, `bash -c` or PowerShell
- **[UNCOVERED]** - Fixed some HTTP MCP servers losing their tools after a short network loss (regression in 2.1.347)
- **[UNCOVERED]** - Fixed every message failing on newer models behind a gateway or cloud proxy that refuses a new beta header with a 403 naming it (regression in 2.1.347)
- **[UNCOVERED]** - Fixed Claude restarting a background command, agent, monitor or MCP call that you had stopped, after the app restarts or you reopen the session
- **[UNCOVERED]** - Fixed the usage limit message repeating each time a background command, scheduled task, teammate or other notice woke Claude at the limit
- **[UNCOVERED]** - Fixed messages typed during `/compact` or a `!` command being sent as separate turns, one per message
- **[UNCOVERED]** - Fixed Claude removing passwords and codes from auto memory after you had asked it to remember them, in conversations started on 2.1.341 through 2.1.346
- **[UNCOVERED]** - Fixed auto mode blocking steps of a plan that you had just approved in the terminal, VS Code or Claude Desktop's Code tab
- **[UNCOVERED]** - Fixed auto mode refusing Claude's first edit to common project files, such as `package.json`, just because your `PreToolUse` or `PermissionRequest` hooks mention them (regression in 2.1.346)
- **[UNCOVERED]** - Fixed auto mode refusing some Bash commands that delete nothing as dangerous removals
- **[UNCOVERED]** - Fixed Claude waiting indefinitely when told to continue only after a background subagent completes
- **[UNCOVERED]** - Fixed auto mode behind a gateway sending a message up to 13 times when the gateway refuses it with an unexplained 400 or 422 later in a session (regression in 2.1.347)
- **[UNCOVERED]** - Fixed a slow commit or push being moved to the background when a subagent reported back, where a failing commit hook could erase Claude's next edits
- **[UNCOVERED]** - Fixed resumed sessions outside auto mode failing with a 400 at every message when a non-Claude model behind a gateway requires its earlier thinking (regression in 2.1.347)
- **[UNCOVERED]** - Fixed a session resumed right after a compaction overwriting its earlier file backups, so that rewinding code restored the wrong text
- **[UNCOVERED]** - Fixed rewinds in cloud and `claude remote-control` sessions: one to before a `/compact` came undone when the session restarted, and some were reported as done though the server hadn't saved them
- **[UNCOVERED]** - Fixed Claude being able to overwrite a notebook that it hadn't seen, or any file on older models, after you stopped it while it was reading that file
- **[UNCOVERED]** - Fixed a session rename or automatic title sometimes reverting to the old name, and background sessions being renamed after their first turn
- **[UNCOVERED]** - Fixed mouse movement interrupting Claude or typing text like `35;61;29M` into the prompt in fullscreen mode on a slow connection or busy container
- **[UNCOVERED]** - Fixed tall tables losing or repeating text in scrollback outside fullscreen when their column widths changed while streaming
- **[UNCOVERED]** - Fixed undo (`Ctrl+_`) removing typed text along with a paste, completion or history pick, and doing nothing after a dialog; it can now also restore a draft replaced by a recalled prompt that you sent
- **[UNCOVERED]** - Fixed a stashed `!` or `/` command returning to the prompt by itself and running with the next line typed; it now waits for `Ctrl+S`
- **[UNCOVERED]** - Fixed a stray space being added to the prompt when a new line follows a pasted image (anthropics/claude-code#91929)
- **[UNCOVERED]** - Fixed plugin marketplace updates deleting your own unpushed changes in the marketplace's folder; they now go to `~/.claude/plugins/.trash` for a while
- **[UNCOVERED]** - Fixed automatic plugin updates replacing a working plugin with one whose npm packages couldn't be installed
- **[UNCOVERED]** - Fixed some workflows failing immediately with the error "parallel() expects an array of functions, not promises"
- **[UNCOVERED]** - Fixed Bash commands sometimes running in the wrong folder when a shell startup file, such as `.bash_profile`, changes directory
- **[UNCOVERED]** - Fixed a symlinked `.git/hooks` or settings file sometimes being deleted after a sandboxed command on macOS and Linux; it is now renamed, and Claude tells you
- **[UNCOVERED]** - Fixed stopping a status line, hook, or shell command on macOS and Linux sometimes terminating an unrelated process that had been given the same process ID
- **[UNCOVERED]** - Fixed connectors sometimes having no tools when their server refused a setup message
- **[UNCOVERED]** - Fixed a claude.ai connector being hidden in interactive sessions by a plugin's MCP server at the same address that you hadn't signed in to
- **[UNCOVERED]** - Fixed forms from MCP servers: some were cancelled after a sign-in or reconnect, the first stayed open after the server cancelled it, and HTTP tool calls timed out after 60 seconds while one was open
- **[UNCOVERED]** - Fixed the `anthropic-user-profile-id` custom header having no effect on Amazon Bedrock, also through `claude gateway`: the ID now goes in the request body, for models that accept it
- **[UNCOVERED]** - Fixed OpenTelemetry export over gRPC with TLS to a collector set by IP address
- **[UNCOVERED]** - Fixed the Read tool showing garbled text for many UTF-16 files that have no byte-order mark
- **[UNCOVERED]** - Fixed `/code-review <number>` reviewing the checked-out branch instead of that pull request in cloud sessions with a newer GitHub CLI
- **[UNCOVERED]** - Fixed `/permissions` and `/config` saying that a change was made when the settings file couldn't be written
- **[UNCOVERED]** - Fixed `claude purge` silently leaving the transcripts of git worktrees outside the project folder; it now warns about them
- **[UNCOVERED]** - Fixed an unknown command starting shells until memory ran out on Fedora without `gettext` installed (anthropics/claude-code#115140)
- **[UNCOVERED]** - Fixed links in Claude's replies not showing their address in screen reader mode
- **[UNCOVERED]** - Fixed the folder trust prompt not showing the security guide's address in screen reader mode and in Terminal.app
- **[UNCOVERED]** - Fixed Ctrl+Backspace, Option+Delete and Ctrl+W not deleting a word in menu text fields in screen reader mode
- **[UNCOVERED]** - Fixed screen magnifiers not following the selected row in `/diff` and other plugin panes. The cursor now moves to that row when `CLAUDE_CODE_ACCESSIBILITY=1` is set
- **[UNCOVERED]** - Linux: Fixed `pkill -f` ending the Bash command that ran it, and `pgrep -f` finding that command's own shell
- **[UNCOVERED]** - Linux: Fixed `~/.claude.json` not being saved, and first-run setup repeating, when the file is writable but its folder is read-only, as in a sandbox
- **[UNCOVERED]** - Remote Control: Fixed `claude remote-control` reopening an archived session at each start, and still refusing to run after an administrator had allowed it
- **[UNCOVERED]** - Remote Control: Fixed deleting a background session sometimes signing you out when your login had expired (regression in 2.1.347)
- **[UNCOVERED]** - Windows: Fixed most cases of editors and scripts failing to save large files, or to move or rewrite files in a slow Git repository, while Claude runs shell commands
- **[UNCOVERED]** - Improved the contrast of gray text, and of colored words in the light themes
- **[UNCOVERED]** - Improved the prompt after auto mode blocks a command: commands with pipes or `&&` can now be allowed for the session, not just once
- **[UNCOVERED]** - Improved startup time of sessions with many plugin skills, most of all on slow disks
- **[UNCOVERED]** - Improved Remote Control and cloud sessions on desktop and web: they now show how far the branch is behind its base, and when its pull request has new commits to pull
- **[UNCOVERED]** - Windows: Improved Bash command speed on some slow PCs where Git Bash takes over 10 seconds to start; `ssh` there now needs an SSH agent for keys with a passphrase
- **[UNCOVERED]** - Changed VS Code and `claude -p` to stop before a Claude plan's chat continues on a Console API key. To go on, use `/fork` in VS Code, or `--fork-session` or `--allow-account-switch` with `claude -p`
- **[UNCOVERED]** - Changed OpenTelemetry cost, token and API request data, when you're signed in to Claude, to name third-party plugins and their skills; to keep those names out, set `OTEL_LOG_TOOL_DETAILS=0`
- **[UNCOVERED]** - Changed `claude -p` and piped runs: `!` shell lines in skills and commands that use piped arguments, beyond one plain word, are left for Claude to run; pass arguments you trust in the prompt instead
- **[UNCOVERED]** - Changed diff views in sandboxed, cloud and Remote Control sessions to show no content for files that the repository's own git filters change, such as notebooks under `nbstripout`
- **[UNCOVERED]** - Changed the Artifact tool to publish pages and files of up to 23 MiB, up from 16 MiB for pages and text files and 15 MiB for others
- **[UNCOVERED]** - Mods: Changed `ui.offer` to also fire before a prompt suggestion is generated, so that a mod can decline it; match `place: "toast"` to hear only toasts
- **[UNCOVERED]** - Self-hosted runner: Fixed failed repository downloads staying on the disk and filling it
- **[UNCOVERED]** - Self-hosted runner: Fixed `git fetch` being cut off after two minutes while Gerrit or an older git server prepares a large repository; it now waits up to ten minutes
- **[UNCOVERED]** - Self-hosted runner: Fixed auto mode turns failing with an authentication error behind a gateway that answers its safety check with a 403
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) `--nested-model-access` to work as in 2.1.346: no nested model access under server-managed settings or Anthropic-managed git
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) git reads without workspace trust to skip most of a clone's filters, not plain Git LFS: diffs can fail or show false edits. Partial clones may need a full fetch
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) those reads to fail on a symlinked `.git/index` or `.git/objects` entry, and to ask first for `git ls-remote`, after a prefix like `timeout` and on Windows
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) what those git reads need from your own `git` wrapper: it must allow `--exec-path`, `rev-parse` and `config`, and pass on `PATH` and `GIT_*` variables
- **[UNCOVERED]** - [VSCode] Added files that Claude changes with Bash commands in auto or bypass permissions mode to Review Session Changes (Git repositories only)
- **[UNCOVERED]** - [VSCode] Fixed permission prompts being answered by accident: by a number typed in the message box, by Enter after you click in the chat and type, or by Enter in Find (anthropics/claude-code#116867)
- **[UNCOVERED]** - [VSCode] Fixed sessions ignoring the Python environment selected from the status bar
- **[UNCOVERED]** - [VSCode] Fixed Claude's edit being lost when you typed in the same file on a mapped or `subst` drive on Windows, and rewinding a later message deleting unsaved text that you typed while Claude edited
- **[UNCOVERED]** - [VSCode] Fixed proposed edits: closing the diff with Save after clicking the chat lost your changes, and your keys went to a chat that the diff covered; the diff now opens behind that chat
- **[UNCOVERED]** - [VSCode] Fixed an unsent prompt in a Claude tab sometimes being lost when VS Code is closed and reopened
- **[UNCOVERED]** - [VSCode] Fixed file links in replies opening a same-named file of another folder after Claude moved into a subfolder, and links into that subfolder not opening over Remote Control
- **[UNCOVERED]** - [VSCode] Fixed Claude treating selected code as current after it had edited part of it, and a selection that you had removed from the message box coming back after you accept or reject an edit
- **[UNCOVERED]** - [VSCode] Fixed sessions being titled after browser automation when Claude in Chrome is connected
- **[UNCOVERED]** - [VSCode] Changed the new look: your messages are bubbles on the right, with selected code, terminal output and browser tabs as chips inside them
- **[UNCOVERED]** - [Claude Code on the web] Added a Copy conversation button to some cloud and Remote Control sessions, offered when copying a long one misses some messages
- **[UNCOVERED]** - [Claude Code on the web] Fixed sessions still showing as Active in a self-hosted environment's admin details after their runner stopped responding; they now read "Runner not responding"
- **[UNCOVERED]** - [Claude Code on the web] Improved a self-hosted environment's admin details: they now point out sessions queued with no runner connected, or waiting to retry after a failed start
- **[UNCOVERED]** - [Remote Control] Fixed a session often staying marked unread on your phone after you read Claude's reply in the desktop app
- **[UNCOVERED]** - [Claude Tag] Fixed people being notified when Claude posted in another Slack thread or channel on their behalf; the post now links to their profile instead of mentioning them
- **[UNCOVERED]** - [Claude Tag] Fixed pull request descriptions often not naming the person who tagged Claude in a Slack thread started by a bot

#### v2.1.347 — released 2026-12-14

- **[covered]** - Added `/eval-builder` (beta on paid Claude plans) to test `/code-review` on your past pull requests and see if a `REVIEW.md` change helps
  - Covered by: `cc-native/configuration/CC-cli-reference.md`
- **[covered]** - Added company sign-in through device management: set `inferenceIdpOidc` and `ANTHROPIC_BASE_URL` in managed settings, and people sign in through your identity provider with no `apiKeyHelper` script
  - Covered by: `cc-native/configuration/CC-managed-settings-fleet-analysis.md`
- **[covered]** - Added skills from MCP servers (beta) on Bedrock, Vertex, Foundry and other clouds, though not in `claude -p`, if an admin sets `disableDirectMcpSkills` to `false` in managed settings
  - Covered by: `cc-native/configuration/CC-managed-settings-fleet-analysis.md`
- **[covered]** - Added MCP tasks (long-running tool calls) in forks, in subagents in VS Code and Claude Desktop, and in both apps on Bedrock, Vertex and Foundry; `CLAUDE_CODE_DISABLE_MCP_TASKS=1` turns them off
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`
- **[covered]** - Added a warning to `/logout` and `claude auth logout` that names the MCP server logins that could not be revoked
  - Covered by: `cc-native/configuration/CC-model-provider-configuration.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Fixed `WebFetch` allow rules not covering pages that Claude reads through a subagent: auto mode reviewed each one, and an `ask` rule for `Agent` made them ask, or fail in `claude -p`
  - Covered by: `cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Fixed messages from a channel (`--channels`) being lost in the terminal when it sent them before Claude Code had listed its tools
  - Covered by: `cc-native/configuration/CC-cli-reference.md`, `cc-native/plugins-ecosystem/CC-channels-analysis.md`
- **[covered]** - Fixed Claude overwriting saved memories that it hadn't read, or lines that another session had added to `MEMORY.md`
  - Covered by: `cc-native/configuration/CC-cli-reference.md`, `cc-native/context-memory/CC-memory-system-analysis.md`
- **[covered]** - Fixed prices such as `$20` in skills and commands being overwritten by arguments; `$N` is now one digit, so use `$ARGUMENTS[10]` for later ones (anthropics/claude-code#87109)
  - Covered by: `cc-native/configuration/CC-bash-mode-analysis.md`
- **[covered]** - Fixed plugins in your own `enabledPlugins` settings not loading when they weren't on your computer yet (anthropics/claude-code#76759), and claude.ai plugins never loading in short `claude -p` runs
  - Covered by: `cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md`, `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`
- **[covered]** - Fixed sessions with `--plugin-dir`, `--mcp-config` or `--agents` still being refused after an admin removed `disableSideloadFlags` from server-managed settings
  - Covered by: `cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md`, `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`
- **[covered]** - Fixed every turn failing after `/effort` or a compaction behind a gateway that drops or rewrites effort settings, and turns failing behind LiteLLM when it falls back to an older model
  - Covered by: `cc-native/agents-skills/CC-dynamic-workflows-analysis.md`, `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/configuration/CC-model-provider-configuration.md`
- **[covered]** - Fixed Esc while `/ultrareview` starts saying "cancelled" when the review still ran and could bill you; it now stops it, or says that it couldn't
  - Covered by: `cc-native/configuration/CC-tools-inventory.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`
- **[covered]** - Fixed `/cost` and the status line reporting a prompt cache miss that didn't happen after Claude asked the advisor (anthropics/claude-code#114031)
  - Covered by: `cc-native/configuration/CC-model-provider-configuration.md`, `cc-native/context-memory/CC-extended-context-analysis.md`
- **[covered]** - Fixed narrow windows cutting off file names in `/memory` and the default model in `/model`, and hiding "don't ask again" for Web Search
  - Covered by: `cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`, `cc-native/agents-skills/CC-output-verification-analysis.md`, `cc-native/context-memory/CC-memory-system-analysis.md`
- **[covered]** - Fixed `/design-sync` leaving out some fonts, components and docs, and cropping some toasts and dialogs
  - Covered by: `cc-native/configuration/CC-cli-reference.md`
- **[covered]** - Improved `/effort` and `ultrathink` on Bedrock, Google Cloud and the Claude apps gateway: with newer models, changing effort keeps the prompt cache, and `ultrathink` runs its turn at xhigh
  - Covered by: `cc-native/agents-skills/CC-dynamic-workflows-analysis.md`, `cc-native/configuration/CC-model-provider-configuration.md`
- **[covered]** - Changed (breaking) Bash allow rules such as `Bash(rm *)` and `Bash(sed *)` to no longer cover those commands when `xargs` runs them: they now ask, or are refused in `claude -p`
  - Covered by: `cc-native/sandboxing/CC-permissions-bypass-analysis.md`
- **[covered]** - Changed `/logout` and `claude auth logout` to ask MCP servers to revoke recently used logins where possible; some servers also sign you out on your other computers
  - Covered by: `cc-native/configuration/CC-model-provider-configuration.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Changed `/code-review`'s findings: ones about security or your `REVIEW.md` are labeled, and "Important" is gone, because any finding with no label is important
  - Covered by: `cc-native/ci-remote/CC-github-actions-analysis.md`, `cc-native/configuration/CC-cli-reference.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`
- **[covered]** - Changed Bedrock, Google Cloud and Claude apps gateway requests to carry one more beta header. If a proxy refuses it, let it through, or drop them all with `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1`
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/configuration/CC-model-provider-configuration.md`, `cc-native/context-memory/CC-prompt-caching-behavior.md`
- **[covered]** - Changed Claude's `PATH` for the new `rm` check: if Bazel 8 or earlier rebuilds as you and Claude take turns, set `--action_env=PATH=<your PATH>` and `--host_action_env=PATH=<your PATH>` in its config
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`, `cc-native/sessions/CC-error-messages-reference.md`
- **[UNCOVERED]** - Added a prompt to allow an action that auto mode blocked, shown when Claude stops without it. For a command in the terminal, press `ctrl+x y` to always allow it or `ctrl+x o` to allow it once
- **[UNCOVERED]** - Added a prompt in VS Code and background sessions before a conversation continues on a different account or organization than it started on (rolling out)
- **[UNCOVERED]** - Added a check on macOS, Linux and WSL that refuses to `rm` your home folder, the whole disk or a top-level system folder, even in a script; not on self-hosted runners or with a temporary config folder
- **[UNCOVERED]** - Added `/desktop` and `claude --desktop` for people signed in with an API key or a Console account; `/desktop` asks before it copies your session to Claude Desktop
- **[UNCOVERED]** - Added a warning in the last 7 days before an Enterprise Admin Console sign-in expires: at startup, on stderr in `claude -p`, and as a date in `claude auth status`
- **[UNCOVERED]** - Added retries to OpenTelemetry exports over HTTP when the collector can't be reached, and support for IPv6 addresses and `user:password@` in endpoints
- **[UNCOVERED]** - Added search to Claude's Artifact tool, so that it can find your artifacts by title
- **[UNCOVERED]** - Added a warning when removing a plugin marketplace or running `claude plugin prune` can't delete a plugin's saved options or secrets
- **[UNCOVERED]** - Fixed Claude being told to carry on with its last task and ask you nothing after `/compact`, or when a compaction runs just before your new prompt
- **[UNCOVERED]** - Fixed auto mode ignoring what you say when it decides what to allow: to a running subagent, in the terminal when you decline a prompt or plan, and, behind gateways, in answer to Claude's questions
- **[UNCOVERED]** - Fixed Claude Code telling you to run `/login` or sign in when a firewall, proxy or organization policy refuses a request (403)
- **[UNCOVERED]** - Fixed Re-authenticate in `/mcp` signing you out of some servers; to revoke the old token, choose Clear authentication first (anthropics/claude-code#113862)
- **[UNCOVERED]** - Fixed MCP tools missing or out of date for a whole session when an HTTP server's first list of them is cut off, or they change while Claude Code loads them
- **[UNCOVERED]** - Fixed `claude --continue` in a worktree opening an old copy of a Claude Desktop conversation, and `/resume` listing a stopped background conversation twice or giving Claude an old `CLAUDE.md`
- **[UNCOVERED]** - Fixed `/rewind` leaving agents running that the removed messages had started, and not saying when a file has no usable backup; `--rewind-files` now exits with status 1 if that left nothing restored
- **[UNCOVERED]** - Fixed Claude deleting or overwriting the wrong cells in Jupyter notebooks whose cells have no IDs
- **[UNCOVERED]** - Fixed subagents restarting after you stop them if a late message arrives from the Claude app, and "Send now" sometimes stopping a subagent instead of moving it to the background
- **[UNCOVERED]** - Fixed subagents being unable to write `.md` files whose names start with report, summary, findings or analysis (anthropics/claude-code#44657, anthropics/claude-code#81475)
- **[UNCOVERED]** - Fixed subagents and tools being unable to open images that you send while Claude is working
- **[UNCOVERED]** - Fixed `SessionStart` hooks that append to `CLAUDE_ENV_FILE` adding the same lines at every resume and compaction, which could make every Bash command fail
- **[UNCOVERED]** - Fixed `SessionStart` hook messages not showing after `/clear`, plain text from `mcp_tool` hooks on a prompt not reaching Claude, and plugin `InstructionsLoaded` hooks not running as `claude -p` starts
- **[UNCOVERED]** - Fixed typing freezing for seconds when a hook's `watchPaths` names a huge folder, or at startup when your keybindings file is very large
- **[UNCOVERED]** - Fixed Enter, pressed to send a message at startup, accepting the offer to try fullscreen instead, which restarted Claude Code and lost the message
- **[UNCOVERED]** - Fixed the red "Auto-update failed" line staying until you quit, even after a later update check succeeds
- **[UNCOVERED]** - Fixed plan mode in `claude -p` spending turns looking for a tool that isn't there before it gives the plan
- **[UNCOVERED]** - Fixed `claude purge` saying that it deletes memory that it keeps, such as a worktree's; it now warns about what it leaves
- **[UNCOVERED]** - Fixed a repository's git hooks no longer running after Claude Code makes a worktree, if its `core.hooksPath` starts with `~`
- **[UNCOVERED]** - Fixed teammates in tmux and iTerm2 panes leaving their team when you press `←` there or run `/background`, `/tui`, `/setup-bedrock` or `/setup-vertex`
- **[UNCOVERED]** - Fixed path lists such as `@./`: Tab closed the list on Windows, and Enter or Tab could overwrite another word or pick a file with a similar name
- **[UNCOVERED]** - Fixed copied text in fullscreen mode holding extra lines from behind the `@` and `/` menus, or missing words under the "Jump to bottom" label
- **[UNCOVERED]** - Fixed screen reader mode: prompts in background sessions took only Esc, and VoiceOver skipped new text in macOS Terminal
- **[UNCOVERED]** - Fixed failed commands being blamed on low inodes when the disk doesn't report how many are free (anthropics/claude-code#113387)
- **[UNCOVERED]** - Fixed connection failures behind company certificates that limit the IP addresses they cover
- **[UNCOVERED]** - Fixed for mods: messages that a compaction hook removed came back on resume, tool calls from some third-party models were lost, and claude.ai connectors asked for a second sign-in
- **[UNCOVERED]** - macOS: Fixed sandboxed commands taking minutes to start on network and cloud drives when a wildcard `Read` deny rule is set (regression in 2.1.346)
- **[UNCOVERED]** - Linux: Fixed Claude Code crashing at startup where a seccomp profile blocks the `personality` system call
- **[UNCOVERED]** - Remote Control: Fixed a message running though you pressed Stop before Claude started on it, and Claude Desktop and VS Code sessions showing as idle while an auto mode prompt waits
- **[UNCOVERED]** - Windows: Fixed a crash at startup when Astrill VPN is installed
- **[UNCOVERED]** - Windows: Fixed folders and file links opening in an Explorer window that you can't see
- **[UNCOVERED]** - Improved reading on Bedrock, Vertex and Foundry, and with telemetry off: Claude opens short PDFs that you @-mention, reads the first 10 pages of long ones, and finds up to 500 files at once
- **[UNCOVERED]** - Improved compaction on Bedrock, Vertex and Foundry, and with telemetry off: Claude is told which skills were cut short, so that it can load them again
- **[UNCOVERED]** - Improved mouse use in fullscreen mode: scrollbars, panel close buttons and slider arrows are easier to click
- **[UNCOVERED]** - Improved screen reader mode: headings and quotes say what they are, `/` and `@` say how many suggestions there are, and VoiceOver in macOS Terminal reads each reply once it's finished
- **[UNCOVERED]** - Windows: Improved startup time for projects on mapped network drives
- **[UNCOVERED]** - Changed (breaking) `CLAUDE_CONFIG_DIR`: when it's set, `~/.claude` instructions stop loading. To keep them, add `@~/.claude/CLAUDE.md` to its `CLAUDE.md` and link its `rules` to `~/.claude/rules`
- **[UNCOVERED]** - Changed (breaking) TLS to refuse trusted root and intermediate certificates that aren't marked as a certificate authority, or that are limited to another use. Reissue them and remove old copies
- **[UNCOVERED]** - Changed (breaking) Agent SDK apps and Claude Code GitHub Actions: read-only Bash commands with shell syntax, such as `$` or brackets, now need the app's permission or a `Bash` allow rule
- **[UNCOVERED]** - Changed plan mode to ask you more often before it plans, where what you want is unclear
- **[UNCOVERED]** - Changed `/remote-control <message>` to turn Remote Control on and send the message to Claude; to name the session, use `/rename`. `/remote-control off` now turns it off
- **[UNCOVERED]** - Changed `claude remote-control --only-plugins claude-science`: root can use it with `--dangerously-skip-sandbox`, it asks about GPUs where there's a job scheduler, and most updates don't make it ask
- **[UNCOVERED]** - Changed a `$N` written after one or two capitals, such as `ID$1`, to stay as written in skills and commands; use `$ARGUMENTS[1]` instead
- **[UNCOVERED]** - Changed `/code-review` with no target to review only the current branch of a Graphite or git-town stack. For all of it: `/code-review origin/main...HEAD plus uncommitted changes`
- **[UNCOVERED]** - Changed recovery from unexplained 400 errors behind gateways and on Bedrock, Vertex and Foundry: Claude Code retries once, then turns off optional API features until `/clear`
- **[UNCOVERED]** - Changed the wait for a first response on custom base URLs, gateways, Bedrock, Vertex and Foundry to end at 5 minutes instead of 5 to 6. To wait longer, raise `CLAUDE_STREAM_IDLE_TIMEOUT_MS`
- **[UNCOVERED]** - Changed files that Claude saves from connectors and the web, when you're signed in to Claude: only you can read them on macOS and Linux, and macOS and Windows mark them as downloaded
- **[UNCOVERED]** - Changed OpenTelemetry `claude_code.llm_request` spans: `gen_ai.request.model` drops the `[1m]` tag, and `gen_ai.response.id` is now the message ID, absent on failed requests
- **[UNCOVERED]** - Changed gateway hint headers: teammates in tmux or iTerm2 panes now send `x-claude-code-request-class: subagent` instead of `main`
- **[UNCOVERED]** - Changed mods to keep routine lines, such as loads and reloads, out of the transcript; failures still show
- **[UNCOVERED]** - Self-hosted runner: Added secret rotation without a restart: the orchestrator picks up a new secret from `--environment-secret-file`
- **[UNCOVERED]** - Self-hosted runner: Added a log warning and two `/metrics` gauges for low memory on Linux, and `connected` and `last_error` in `GET /healthz`, which show why a runner isn't polling
- **[UNCOVERED]** - Self-hosted runner: Fixed the runner exiting, and stopping all its sessions, when reading one session's output failed
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) sessions with `--nested-model-access` and server-managed settings: an older Claude Code started inside one is refused. Update it, or turn the option off
- **[UNCOVERED]** - [VSCode] Added a "Show older messages" button that brings back earlier messages in reopened compacted sessions and in very long ones
- **[UNCOVERED]** - [VSCode] Added the `claudeCode.transcriptWidth` setting (narrow, medium or wide) for the new look, which now uses more of a wide tab by default
- **[UNCOVERED]** - [VSCode] Added to the new look: a Delete button in a chat's session history (anthropics/claude-code#91945), and the minutes left on the prompt cache (anthropics/claude-code#115157)
- **[UNCOVERED]** - [VSCode] Fixed Claude missing unsaved changes in a file that you @-mention
- **[UNCOVERED]** - [VSCode] Fixed rewinding code deleting text that you had typed, but not saved, before sending the message
- **[UNCOVERED]** - [VSCode] Fixed edits to a proposed diff being lost when you save it right away or the file changes before you accept it, and a slow format on save losing Claude's next edit
- **[UNCOVERED]** - [VSCode] Fixed reopened conversations missing their later turns after a question or permission prompt that you left unanswered
- **[UNCOVERED]** - [VSCode] Fixed turns made in a terminal going missing when you return to the session in the panel, or after Kill Terminal
- **[UNCOVERED]** - [VSCode] Fixed `/model` saying that it switched back to the session's first model while prompts kept going to another
- **[UNCOVERED]** - [VSCode] Fixed subagents losing their earlier work ("No transcript found") after you fork or rewind a session
- **[UNCOVERED]** - [VSCode] Fixed Claude being unable to use the Chrome tab that `@browser` opens or that you pick from its list; `/clear` closes that tab unless you picked a page
- **[UNCOVERED]** - [VSCode] Fixed @-mention suggestions following links with `search.followSymlinks` off and, in very large folders, missing files or ranking an exact name low
- **[UNCOVERED]** - [VSCode] Fixed code pasted at the start of a line losing its first line's indentation when you send it
- **[UNCOVERED]** - [VSCode] Fixed renamed sessions getting their old name back after a large message
- **[UNCOVERED]** - [VSCode] Fixed the microphone button looking ready before it was recording, so that your first words were lost
- **[UNCOVERED]** - [VSCode] Fixed sessions that are working, run a background task or use Remote Control still sending usage events after you turn off VS Code's telemetry setting
- **[UNCOVERED]** - [VSCode] Fixed in the new look: text typed under an open prompt vanished from the fifth line on, and Session history and New session were missing from Cursor's side bar
- **[UNCOVERED]** - [VSCode] Fixed the plan link doing nothing in the new look while the plan's tab is open (anthropics/claude-code#116606)
- **[UNCOVERED]** - [VSCode] Improved the new look's speed: opening and switching between long sessions, Find, and the file list after `@`, which now updates as you type
- **[UNCOVERED]** - [Claude Code on the web] Added an Owner setting on Team and Enterprise plans that turns off personal cloud environments, so members can start new sessions only in ones shared with the organization
- **[UNCOVERED]** - [Claude Code on the web] Added a "Download all" button for when Claude sends you several files at once in a cloud session
- **[UNCOVERED]** - [Claude Code on the web] Fixed an MCP server's form or link request not appearing in your sessions on self-hosted runners, which could leave Claude waiting until it timed out
- **[UNCOVERED]** - [Claude Code on the web] Fixed some cloud sessions offering to edit environment settings that couldn't be saved
- **[UNCOVERED]** - [Claude Code on the web] Fixed scheduled tasks showing a run as completed when it had ended with a question from Claude
- **[UNCOVERED]** - [Remote Control] Fixed a disconnected terminal session sometimes looking as if Claude was replying after you sent a message; the page now says messages wait until it reconnects

---
_Generated by `.github/scripts/changelog-compare.py`_
## Native Sources Monitor Report

Sources checked: **3**

### anthropic-blog

- Source: Anthropic Blog — announcements and product updates
- Entries fetched: 29
- New uncovered: 1

| Entry | Section | Description |
|-------|---------|-------------|
| Disrupting the use of Claude in a deceptive recruitment oper | Anthropic Blog | Disrupting the use of Claude in a deceptive recruitment operation for Russia’s w |

### cc-issues-enhancement

- Source: CC GitHub Issues labeled 'enhancement'
- Entries fetched: 300
- New uncovered: 8

| Entry | Section | Description |
|-------|---------|-------------|
| La inteligencia artificial que estan creando tiene falencias | GitHub Issues (enhancement) | **What happened** La inteligencia artificial que estan creando tiene falencias e |
| v planu neni mozne diktovat komentáře, narozdíl od chatu neb | GitHub Issues (enhancement) | **What happened** v planu neni mozne diktovat komentáře, narozdíl od chatu nebo  |
| Nei progetti vorrei poter disattivare i thread e lavorare in | GitHub Issues (enhancement) | **What happened** Nei progetti vorrei poter disattivare i thread e lavorare in u |
| O modelo novo de projeto atrapalham o trabalho em vez de aju | GitHub Issues (enhancement) | **What happened** O modelo novo de projeto atrapalham o trabalho em vez de ajuda |
| Computer Use / Claude in Chrome: Browser-Sperre macht einfac | GitHub Issues (enhancement) | Ich habe Claude Code in der Desktop-App (Windows) gebeten, eine selbstgebaute Ch |
| Votre systeme de projet m'enerve, j'avais mis des hook en lo | GitHub Issues (enhancement) | **What happened** Votre systeme de projet m'enerve, j'avais mis des hook en loca |
| Cuando uno revisa documentos PDF dentro de claude code, debe | GitHub Issues (enhancement) | **What happened** Cuando uno revisa documentos PDF dentro de claude code, deberí |
| dans des threads differents qui travaille tous sur le meme D | GitHub Issues (enhancement) | **What happened** dans des threads differents qui travaille tous sur le meme Des |

### cc-discussions-feature-request

- Source: CC GitHub Discussions in feature-request category
- Entries fetched: 0
- New uncovered: 0

---
Total new uncovered entries: **9**

_Generated by `.github/scripts/native-sources-monitor.py`_
