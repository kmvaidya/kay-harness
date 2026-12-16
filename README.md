# kay-harness

Kay Harness is the general-purpose harness Kay curates to bring to any project, on any device, across AI tools. The goal is to carry the ways Kay has chosen to work from one setting to another, from writing code in an editor to working through a research question in a chat app.

The harness can include agents, skills, hooks, instructions, tools, MCP servers, permissions and other components. Kay decides what belongs in it and [retains control over major decisions](AGENTS.md#major-decisions-belong-to-kay).

The 0.3.0 proposal bundles 12 skills for Codex and Claude Code with 10 approved lessons. Each skill works on its own. The [project instructions](AGENTS.md) explain how to apply the lessons while working on Kay Harness.

## Plan, delegate and resume work

| Skill | Example request | Bundled lesson |
| --- | --- | --- |
| [`scope-agent-work`](plugins/kay-harness/skills/scope-agent-work/SKILL.md) | What should we settle before building this importer, and how can I review the result? | [Working with a coding agent](plugins/kay-harness/skills/delegate-work/references/working-with-a-coding-agent.md#start-with-the-review-even-when-working-alone) |
| [`delegate-work`](plugins/kay-harness/skills/delegate-work/SKILL.md) | Draft the assignments for two agents planning our event. Which work can start today? | [Working with a coding agent](plugins/kay-harness/skills/delegate-work/references/working-with-a-coding-agent.md) |
| [`recover-tool-call`](plugins/kay-harness/skills/recover-tool-call/SKILL.md) | The submission timed out. Can we try again without paying twice? | [Should the agent retry a failed tool call?](plugins/kay-harness/skills/recover-tool-call/references/retrying-a-failed-tool-call.md) |
| [`resume-work`](plugins/kay-harness/skills/resume-work/SKILL.md) | Resume yesterday’s work. Which checks still hold after this morning’s edits? | [Resuming interrupted agent work](plugins/kay-harness/skills/resume-work/references/resuming-interrupted-agent-work.md) |

## Test and improve the agent’s instructions, tools and checks

| Skill | Example request | Bundled lesson |
| --- | --- | --- |
| [`check-agent-eval`](plugins/kay-harness/skills/check-agent-eval/SKILL.md) | Could our grader pass an export of yesterday’s drawing? | [Checking what an agent evaluation proves](plugins/kay-harness/skills/check-agent-eval/references/checking-what-an-agent-evaluation-proves.md) |
| [`test-agent-skill`](plugins/kay-harness/skills/test-agent-skill/SKILL.md) | Our skill only seems to help when named. How can we tell why? | [Testing whether an agent skill helps](plugins/kay-harness/skills/test-agent-skill/references/testing-whether-an-agent-skill-helps.md) |
| [`enforce-agent-rules`](plugins/kay-harness/skills/enforce-agent-rules/SKILL.md) | Which release rules need an editor, a validator or a publishing permission check? | [Which agent rules belong in code?](plugins/kay-harness/skills/enforce-agent-rules/references/enforcing-agent-rules-in-code.md) |
| [`review-workaround`](plugins/kay-harness/skills/review-workaround/SKILL.md) | The chart tool now converts units. Where do we still need a second review? | [When to retire a harness workaround](plugins/kay-harness/skills/review-workaround/references/retiring-a-harness-workaround.md) |
| [`tune-agent-instructions`](plugins/kay-harness/skills/tune-agent-instructions/SKILL.md) | Should we invite delegation in every request, one skill or the project instructions? | [Working with a coding agent](plugins/kay-harness/skills/delegate-work/references/working-with-a-coding-agent.md#keep-project-instructions-lean) |

## Read, survey and write

| Skill | Example request | Bundled lesson |
| --- | --- | --- |
| [`read-source`](plugins/kay-harness/skills/read-source/SKILL.md) | Which dates in this plan are commitments? | [Reading with progressive depth](plugins/kay-harness/skills/read-source/references/reading-with-progressive-depth.md) |
| [`survey-sources`](plugins/kay-harness/skills/survey-sources/SKILL.md) | Do these reports give independent estimates or do they all rely on one poll? | [Conducting a literature survey](plugins/kay-harness/skills/survey-sources/references/conducting-a-literature-survey.md) |
| [`write-for-skimming`](plugins/kay-harness/skills/write-for-skimming/SKILL.md) | Rewrite the pickup notice so parents can tell at a glance where to go. | [Writing for progressive comprehension](plugins/kay-harness/skills/write-for-skimming/references/writing-for-progressive-comprehension.md) |

`survey-sources` follows references back to the underlying evidence and looks for newer work. It includes academic search guidance for literature reviews. Outside academia, it fits questions where sources point to one another or share evidence.

## Load the local plugin

In the PowerShell examples below, set `$harness` to the absolute path of this checkout, then run the commands from the project where you want to use the plugin.

### Codex CLI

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

### Claude Code

Load the plugin for one session from its local directory.

```powershell
claude --plugin-dir "$harness/plugins/kay-harness"
```

Type `/kay-harness:` to discover the skills. For example, `/kay-harness:delegate-work Draft the worker briefs for the investigation we just scoped.`

For a persistent install limited to the current project, run `claude plugin install kay-harness --scope local --marketplace "$harness"` and start a new session. Claude records the marketplace in user settings and enables the plugin locally for this project.

See the official guides for [OpenAI local plugins](https://developers.openai.com/plugins/build/plugins) and [Claude Code plugins](https://code.claude.com/docs/en/plugins/create).

## Check skill behaviour

Use the [sample requests and review criteria](tests/skill-cases.md) to check which skill a client selects and whether its guidance leads to a sound decision.
