# Orca CLI 1.4.328 · Windows

464 registered command paths across 52 top-level names, plus 16 aliases. Each command links to captured --help and its pinned source definition. Aliases share their canonical definition. Help confirms syntax only. Check the target runtime before use.

[Orchestration field guide](ORCHESTRATION.md) · [Community findings](COMMUNITY.md) · [Build](build.json) · [Registry](registry.json) · [Release](https://github.com/stablyai/orca/releases/tag/v1.4.328) · [MIT license](github/LICENSE)

[Registry and help comparison](FLAGS.md)

[Runtime source notes](runtime-reference/README.md) · [Additional help](#additional-help) · [Compared with 1.4.327](changes.json)

These registered names are absent as standalone terms from the orchestration guide. deny, gate-create, gate-list, gate-resolve, request-show, run-current, run-list, run-show. Private process entry points and arguments delegated to other programs are outside this inventory.

## Bundled guides

- [jira-tickets](guides/jira-tickets/full.md) · [compact](guides/jira-tickets/compact.md) · 0 references

- [linear-tickets](guides/linear-tickets/full.md) · [compact](guides/linear-tickets/compact.md) · 0 references

- [orca-cli](guides/orca-cli/full.md) · [compact](guides/orca-cli/compact.md) · 18 references

- [orca-computer-use](guides/orca-computer-use/full.md) · [compact](guides/orca-computer-use/compact.md) · 0 references

- [orca-emulator](guides/orca-emulator/full.md) · [compact](guides/orca-emulator/compact.md) · 0 references

- [orca-emulator-android](guides/orca-emulator-android/full.md) · [compact](guides/orca-emulator-android/compact.md) · 0 references

- [orca-jira](guides/orca-jira/full.md) · [compact](guides/orca-jira/compact.md) · 0 references

- [orca-linear](guides/orca-linear/full.md) · [compact](guides/orca-linear/compact.md) · 0 references

- [orca-per-workspace-env](guides/orca-per-workspace-env/full.md) · [compact](guides/orca-per-workspace-env/compact.md) · 5 references

- [orca-plugin-authoring](guides/orca-plugin-authoring/full.md) · [compact](guides/orca-plugin-authoring/compact.md) · 8 references

- [orchestration](guides/orchestration/full.md) · [compact](guides/orchestration/compact.md) · 7 references

## account

- [account add](help/account__add.txt) — Add a managed agent account by signing in on this Orca host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/account.ts#L7)

- [account list](help/account__list.txt) — List managed agent accounts on this Orca host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/account.ts#L32)

- [account rm](help/account__rm.txt) — Remove a managed agent account and its private data · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/account.ts#L61)

- [account remove](help/account__remove.txt) — alias of account rm · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/account.ts#L61)

- [account select](help/account__select.txt) — Select the account new agent launches use on this Orca host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/account.ts#L44)

## agent

- [agent hooks off](help/agent__hooks__off.txt) — Disable Orca-managed agent status hooks and remove local hook entries · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-hooks.ts#L24)

- [agent hooks on](help/agent__hooks__on.txt) — Enable Orca-managed agent status hooks · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-hooks.ts#L31)

- [agent hooks prepare-codex](help/agent__hooks__prepare-codex.txt) — Prepare a WSL pane's Orca-managed Codex home before a shell launch · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-hooks.ts#L7)

- [agent hooks status](help/agent__hooks__status.txt) — Show whether Orca-managed agent status hooks are enabled locally and on SSH hosts · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-hooks.ts#L13)

- [agent installed](help/agent__installed.txt) — List the agent CLIs installed on this host, with the IDs --agent takes · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-launch.ts#L40)

- [agent launch](help/agent__launch.txt) — Start an agent in an existing workspace, as a chat or a terminal · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-launch.ts#L6)

- [agent list](help/agent__list.txt) — List agents, chats and terminals, with their Orca session IDs · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-conversations.ts#L6)

- [agent models](help/agent__models.txt) — List the provider model IDs installed agents can use at launch · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-launch.ts#L56)

- [agent read](help/agent__read.txt) — Read what an agent said, by its Orca session ID · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-conversations.ts#L38)

- [agent send](help/agent__send.txt) — Send a message to a chat agent, by its Orca session ID · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-conversations.ts#L56)

- [agent show](help/agent__show.txt) — Show where an agent is, by its Orca session ID · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-conversations.ts#L25)

- [agent wait](help/agent__wait.txt) — Wait for the turn that took an `agent send` message to end · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/agent-conversations.ts#L74)

## agent-context

- [agent-context](help/agent-context.txt) — Print the machine-readable command schema for agents · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/introspection.ts#L6)

## artifacts

- [artifacts delete](help/artifacts__delete.txt) — Delete an artifact owned by the signed-in Orca account · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/artifacts.ts#L44)

- [artifacts rm](help/artifacts__rm.txt) — alias of artifacts delete · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/artifacts.ts#L44)

- [artifacts list](help/artifacts__list.txt) — List artifacts owned by the signed-in Orca account · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/artifacts.ts#L38)

- [artifacts share](help/artifacts__share.txt) — Share an HTML or Markdown file with your Orca account · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/artifacts.ts#L13)

- [artifacts unshare](help/artifacts__unshare.txt) — Delete the artifact associated with a previously shared file · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/artifacts.ts#L30)

- [artifacts update](help/artifacts__update.txt) — Update a file previously shared from this Orca profile · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/artifacts.ts#L22)

## auth

- [auth login](help/auth__login.txt) — Sign this host's Orca in to your Orca account · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/auth.ts#L7)

- [auth logout](help/auth__logout.txt) — Sign this host's Orca out of its Orca account · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/auth.ts#L27)

- [auth status](help/auth__status.txt) — Show which Orca account this host's Orca is signed in to · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/auth.ts#L19)

## automations

- [automations cancel-run](help/automations__cancel-run.txt) — Cancel an automation run Orca still shows as running · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L226)

- [automations create](help/automations__create.txt) — Create a scheduled Orca automation · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L43)

- [automations edit](help/automations__edit.txt) — Edit an Orca automation · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L136)

- [automations list](help/automations__list.txt) — List scheduled Orca automations · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L26)

- [automations remove](help/automations__remove.txt) — Remove an Orca automation and its run history · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L198)

- [automations delete](help/automations__delete.txt) — alias of automations remove · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L198)

- [automations run](help/automations__run.txt) — Run an Orca automation now · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L209)

- [automations runs](help/automations__runs.txt) — List automation run history · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L239)

- [automations show](help/automations__show.txt) — Show one Orca automation · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L34)

- [automations trigger-options](help/automations__trigger-options.txt) — List the events a bot automation can start on · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L186)

- [automations watch-pr](help/automations__watch-pr.txt) — Wait on a pull request until its next step is due · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/automations.ts#L105)

## bot

- [bot asks](help/bot__asks.txt) — List your newest asks: pending, answered-delivered, answered, answered-not-delivered or cancelled:<cause> · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L92)

- [bot chats](help/bot__chats.txt) — List a bot's chats: each one's id, title, last activity, and what it was last asked and said · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L77)

- [bot chats close](help/bot__chats__close.txt) — Close chats a bot is done with; their history stays and they can be opened again · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-chats-close.ts#L5)

- [bot chats open](help/bot__chats__open.txt) — Open one of a bot's chats in its tab bar, by the id `orca bot chats` prints · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L100)

- [bot composio events](help/bot__composio__events.txt) — Put the card in this bot's chat that sends a Composio trigger's events to one of its webhooks · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-composio.ts#L17)

- [bot composio setup](help/bot__composio__setup.txt) — Put the next Composio setup card in this bot's chat: the owner's key, then the app's sign-in · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-composio.ts#L6)

- [bot connectors](help/bot__connectors.txt) — Show, per service, which tool to use, who it acts as, whether it is signed in, and where this bot is · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L146)

- [bot create](help/bot__create.txt) — Propose a new bot to your owner as a card in your chat; it is created only when they accept · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L10)

- [bot google-setup answer](help/bot__google-setup__answer.txt) — Record what the person typed as their answer to a setup card, so the card locks to it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-google-setup.ts#L69)

- [bot google-setup done](help/bot__google-setup__done.txt) — Finish Google setup once the owner has signed in with the new app · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-google-setup.ts#L82)

- [bot google-setup fail](help/bot__google-setup__fail.txt) — End Google setup when it can't go on, with why · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-google-setup.ts#L91)

- [bot google-setup need-user](help/bot__google-setup__need-user.txt) — Hand a step to the person, with what they need to do · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-google-setup.ts#L48)

- [bot google-setup set](help/bot__google-setup__set.txt) — Record the account, work or personal, the project id, the services, or the page · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-google-setup.ts#L59)

- [bot google-setup show](help/bot__google-setup__show.txt) — Show this bot's Google setup: path, each step and who did it, and the owner's answers · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-google-setup.ts#L11)

- [bot google-setup start](help/bot__google-setup__start.txt) — Start Google setup for this bot, or pick up the one already running · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-google-setup.ts#L22)

- [bot google-setup step](help/bot__google-setup__step.txt) — Mark a setup step active, done, skipped or failed · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-google-setup.ts#L35)

- [bot import done](help/bot__import__done.txt) — Show your owner what an import brought over, as a summary card in your chat · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L193)

- [bot import plan](help/bot__import__plan.txt) — Show your owner your plan for bringing a bot over from another app, as a card in your chat · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L182)

- [bot import read](help/bot__import__read.txt) — Read another app's file for an import, with anything that looks like a secret left out · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L170)

- [bot import sources](help/bot__import__sources.txt) — List the bots OpenClaw, Hermes and OpenBot keep on this computer, and their folders · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L163)

- [bot list](help/bot__list.txt) — List the bots you can reach, what each is for, and the address that reaches it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L42)

- [bot post](help/bot__post.txt) — Post a message to this bot's owner in their paired Feishu, Telegram or iMessage DM · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-post.ts#L7)

- [bot reply](help/bot__reply.txt) — Answer, as this bot, in the issue, pull request or thread that woke this run · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-reply.ts#L11)

- [bot set](help/bot__set.txt) — Set an existing bot’s default agent, model or reasoning effort, or how it works · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L53)

- [bot tools](help/bot__tools.txt) — List a bot's own tools (MCP servers) and the ones it gets from your Claude Code or Codex · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L202)

- [bot tools add](help/bot__tools__add.txt) — Give a bot a tool of its own: an MCP server by its URL or the command that starts it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L212)

- [bot tools connect](help/bot__tools__connect.txt) — Sign one of a bot's own tools in, in the browser · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L230)

- [bot tools rm](help/bot__tools__rm.txt) — Remove one of a bot's own tools · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L223)

## browser

- [browser back](help/browser__back.txt) — Navigate back in browser history · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L101)

- [browser capture start](help/browser__capture__start.txt) — Start capturing console and network events · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L85)

- [browser capture stop](help/browser__capture__stop.txt) — Stop capturing console and network events · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L92)

- [browser check](help/browser__check.txt) — Check a checkbox/radio by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L148)

- [browser clear](help/browser__clear.txt) — Clear an input element by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L172)

- [browser click](help/browser__click.txt) — Click a browser element by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L51)

- [browser clipboard read](help/browser__clipboard__read.txt) — Read clipboard contents · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L208)

- [browser clipboard write](help/browser__clipboard__write.txt) — Write text to clipboard · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L215)

- [browser console](help/browser__console.txt) — Show captured console log entries · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L99)

- [browser cookie delete](help/browser__cookie__delete.txt) — Delete a cookie by name · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L37)

- [browser cookie get](help/browser__cookie__get.txt) — Get cookies for the active tab (optionally filter by URL) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L10)

- [browser cookie import](help/browser__cookie__import.txt) — Import site cookies from another browser into an Orca profile · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-cookie-import.ts#L13)

- [browser cookie refresh](help/browser__cookie__refresh.txt) — Refresh previously imported site cookies from their source browser · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-cookie-import.ts#L25)

- [browser cookie set](help/browser__cookie__set.txt) — Set a cookie · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L17)

- [browser cookie sources](help/browser__cookie__sources.txt) — List installed browsers and profiles available for cookie import · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-cookie-import.ts#L6)

- [browser dblclick](help/browser__dblclick.txt) — Double-click element by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L113)

- [browser dialog accept](help/browser__dialog__accept.txt) — Accept a browser dialog · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L222)

- [browser dialog dismiss](help/browser__dialog__dismiss.txt) — Dismiss a browser dialog · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L229)

- [browser download](help/browser__download.txt) — Download a file by clicking a selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L282)

- [browser drag](help/browser__drag.txt) — Drag from one element to another · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L217)

- [browser eval](help/browser__eval.txt) — Evaluate JavaScript in the browser page context · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L115)

- [browser exec](help/browser__exec.txt) — Run any agent-browser command against the active browser tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L302)

- [browser extension list](help/browser__extension__list.txt) — List installed browser extensions and their enabled state · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-extension.ts#L6)

- [browser extension reload](help/browser__extension__reload.txt) — Reload an installed unpacked browser extension · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-extension.ts#L14)

- [browser fill](help/browser__fill.txt) — Clear and fill a browser input by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L62)

- [browser find](help/browser__find.txt) — Find element by semantic locator and perform action · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L159)

- [browser focus](help/browser__focus.txt) — Focus a browser element by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L164)

- [browser forward](help/browser__forward.txt) — Navigate forward in browser history · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L121)

- [browser full-screenshot](help/browser__full-screenshot.txt) — Save a full-page screenshot (beyond viewport) and print its path · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L202)

- [browser geolocation](help/browser__geolocation.txt) — Override browser geolocation · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L56)

- [browser get](help/browser__get.txt) — Get element property (text, html, value, url, title, count, box) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L136)

- [browser goto](help/browser__goto.txt) — Navigate the active browser tab to a URL · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L94)

- [browser highlight](help/browser__highlight.txt) — Highlight an element by selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L289)

- [browser hover](help/browser__hover.txt) — Hover over a browser element by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L209)

- [browser identity get](help/browser__identity__get.txt) — Show the browser identity configured on this Orca host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-identity.ts#L6)

- [browser identity show](help/browser__identity__show.txt) — alias of browser identity get · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-identity.ts#L6)

- [browser identity set](help/browser__identity__set.txt) — Choose the browser identity for pages this Orca host renders · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-identity.ts#L13)

- [browser inserttext](help/browser__inserttext.txt) — Insert text without key events · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L152)

- [browser intercept disable](help/browser__intercept__disable.txt) — Disable request interception · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L71)

- [browser intercept enable](help/browser__intercept__enable.txt) — Enable request interception (pause matching requests) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L64)

- [browser intercept list](help/browser__intercept__list.txt) — List paused (intercepted) requests · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L78)

- [browser is](help/browser__is.txt) — Check element state (visible, enabled, checked) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L144)

- [browser keypress](help/browser__keypress.txt) — Press a key (Enter, Tab, Escape, ArrowDown, etc.) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L188)

- [browser mouse click](help/browser__mouse__click.txt) — Click at viewport CSS pixel coordinates · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-mouse.ts#L7)

- [browser mouse down](help/browser__mouse__down.txt) — Press mouse button (optionally at viewport CSS pixel x,y coordinates) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-mouse.ts#L28)

- [browser mouse move](help/browser__mouse__move.txt) — Move mouse to viewport CSS pixel x,y coordinates · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-mouse.ts#L18)

- [browser mouse up](help/browser__mouse__up.txt) — Release mouse button (optionally at viewport CSS pixel x,y coordinates) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-mouse.ts#L39)

- [browser mouse wheel](help/browser__mouse__wheel.txt) — Scroll wheel · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-mouse.ts#L50)

- [browser network](help/browser__network.txt) — Show captured network requests · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L106)

- [browser pdf](help/browser__pdf.txt) — Save the active browser tab as a PDF and print its path · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L195)

- [browser reload](help/browser__reload.txt) — Reload the active browser tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L108)

- [browser screenshot](help/browser__screenshot.txt) — Save a viewport screenshot of the active browser tab and print its path · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L40)

- [browser scroll](help/browser__scroll.txt) — Scroll the browser viewport · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L86)

- [browser scrollintoview](help/browser__scrollintoview.txt) — Scroll element into view · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L128)

- [browser select](help/browser__select.txt) — Select a dropdown option by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L78)

- [browser select-all](help/browser__select-all.txt) — Select all text in an input by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L180)

- [browser set credentials](help/browser__set__credentials.txt) — Set HTTP auth credentials · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L191)

- [browser set device](help/browser__set__device.txt) — Emulate a device · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L167)

- [browser set headers](help/browser__set__headers.txt) — Set extra HTTP headers · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L184)

- [browser set media](help/browser__set__media.txt) — Set color scheme and reduced motion preferences (omitted ones reset to no preference) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L199)

- [browser set offline](help/browser__set__offline.txt) — Toggle offline mode · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L174)

- [browser snapshot](help/browser__snapshot.txt) — Capture an accessibility snapshot of the active browser tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L18)

- [browser storage local clear](help/browser__storage__local__clear.txt) — Clear all localStorage · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L251)

- [browser storage local get](help/browser__storage__local__get.txt) — Get a localStorage value by key · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L236)

- [browser storage local set](help/browser__storage__local__set.txt) — Set a localStorage value · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L243)

- [browser storage session clear](help/browser__storage__session__clear.txt) — Clear all sessionStorage · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L274)

- [browser storage session get](help/browser__storage__session__get.txt) — Get a sessionStorage value by key · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L259)

- [browser storage session set](help/browser__storage__session__set.txt) — Set a sessionStorage value · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L266)

- [browser tab annotations](help/browser__tab__annotations.txt) — Show the notes the user left on a browser tab and hasn't sent yet · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L250)

- [browser tab close](help/browser__tab__close.txt) — Close a browser tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L294)

- [browser tab create](help/browser__tab__create.txt) — Create a new browser tab in the current worktree · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L272)

- [browser tab current](help/browser__tab__current.txt) — Show the current browser tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L257)

- [browser tab list](help/browser__tab__list.txt) — List open browser tabs · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L233)

- [browser tab profile clone](help/browser__tab__profile__clone.txt) — Clone a browser tab into a different browser profile · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-tab-profile.ts#L58)

- [browser tab profile create](help/browser__tab__profile__create.txt) — Create a browser session profile for browser tabs · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-tab-profile.ts#L14)

- [browser tab profile delete](help/browser__tab__profile__delete.txt) — Delete a browser session profile used by browser tabs · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-tab-profile.ts#L21)

- [browser tab profile list](help/browser__tab__profile__list.txt) — List browser session profiles available to browser tabs · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-tab-profile.ts#L7)

- [browser tab profile set](help/browser__tab__profile__set.txt) — Switch a browser tab to a different browser profile · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-tab-profile.ts#L36)

- [browser tab profile set-default](help/browser__tab__profile__set-default.txt) — Set the default browser profile for new tabs · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-tab-profile.ts#L29)

- [browser tab profile show](help/browser__tab__profile__show.txt) — Show the browser profile bound to a tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-tab-profile.ts#L44)

- [browser tab profile use-default](help/browser__tab__profile__use-default.txt) — Switch a browser tab back to the default browser profile · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-tab-profile.ts#L51)

- [browser tab show](help/browser__tab__show.txt) — Show one browser tab by page id · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L243)

- [browser tab switch](help/browser__tab__switch.txt) — Switch the active browser tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L264)

- [browser type](help/browser__type.txt) — Type text at the current browser focus · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L71)

- [browser uncheck](help/browser__uncheck.txt) — Uncheck a checkbox/radio by ref or CSS/XPath selector · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L156)

- [browser upload](help/browser__upload.txt) — Upload files to a file input, or to the one a picker button opens · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L225)

- [browser viewport](help/browser__viewport.txt) — Set browser viewport size; it holds across loads and pane resizes until --reset · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-advanced.ts#L47)

- [browser wait](help/browser__wait.txt) — Wait for element, text, URL, load state, JS condition, or timeout · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L127)

## calendar

- [calendar create](help/calendar__create.txt) — Create a calendar event, optionally with guests and a Meet link · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L116)

- [calendar delete](help/calendar__delete.txt) — Cancel a calendar event, or take it off this calendar · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L195)

- [calendar rm](help/calendar__rm.txt) — alias of calendar delete · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L195)

- [calendar get](help/calendar__get.txt) — Show one calendar event in full: people and replies, description, Meet link · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-read.ts#L69)

- [calendar show](help/calendar__show.txt) — alias of calendar get · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-read.ts#L69)

- [calendar list](help/calendar__list.txt) — List calendar events (today and tomorrow by default), or your calendars · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-read.ts#L49)

- [calendar respond](help/calendar__respond.txt) — Answer an invitation: accept, decline or maybe · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L212)

- [calendar suggest-time](help/calendar__suggest-time.txt) — Find free times for you and other people · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L223)

- [calendar update](help/calendar__update.txt) — Change a calendar event: time, title, place, guests, Meet link · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L153)

## chat

- [chat rename](help/chat__rename.txt) — Rename a chat tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/chat.ts#L6)

## claude-teams

- [claude-teams](help/claude-teams.txt) — Start Claude Code Agent Teams in the current Orca terminal · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L48)

## computer

- [computer capabilities](help/computer__capabilities.txt) — Show computer-use provider capabilities · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L23)

- [computer click](help/computer__click.txt) — Click an app element or window coordinate, optionally with modifiers · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L96)

- [computer drag](help/computer__drag.txt) — Drag between app elements or window coordinates · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L128)

- [computer get-app-state](help/computer__get-app-state.txt) — Capture a compact accessibility snapshot of an app · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L68)

- [computer hotkey](help/computer__hotkey.txt) — Press a platform-aware key combination · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L160)

- [computer launch-app](help/computer__launch-app.txt) — Start a closed app without taking the foreground · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L48)

- [computer list-apps](help/computer__list-apps.txt) — List running apps available to computer-use · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L30)

- [computer list-windows](help/computer__list-windows.txt) — List windows for an app available to computer-use · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L61)

- [computer paste-text](help/computer__paste-text.txt) — Paste exact text at the current app focus · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L171)

- [computer perform-secondary-action](help/computer__perform-secondary-action.txt) — Perform an advertised secondary accessibility action · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L112)

- [computer permissions](help/computer__permissions.txt) — Open computer-use permission setup · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L37)

- [computer press-key](help/computer__press-key.txt) — Press a single key such as Return or Escape · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L152)

- [computer scroll](help/computer__scroll.txt) — Scroll an app element or window coordinate · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L120)

- [computer set-value](help/computer__set-value.txt) — Set the value of a settable app element · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L179)

- [computer type-text](help/computer__type-text.txt) — Type literal text at the current app focus or into an element · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L144)

- [computer wait](help/computer__wait.txt) — Wait until an app shows text, enables a control, or opens a window · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/computer.ts#L76)

## contacts

- [contacts find](help/contacts__find.txt) — Look a person’s email up by name · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-read.ts#L80)

## diagnostics

- [diagnostics memory](help/diagnostics__memory.txt) — Collect a memory snapshot for Orca and managed terminals · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/diagnostics.ts#L6)

## discord

- [discord read](help/discord__read.txt) — Read recent messages in a Discord channel, thread, or DM, oldest first · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/discord.ts#L13)

## docs

- [docs append](help/docs__append.txt) — Add Markdown to the end of a Google Doc · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L124)

- [docs comment](help/docs__comment.txt) — Comment on a Google Doc, on quoted text or on the whole doc · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L156)

- [docs create](help/docs__create.txt) — Make a new Google Doc from Markdown · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L114)

- [docs read](help/docs__read.txt) — Read a Google Doc: its text, open comments and pending suggestions · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L101)

- [docs replace](help/docs__replace.txt) — Replace exact text in a Google Doc, directly or as suggestions · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L137)

## drive

- [drive list](help/drive__list.txt) — List what is in a Drive folder · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L32)

- [drive mkdir](help/drive__mkdir.txt) — Make a Drive folder · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L69)

- [drive move](help/drive__move.txt) — Move a Drive file into a folder · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L78)

- [drive read](help/drive__read.txt) — Read any Drive file as text, or download it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L41)

- [drive search](help/drive__search.txt) — Find Drive files by words in their name or text, or the newest ones · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L18)

- [drive share](help/drive__share.txt) — Share a Drive file with people · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L87)

- [drive upload](help/drive__upload.txt) — Upload a file to Drive, optionally converting it to a Doc or Sheet · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L56)

## emulator

- [emulator attach](help/emulator__attach.txt) — Attach/start helper for a device and make it active for the worktree · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L22)

- [emulator ax](help/emulator__ax.txt) — Dump the accessibility tree with 0..1 frames (Android uiautomator; iOS serve-sim AX) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L274)

- [emulator button](help/emulator__button.txt) — Hardware button (home, side_button, etc.) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L131)

- [emulator close-tab](help/emulator__close-tab.txt) — Close a worktree's emulator tab, or one tab by id · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L227)

- [emulator devices](help/emulator__devices.txt) — List all emulator devices/AVDs across iOS and Android · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L16)

- [emulator exec](help/emulator__exec.txt) — Raw passthrough (e.g. orca emulator exec --command "tap 0.5 0.7" or "ca-debug blended on") · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L185)

- [emulator gesture](help/emulator__gesture.txt) — Send a multi-point gesture sequence · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L110)

- [emulator install](help/emulator__install.txt) — Install an app onto the target device (Android .apk, iOS simulator .app) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L244)

- [emulator key](help/emulator__key.txt) — Press a keyboard key (Backspace, Enter, Tab, Escape, Delete, arrows) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L95)

- [emulator kill](help/emulator__kill.txt) — Stop helper for device · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L197)

- [emulator launch](help/emulator__launch.txt) — Launch an app by Android package (and optional activity) or iOS bundle id · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L251)

- [emulator list](help/emulator__list.txt) — List the worktree's attached emulator sessions (iOS and Android) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L9)

- [emulator logcat](help/emulator__logcat.txt) — Capture a one-shot logcat dump from the Android device · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L280)

- [emulator open-url](help/emulator__open-url.txt) — Open a web link or deep link on the device · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L158)

- [emulator permissions](help/emulator__permissions.txt) — Grant/revoke an Android runtime permission, or reset all runtime grants · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L258)

- [emulator rotate](help/emulator__rotate.txt) — Rotate device · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L139)

- [emulator screenshot](help/emulator__screenshot.txt) — Save a full-resolution PNG of the device screen and print its path · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L170)

- [emulator shake](help/emulator__shake.txt) — Shake the device (iOS simulators and Android emulators) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L151)

- [emulator shutdown](help/emulator__shutdown.txt) — Stop helper and shut down the simulator device · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L207)

- [emulator tabs](help/emulator__tabs.txt) — List open emulator tabs, including those with no device attached · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L217)

- [emulator tap](help/emulator__tap.txt) — Tap an element by its label, or at normalized 0..1 coords · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L50)

- [emulator type](help/emulator__type.txt) — Type any text (Android without a stream: US ASCII) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L80)

- [emulator wait](help/emulator__wait.txt) — Wait until an element with a label is on screen, or with --gone until it is not · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/emulator.ts#L59)

## environment

- [environment add](help/environment__add.txt) — Save a remote Orca runtime environment from a pairing code · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/environment.ts#L56)

- [environment cancel-stop](help/environment__cancel-stop.txt) — Withdraw a managed Orca server stop that orcad has not acted on yet · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/managed-server.ts#L87)

- [environment forget](help/environment__forget.txt) — Unlink a managed Orca server (SSH or WSL host) without stopping it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/managed-server.ts#L71)

- [environment list](help/environment__list.txt) — List saved Orca runtime environments · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/environment.ts#L70)

- [environment recover](help/environment__recover.txt) — Finish or undo a managed Orca server’s interrupted update, rollback or stop · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/managed-server.ts#L40)

- [environment rm](help/environment__rm.txt) — Remove one saved Orca runtime environment · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/environment.ts#L87)

- [environment rollback](help/environment__rollback.txt) — Roll a managed Orca server back to its previous version · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/managed-server.ts#L32)

- [environment show](help/environment__show.txt) — Show one saved Orca runtime environment · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/environment.ts#L80)

- [environment status](help/environment__status.txt) — Show a managed Orca server’s active version, terminals and pending work · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/managed-server.ts#L11)

- [environment stop](help/environment__stop.txt) — Stop a managed Orca server and unlink it from this machine (decommission) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/managed-server.ts#L56)

- [environment update](help/environment__update.txt) — Update a managed Orca server to this build’s version · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/managed-server.ts#L19)

## file

- [file diff](help/file__diff.txt) — Open a file diff as a tab in its worktree without changing your view; --focus brings you to it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/file.ts#L34)

- [file open](help/file__open.txt) — Open a file as a tab in its worktree without changing your view; --focus brings you to it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/file.ts#L9)

- [file open-changed](help/file__open-changed.txt) — Open all git-changed files as tabs without changing your view; --focus brings you to them · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/file.ts#L55)

## gmail

- [gmail archive](help/gmail__archive.txt) — Archive mail (take it out of the inbox) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L75)

- [gmail draft](help/gmail__draft.txt) — Save a mail draft: new, a reply, a forward, or a revision of one · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L15)

- [gmail label](help/gmail__label.txt) — Add or take off Gmail labels by name · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L87)

- [gmail mark-read](help/gmail__mark-read.txt) — Mark mail as read · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L104)

- [gmail read](help/gmail__read.txt) — Read a mail thread or message as text, or save an attachment · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-read.ts#L29)

- [gmail search](help/gmail__search.txt) — Find mail threads with Gmail search · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-read.ts#L11)

- [gmail send](help/gmail__send.txt) — Send a saved draft · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L50)

- [gmail trash-draft](help/gmail__trash-draft.txt) — Move a draft to Trash · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-write.ts#L62)

## google

- [google bot](help/google__bot.txt) — Turn a bot's use of Google on or off, or choose its accounts · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google.ts#L92)

- [google client export](help/google__client__export.txt) — Save this computer's Google client as a file to hand to teammates · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google.ts#L36)

- [google client import](help/google__client__import.txt) — Add your team's Google client (a Desktop app client file) to this computer · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google.ts#L23)

- [google connect](help/google__connect.txt) — Sign a Google account in on this computer · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google.ts#L48)

- [google default](help/google__default.txt) — Show or set the Google account used when a command or automation names none · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google.ts#L79)

- [google disconnect](help/google__disconnect.txt) — Remove a Google account from this computer, and optionally revoke it at Google · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google.ts#L66)

- [google status](help/google__status.txt) — Show the Google client and accounts on this computer, which services work, and which bots may use them · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google.ts#L10)

## host

- [host list](help/host__list.txt) — List every machine this Orca host can target, and how to name each one · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/environment.ts#L18)

- [host name](help/host__name.txt) — Show or set the name this Orca runtime reports to connected clients · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/environment.ts#L7)

- [host rm](help/host__rm.txt) — Remove one saved SSH target from this Orca host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/environment.ts#L39)

## jira

- [jira assignee clear](help/jira__assignee__clear.txt) — Clear a Jira issue assignee · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L134)

- [jira assignee list](help/jira__assignee__list.txt) — List assignable users for a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L118)

- [jira assignee set](help/jira__assignee__set.txt) — Assign a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L126)

- [jira comment add](help/jira__comment__add.txt) — Comment on a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L89)

- [jira comment list](help/jira__comment__list.txt) — List comments on a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L81)

- [jira connection](help/jira__connection.txt) — List saved Jira site connections · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L8)

- [jira create](help/jira__create.txt) — Create a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L42)

- [jira issue](help/jira__issue.txt) — Read a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L15)

- [jira label add](help/jira__label__add.txt) — Add labels to a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L174)

- [jira label rm](help/jira__label__rm.txt) — Remove labels from a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L174)

- [jira label set](help/jira__label__set.txt) — Replace the labels on a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L165)

- [jira list](help/jira__list.txt) — List Jira issues for task triage · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L23)

- [jira priority clear](help/jira__priority__clear.txt) — Clear a Jira issue priority · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L157)

- [jira priority list](help/jira__priority__list.txt) — List Jira priorities · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L142)

- [jira priority set](help/jira__priority__set.txt) — Set a Jira issue priority · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L149)

- [jira project fields](help/jira__project__fields.txt) — List create fields for a Jira project and issue type · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L74)

- [jira project list](help/jira__project__list.txt) — List Jira projects · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L60)

- [jira project types](help/jira__project__types.txt) — List Jira issue types for a project · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L67)

- [jira search](help/jira__search.txt) — Search Jira issues with JQL · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L31)

- [jira status list](help/jira__status__list.txt) — List available transitions for a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L98)

- [jira status set](help/jira__status__set.txt) — Transition a Jira issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/jira.ts#L106)

## lark

- [lark attach](help/lark__attach.txt) — Attach a file or image in a Feishu / Lark group, thread, or DM as this bot · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/lark.ts#L58)

- [lark delete](help/lark__delete.txt) — Delete one of this bot's own Feishu / Lark messages · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/lark.ts#L83)

- [lark rm](help/lark__rm.txt) — alias of lark delete · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/lark.ts#L83)

- [lark edit](help/lark__edit.txt) — Replace the text of one of this bot's own Feishu / Lark messages · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/lark.ts#L78)

- [lark find](help/lark__find.txt) — List Feishu / Lark group chats and known people matching a name · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/lark.ts#L23)

- [lark post](help/lark__post.txt) — Post a message in a Feishu / Lark group, thread, or DM as this bot · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/lark.ts#L45)

- [lark react](help/lark__react.txt) — Add or remove an emoji reaction on a Feishu / Lark message as this bot · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/lark.ts#L69)

- [lark read](help/lark__read.txt) — Read recent messages in a Feishu / Lark group chat or thread, oldest first · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/lark.ts#L32)

## linear

- [linear assignee clear](help/linear__assignee__clear.txt) — Clear a Linear issue assignee · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L124)

- [linear assignee set](help/linear__assignee__set.txt) — Assign a Linear issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L115)

- [linear attach](help/linear__attach.txt) — Attach a link to a Linear issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L248)

- [linear comment add](help/linear__comment__add.txt) — Add a comment to a Linear issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L197)

- [linear comment delete](help/linear__comment__delete.txt) — Delete a Linear comment · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L235)

- [linear comment rm](help/linear__comment__rm.txt) — alias of linear comment delete · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L235)

- [linear comment edit](help/linear__comment__edit.txt) — Replace the body of a Linear comment · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L219)

- [linear connect](help/linear__connect.txt) — Connect Linear on this Orca host with an API key read from stdin · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L8)

- [linear create](help/linear__create.txt) — Create a Linear issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L260)

- [linear due-date clear](help/linear__due-date__clear.txt) — Clear a Linear issue due date · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L174)

- [linear due-date set](help/linear__due-date__set.txt) — Set a Linear issue due date · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L165)

- [linear estimate clear](help/linear__estimate__clear.txt) — Clear a Linear issue estimate · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L157)

- [linear estimate set](help/linear__estimate__set.txt) — Set a Linear issue estimate · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L149)

- [linear issue](help/linear__issue.txt) — Read Linear issue context for agents · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L23)

- [linear label add](help/linear__label__add.txt) — Add labels to a Linear issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L188)

- [linear label remove](help/linear__label__remove.txt) — Remove labels from a Linear issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L188)

- [linear label set](help/linear__label__set.txt) — Replace labels on a Linear issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L188)

- [linear list](help/linear__list.txt) — List Linear issues for task triage · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L96)

- [linear list-issues](help/linear__list-issues.txt) — List Linear issues with MCP-compatible filters · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear-mcp.ts#L44)

- [linear priority clear](help/linear__priority__clear.txt) — Clear a Linear issue priority · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L141)

- [linear priority set](help/linear__priority__set.txt) — Set a Linear issue priority · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L132)

- [linear project list](help/linear__project__list.txt) — List connected Linear projects · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L85)

- [linear relation add](help/linear__relation__add.txt) — Add a Linear issue relation · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear-mcp.ts#L84)

- [linear relation remove](help/linear__relation__remove.txt) — Remove a Linear issue relation · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear-mcp.ts#L96)

- [linear relation rm](help/linear__relation__rm.txt) — alias of linear relation remove · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear-mcp.ts#L96)

- [linear save-issue](help/linear__save-issue.txt) — Create or update a Linear issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear-mcp.ts#L6)

- [linear search](help/linear__search.txt) — Search connected Linear workspaces · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L49)

- [linear status set](help/linear__status__set.txt) — Set a Linear issue status · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L104)

- [linear team labels](help/linear__team__labels.txt) — List Linear team labels · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L78)

- [linear team list](help/linear__team__list.txt) — List connected Linear teams · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L57)

- [linear team members](help/linear__team__members.txt) — List Linear team members · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L64)

- [linear team states](help/linear__team__states.txt) — List Linear team workflow states · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear.ts#L71)

- [linear view issues](help/linear__view__issues.txt) — List issues in a Linear custom view · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear-mcp.ts#L138)

- [linear view list](help/linear__view__list.txt) — List Linear custom views · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear-mcp.ts#L107)

- [linear view projects](help/linear__view__projects.txt) — List projects in a Linear custom view · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear-mcp.ts#L153)

- [linear view show](help/linear__view__show.txt) — Show details for a Linear custom view · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/linear-mcp.ts#L123)

## mcp

- [mcp list](help/mcp__list.txt) — List the MCP servers configured in Orca on the selected host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/mcp.ts#L7)

## open

- [open](help/open.txt) — Launch Orca, or open a project, workspace, or bot in a new window · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L14)

## open-url

- [open-url](help/open-url.txt) — Open a URL on the paired client that hosts this terminal · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/browser-basic.ts#L11)

## orchestration

- [orchestration ask](help/orchestration__ask.txt) — Ask the coordinator a question; Orca wakes you with the answer · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L258)

- [orchestration brief](help/orchestration__brief.txt) — Print the full dispatch brief (preamble and task) for a Dispatch · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L247)

- [orchestration check](help/orchestration__check.txt) — Check this agent's messages · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L70)

- [orchestration deny](help/orchestration__deny.txt) — Deny a worker's permission prompt with a reason; the worker carries on · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L137)

- [orchestration dispatch](help/orchestration__dispatch.txt) — Dispatch a task to a terminal · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L206)

- [orchestration dispatch-show](help/orchestration__dispatch-show.txt) — Show dispatch context for a task · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L237)

- [orchestration gate-create](help/orchestration__gate-create.txt) — Create a decision gate blocking a task · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-gate-specs.ts#L6)

- [orchestration gate-list](help/orchestration__gate-list.txt) — List decision gates · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-gate-specs.ts#L24)

- [orchestration gate-resolve](help/orchestration__gate-resolve.txt) — Resolve a pending decision gate · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-gate-specs.ts#L15)

- [orchestration inbox](help/orchestration__inbox.txt) — Show messages across (or for) recipients · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L127)

- [orchestration reply](help/orchestration__reply.txt) — Reply to a message · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L113)

- [orchestration request-show](help/orchestration__request-show.txt) — Ask whether one orchestration mutation request already took effect · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L225)

- [orchestration reset](help/orchestration__reset.txt) — Reset one explicit orchestration state scope · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L283)

- [orchestration run-create](help/orchestration__run-create.txt) — Create and bind a lightweight orchestration Run · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L16)

- [orchestration run-current](help/orchestration__run-current.txt) — Show the Run bound to this coordinator · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L47)

- [orchestration run-list](help/orchestration__run-list.txt) — List lightweight orchestration Runs · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L55)

- [orchestration run-show](help/orchestration__run-show.txt) — Show one lightweight orchestration Run · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L62)

- [orchestration run-use](help/orchestration__run-use.txt) — Resume coordinating a Run · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L29)

- [orchestration send](help/orchestration__send.txt) — Send an inter-agent message · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-send-spec.ts#L10)

- [orchestration task-create](help/orchestration__task-create.txt) — Create an orchestration task · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L146)

- [orchestration task-list](help/orchestration__task-list.txt) — List orchestration tasks · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L166)

- [orchestration task-update](help/orchestration__task-update.txt) — Update a task status or passive worker note · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration.ts#L179)

- [orchestration worker-abandon](help/orchestration__worker-abandon.txt) — Fence a worker without claiming its process stopped · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L150)

- [orchestration worker-keep-open](help/orchestration__worker-keep-open.txt) — Keep a worker open after it finishes · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L187)

- [orchestration worker-list](help/orchestration__worker-list.txt) — List supervised worker terminal resource accounting · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L211)

- [orchestration worker-read](help/orchestration__worker-read.txt) — Read bounded output from one supervised worker · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L85)

- [orchestration worker-release](help/orchestration__worker-release.txt) — Release the terminal of one settled supervised worker · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L165)

- [orchestration worker-show](help/orchestration__worker-show.txt) — Inspect one supervised worker Dispatch · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L74)

- [orchestration worker-start](help/orchestration__worker-start.txt) — Start one supervised worker on the Run home or a connected Orca server · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L6)

- [orchestration worker-stop](help/orchestration__worker-stop.txt) — Fence one Dispatch and stop its supervised agent terminal and its helpers · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L101)

## pair

- [pair](help/pair.txt) — Pair a phone or another Orca with the Orca already running here, without restarting it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/pair.ts#L6)

- [pair devices](help/pair__devices.txt) — List paired devices and access links on this Orca server · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/pair.ts#L51)

- [pair mobile](help/pair__mobile.txt) — Open Settings → Mobile in Orca desktop to show a phone pairing QR code on screen · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/pair.ts#L38)

- [pair revoke](help/pair__revoke.txt) — Revoke access for a device or access link by ID · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/pair.ts#L58)

## plugin

- [plugin catalog add](help/plugin__catalog__add.txt) — Add a plugin catalog; needs --approve · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-install.ts#L90)

- [plugin catalog list](help/plugin__catalog__list.txt) — List the plugin catalogs on the Orca host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-install.ts#L80)

- [plugin catalog rm](help/plugin__catalog__rm.txt) — Remove a plugin catalog · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-install.ts#L107)

- [plugin catalog remove](help/plugin__catalog__remove.txt) — alias of plugin catalog rm · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-install.ts#L107)

- [plugin check](help/plugin__check.txt) — Validate a plugin, render each components panel once on this machine (unsandboxed: only for code you trust), and statically check each custom editor · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin.ts#L73)

- [plugin create](help/plugin__create.txt) — Scaffold a new Orca plugin from a template · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin.ts#L12)

- [plugin dev emit](help/plugin__dev__emit.txt) — Fire a test event at a development plugin's worker and open panels · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L169)

- [plugin dev hook](help/plugin__dev__hook.txt) — Run a hook through a development plugin's worker and print what the chain decided · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-dev-request.ts#L6)

- [plugin dev inspect](help/plugin__dev__inspect.txt) — Open DevTools for a plugin's open panels and editors · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L156)

- [plugin dev load](help/plugin__dev__load.txt) — Load a plugin folder into Orca as a development plugin · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L125)

- [plugin dev reload](help/plugin__dev__reload.txt) — Reload development plugins now, or one folder and re-check its approval · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L143)

- [plugin dev request](help/plugin__dev__request.txt) — Call a development plugin's worker handler the way a panel's plugin.request does · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-dev-request.ts#L23)

- [plugin dev unload](help/plugin__dev__unload.txt) — Remove a development folder from Orca · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L193)

- [plugin dev watch](help/plugin__dev__watch.txt) — Load a plugin folder, then stream its logs and reloads until Ctrl-C · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L94)

- [plugin disable](help/plugin__disable.txt) — Disable a plugin · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L46)

- [plugin enable](help/plugin__enable.txt) — Enable a plugin; code and capabilities need --approve · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L32)

- [plugin inspect](help/plugin__inspect.txt) — Show what a plugin folder contributes, the access it asks for, and its content hash · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin.ts#L110)

- [plugin install](help/plugin__install.txt) — Install a plugin from a catalog, a Git repository or a folder · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-install.ts#L18)

- [plugin list](help/plugin__list.txt) — List plugins on the Orca host with their status and access level · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L11)

- [plugin logs](help/plugin__logs.txt) — Print the recent log lines of a plugin · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L22)

- [plugin open](help/plugin__open.txt) — Show a plugin's panel in Orca's right sidebar, or open a file in its editor · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-view.ts#L7)

- [plugin release-entry](help/plugin__release-entry.txt) — Print the catalog release entry for a plugin folder's committed HEAD · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin.ts#L128)

- [plugin restart](help/plugin__restart.txt) — Stop a plugin's worker so it starts fresh · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L80)

- [plugin shot](help/plugin__shot.txt) — Save a PNG of a plugin panel exactly as Orca draws it, to look at what you built · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-view.ts#L27)

- [plugin system off](help/plugin__system__off.txt) — Turn plugins off for the Orca host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L69)

- [plugin system on](help/plugin__system__on.txt) — Turn plugins on for the Orca host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-runtime.ts#L58)

- [plugin test](help/plugin__test.txt) — Run a plugin's own tests on this machine, unsandboxed: only for code you trust · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin.ts#L57)

- [plugin types](help/plugin__types.txt) — Write the TypeScript typings for Orca plugins into a plugin folder · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin.ts#L38)

- [plugin uninstall](help/plugin__uninstall.txt) — Remove an installed plugin and its saved data · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-install.ts#L68)

- [plugin update](help/plugin__update.txt) — Update one installed plugin, or all of them · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin-install.ts#L45)

- [plugin validate](help/plugin__validate.txt) — Check a plugin folder, manifest or catalog the way Orca will load it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/plugin.ts#L92)

## ports

- [ports](help/ports.txt) — List the listening ports Orca detected for a workspace · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/ports.ts#L6)

## profile

- [profile state exports](help/profile__state__exports.txt) — List retained SQLite backups and JSON exports for profile-state recovery · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/profile-state.ts#L6)

- [profile state rollback](help/profile__state__rollback.txt) — Repair damaged sections, restore a SQLite backup or retained JSON export, or keep the current JSON or SQLite profile · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/profile-state.ts#L12)

## project

- [project list](help/project__list.txt) — List durable projects known to Orca · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/project.ts#L6)

- [project setup-clone](help/project__setup-clone.txt) — Make a project available on a host by cloning a repository · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/project.ts#L52)

- [project setup-create](help/project__setup-create.txt) — Create independent project host setup metadata · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/project.ts#L78)

- [project setup-delete](help/project__setup-delete.txt) — Remove a project host setup · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/project.ts#L134)

- [project setup-existing-folder](help/project__setup-existing-folder.txt) — Make a project available on a host by importing an existing folder · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/project.ts#L34)

- [project setup-update](help/project__setup-update.txt) — Update project host setup metadata · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/project.ts#L106)

- [project setups](help/project__setups.txt) — List project host setups · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/project.ts#L14)

## reference

- [reference add](help/reference__add.txt) — Attach reviews or issues to a workspace · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/reference.ts#L13)

- [reference find](help/reference__find.txt) — Find workspaces and agents associated with a review or issue · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/reference.ts#L47)

- [reference list](help/reference__list.txt) — List the reviews and issues attached to a workspace · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/reference.ts#L6)

- [reference remove](help/reference__remove.txt) — Detach reviews or issues from a workspace · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/reference.ts#L32)

- [reference rm](help/reference__rm.txt) — alias of reference remove · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/reference.ts#L32)

## repo

- [repo add](help/repo__add.txt) — Add a project to Orca by filesystem path · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/repo.ts#L13)

- [repo hide](help/repo__hide.txt) — Hide a project from Orca's sidebar · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/repo.ts#L61)

- [repo list](help/repo__list.txt) — List repos registered in Orca · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/repo.ts#L6)

- [repo search-refs](help/repo__search-refs.txt) — Search branch/tag refs within a repo · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/repo.ts#L89)

- [repo set](help/repo__set.txt) — Clear a repo's GitHub project link, or set its non-Orca worktree visibility or browser profile · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/repo.ts#L32)

- [repo set-base-ref](help/repo__set-base-ref.txt) — Set the repo's default base ref for future worktrees · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/repo.ts#L82)

- [repo show](help/repo__show.txt) — Show one registered repo · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/repo.ts#L25)

- [repo unhide](help/repo__unhide.txt) — Show a hidden project in Orca's sidebar again · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/repo.ts#L74)

## search

- [search](help/search.txt) — Search the full text of agent sessions indexed on the selected Orca host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/search.ts#L7)

## serve

- [serve](help/serve.txt) — Start an Orca runtime server without opening a desktop window · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/serve.ts#L6)

- [serve reset-identity](help/serve__reset-identity.txt) — Give this machine's Orca server a new pairing identity · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/serve.ts#L73)

- [serve restore resume](help/serve__restore__resume.txt) — Resume automatic terminal restores that this host paused · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/serve.ts#L61)

- [serve service install](help/serve__service__install.txt) — Run orca serve as a per-user background service that restarts itself · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/serve.ts#L85)

- [serve service status](help/serve__service__status.txt) — Show whether this profile's orca serve service is running · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/serve.ts#L114)

- [serve service uninstall](help/serve__service__uninstall.txt) — Stop and remove this profile's orca serve service · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/serve.ts#L124)

## sheets

- [sheets append](help/sheets__append.txt) — Add rows after the last row of a Google Sheet tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L205)

- [sheets create](help/sheets__create.txt) — Make a new Google Sheet · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L169)

- [sheets read](help/sheets__read.txt) — Read cells from a Google Sheet as a table · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L178)

- [sheets upsert](help/sheets__upsert.txt) — Update the row whose key matches, else add it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L217)

- [sheets write](help/sheets__write.txt) — Overwrite cells in a Google Sheet · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/google-files.ts#L193)

## skills

- [skills get](help/skills__get.txt) — Print a version-matched skill guide as Markdown · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/skills.ts#L61)

- [skills show](help/skills__show.txt) — alias of skills get · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/skills.ts#L61)

- [skills install](help/skills__install.txt) — Install bundled Orca skills on this machine · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/skills.ts#L83)

- [skills installed](help/skills__installed.txt) — List installed skill selectors · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/skills.ts#L15)

- [skills list](help/skills__list.txt) — List version-matched skill guides bundled with this Orca CLI · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/skills.ts#L49)

- [skills share](help/skills__share.txt) — Publish explicitly selected installed skills behind one unlisted link · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/skills.ts#L27)

- [skills update](help/skills__update.txt) — Update Orca skills to the version this Orca build ships · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/skills.ts#L119)

## slack

- [slack attach](help/slack__attach.txt) — Attach a file in a Slack channel, thread or DM as this bot, with an optional comment · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L129)

- [slack canvas](help/slack__canvas.txt) — Make a canvas in a Slack channel from Markdown, as this bot · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L37)

- [slack check](help/slack__check.txt) — Say whether this bot is in a Slack channel, and how it gets in · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L93)

- [slack delete](help/slack__delete.txt) — Delete one of this bot's own Slack messages · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L162)

- [slack rm](help/slack__rm.txt) — alias of slack delete · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L162)

- [slack edit](help/slack__edit.txt) — Replace the text of one of this bot's own Slack messages · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L150)

- [slack find](help/slack__find.txt) — List Slack channels matching a name or link, best first, look a person up, or search Slack as the person asking · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L80)

- [slack list](help/slack__list.txt) — Make a Slack list of tasks and share it with a channel, as this bot · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L50)

- [slack pin](help/slack__pin.txt) — Pin a Slack message to its channel, or unpin it, as this bot · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L25)

- [slack post](help/slack__post.txt) — Post a message in a Slack channel, thread or DM as this bot · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L111)

- [slack react](help/slack__react.txt) — Add or remove an emoji reaction on a Slack message as this bot · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L141)

- [slack read](help/slack__read.txt) — Read recent messages in a Slack channel or thread, oldest first · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L99)

- [slack scheduled](help/slack__scheduled.txt) — See the posts this bot scheduled in a Slack channel, or cancel one · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/slack.ts#L63)

## speech

- [speech openai-key clear](help/speech__openai-key__clear.txt) — Remove the OpenAI key cloud voice dictation uses on this host · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/speech.ts#L27)

- [speech openai-key set](help/speech__openai-key__set.txt) — Save the OpenAI key cloud voice dictation uses on this host, read from stdin · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/speech.ts#L13)

- [speech openai-key status](help/speech__openai-key__status.txt) — Show whether this host has an OpenAI key for cloud voice dictation · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/speech.ts#L6)

## status

- [status](help/status.txt) — Show app/runtime/graph readiness · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L37)

## tab

- [tab move](help/tab__move.txt) — Move a workspace tab to a window of its own, another window of its workspace, or back · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/window.ts#L27)

## telegram

- [telegram find](help/telegram__find.txt) — List reachable Telegram people and groups matching an optional query · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/telegram.ts#L17)

- [telegram post](help/telegram__post.txt) — Post a message in Telegram to the owner, an allowed person or a group you are both in as this bot · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/telegram.ts#L37)

- [telegram read](help/telegram__read.txt) — Download a file from a Telegram message Orca listed · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/telegram.ts#L26)

## terminal

- [terminal close](help/terminal__close.txt) — Close one terminal, its whole tab, or every terminal in a workspace · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/terminal-close.ts#L5)

- [terminal create](help/terminal__create.txt) — Create a terminal session in the current worktree · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L209)

- [terminal list](help/terminal__list.txt) — List live Orca-managed terminals · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L147)

- [terminal read](help/terminal__read.txt) — Read bounded terminal output · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L165)

- [terminal rename](help/terminal__rename.txt) — Set or clear the title of a terminal tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L248)

- [terminal send](help/terminal__send.txt) — Send input to a live terminal · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/terminal-send.ts#L5)

- [terminal set-pane-title](help/terminal__set-pane-title.txt) — Set or clear the title of one terminal pane · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/terminal-set-pane-title.ts#L5)

- [terminal show](help/terminal__show.txt) — Show terminal metadata and preview · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L158)

- [terminal split](help/terminal__split.txt) — Split an existing terminal pane · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L264)

- [terminal switch](help/terminal__switch.txt) — Ask Orca to show a terminal tab · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L232)

- [terminal focus](help/terminal__focus.txt) — alias of terminal switch · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L232)

- [terminal wait](help/terminal__wait.txt) — Wait for a terminal condition · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L193)

## terminal-daemon

- [terminal-daemon restart](help/terminal-daemon__restart.txt) — Restart a terminal daemon whose program files are gone · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/terminal-daemon.ts#L19)

- [terminal-daemon status](help/terminal-daemon__status.txt) — Report whether the terminal daemon is running, its process ceiling, and whether it still has its program files · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/terminal-daemon.ts#L6)

## vm

- [vm env doctor](help/vm__env__doctor.txt) — Check that this environment can run agents on the workspace · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/vm-env.ts#L6)

- [vm recipe doctor](help/vm__recipe__doctor.txt) — Validate a per-workspace environment recipe without provisioning by default · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/vm.ts#L6)

## window

- [window focus](help/window__focus.txt) — Focus an Orca desktop window (or reopen the main window) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/window.ts#L16)

- [window list](help/window__list.txt) — List open Orca desktop windows · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/window.ts#L6)

## workspace

- [workspace cleanup preview](help/workspace__cleanup__preview.txt) — Show what the cleanup rules would remove now, and why the rest stay · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/workspace-cleanup.ts#L50)

- [workspace cleanup report](help/workspace__cleanup__report.txt) — Show the last cleanup runs and when the next one is due · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/workspace-cleanup.ts#L82)

- [workspace cleanup rules](help/workspace__cleanup__rules.txt) — Read the host-wide automatic cleanup rules · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/workspace-cleanup.ts#L13)

- [workspace cleanup rules set](help/workspace__cleanup__rules__set.txt) — Turn one host-wide automatic cleanup rule on or off · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/workspace-cleanup.ts#L30)

- [workspace cleanup run](help/workspace__cleanup__run.txt) — Run the cleanup rules now and print what was removed, kept and failed · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/workspace-cleanup.ts#L66)

## worktree

- [worktree activate](help/worktree__activate.txt) — Ask its host to open a worktree, waking a sleeping recipe VM behind it · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L77)

- [worktree create](help/worktree__create.txt) — Create a new Orca-managed worktree · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/worktree-create.ts#L5)

- [worktree current](help/worktree__current.txt) — Show the Orca-managed worktree for the current directory · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L92)

- [worktree list](help/worktree__list.txt) — List Orca-managed worktrees · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L62)

- [worktree ps](help/worktree__ps.txt) — Show a compact orchestration summary across worktrees · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L135)

- [worktree rm](help/worktree__rm.txt) — Remove a Git worktree or a folder workspace entry from Orca · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L105)

- [worktree remove](help/worktree__remove.txt) — alias of worktree rm · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L105)

- [worktree delete](help/worktree__delete.txt) — alias of worktree rm · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L105)

- [worktree set](help/worktree__set.txt) — Update Orca metadata for a worktree · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/worktree-set.ts#L5)

- [worktree show](help/worktree__show.txt) — Show one worktree · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/core.ts#L70)

## Additional help

28 additional source-defined paths have local help outside the public registry. Some need explicit enablement or older names. Verify current permissions and runtime behavior before use. Inventory used help only.

- [bot item add](supplement/bot__item__add.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-items.ts#L16)

- [bot item cancel](supplement/bot__item__cancel.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-items.ts#L111)

- [bot item comment](supplement/bot__item__comment.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-items.ts#L84)

- [bot item done](supplement/bot__item__done.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-items.ts#L98)

- [bot item link](supplement/bot__item__link.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-items.ts#L124)

- [bot item list](supplement/bot__item__list.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-items.ts#L152)

- [bot item reassign](supplement/bot__item__reassign.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-items.ts#L139)

- [bot item set](supplement/bot__item__set.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-items.ts#L42)

- [bot item show](supplement/bot__item__show.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot-items.ts#L177)

- [bot look-around set](supplement/bot__look-around__set.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L260)

- [bot memory forget](supplement/bot__memory__forget.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L124)

- [bot new-chat](supplement/bot__new-chat.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L113)

- [bot suggest](supplement/bot__suggest.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L135)

- [bot work forget](supplement/bot__work__forget.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L250)

- [bot work list](supplement/bot__work__list.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/bot.ts#L242)

- [mcp connect](supplement/mcp__connect.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/mcp.ts#L18)

- [mcp env](supplement/mcp__env.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/mcp.ts#L38)

- [mcp exec](supplement/mcp__exec.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/mcp.ts#L28)

- [orchestration approve](supplement/orchestration__approve.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L122)

- [orchestration worker-retain](supplement/orchestration__worker-retain.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/orchestration-worker-specs.ts#L203)

- [teams find](supplement/teams__find.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/teams.ts#L18)

- [teams post](supplement/teams__post.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/teams.ts#L39)

- [teams react](supplement/teams__react.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/teams.ts#L53)

- [teams read](supplement/teams__read.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/teams.ts#L27)

- [webhooks calls](supplement/webhooks__calls.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/webhooks.ts#L28)

- [webhooks check](supplement/webhooks__check.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/webhooks.ts#L38)

- [webhooks list](supplement/webhooks__list.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/webhooks.ts#L12)

- [webhooks show](supplement/webhooks__show.txt) · [source](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/specs/webhooks.ts#L20)
