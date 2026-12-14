# kay-harness

Kay-harness is a general-purpose plugin for work with AI agents in Codex and Claude Code. Each skill works on its own and draws on one approved lesson from the harness knowledge base. See [how we decide what to ship](AGENTS.md).

| Skill | Example request | Bundled lesson |
| --- | --- | --- |
| [`delegate-work`](plugins/kay-harness/skills/delegate-work/SKILL.md) | Draft the assignments for two agents planning our event. Which work can start today? | [Working with a coding agent](plugins/kay-harness/skills/delegate-work/references/working-with-a-coding-agent.md) |
| [`read-source`](plugins/kay-harness/skills/read-source/SKILL.md) | Which dates in this plan are commitments? | [Reading with progressive depth](plugins/kay-harness/skills/read-source/references/reading-with-progressive-depth.md) |
| [`survey-sources`](plugins/kay-harness/skills/survey-sources/SKILL.md) | Do these reports give independent estimates or do they all rely on one poll? | [Conducting a literature survey](plugins/kay-harness/skills/survey-sources/references/conducting-a-literature-survey.md) |
| [`write-for-skimming`](plugins/kay-harness/skills/write-for-skimming/SKILL.md) | Rewrite the pickup notice so parents can tell at a glance where to go. | [Writing for progressive comprehension](plugins/kay-harness/skills/write-for-skimming/references/writing-for-progressive-comprehension.md) |

`survey-sources` follows references back to the underlying evidence and looks for newer work. It includes academic search guidance for literature reviews. Outside academia, it fits questions where sources point to one another or share evidence.

In the PowerShell examples below, set `$harness` to the absolute path of this checkout, then run the commands from the project where you want to use the plugin.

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

The new home has its own login and plugin settings. In Codex, type `$` and select a skill. For example, `$kay-harness:read-source Which dates in this plan are commitments?`

## Claude Code

Load the plugin for one session from its local directory.

```powershell
claude --plugin-dir "$harness/plugins/kay-harness"
```

Type `/kay-harness:` to discover the skills. For example, `/kay-harness:delegate-work Draft the worker briefs for the investigation we just scoped.`

For a persistent install limited to the current project, run `claude plugin install kay-harness --scope local --marketplace "$harness"` and start a new session. Claude records the marketplace in user settings and enables the plugin locally for this project.

See the official guides for [OpenAI local plugins](https://developers.openai.com/plugins/build/plugins) and [Claude Code plugins](https://code.claude.com/docs/en/plugins/create).
