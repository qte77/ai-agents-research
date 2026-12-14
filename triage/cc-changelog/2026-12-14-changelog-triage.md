# CC Changelog & Native Sources: New Uncovered Features Detected

## Changelog Monitor Report

Last scanned version: **2.1.337**
New versions detected: **5**

Release channels: latest **2.1.346**, stable **2.1.332**

### New Versions Summary

| Version | Features | Covered | Uncovered |
|---------|----------|---------|-----------|
| 2.1.346 | 83 | 5 | 78 |
| 2.1.345 | 105 | 17 | 88 |
| 2.1.341 | 90 | 7 | 83 |
| 2.1.340 | 75 | 5 | 70 |
| 2.1.339 | 123 | 12 | 111 |

### Feature Coverage Details

#### v2.1.346 — released 2026-12-11

- **[covered]** - Fixed built-in commands such as `/plan` and `/goal` running twice when a new message interrupts a `UserPromptSubmit` hook
  - Covered by: `cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`
- **[covered]** - Fixed Claude not getting a folder's `AGENTS.md` after you `/cd` into it, and `InstructionsLoaded` hooks not firing for a subfolder's `AGENTS.md` when Claude reads a file there
  - Covered by: `cc-native/context-memory/CC-memory-system-analysis.md`
- **[covered]** - Fixed an organization's effort cap of `low` or `medium` not applying when `CLAUDE_CODE_EFFORT_LEVEL` is `auto` or `unset`, or effort is a number
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/configuration/CC-model-provider-configuration.md`
- **[covered]** - Fixed `/code-review` of a branch in a shallow clone reporting changes that the branch never made
  - Covered by: `cc-native/ci-remote/CC-github-actions-analysis.md`, `cc-native/configuration/CC-tools-inventory.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`
- **[covered]** - Fixed forking a `/btw` side question with `f` asking the question a second time
  - Covered by: `cc-native/configuration/CC-changelog-feature-scan.md`, `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[UNCOVERED]** - Added `sandbox.allowNewRepositories` for macOS: with it on, sandboxed commands can clone or create git repositories inside your project
- **[UNCOVERED]** - Added a warning to `claude plugin uninstall` and `/plugin` when a plugin's saved options or secrets may not have been deleted, with what to do next
- **[UNCOVERED]** - Added `OTEL_LOG_SYSTEM_PROMPTS`, which puts custom and appended system prompts on OpenTelemetry trace spans in terminal and SDK sessions; off by default
- **[UNCOVERED]** - Added `error.type`, request settings and tool names to OpenTelemetry spans. Failed turns now have the status error, so check dashboards and alerts that count it
- **[UNCOVERED]** - Added `cc_entrypoint`, the name of the Claude Code app in use, to `metadata.user_id` in requests through an LLM gateway; `CLAUDE_CODE_ATTRIBUTION_HEADER=0` leaves it out
- **[UNCOVERED]** - Fixed Claude often ignoring your next message after you press Esc on `/compact` or a `!` command, or `/rewind` to a command
- **[UNCOVERED]** - Fixed "Summarize from here" in `/rewind` losing part of the conversation when you pick a message that comes before an earlier summary
- **[UNCOVERED]** - Fixed long conversations failing with "Prompt is too long" after a large `CLAUDE.md` changes, and summaries being cut off at the end when the model reaches its output limit
- **[UNCOVERED]** - Fixed deleting a background session in `claude agents` also deleting a worktree that another session uses, with its uncommitted changes
- **[UNCOVERED]** - Fixed cloud and self-hosted sessions sometimes running an old message again after you press Stop, and Stop not ending a `/loop` that sets its own pace
- **[UNCOVERED]** - Fixed subagents ending early, without a result, after they start a Monitor, and sometimes losing their task when they're resumed
- **[UNCOVERED]** - Fixed commands with a `timeout` over 10 minutes being stopped early in `claude -p`, the Agent SDK and cloud sessions
- **[UNCOVERED]** - Fixed Claude sometimes undoing your edits to a file it wrote, after you mention only some lines of that file
- **[UNCOVERED]** - Fixed changes you make in VS Code's diff being dropped when you answer Yes in the terminal, and an edit that waits for your approval being rejected when another agent finishes
- **[UNCOVERED]** - Fixed the `@` list attaching the wrong file, or none, for some names with non-English letters, symbols or spaces
- **[UNCOVERED]** - Fixed Grep missing matches at the end of a line in files with Windows (CRLF) line endings
- **[UNCOVERED]** - Fixed Claude not being able to read part of a Jupyter notebook that's too large to read whole
- **[UNCOVERED]** - Fixed picking a built-in command such as `/login` in the `/` menu running a skill of the same name
- **[UNCOVERED]** - Fixed skills with `context: fork` reporting only success when their agent hit `maxTurns`, or when `general-purpose` ran because their agent wasn't loaded
- **[UNCOVERED]** - Fixed Claude Code telling you to run `/login` when the API refuses a request for another reason, such as a blocked IP address
- **[UNCOVERED]** - Fixed earlier thinking and the prompt cache being lost when you resume a conversation behind a gateway that has its own names for models
- **[UNCOVERED]** - Fixed Claude not seeing changes to an MCP server's tools until it reconnects, when the server doesn't declare `tools.listChanged`
- **[UNCOVERED]** - Fixed Claude still starting workflows after you turn Ultracode off in a conversation that was compacted
- **[UNCOVERED]** - Fixed `claude plugin eval` in a terminal using an `ANTHROPIC_API_KEY` that you declined, instead of your claude.ai login
- **[UNCOVERED]** - Fixed an extra billed request at startup when `ANTHROPIC_AUTH_TOKEN` holds a Claude apps gateway token outside gateway mode; spend warnings in those sessions now wait for the first reply
- **[UNCOVERED]** - Fixed `/desktop` failing when you run it before your first message
- **[UNCOVERED]** - Fixed `cp` and `sed` asking for permission to edit files in skill, agent, command and `--plugin-dir` folders when they only read them
- **[UNCOVERED]** - Fixed `claude agents` showing a resumed background session twice, and the error for an outdated session not giving the `claude respawn` command that restarts it
- **[UNCOVERED]** - Fixed `claude purge` reporting success when it can't read a transcript folder; it now lists the folder and exits with status 1
- **[UNCOVERED]** - Fixed copied text missing or repeating lines in fullscreen mode when you scroll or drag past the edge while selecting, or make the window shorter
- **[UNCOVERED]** - Fixed the cursor jumping out of the prompt while you type when an MCP server's form is waiting
- **[UNCOVERED]** - Fixed mods' floating boxes covering warnings and queued messages, and clicks landing on the wrong row in fullscreen in VS Code's terminal while a mod shows a clickable element
- **[UNCOVERED]** - Fixed web search failing with a 400 error on Vertex AI when Claude Code doesn't recognize the model ID
- **[UNCOVERED]** - Fixed requests with tools failing on Bedrock when the endpoint refuses the `eager_input_streaming` field
- **[UNCOVERED]** - Fixed plugin marketplaces on Bitbucket failing over SSH on a computer that trusts only one of `bitbucket.org` and `ssh.bitbucket.org`
- **[UNCOVERED]** - Fixed the error for adding an Anthropic web address as a plugin marketplace, which now names the official marketplace to add instead (anthropics/claude-code#64795)
- **[UNCOVERED]** - Fixed Git over SSH failing in the sandbox despite `allowRead` on your key, when `~/.ssh` or its files are symlinks or `allowRead` also lists `~`
- **[UNCOVERED]** - macOS: Fixed "Not logged in" at startup and remote MCP servers asking you to sign in again when the keychain is slow, and the keychain locking again after you enter its password
- **[UNCOVERED]** - macOS: Fixed `sysctl` failing in the sandbox for values that the sandbox allows, such as `hw.ncpu`; ones that it refuses are now left out of the output with no error
- **[UNCOVERED]** - Linux: Fixed sandboxed commands silently losing what they write to a hidden `~/.ssh`, `~/.aws` or `~/.okta`; most such writes now fail with an error
- **[UNCOVERED]** - Remote Control: Fixed messages that you type in a terminal being lost when the Claude app opens the same conversation again
- **[UNCOVERED]** - Remote Control: Fixed each notification starting a turn that fails after your stored sign-in expires, in terminal and `claude -p` sessions
- **[UNCOVERED]** - Windows: Fixed scripts that Claude pipes to another program in Windows PowerShell 5.1 losing their first command, and mouse hover in fullscreen in older versions of Windows Terminal
- **[UNCOVERED]** - Windows: Fixed MCP servers added in a terminal missing in VS Code for the same folder, and the other way round
- **[UNCOVERED]** - Improved npm 12 installs: when npm skips Claude Code's install script, the error now gives the command that fixes it, and `claude` exits with status 126
- **[UNCOVERED]** - Improved cloud sessions: when your network settings block a site, Claude can now use an allowed official source for the same thing, or ask you to allow the site
- **[UNCOVERED]** - macOS: Improved home-folder searches to cause fewer "access data from other apps" prompts: Claude's built-in `rg` now skips `~/Library/Containers` and `~/Library/Group Containers`
- **[UNCOVERED]** - Windows: Improved how soon PowerShell commands start on Bedrock, Vertex and Foundry, and with telemetry off; `CLAUDE_CODE_DISABLE_SHELL_HEAD_START=1` turns this off
- **[UNCOVERED]** - Changed auto mode to check Claude's edits to scripts that your `PreToolUse` and `PermissionRequest` hooks run
- **[UNCOVERED]** - Changed `claude -p` with text or JSON output to exit with status 1, not 0, when a skill or custom command can't build its prompt, such as when its shell command fails
- **[UNCOVERED]** - Changed `claude mcp get` to hide secret header and environment values, such as `Authorization` tokens; scripts that read them now get `[REDACTED]`
- **[UNCOVERED]** - Changed results of background MCP tools over 50,000 characters to be saved to a file, to use less context; a tool can raise this with `anthropic/maxResultSizeChars`
- **[UNCOVERED]** - Changed the sandbox on macOS and Linux to keep Claude Code's own program read-only; if your project installs Claude Code or the Agent SDK, run `npm ci` or update that package outside the sandbox
- **[UNCOVERED]** - Changed `OTEL_LOG_TOOL_DETAILS` to also put the names of the tools offered to the model on OpenTelemetry trace spans
- **[UNCOVERED]** - Changed `claude plugin validate` to report files in a plugin's `bin/` folder as a note, not a warning, so `--strict` no longer fails on them
- **[UNCOVERED]** - Changed Bedrock on AWS GovCloud, where `ANTHROPIC_BEDROCK_BASE_URL` names its host, to show long file writes as they're made; `CLAUDE_CODE_ENABLE_FINE_GRAINED_TOOL_STREAMING=0` turns it off
- **[UNCOVERED]** - Linux: Changed (breaking) the sandbox to start your system's `bwrap` and `socat` even if others come first on `PATH`; managed `sandbox.bwrapPath` and `sandbox.socatPath` pick others
- **[UNCOVERED]** - Self-hosted runner: Added a daily log warning, from 30 days before the environment secret expires, and a metric with its expiry time
- **[UNCOVERED]** - Self-hosted runner: Added `claude_code_self_hosted_runner_session_queue_wait_seconds`, how long sessions waited for a runner, to each runner's `/metrics`
- **[UNCOVERED]** - Self-hosted runner: Added a log line that says what to do when a session can't start because git has no credentials
- **[UNCOVERED]** - Self-hosted runner: Fixed most cases of a session resumed on a kept disk undoing a teammate's work: if a file its branch added differs or uses a git filter, it starts from its original branch again
- **[UNCOVERED]** - Self-hosted runner: Fixed a setup or Stop hook running twice at once when user settings list it in the background and project settings in the foreground
- **[UNCOVERED]** - [VSCode] Added support for MCP servers that ask you to open a link, such as a sign-in page, and for their forms in the panel's old look
- **[UNCOVERED]** - [VSCode] Fixed Claude's edit missing from an open file, or lost at your next save, when you type in the file at the same time
- **[UNCOVERED]** - [VSCode] Fixed unsent text in a Claude tab being lost when VS Code restarts its extensions
- **[UNCOVERED]** - [VSCode] Fixed chats missing from the session list, and blank after a reload, when their prompts begin with a tag such as `<task>` and no title was made
- **[UNCOVERED]** - [VSCode] Fixed a double-click on a collapsed permission prompt's arrow pressing one of its answers
- **[UNCOVERED]** - [VSCode] Fixed typing `/review` or `/new` running a built-in command instead of your own command of that name
- **[UNCOVERED]** - [VSCode] Fixed Rewind code deleting or reverting files that only the original session edited, in a session forked at a message sent while Claude was working
- **[UNCOVERED]** - [VSCode] Fixed session groups disappearing when you change groups in two windows of the same repository
- **[UNCOVERED]** - [VSCode] Fixed the extension being blocked as modified in Cursor when signature verification is on
- **[UNCOVERED]** - [VSCode] Fixed selected lines staying attached to your next message in Claude Code's terminal after you close their file (anthropics/claude-code#58886)
- **[UNCOVERED]** - [VSCode] Fixed voice dictation being off while `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` is set, and its shortcut not working on Hindi, Bengali, Tamil and similar keyboards
- **[UNCOVERED]** - [VSCode] Fixed session search not finding two-character Chinese, Japanese and Korean words in messages
- **[UNCOVERED]** - [VSCode] Fixed file links such as `__init__.py` in Claude's replies losing their underscores
- **[UNCOVERED]** - [VSCode] Improved how quickly chats open when git is slow to start
- **[UNCOVERED]** - [VSCode] Changed a turn that a window reload interrupts to go on in the mode you sent it in, instead of in Manual
- **[UNCOVERED]** - [VSCode] Changed the usage bars to warn at the same percentages as claude.ai

#### v2.1.345 — released 2026-12-10

- **[covered]** - Added a way to resume workflows that failed or that you stopped: press `p` in `/workflows`. Agents that had finished don't run again
  - Covered by: `cc-native/agents-skills/CC-dynamic-workflows-analysis.md`
- **[covered]** - Added a notice for subscribers that fast mode draws from usage credits: at startup when it's on, and in `/fast`
  - Covered by: `cc-native/configuration/CC-fast-mode-analysis.md`, `cc-native/configuration/CC-model-provider-configuration.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Added warnings on Bedrock and Vertex when your region settings don't fit your model, or when only some of your model settings have `[1m]`
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/configuration/CC-model-provider-configuration.md`, `cc-native/context-memory/CC-extended-context-analysis.md`
- **[covered]** - Fixed plugins being uninstalled after a rename when their marketplace can't be read, and no longer loading after a marketplace's update brought a bad `marketplace.json`
  - Covered by: `cc-native/plugins-ecosystem/CC-office-document-skills.md`, `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`
- **[covered]** - Fixed worktree sessions and subagents refusing ordinary Bash commands, such as loops and `source`
  - Covered by: `cc-native/sandboxing/CC-sandbox-codespaces-friction.md`
- **[covered]** - Fixed Stop and Esc not ending a command that the "Send now" button had moved to the background
  - Covered by: `cc-native/sessions/CC-goal-analysis.md`
- **[covered]** - Fixed `/code-review` asking for permission at every read when the branch or commit isn't checked out
  - Covered by: `cc-native/ci-remote/CC-github-actions-analysis.md`, `cc-native/configuration/CC-tools-inventory.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`
- **[covered]** - Fixed `claude purge` reporting success while leaving data behind when `~/.claude/projects`, or a project's folder in it, is a symlink; it now exits with status 1 and lists what to delete by hand
  - Covered by: `cc-native/plugins-ecosystem/CC-connectors-overview.md`
- **[covered]** - Improved screen reader mode: MCP questions and forms, tabs and `/diff` now say what's selected, and Ctrl+C clears the text field in prompts
  - Covered by: `cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md`
- **[covered]** - Improved automatic session titles: they now name the goal of the work
  - Covered by: `cc-native/sessions/CC-goal-analysis.md`
- **[covered]** - Changed auto mode to check sandboxed Bash commands like any other: `sandbox.autoAllowBashIfSandboxed` no longer approves them, and an ask rule on all of `Bash` asks for them too
  - Covered by: `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - Changed the sandbox to look for `@anthropic-ai/sandbox-runtime` on your PATH; if Java tools lose the network, reinstall it with `--prefix ~/.npm-global`
  - Covered by: `cc-native/sandboxing/CC-sandbox-platforms-landscape.md`
- **[covered]** - Changed (breaking, since 2.1.283) managed `sandbox` settings that hold an invalid value: they're no longer ignored, and can restrict commands or stop startup. `claude doctor` lists most such values
  - Covered by: `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - Windows: Changed `claude purge` to leave data in place and exit with status 1 in a few setups, such as `~/.claude` linked to a network share; its output lists what to delete by hand
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/sandboxing/CC-sandbox-codespaces-friction.md`, `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - Self-hosted runner: Changed (breaking) runners with `--hooks-dir`: the runner or a session can now fail to start if that folder hangs or errors for 60 seconds
  - Covered by: `cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`
- **[covered]** - Self-hosted runner: Changed on-demand runners: they keep trying to register, and `/healthz` doesn't answer meanwhile. Give a liveness probe two minutes or more
  - Covered by: `cc-native/ci-remote/CC-cloud-sessions-analysis.md`
- **[covered]** - [VSCode] Fixed the model picker on Bedrock, Vertex and Foundry leaving you on a model that your account can't use
  - Covered by: `cc-native/configuration/CC-model-provider-configuration.md`
- **[UNCOVERED]** - Added Shift-click to select text in fullscreen mode without dragging. Click the start, then Shift-click the end. Works in terminals that pass Shift-clicks to Claude Code
- **[UNCOVERED]** - Added automatic model switching for messages that safeguards flag as cryptanalysis: Fable 5.2 switches to Fable 5.1, and Opus 5.5 to Opus 5
- **[UNCOVERED]** - Added Workforce Identity (Vertex AI) and Microsoft Entra ID (Foundry) sign-in to `/login`, for organizations managed in Anthropic's Enterprise Admin Console; it replaces gcloud or az
- **[UNCOVERED]** - Added `permissions.webFetchAllowRulesSkipAsk` to managed settings: Claude then fetches the sites that you allow without asking, even if a rule makes it ask about all others
- **[UNCOVERED]** - Added the managed setting `sandbox.allowManagedExcludedCommandsOnly`: with it, only admins can exclude commands from the sandbox
- **[UNCOVERED]** - Added `model` and `context_window.context_window_size` to what tool, permission and Stop hooks receive
- **[UNCOVERED]** - Added to OpenTelemetry: `canonical_model`, which names a model the same way on every provider, each request's cost and context window size, and an event for plugins that don't load
- **[UNCOVERED]** - Fixed `npm install` on Node.js 18 and 20 installing 2.1.197, a version from June: unless you pin a version, you now get the current one
- **[UNCOVERED]** - Fixed conversations staying stuck on "Prompt is too long" when your MCP tools are too large for one request (anthropics/claude-code#102389)
- **[UNCOVERED]** - Fixed MCP servers being skipped for up to 15 minutes after you correct their settings, and long calls to local MCP servers timing out when your computer wakes from sleep
- **[UNCOVERED]** - Fixed an unrelated program sometimes being ended when Claude Code stops a local MCP server, on macOS and Linux
- **[UNCOVERED]** - Fixed `claude plugin install` failing for official plugins on a computer where you had never opened Claude Code
- **[UNCOVERED]** - Fixed plugin marketplaces on Bitbucket failing over SSH after Bitbucket's move from bitbucket.org to ssh.bitbucket.org
- **[UNCOVERED]** - Fixed `/model` on Bedrock, Vertex and Foundry leaving you on a model that your account can't use, and hiding other versions of the model you're on
- **[UNCOVERED]** - Fixed `/model` showing and running the wrong default model for Enterprise members who had saved a model, when their admin had set a default
- **[UNCOVERED]** - Fixed resumed conversations behind an `ANTHROPIC_BASE_URL` gateway switching to another model ID, which could make your next message fail
- **[UNCOVERED]** - Fixed rewind overwriting your own changes to a file after Claude's edit to it was refused
- **[UNCOVERED]** - Fixed pictures and documents being removed from the conversation without notice when the API refuses one
- **[UNCOVERED]** - Fixed background hooks failing silently: you now see when one fails, and Claude gets the message of an `async` hook that exits with code 2
- **[UNCOVERED]** - Fixed hooks in a project's settings getting the wrong `$CLAUDE_PROJECT_DIR` after `/cd`, and a CLAUDE.md that a `SessionStart` hook creates not being read
- **[UNCOVERED]** - Fixed rules in `~/.claude/rules` being ignored when that folder has a link that Claude Code can't read
- **[UNCOVERED]** - Fixed Bash commands of parallel subagents waiting, sometimes for minutes, in repositories where `git status` is slow
- **[UNCOVERED]** - Fixed subagents in a scheduled task getting the whole task and sometimes doing all of it (anthropics/claude-code#115578)
- **[UNCOVERED]** - Fixed subagents' worktrees staying locked after their background work ended, or being deleted when a message arrived as the subagent finished
- **[UNCOVERED]** - Fixed Claude waiting for background agents that had already finished, after you rewind, retry or edit a message
- **[UNCOVERED]** - Fixed `/stop` typed in `claude agents` starting a new session; it now tells you to open the session you mean and run `/stop` there
- **[UNCOVERED]** - Fixed long background sessions stalling on the first turn after a restart
- **[UNCOVERED]** - Fixed "Unknown skill" errors when Claude calls a skill it just saved with Write or Edit in an existing skills folder
- **[UNCOVERED]** - Fixed auto mode blocking ordinary work as if it were a way around tools that Claude Code itself had turned off, such as PowerShell on Windows
- **[UNCOVERED]** - Fixed Claude still saving memories in an open conversation after you turn auto-memory off
- **[UNCOVERED]** - Fixed high memory use at each prompt in sessions where Claude edits very large files
- **[UNCOVERED]** - Fixed small or narrow windows hiding the selected option in questions and `/model`, "don't ask again" in prompts for MCP tools, and long setting names in `/config`
- **[UNCOVERED]** - Fixed copied text being repeated or out of order when you scroll while selecting in fullscreen mode
- **[UNCOVERED]** - Fixed macOS asking for access to your folders for no clear reason when you start Claude Code in your home folder
- **[UNCOVERED]** - Fixed sandboxed commands sometimes not starting on Linux when a folder they can't write to is inside one they can't read (anthropics/claude-code#111621)
- **[UNCOVERED]** - Fixed `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` on Linux stopping Bash from loading `~/.profile`
- **[UNCOVERED]** - Fixed `/voice on` being refused as an unknown mode (anthropics/claude-code#113361)
- **[UNCOVERED]** - Fixed an `opusplan` row from the `modelPicker` setting not showing in `/model` (anthropics/claude-code#89690)
- **[UNCOVERED]** - Fixed OpenTelemetry's active time counting the time that a computer slept during a reply (anthropics/claude-code#109242)
- **[UNCOVERED]** - Fixed cloud and Remote Control sessions sometimes waiting forever on a permission prompt, ignoring a model switch, or replacing the permission mode you picked
- **[UNCOVERED]** - Remote Control: Fixed sessions ending after one refused request on a computer whose clock is ahead, and `claude remote-control` writing screen codes into log files
- **[UNCOVERED]** - Remote Control: Fixed a session keeping its old name when you rename it while the terminal or VS Code is closed
- **[UNCOVERED]** - Windows: Fixed garbled command output in Japanese, Chinese and Korean, and slow downloads and zip commands in PowerShell
- **[UNCOVERED]** - Windows: Fixed subagents and workflows failing when your computer wakes from sleep
- **[UNCOVERED]** - Improved startup: the prompt can now appear up to 2 seconds sooner
- **[UNCOVERED]** - Improved screen reader mode: Up and Down move through the `/` and `@` suggestions, and Enter runs a command only if you arrow to it or type its full name
- **[UNCOVERED]** - Improved costs behind an `ANTHROPIC_BASE_URL` proxy: status lines of subagents now use far fewer tokens
- **[UNCOVERED]** - Changed plan mode: Claude now decides whether to use Explore and Plan agents, and suggests plan mode only when the right approach is unclear
- **[UNCOVERED]** - Changed what happens after Claude asks you a question: other actions that it had planned in the same reply no longer run, and Claude decides again with your answer
- **[UNCOVERED]** - Changed auto memory: Claude can again act on a go-ahead that you asked it to remember, such as "always push after you commit", without asking each time
- **[UNCOVERED]** - Changed `/release-notes` to `/changelog`, which shows what's new since your last update and can be searched; the old name still works
- **[UNCOVERED]** - Changed `claude login` and `claude logout` to point you to `claude auth login` and `claude auth logout`, instead of starting a session
- **[UNCOVERED]** - Changed auto mode to ignore approvals from hooks of skills, commands and agents; hooks in your settings and plugins can still approve
- **[UNCOVERED]** - Changed `/model` on Bedrock and Vertex to also list versions older than one pinned with a setting such as `ANTHROPIC_DEFAULT_OPUS_MODEL`; use `modelPicker` to set your own list
- **[UNCOVERED]** - Changed macOS managed preferences profiles: `cleanupPeriodDays` and `desktopSessionCleanupPeriodDays` under `Settings` are ignored again, as before 2.1.341. Set them outside `Settings`
- **[UNCOVERED]** - Changed computer use on macOS: when you type a new prompt, Claude can again use the apps that you allowed in the last 24 hours
- **[UNCOVERED]** - Changed for Workforce Identity admins: before people update, register the redirect address that ends in `/gateway-sign-in/callback` with your identity provider, or they can't sign in
- **[UNCOVERED]** - Changed for Claude Desktop admins: when only `allowedWorkspaceFolders` turns the sandbox on, sandboxed commands in the Code tab can again read saved SSH and cloud logins
- **[UNCOVERED]** - Self-hosted runner: Added log lines and metrics on how long each step of a session's start takes, and on tool calls that a failing `PreToolUse` hook didn't check
- **[UNCOVERED]** - Self-hosted runner: Added warnings when Anthropic stops trying to start a runner for a session, and when `--exec-path` names a file that can't be run
- **[UNCOVERED]** - Self-hosted runner: Fixed sessions with `--push-outcome-on-release` losing their commits after a slow push
- **[UNCOVERED]** - Self-hosted runner: Fixed runners exiting on output that they can't handle, and taking sessions with no usable temporary folder; those with a work order now keep trying to register
- **[UNCOVERED]** - Self-hosted runner: Changed resumed sessions on a kept disk with `--push-outcome-on-release`: old copies of files can undo a teammate's work when you commit. Use a new disk for each session
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) what Claude Code passes to git. If you put your own `git` script in git's place and it blocks what it doesn't know, sessions and plugin installs can fail
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) who can edit a runner's `--base-dir` on macOS and Linux: other sandboxed sessions must start in it, or allow it in user or managed settings
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking, in 2.1.283) a wrapper's `--system-prompt` or `--append-system-prompt` text to add to the server's prompt. To replace it, use the flag's `-file` form
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking, since 2.1.283) Anthropic-managed git behind a proxy that inspects TLS: set `GIT_SSL_CAINFO` to its CA file, since `GIT_SSL_NO_VERIFY` may no longer be enough
- **[UNCOVERED]** - Self-hosted runner: Changed `--push-outcome-on-release`: a slow push can hold its session for up to 15 minutes. Give a runner at least 110 seconds to stop
- **[UNCOVERED]** - Self-hosted runner: Changed background hooks in the host's `settings.json` to run even if a project lists the same hook; list it in one place, or it can run twice
- **[UNCOVERED]** - Self-hosted runner: Changed log lines that your alerts may match: look for `account workload drained` when a runner exits, and for `RefreshToken call:` and `IssueSessionToken call:`
- **[UNCOVERED]** - [VSCode] Added tools that let Claude see your recent terminal commands with their output, and list your open tabs; permission rules can make each ask, or turn it off
- **[UNCOVERED]** - [VSCode] Fixed pressing Enter twice, after typing a message under a permission prompt, approving the request
- **[UNCOVERED]** - [VSCode] Fixed the session list starting your MCP servers and running your session hooks each time a window opens
- **[UNCOVERED]** - [VSCode] Fixed the window freezing when Claude reads part of a very large file
- **[UNCOVERED]** - [VSCode] Fixed `/model` typed in the Claude panel not saving the model for new chats
- **[UNCOVERED]** - [VSCode] Fixed a chat taking the keyboard from the file or chat you type in when its permission prompt closes by itself
- **[UNCOVERED]** - [VSCode] Fixed sign-in to your company's organization being refused while you're signed in to another one, and an MCP server's "Reopen sign-in page" leading to a dead page
- **[UNCOVERED]** - [VSCode] Improved CPU use while Claude replies, and how fast long, compacted sessions open
- **[UNCOVERED]** - [VSCode] Improved permission prompts and questions in a short chat panel: No and Submit are less often out of view
- **[UNCOVERED]** - [Claude Code on the web] Added a message box to a running subagent's panel in most new cloud and Remote Control sessions (Remote Control needs Claude Code v2.1.339 or later)
- **[UNCOVERED]** - [Claude Code on the web] Added a "Retry on any runner" option for admins when a queued session in a self-hosted environment is being kept off runners that already failed it
- **[UNCOVERED]** - [Claude Code on the web] Fixed Add repository in a cloud session showing nothing in the side panel while Claude is working; the repository you pick now appears there right away
- **[UNCOVERED]** - [Claude Code on the web] Improved /autocompact: the size you set is now saved for most of your later cloud sessions on the same model (in a terminal or VS Code, this needs v2.1.340 or later)
- **[UNCOVERED]** - [Claude Code on the web] Improved one-time, Run now and API-triggered scheduled task runs: most that hit a temporary problem while starting are now retried instead of failing
- **[UNCOVERED]** - [Claude Code on the web] Improved the card shown when Claude can't access a repository you want in a cloud session: it can now name it, and "See how to fix" opens a check of your GitHub access
- **[UNCOVERED]** - [Claude Code on the web] Improved the message when repositories or branches can't load because your GitHub email is unverified: it now links to GitHub's email settings
- **[UNCOVERED]** - [Remote Control] Added the Fast mode switch to the model menu at claude.ai/code, shown in sessions where fast mode is available (requires Claude Code v2.1.340 or later)
- **[UNCOVERED]** - [Claude Tag] Changed Claude Tag in Slack from beta to generally available on Team and Enterprise plans

#### v2.1.341 — released 2026-12-09

- **[covered]** - Fixed plugins and skills from your claude.ai account not syncing when `DISABLE_TELEMETRY` or `DO_NOT_TRACK` is set, or when your editor's telemetry is off in VS Code
  - Covered by: `cc-native/ci-remote/CC-remote-control-analysis.md`, `cc-native/plugins-ecosystem/CC-connectors-overview.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`
- **[covered]** - Fixed `/model` and `/fast` sometimes saying that fast mode is on when it isn't
  - Covered by: `cc-native/configuration/CC-fast-mode-analysis.md`, `cc-native/configuration/CC-model-provider-configuration.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Fixed the agents view forgetting your `/model`, `/effort` and `/fast` choices for new sessions after an update
  - Covered by: `cc-native/configuration/CC-model-provider-configuration.md`
- **[covered]** - Fixed settings in a macOS managed preferences profile being ignored when they're under a `Settings` key; a `cleanupPeriodDays` there now deletes older conversations
  - Covered by: `cc-native/ci-remote/CC-github-actions-analysis.md`
- **[covered]** - Fixed `claude --teleport` not accepting session links, and `/teleport` asking you to sign in again when it didn't need to
  - Covered by: `cc-native/ci-remote/CC-cloud-sessions-analysis.md`, `cc-native/configuration/CC-changelog-feature-scan.md`, `cc-native/plugins-ecosystem/CC-cowork-skills-api-workflows.md`
- **[covered]** - Fixed `/code-review` not following a repository's REVIEW.md in cloud sessions
  - Covered by: `cc-native/ci-remote/CC-github-actions-analysis.md`, `cc-native/configuration/CC-tools-inventory.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`
- **[covered]** - [Remote Control] Added "Compare against" to a session's Changes pane at claude.ai/code, to compare its pushed commits with another GitHub branch
  - Covered by: `cc-native/ci-remote/CC-remote-control-analysis.md`
- **[UNCOVERED]** - Added `customHeadersHelper`, a setting for a command that adds HTTP headers to model requests, for gateways that need a short-lived token
- **[UNCOVERED]** - Fixed sessions starting in auto mode when `"defaultMode": "default"` is at the top level of your managed or user settings; they now start in manual mode
- **[UNCOVERED]** - Fixed remote MCP servers asking you to sign in again after several sessions used them at once, and your answer to a server's question sometimes being lost
- **[UNCOVERED]** - Fixed images sometimes being dropped from the conversation
- **[UNCOVERED]** - Fixed compaction failing in conversations with many large images, and some turns that read many large files ending with "Autocompact is thrashing"
- **[UNCOVERED]** - Fixed scheduled tasks sometimes running in several sessions at once, or not running in a background session that was restarted
- **[UNCOVERED]** - Fixed background sessions sometimes repeating their first prompt or a tool call after a restart
- **[UNCOVERED]** - Fixed background sessions on macOS losing their sign-in and network access after you log out of your Mac; they now restart the next time you open `claude agents`
- **[UNCOVERED]** - Fixed auto mode denying some actions on models such as Sonnet 5.5 and Haiku 5.5; its notice about billed safety checks now waits for your answer
- **[UNCOVERED]** - Fixed "Always allow" rules being asked for again after you accept a plan in the desktop app or an IDE
- **[UNCOVERED]** - Fixed resumed sessions sometimes missing earlier messages in `claude -p`, and refusing edits to files that hadn't changed
- **[UNCOVERED]** - Fixed `claude -p` printing a blank line, instead of the error, when a built-in command such as `/compact` fails
- **[UNCOVERED]** - Fixed memory growing by a gigabyte or more when Claude edits large files many times in one turn, in the desktop app, VS Code and `claude -p`
- **[UNCOVERED]** - Fixed Claude working outside its worktree after you rewind or edit a message in the desktop app
- **[UNCOVERED]** - Fixed Claude's `pkill` commands on macOS sometimes ending other sessions in the desktop app
- **[UNCOVERED]** - Fixed `claude doctor`, `claude update`, `/status` and plugin installs hanging for up to 10 minutes when npm or git doesn't respond
- **[UNCOVERED]** - Fixed freezes when you expand a very large diff, import another agent's settings with thousands of MCP servers, or change thousands of files that a `FileChanged` hook watches
- **[UNCOVERED]** - Fixed finished subagents not getting your messages after you move a session to the background
- **[UNCOVERED]** - Fixed failed Xcode, Swift and Android Gradle test runs not being marked as failed when their output was piped through another command
- **[UNCOVERED]** - Fixed Claude Code sometimes undoing another program's edit to `settings.json`, and deleting mistyped permission rules before it could warn you about them
- **[UNCOVERED]** - Fixed MDM and `managed-settings.json` rules, except `cleanupPeriodDays`, being ignored when server settings hold nothing valid; they can now stop startup (`sandbox.failIfUnavailable`)
- **[UNCOVERED]** - Fixed Vertex requests being refused since 2.1.340 when your credential file names your own token service; if they still are, set `CLAUDE_CODE_GOOGLE_CREDENTIAL_HOSTS` to its host in the environment
- **[UNCOVERED]** - Fixed Bedrock requests failing in the desktop app on networks that need a proxy, when your AWS profile assumes a role
- **[UNCOVERED]** - Fixed cloud sessions sometimes leaving a message unanswered, ignoring Stop, or bringing back a message that a rewind had removed
- **[UNCOVERED]** - Fixed Claude in Chrome switching to another session's browser, and saying that no browser is connected when the connection had stopped answering
- **[UNCOVERED]** - Fixed the terminal being left unusable when `claude attach` is killed, and the keyboard staying stuck after another program exits; pressing Enter now brings it back
- **[UNCOVERED]** - Fixed words like "down" or "escape" acting as keys in menus and questions when you type quickly or dictate
- **[UNCOVERED]** - Fixed fullscreen mode sometimes not copying the text you selected, and not following new output after you scroll to the bottom
- **[UNCOVERED]** - Fixed missing items in very long lists, tables inside lists showing as plain text, and Hindi, Bengali and similar text being cut at the right edge of the window
- **[UNCOVERED]** - Remote Control: Fixed the connection ending after one refused request, and Claude starting again by itself after you press Stop all tasks
- **[UNCOVERED]** - Remote Control: Fixed session titles changing after a reconnect, and new names not reaching VS Code or the Claude apps
- **[UNCOVERED]** - Remote Control: Fixed phones and the web not telling you when a safeguard switched the conversation to another model
- **[UNCOVERED]** - Windows: Fixed commands that Claude runs continuing after you quit the app, and background commands after you rewind
- **[UNCOVERED]** - Windows: Fixed folders that you trusted in VS Code being asked about again in a terminal, and the other way round
- **[UNCOVERED]** - Improved compaction speed: `/compact`, auto-compact and `/rewind` now write the summary directly, without a draft first
- **[UNCOVERED]** - Improved how quickly plugins load when you have many, especially on Windows
- **[UNCOVERED]** - Improved the agents view: while it's open, agents that have finished usually stay ready for up to 4 hours instead of one
- **[UNCOVERED]** - Improved plan approval: if you start typing while "Yes" is selected, your words now go to Claude as feedback
- **[UNCOVERED]** - Improved Linux and WSL: Claude Code now says why when the sandbox can't start
- **[UNCOVERED]** - Improved cloud sessions: Claude can now tell when your network settings blocked a site, so it's less likely to try other sites
- **[UNCOVERED]** - Improved managed settings: turning auto mode off for your organization now also applies to running sessions, soon after they next enter auto mode
- **[UNCOVERED]** - Changed sandboxed commands to no longer read saved SSH, cloud and similar logins by default; allow one with `sandbox.filesystem.allowRead`, or all with `sandbox.credentials.preset` set to `"none"`
- **[UNCOVERED]** - Changed for Claude Desktop admins: hiding saved logins is paused in Desktop, except with telemetry off, or on third-party providers where Claude Code's own settings turn on the sandbox
- **[UNCOVERED]** - Changed for Claude Desktop admins: to keep access, set `sandbox.credentials.preset` to `"none"` in managed settings; without `parentSettingsBehavior: "merge"`, any setting there turns the sandbox off
- **[UNCOVERED]** - Changed demo mode (`IS_DEMO`) and background sessions to ask for folder trust; to skip it, set `projects["<path>"].hasTrustDialogAccepted` to `true` in `~/.claude.json` (use `/` in Windows paths)
- **[UNCOVERED]** - Changed Claude to ask before it uses a worktree of another repository, such as a submodule, that you haven't trusted
- **[UNCOVERED]** - Changed `claude -p` to stop before continuing another account's or API key's session (rolling out). `--allow-account-switch` or `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` lets it continue
- **[UNCOVERED]** - Changed auto mode to tell Claude to stop only the programs it started, unless you ask it to stop another
- **[UNCOVERED]** - Changed claude.ai connectors that your organization limits: tools without a setting of their own now ask before every use
- **[UNCOVERED]** - Changed how MCP sign-in picks its local port: if your provider accepts only one port, set it with `--callback-port`
- **[UNCOVERED]** - Changed the "You should know" plugin to show notes less often
- **[UNCOVERED]** - Changed key hints in dialogs to lower case, such as `enter to confirm`; update any scripts that look for the old text
- **[UNCOVERED]** - Gateway: Changed the gateway to start with a warning, instead of not starting, when a `desktop` setting is one that Claude Desktop has removed
- **[UNCOVERED]** - Windows: Changed Bash to refuse most commands whose backslashes a `PreToolUse` hook doubled. Remove such a hook: since 2.1.340 it isn't needed, and it can make `rm` delete the wrong files
- **[UNCOVERED]** - Windows: Changed Bash commands to ask before they write, move or delete shortcuts (`.lnk`) and system files
- **[UNCOVERED]** - Self-hosted runner: Added `--health-host 127.0.0.1`, a `/readyz` page on the orchestrator, and metrics for refused model requests and for how sessions are released
- **[UNCOVERED]** - Self-hosted runner: Added startup warnings for hooks that can't run and host config that can't be read
- **[UNCOVERED]** - Self-hosted runner: Fixed sessions failing to start when Anthropic's API asked the runner to wait, when their tool lists were very long, and after some failed or leftover git fetches
- **[UNCOVERED]** - Self-hosted runner: Fixed all sessions ending when the runner ran out of open files, and sessions left running after the runner had an internal error
- **[UNCOVERED]** - Self-hosted runner: Fixed sessions' worktrees being deleted when the server or a proxy refused the session, and sessions picking up another conversation
- **[UNCOVERED]** - Self-hosted runner: Fixed the runner not exiting while a program that a post-session hook started still runs, and ignoring time limits and shutdowns when a hook prints without end
- **[UNCOVERED]** - Self-hosted runner: Changed the git commands that start a session; a `git` wrapper must allow new ones, such as `symbolic-ref`, `for-each-ref`, `version` and fetches into `refs/worktree/`
- **[UNCOVERED]** - Self-hosted runner: Changed how sessions with very long tool lists start: a wrapper script must pass on `--session-args-file`, `--sdk-url` and `CLAUDE_CONFIG_DIR`, and start this version or newer
- **[UNCOVERED]** - [VSCode] Fixed text in the message box being lost when a session reopens after a window reload, or when the Claude tab moves to another window
- **[UNCOVERED]** - [VSCode] Fixed chats and session history going missing when the open folder is the top of a Windows network share
- **[UNCOVERED]** - [VSCode] Fixed chats not starting on Amazon Bedrock when the AWS sign-in takes longer than a minute; its link and code now show while you wait
- **[UNCOVERED]** - [VSCode] Fixed pasted text over 50,000 characters being refused: up to about 150 KB is now attached
- **[UNCOVERED]** - [VSCode] Fixed "Something went wrong" errors when another extension or a page translator changes the chat's text
- **[UNCOVERED]** - [VSCode] Fixed new sessions starting at Extra high effort after you moved the effort slider up to Max
- **[UNCOVERED]** - [VSCode] Fixed `@terminal` mentions sending another terminal's output, or none
- **[UNCOVERED]** - [VSCode] Fixed links that open Claude Code cutting off or garbling their prompt
- **[UNCOVERED]** - [VSCode] Fixed Claude in the terminal not knowing which file is open until you click in it
- **[UNCOVERED]** - [VSCode] Fixed Claude continuing to run after you archive an idle chat from Session history
- **[UNCOVERED]** - [VSCode] Improved the speed of long chats, and of session history with many sessions
- **[UNCOVERED]** - [VSCode] Changed permission prompts and questions to leave the keyboard in the message box, so you can keep typing when one appears
- **[UNCOVERED]** - [VSCode] Changed chats to start only in folders that you trust, including your home folder
- **[UNCOVERED]** - [Claude Code on the web] Added automatic resuming of subagents after a cloud session restarts; you can still answer their permission prompts
- **[UNCOVERED]** - [Claude Code on the web] Fixed recurring scheduled tasks sometimes being skipped when their session couldn't start, and showing as finished while subagents were still working
- **[UNCOVERED]** - [Claude Code on the web] Fixed the working indicator and Stop button disappearing after you set a goal with `/goal`
- **[UNCOVERED]** - [Claude Code on the web] Improved the error when a session can't start in a self-hosted environment: it can now say that the repository couldn't be prepared or the branch or tag couldn't be found
- **[UNCOVERED]** - [Remote Control] Improved choosing where a new session starts at claude.ai/code: you now pick a computer first, then one of its folders
- **[UNCOVERED]** - [Claude Tag] Added a read-only level for github.com repositories in admin settings, so Claude can read a repository from Slack but can't push or comment
- **[UNCOVERED]** - [Code Review] Fixed placeholder names in angle brackets, such as an ID in a URL path, sometimes missing from review comments on GitHub

#### v2.1.340 — released 2026-12-08

- **[covered]** - Added warnings when a plugin that your organization set up can't be installed, and when `claude -p` can't save its transcript
  - Covered by: `cc-native/plugins-ecosystem/CC-plugin-packaging-research.md`
- **[covered]** - Fixed a `grep` or `diff` that was killed being reported as "No matches found" or "Files differ"
  - Covered by: `cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md`
- **[covered]** - Fixed `/logout` not being available on Bedrock, Vertex and Foundry in organizations managed in Anthropic's Enterprise Admin Console
  - Covered by: `cc-native/configuration/CC-model-provider-configuration.md`, `cc-native/configuration/CC-tools-inventory.md`
- **[covered]** - Self-hosted runner: Changed (breaking) sessions to use the cloud provider and sign-in command in `managed-settings.json`, on your cloud bill; before you update, delete any there that you don't want
  - Covered by: `cc-native/agents-skills/CC-skills-adoption-analysis.md`, `cc-native/configuration/CC-managed-settings-fleet-analysis.md`, `cc-native/context-memory/CC-memory-system-analysis.md`
- **[covered]** - [Remote Control] Fixed Open in Terminal and `/teleport` sometimes giving you a command that opens an empty session
  - Covered by: `cc-native/ci-remote/CC-cloud-sessions-analysis.md`, `cc-native/configuration/CC-changelog-feature-scan.md`, `cc-native/plugins-ecosystem/CC-cowork-skills-api-workflows.md`
- **[UNCOVERED]** - Added `lockedEffortLevel` to managed settings, so admins can lock the effort level for their organization
- **[UNCOVERED]** - Added Google sign-in in `/login` for organizations that use Vertex AI and are managed in Anthropic's Enterprise Admin Console; it's used instead of your own gcloud credentials
- **[UNCOVERED]** - Gateway: Added `managed.require_loaded_settings`, which refuses requests from people whose Claude Code hasn't loaded your organization's settings
- **[UNCOVERED]** - Gateway: Added sign-ins, and each request's IP address and user agent, to the audit events
- **[UNCOVERED]** - Gateway: Added startup warnings for four settings that Claude Desktop stops accepting on December 17, 2026, such as `chatTabEnabled`
- **[UNCOVERED]** - Fixed Claude Code crashing in Intel (x64) Linux containers on Macs with Apple silicon
- **[UNCOVERED]** - Fixed messages sometimes missing from a resumed conversation after Claude Code was killed in the middle of a response
- **[UNCOVERED]** - Fixed Claude Code hanging when git doesn't respond, such as when you quit, resume a session or use a worktree
- **[UNCOVERED]** - Fixed pasted text being lost when you paste twice in quick succession, and some garbled non-English characters
- **[UNCOVERED]** - Fixed a message you type at startup being taken as your answer to the question about Remote Control
- **[UNCOVERED]** - Fixed computer use not being available after you sign in until you restart Claude Code
- **[UNCOVERED]** - Fixed Code Mode sometimes closing questions and permission prompts before you could answer, and holding back your messages while a background agent was busy
- **[UNCOVERED]** - Fixed Code Mode stopping when it took over 20 seconds to read or edit a file; it now waits up to 5 minutes
- **[UNCOVERED]** - Fixed long waits with nothing on screen after an API error when telemetry is turned off
- **[UNCOVERED]** - Fixed auto mode refusing many actions that one of your hooks had changed
- **[UNCOVERED]** - Fixed MCP tools staying unavailable after a slow reply from a remote server, calls hanging after a bad reply, and results with many images being cut short
- **[UNCOVERED]** - Fixed HTTP hooks at `localhost` being refused on some computers, and SessionStart hooks' output not reaching Claude after you edit an earlier message in the desktop app
- **[UNCOVERED]** - Fixed artifacts that couldn't be published after `/clear`, a rewind or a fork, couldn't be opened after switching accounts, or were wrongly reported as missing
- **[UNCOVERED]** - Fixed `pkill` and `kill` commands that Claude runs sometimes crashing the desktop app or ending their own session
- **[UNCOVERED]** - Fixed Claude being told, in side chats and forks in the desktop app, that running background commands had stopped
- **[UNCOVERED]** - Fixed `/goal clear` doing nothing in the desktop app while Claude is working
- **[UNCOVERED]** - Fixed pressing Esc in a cloud session sometimes stopping background agents too
- **[UNCOVERED]** - Fixed messages to a running subagent being refused in organizations that turn on the security-guidance plugin
- **[UNCOVERED]** - Fixed some plugins being turned off by an update (regression in 2.1.339)
- **[UNCOVERED]** - Fixed `claude respawn --all` repeating shell commands that had already run, and leaving finished background sessions on the old version after an update
- **[UNCOVERED]** - Fixed Ctrl+C and Ctrl+D doing nothing at some prompts, such as the ones about Chrome and Remote Control
- **[UNCOVERED]** - Fixed a mistyped `maxEffortLevel` or `forceLoginMethod` in managed settings being ignored without a warning
- **[UNCOVERED]** - Fixed Claude Code crashing when `~/.claude.json` contains an invalid value
- **[UNCOVERED]** - Fixed Claude Code not starting when `NODE_OPTIONS` has `--inspect` in it
- **[UNCOVERED]** - Fixed workflows sometimes stopping with a "bad file descriptor" error
- **[UNCOVERED]** - Fixed a freeze when a long file or notebook cell is shown in a very narrow window
- **[UNCOVERED]** - Fixed descriptions of running commands not showing in Hindi, Thai and some other languages
- **[UNCOVERED]** - Remote Control: Fixed messages being lost when Claude Code closed or restarted before Claude had read them
- **[UNCOVERED]** - Windows: Fixed tools of local Python MCP servers hanging when they start another program, such as Git
- **[UNCOVERED]** - Windows: Fixed commands that hang or keep running after you stop them, on an unreachable network drive or over SSH
- **[UNCOVERED]** - Improved the speed of diffs for small edits in very large files
- **[UNCOVERED]** - Improved cloud scheduled tasks: if nobody answers when Claude asks to open a web page, it now searches for the page instead
- **[UNCOVERED]** - Windows: Improved memory use, by about a quarter for each session, and how quickly hooks start on Bedrock, Vertex and Foundry
- **[UNCOVERED]** - Changed accept edits mode to ask before every `mv`; headless, background and scheduled runs in that mode now need an allow rule such as `Bash(mv *)`
- **[UNCOVERED]** - Changed auto mode to block browser and simulator actions from MCP servers, such as Playwright clicks, when its safety check flags them, even if a rule allows them
- **[UNCOVERED]** - Changed computer use on macOS 15 or later to work in the background, so you can keep using your Mac; to go back, change "How Claude uses the apps you allow" in `/config`
- **[UNCOVERED]** - Changed Claude Code to usually stop when a Team or Enterprise login expires, instead of continuing on a saved Console sign-in
- **[UNCOVERED]** - Changed Remote Control to stop when the computer signs in to a different account, and in the desktop app to start without earlier messages that belong to another account
- **[UNCOVERED]** - Changed plugins from third-party marketplaces: most edits to a plugin's marketplace listing now reach you only with a new version or a reinstall
- **[UNCOVERED]** - Changed plugin downloads to fail when git can't apply an address rewrite (`insteadOf`) from your git template
- **[UNCOVERED]** - Changed skills, commands, and agents from a project or plugin to not load if the frontmatter at the top of their file is over 64 KB; `/status` names the file
- **[UNCOVERED]** - Changed Esc to also cancel a workflow that you asked to resume while Claude was working
- **[UNCOVERED]** - Changed the "You should know" plugin to ask why you dismissed a note only about one time in five
- **[UNCOVERED]** - Windows: Changed how Bash commands treat backslashes, to match Git Bash; check skills and instructions for commands with two backslashes in a row
- **[UNCOVERED]** - Self-hosted runner: Changed the orchestrator to delete the files it wrote to `--debug-dir` when it exits
- **[UNCOVERED]** - [VSCode] Fixed typed text being lost and clicks being ignored in the chat panel, and keyboard shortcuts acting on the open file after you answer a prompt
- **[UNCOVERED]** - [VSCode] Fixed the session list showing deleted sessions, and sometimes failing to load Web sessions
- **[UNCOVERED]** - [VSCode] Fixed suggested tasks starting in your default mode instead of the one their session uses
- **[UNCOVERED]** - [VSCode] Improved memory use, mostly in long sessions, and fixed a short freeze when a very long session opens
- **[UNCOVERED]** - [VSCode] Improved how quickly Claude Code first starts after you install the extension, on macOS 14 or later
- **[UNCOVERED]** - [VSCode] Improved the start screen in the new look: recent sessions now show which one needs your input
- **[UNCOVERED]** - [Claude Code on the web] Added live output for more commands in some cloud sessions, so you can follow them while they run
- **[UNCOVERED]** - [Claude Code on the web] Fixed Claude sometimes starting again just after you press Stop in a cloud session
- **[UNCOVERED]** - [Claude Code on the web] Fixed scheduled tasks for draft pull requests often not running, and one-time tasks missing from the Scheduled tasks page while they run
- **[UNCOVERED]** - [Claude Code on the web] Fixed the full output of long commands, and files in sessions without a repository, often not opening
- **[UNCOVERED]** - [Claude Code on the web] Fixed `/output-style` being refused in cloud and Remote Control sessions
- **[UNCOVERED]** - [Claude Code on the web] Improved files you have open: they now usually update while Claude edits them, not only when it finishes
- **[UNCOVERED]** - [Claude Code on the web] Improved cloud sessions to accept more images in one message
- **[UNCOVERED]** - [Claude Code on the web] Improved scheduled tasks that can't run because GitHub isn't connected: their page now usually says so
- **[UNCOVERED]** - [Claude Code on the web] Changed archiving an idle cloud session to usually skip the confirmation when background tasks are running; archiving can stop them
- **[UNCOVERED]** - [Remote Control] Fixed sessions seeming stuck while they wait for an answer that you can only give on your computer; they now say so (requires Claude Code v2.1.326 or later)
- **[UNCOVERED]** - [Remote Control] Fixed claude.ai/code showing a cost of $0.00 for terminal sessions, and hiding unchanged lines with no way to show them
- **[UNCOVERED]** - [Claude Tag] Added a record in the Compliance API, on Enterprise plans and with Slack IDs, when Claude is first added to or used in a Slack channel
- **[UNCOVERED]** - [Claude Tag] Fixed an environment's setup script running again for most new Slack threads, so Claude can often start sooner
- **[UNCOVERED]** - [Claude Tag] Fixed Claude sometimes being unable to use a channel's GitHub repositories when the environment has limited network access

#### v2.1.339 — released 2026-12-07

- **[covered]** - Added Haiku 5.5 to `/model` on Bedrock, Vertex and Foundry
  - Covered by: `cc-native/configuration/CC-model-provider-configuration.md`
- **[covered]** - Fixed `/btw` after a break making your next message pay for the whole conversation again; it now follows `promptCacheTtl`, not `subagentPromptCacheTtl`
  - Covered by: `cc-native/configuration/CC-env-vars-reference.md`
- **[covered]** - Fixed `~` not being expanded in some flags written with `=`, such as `--settings=~/settings.json` and `--debug-file=~/debug.log`
  - Covered by: `cc-native/configuration/CC-cli-reference.md`, `cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md`
- **[covered]** - Fixed `/code-review` showing "Invalid tool parameters" instead of accepting its findings when one had a label that was too long
  - Covered by: `cc-native/ci-remote/CC-github-actions-analysis.md`, `cc-native/configuration/CC-tools-inventory.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`
- **[covered]** - Windows: Fixed `.claude.json` being replaced with default settings when it was online-only in a cloud drive and could not be read
  - Covered by: `cc-native/configuration/CC-binary-architecture.md`, `cc-native/configuration/CC-tools-inventory.md`, `cc-native/sessions/CC-session-lifecycle-analysis.md`
- **[covered]** - Changed how `disableRemoteControl` is read: to get Remote Control back where it's now off, remove `disableRemoteControl: true` from your settings files
  - Covered by: `cc-native/ci-remote/CC-remote-control-analysis.md`
- **[covered]** - Changed open sessions to load newly installed plugins on their own, instead of asking or waiting for `/reload-plugins`
  - Covered by: `cc-native/agents-skills/CC-skills-adoption-analysis.md`, `cc-native/configuration/CC-changelog-feature-scan.md`
- **[covered]** - Changed how HTTP hooks are sent behind a company proxy with the Bash sandbox on; list each hook's host in `sandbox.network.allowedDomains`
  - Covered by: `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - Removed auto mode's one-time question before its first read outside the working directories; `permissions.blockReadsOutsideWorkingDirectories` still blocks such reads
  - Covered by: `cc-native/sandboxing/CC-sandboxing-analysis.md`
- **[covered]** - [VSCode] Fixed a message being lost when you stopped it while a `UserPromptSubmit` hook was running
  - Covered by: `cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`, `cc-native/configuration/CC-hooks-system-analysis.md`, `cc-native/plugins-ecosystem/CC-official-plugins-landscape.md`
- **[covered]** - [VSCode] Changed `/effort` without a level to open the model picker, which has the Effort slider
  - Covered by: `cc-native/agents-skills/CC-dynamic-workflows-analysis.md`, `cc-native/configuration/CC-env-vars-reference.md`, `cc-native/configuration/CC-model-provider-configuration.md`
- **[covered]** - [Claude Code on the web] Added Copy session ID to the session menu for cloud and Remote Control sessions
  - Covered by: `cc-native/agents-skills/CC-cross-session-messaging-analysis.md`, `cc-native/ci-remote/CC-remote-control-analysis.md`, `cc-native/configuration/CC-cli-reference.md`
- **[UNCOVERED]** - Added a prompt in the terminal before a conversation continues on a different account or organization than it started on, with options to exit, change login or continue in a copy
- **[UNCOVERED]** - Added a "don't ask again" choice to the "This session belongs to another account" dialog, and `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` to turn the dialog off (anthropics/claude-code#113656)
- **[UNCOVERED]** - Added Remote Control, `/background` and `/fork` to Code Mode
- **[UNCOVERED]** - Added View live output to running commands in Remote Control sessions
- **[UNCOVERED]** - Added a warning that auto mode's built-in safety check is ending, in sessions that connect to Anthropic directly or through a gateway and don't get the server-side check that replaces it
- **[UNCOVERED]** - Added a warning about what will change for hooks that edit tool input after auto mode's built-in safety check ends, for sessions that connect to Anthropic directly or through a gateway
- **[UNCOVERED]** - Mods: Added messages, tools and a `from` option to `$.model.complete` and `$.model.stream`; `from` continues a conversation from its cached prefix
- **[UNCOVERED]** - Self-hosted runner: Added a startup warning when the host config can't be copied; fix the cause before you next update
- **[UNCOVERED]** - Fixed worktrees being removed although work had just been saved in them, a workflow was running in them, or the session was launched in them
- **[UNCOVERED]** - Fixed Edit rewriting every line ending in files that mix CRLF and LF
- **[UNCOVERED]** - Fixed a partly shown reply disappearing when the connection drops and Claude can't finish it
- **[UNCOVERED]** - Fixed the first message after a pause, or after resuming a session, occasionally being sent twice and counted twice toward usage
- **[UNCOVERED]** - Fixed recurring scheduled tasks skipping a run after a resume or restart, and firing extra times on `*/11` and `*/55` minute schedules
- **[UNCOVERED]** - Fixed conversations not being saved on encrypted Linux home folders when the project path is long
- **[UNCOVERED]** - Fixed text that you paste, dictate or type in Japanese, Chinese or Korean at a permission prompt being lost: it now goes to your message
- **[UNCOVERED]** - Fixed Ctrl+C and Ctrl+D doing nothing at permission prompts, in MCP server forms and in `claude setup-token`: pressed twice, they now cancel or exit
- **[UNCOVERED]** - Fixed more menus, lists and forms ignoring keys and clicks just after they open, and background sessions on Windows doing the same
- **[UNCOVERED]** - Fixed a multi-line paste being sent line by line when a slow connection interrupts it
- **[UNCOVERED]** - Fixed Page Up skipping messages in a fullscreen session reopened after a compaction
- **[UNCOVERED]** - Fixed the mouse wheel scrolling lists and panels that the pointer isn't over in fullscreen
- **[UNCOVERED]** - Fixed a middle click pasting twice in fullscreen in the VS Code and JetBrains terminals on Linux
- **[UNCOVERED]** - Fixed Ctrl+B not moving a command to the background when pressed in the command's first seconds
- **[UNCOVERED]** - Fixed usage limit warnings that came too early on phones, and that never came in the terminal for Team and Enterprise members whose usage credits won't cover them
- **[UNCOVERED]** - Fixed numeric environment variables dropping a unit: `64k` now means 64000, and durations like `60s` are ignored instead of read as 60
- **[UNCOVERED]** - Fixed `/add-dir`, `/cd` and `/export` not accepting a quoted or dragged-in path
- **[UNCOVERED]** - Fixed `CLAUDE.md` imports of Markdown files not loading when a comma or period follows, and `@agent-name` mentions being ignored when a period follows
- **[UNCOVERED]** - Fixed the external editor not opening on macOS and Linux when `$EDITOR` or `$VISUAL` contains quotes
- **[UNCOVERED]** - Fixed MCP prompt commands splitting quoted arguments, and Claude not seeing images in failed MCP tool results
- **[UNCOVERED]** - Fixed artifact updates being refused when Claude sent edits to the page together with its other files
- **[UNCOVERED]** - Fixed Stop hooks receiving an earlier turn's reply in `last_assistant_message` when a turn ended with no text
- **[UNCOVERED]** - Fixed Claude not being told when a message it sent to another session on the same computer was lost because that session ended before reading it
- **[UNCOVERED]** - Fixed the desktop app's automatic "continue" after a restart, sleep or a usage limit showing as your own message on phones and claude.ai with Remote Control on
- **[UNCOVERED]** - Fixed Claude starting a reply by itself after you press Stop all tasks in a cloud session
- **[UNCOVERED]** - Remote Control: Fixed Changes and Create PR using the default branch instead of the branch the session's worktree was made from
- **[UNCOVERED]** - Remote Control: Fixed answers picked on a question card being lost when you typed the last answer as a message
- **[UNCOVERED]** - Remote Control: Fixed the goal set with `/goal` not showing when you follow a session on claude.ai/code
- **[UNCOVERED]** - Windows: Fixed worktrees being refused in VS Code; they now use the main checkout's trust, auto memory and MCP servers, so servers you added in a worktree must be added again
- **[UNCOVERED]** - Fixed `claude --bg` crashing on Windows when stdin is a named pipe that nothing has connected to; `-p` now warns there, and stream-json input exits with an error
- **[UNCOVERED]** - Self-hosted runner: Fixed running sessions ending when tokens couldn't be renewed for a few minutes, and sessions failing to start on SHA-256 git repositories
- **[UNCOVERED]** - Reverted the 2.1.337 fix for repeated refused requests in cloud sessions at a usage limit, because it could make Claude start again after you pressed Stop
- **[UNCOVERED]** - Improved subagent launches: Claude is now less likely to pick a costlier model than your session's without being asked
- **[UNCOVERED]** - Improved memory use, especially in folders with very many files, such as a home folder
- **[UNCOVERED]** - Improved Claude's multiple-choice questions: type on any option to answer in your own words, and Esc moves what you typed to the prompt
- **[UNCOVERED]** - Improved switching to auto mode during a reply when connected to Anthropic directly: fewer of its remaining edits and commands ask for approval
- **[UNCOVERED]** - Improved recovery on Vertex and Foundry when a server error cuts off a response: `claude -p` and subagents now wait between retries and retry up to the retry limit
- **[UNCOVERED]** - Changed the binaries for every platform to be compiled ahead of time; they ignore `BUN_INSPECT` and most `BUN_OPTIONS` flags, and on Linux and macOS need a stack limit of at least 540 KB
- **[UNCOVERED]** - Linux: Changed what Claude Code needs to start: it may fail to start with `vm.overcommit_memory=2`, at some `ulimit -d` values under 7 GB, or as x64 under Rosetta with its cache on
- **[UNCOVERED]** - Changed permission prompts and questions to wait while you have an unsent message: send, clear or stash it (Ctrl+S) to answer
- **[UNCOVERED]** - Changed Remote Control to ask in the terminal before it turns on by default; admins can still turn it on with `remoteControlAtStartup` in MDM or `managed-settings.json`
- **[UNCOVERED]** - Changed auto mode to ask you in more cases, instead of refusing, when its safety check can't run: about actions, and about new hosts that sandboxed commands try to reach
- **[UNCOVERED]** - Changed edits to a plugin loaded from a local marketplace folder to ask first in default and accept edits modes
- **[UNCOVERED]** - Changed `/plugin install <name>@<marketplace>` to install at user scope right away when you type it, instead of opening the details screen
- **[UNCOVERED]** - Changed resuming a Code Mode session where Code Mode is off: it usually moves to the ordinary tools for good instead of being refused
- **[UNCOVERED]** - Changed the question about your organization's managed settings at startup to open on "No, exit Claude Code"
- **[UNCOVERED]** - macOS: Changed computer use to require macOS 14 or later, and to refuse apps on the Claude desktop app's denied apps list
- **[UNCOVERED]** - Windows: Changed Claude Code's temp paths to long names where `%TEMP%` has a short (8.3) name; hooks and permission rules that name the short path should name the long one too
- **[UNCOVERED]** - Mods: Changed a mod's own code to run without a JIT, so heavy computation takes longer
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) `--trust-workspace false`: before you update, put the allow rules, folders (full paths), sandbox hosts and model that sessions need in the host's `settings.json`
- **[UNCOVERED]** - Self-hosted runner: Changed (breaking) how config mounted read-only from a Kubernetes ConfigMap or Secret is read: review its settings, rules, hooks and `env` before you update
- **[UNCOVERED]** - Self-hosted runner: Changed Kubernetes-mounted config: hook scripts need `defaultMode: 0755`, and a step that links or copies the config into sessions should add only the files that are absent
- **[UNCOVERED]** - Self-hosted runner: Changed how HTTP hooks are sent with `--proxy-authorization-*` and the Bash sandbox on; list each hook's host in `sandbox.network.allowedDomains`
- **[UNCOVERED]** - Self-hosted runner: Changed which variables a wrapper script must pass on: a fixed list now needs `SESSION_INGRESS_URL`, `CLAUDE_RUNNER_API_BASE_URL` and `CLAUDE_CODE_RUNNER_FORWARDER_ORIGIN`
- **[UNCOVERED]** - Removed option previews and the "Chat about this" row from Claude's questions in the terminal
- **[UNCOVERED]** - [VSCode] Changed new installs to start in the panel's new look; to go back, turn off `claudeCode.newLook` in the settings
- **[UNCOVERED]** - [VSCode] Added suggested tasks in the new look: Claude can suggest a follow-up, and one click starts it in a new session
- **[UNCOVERED]** - [VSCode] Added Find to the chat in the new look, with Ctrl+F (Cmd+F on macOS)
- **[UNCOVERED]** - [VSCode] Added a way for Claude to rename its session in the new look, when you ask or when the topic has clearly changed
- **[UNCOVERED]** - [VSCode] Added forms to the new look for answering MCP servers that ask for your input
- **[UNCOVERED]** - [VSCode] Added commands to the new look that switch to the next or previous session, and go to your next or previous prompt
- **[UNCOVERED]** - [VSCode] Fixed most cases of Claude's edit missing from an open file, or lost at the next save, when you type in the file while Claude asks to edit it
- **[UNCOVERED]** - [VSCode] Fixed both sides of a merge conflict being lost from the file when Claude reads it while VS Code's merge editor is open
- **[UNCOVERED]** - [VSCode] Fixed losing queued messages when the window reloads (they come back unsent), answers you'd begun when you switch sessions, and Claude's unfinished reply when you close its tab
- **[UNCOVERED]** - [VSCode] Fixed queued messages being lost when Claude Code stops unexpectedly, and messages staying unsent after you trust a folder
- **[UNCOVERED]** - [VSCode] Fixed chat tabs not coming back when the window reloads after a lost remote connection or a crash: a notification now offers to reopen them
- **[UNCOVERED]** - [VSCode] Fixed most cases of Claude Code not starting when another extension uses the same command names
- **[UNCOVERED]** - [VSCode] Fixed open chats failing after an update removed the version that the window was running
- **[UNCOVERED]** - [VSCode] Fixed an error in one permission prompt or dialog making the whole chat panel unusable until a reload
- **[UNCOVERED]** - [VSCode] Fixed typed text being lost or landing in the editor after picking a model or mode, closing the session history or opening Claude's side bar in a new window
- **[UNCOVERED]** - [VSCode] Fixed most cases of Claude's proposed edit taking the keyboard from the file you're typing in
- **[UNCOVERED]** - [VSCode] Fixed permission prompts ignoring clicks in their first half second, and losing words typed on them when you chose Yes or pressed Esc
- **[UNCOVERED]** - [VSCode] Fixed a permission request showing beside another session's diff or plan
- **[UNCOVERED]** - [VSCode] Fixed proposed diffs: accepting one change also marked others with the same text as accepted, and, in the new look, closing the tab declined the edit
- **[UNCOVERED]** - [VSCode] Fixed replies in remote windows (SSH, WSL, dev containers) appearing only once complete; they now show as Claude writes
- **[UNCOVERED]** - [VSCode] Fixed `localhost` links in remote windows opening the port of your own computer instead of the forwarded one
- **[UNCOVERED]** - [VSCode] Fixed sessions missing from the session list: those that Claude moved into a worktree, and those that only got messages from other sessions
- **[UNCOVERED]** - [VSCode] Fixed Rewind listing only the latest prompts in long sessions, and Fork and Rewind dropping a prompt's images and files
- **[UNCOVERED]** - [VSCode] Fixed cloud sessions having no Cancel button while they load, and not showing a question that waits for your answer when you open them
- **[UNCOVERED]** - [VSCode] Fixed Remote Control ending when the window reloads, and finished replies showing as still working for a few seconds while it's on
- **[UNCOVERED]** - [VSCode] Fixed file links in replies opening the same-named file of another workspace folder, or saying a file was moved or deleted when it's in an agent's worktree
- **[UNCOVERED]** - [VSCode] Fixed background agents that keep running after `/clear` filling the new chat with their steps and missing from the agent map
- **[UNCOVERED]** - [VSCode] Fixed spreadsheet cells pasting as a picture, attached `.jsonl`, `.tf` and other text files being refused, and attached CSV files from Excel on Windows losing accented letters
- **[UNCOVERED]** - [VSCode] Fixed the @ file menu missing files in other workspace folders, and missing files and folders when ripgrep is not installed
- **[UNCOVERED]** - [VSCode] Fixed voice dictation stopping right after a slow press of the microphone, and losing your words if you stopped while Claude Code was starting
- **[UNCOVERED]** - [VSCode] Fixed dictation tools and Shift+Insert inserting nothing into Claude Code in the integrated terminal on Windows
- **[UNCOVERED]** - [VSCode] Fixed Shift+Tab sticking when Bypass permissions can't be switched on, and allow rules that auto mode turns off missing from the Permission rules dialog
- **[UNCOVERED]** - [VSCode] Fixed long formulas and matrices in replies showing as typed code, and numbered lists showing other numbers than Claude wrote
- **[UNCOVERED]** - [VSCode] Improved the @ file list in the new look: it now lists files outside the workspace for paths such as `@~/` and `@../`, and finds names with spaces
- **[UNCOVERED]** - [VSCode] Improved the session list in the new look: search also finds text in messages, and the menus have Delete for sessions and Archive Sessions for groups
- **[UNCOVERED]** - [VSCode] Improved startup: the message box of a new or reopened session appears sooner while other extensions are starting
- **[UNCOVERED]** - [VSCode] Improved speed when Claude edits a file and then runs a command: the command often no longer waits for the editor to look for problems
- **[UNCOVERED]** - [VSCode] Changed rewinding a session in the new look to continue in the same tab, with the later messages in an archived copy
- **[UNCOVERED]** - [VSCode] Changed the Up key in the new look to keep your draft instead of replacing it with an earlier prompt
- **[UNCOVERED]** - [VSCode] Changed the shortcut that focuses Claude to work from the terminal too. On Windows, programs in the terminal no longer receive Alt+Y
- **[UNCOVERED]** - [Claude Code on the web] Fixed some cloud sessions failing to start on repositories that use Git's SHA-256 object format
- **[UNCOVERED]** - [Claude Code on the web] Fixed some cloud sessions failing to reopen when the branch they started from had been deleted; they now start on the session's own branch if it was pushed
- **[UNCOVERED]** - [Claude Code on the web] Fixed some scheduled task runs triggered by a new pull request failing to start when the pull request couldn't yet be fetched from GitHub; the fetch is now retried
- **[UNCOVERED]** - [Claude Code on the web] Fixed the scheduled task form offering Add cloud environment in organizations that hide Anthropic-hosted environments, where saving the new environment failed
- **[UNCOVERED]** - [Claude Code on the web] Fixed Claude being unable to add a repository named .github to most running cloud sessions
- **[UNCOVERED]** - [Claude Code on the web] Improved the error when a cloud session can't clone a GitHub repository: it can now name single sign-on, an IP allow list or a missing GitHub connection as the cause
- **[UNCOVERED]** - [Remote Control] Added a folder picker for new sessions at claude.ai/code, to start in a subfolder of the one `claude remote-control` runs in (requires Claude Code v2.1.334 or later)
- **[UNCOVERED]** - [Claude Tag] Fixed members with the Claude Tag Admin permission getting "Couldn't load scheduled work" on the Activity page; they can now see, pause, resume and delete channels' scheduled tasks

---
_Generated by `.github/scripts/changelog-compare.py`_
## Native Sources Monitor Report

Sources checked: **3**

### anthropic-blog

- Source: Anthropic Blog — announcements and product updates
- Entries fetched: 29
- New uncovered: 0

### cc-issues-enhancement

- Source: CC GitHub Issues labeled 'enhancement'
- Entries fetched: 300
- New uncovered: 8

| Entry | Section | Description |
|-------|---------|-------------|
| Gut gedacht, aber mir fehlt hier die Vorlesefunktion und die | GitHub Issues (enhancement) | **What happened** Gut gedacht, aber mir fehlt hier die Vorlesefunktion und die A |
| Sono un artigiano e gestisco tutta l'azienda con Claude: cin | GitHub Issues (enhancement) | **What happened** Sono un artigiano e gestisco tutta l'azienda con Claude: cinqu |
| En los hilos de proyecto no está disponible AskUserQuestion. | GitHub Issues (enhancement) | **What happened** En los hilos de proyecto no está disponible AskUserQuestion. U |
| Preferirei che le nelle risposte usasse piú grafici | GitHub Issues (enhancement) | **What happened** Preferirei che le nelle risposte usasse piú grafici o comunque |
| Das neue Layout für Projekte ist noch etwas gewöhnungsbedürf | GitHub Issues (enhancement) | **What happened** Das neue Layout für Projekte ist noch etwas gewöhnungsbedürfti |
| CRIAR URGENTE CRÉDITO IGUAL AO CHATGPT DE PAGAR R$ 2.500,00  | GitHub Issues (enhancement) | **What happened** CRIAR URGENTE CRÉDITO IGUAL AO CHATGPT DE PAGAR R$ 2.500,00 UM |
| Le mode coordinateur se conduit en concepteur irrespectueux  | GitHub Issues (enhancement) | **What happened** Dans un système organisé, le mode Coordinateur se conduit en é |
| Sugestão: quando uma tarefa do Claude Code termina, fica par | GitHub Issues (enhancement) | **What happened** Sugestão: quando uma tarefa do Claude Code termina, fica parad |

### cc-discussions-feature-request

- Source: CC GitHub Discussions in feature-request category
- Entries fetched: 0
- New uncovered: 0

---
Total new uncovered entries: **8**

_Generated by `.github/scripts/native-sources-monitor.py`_
