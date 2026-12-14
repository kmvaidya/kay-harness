# kay-harness

Kay-harness is a general-purpose plugin for work with AI agents. Its skills draw on approved lessons from the harness knowledge base. Each skill keeps the scope of the guidance it teaches, which can be broad or specific to a field. See [how we decide what to ship](AGENTS.md).

Version 0.1.0 ships one skill, `delegate-work`. Its description focuses on coding tasks. In one invocation, it helps a lead agent decide which assignments can start independently, draft each worker’s brief and specify what evidence to return.

Both clients load the same [skill](plugins/kay-harness/skills/delegate-work/SKILL.md) and [lesson](plugins/kay-harness/skills/delegate-work/references/working-with-a-coding-agent.md). In the PowerShell examples below, set `$harness` to the absolute path of this checkout, then run the commands from the project where you want to use the skill.

## Codex CLI

In a fresh PowerShell window, use a dedicated Codex home for this harness. Keep using that window for the session.

```powershell
$harnessData = Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'kay-harness/codex'
$env:CODEX_HOME = (New-Item -ItemType Directory -Force -Path $harnessData).FullName
codex plugin marketplace add "$harness"
codex plugin add kay-harness@kay-harness-local
codex plugin list --marketplace kay-harness-local
codex login
codex
```

The new home has its own login and plugin settings. In Codex, type `$` and select `kay-harness:delegate-work`, then describe the work. For example, `$kay-harness:delegate-work Draft the worker briefs for the investigation we just scoped.`

## Claude Code

Load the plugin for one session from its local directory.

```powershell
claude --plugin-dir "$harness/plugins/kay-harness"
```

Type `/kay-harness:` to discover the skill. Invoke it with `/kay-harness:delegate-work Draft the worker briefs for the investigation we just scoped.`

For a persistent install limited to the current project, run `claude plugin install kay-harness --scope local --marketplace "$harness"` and start a new session. Claude records the marketplace in user settings and enables the plugin locally for this project.

See the official guides for [OpenAI local plugins](https://developers.openai.com/plugins/build/plugins) and [Claude Code plugins](https://code.claude.com/docs/en/plugins/create).
