# kay-harness

Kay Harness is the general-purpose harness Kay curates to bring to any project, on any device, across AI tools. The goal is to carry the ways Kay has chosen to work from one setting to another, from writing code in an editor to working through a research question in a chat app.

The harness can include agents, skills, hooks, instructions, tools, MCP servers, permissions and other components. Kay decides what belongs in it and [retains control over major decisions](AGENTS.md#major-decisions-belong-to-kay).

**[Kay Harness v0.5.0](https://github.com/kmvaidya/kay-harness/releases/tag/v0.5.0)** includes [23 skills](#plan-delegate-and-resume-work), eight of them new. [Explicit setup](plugins/kay-harness/skills/setup-kay-harness/SKILL.md) carries all [34 approved behaviours](behaviours/README.md). The other 22 skills work without setup. See [what each skill contributes](plugins/kay-harness/skills/setup-kay-harness/references/coverage.md).

The package and Codex startup checks passed. Controlled client outcomes remain unverified. See the [v0.5.0 evaluation](docs/candidate-0.5.0.md), [distribution decision](docs/distribution.md), [setup plan](docs/onboarding-plan.md) and [earlier client checks](docs/onboarding-results.md).

## Install from the private GitHub marketplace

Use the commands for the client you want. Git needs access to this private repository. The marketplace ID is `kay-harness-local` even when the source is GitHub. If already registered, skip the add step. Check existing installations first, including any copy synced from Claude.

| Client | First install | Update an existing installation |
| --- | --- | --- |
| [Codex](https://developers.openai.com/plugins/build/plugins) | `codex plugin marketplace add https://github.com/kmvaidya/kay-harness.git`<br>`codex plugin add kay-harness@kay-harness-local` | `codex plugin marketplace upgrade kay-harness-local`<br>`codex plugin add kay-harness@kay-harness-local` |
| [Claude Code](https://code.claude.com/docs/en/plugins/install) | `claude plugin marketplace add kmvaidya/kay-harness`<br>`claude plugin install kay-harness@kay-harness-local --scope user` | `claude plugin marketplace update kay-harness-local`<br>`claude plugin update kay-harness@kay-harness-local --scope user` |

Start a fresh session to use the installed version. An enabled local Claude Code plugin takes precedence over a synced plugin of the same name.

## Preview setup before making changes

First check whether the current client already offers Kay Harness. Select **setup-kay-harness** and try this request.

> Preview Kay Harness setup here. Show which behaviours are already covered, any conflicting instructions and the smallest change you recommend. Leave settings and files unchanged.

Setup can suggest personal preferences or project guidance. Review the actual wording, destination and audience before approving any change. It can provide manual steps where it lacks access. Run it again after an update to check for overlap. Repeating setup in an unchanged environment should leave it unchanged.

| Client | Where to start |
| --- | --- |
| Claude | In [Plugins](https://claude.com/docs/plugins/overview), use **Add → Upload plugin** for the release ZIP if available. In a new conversation select the setup skill or ask explicitly to run it. |
| ChatGPT | Where available, use [Add ZIP file](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) on the web. Select **Set up** where offered or select the setup skill in a new chat. Check the active workspace and project. |
| Claude Code | Check account sync before installing locally. In a fresh session try `/kay-harness:setup-kay-harness`. |
| Codex | In a plugin-capable app or CLI session, select `$kay-harness:setup-kay-harness`. Check the active plugin version in this client. |

For manual imports use [kay-harness-0.5.0.zip](https://github.com/kmvaidya/kay-harness/releases/download/v0.5.0/kay-harness-0.5.0.zip). The source archives contain the entire repository. Account uploads may require workspace permissions and can affect other sessions. A manual copy can lag behind future updates. Setup supplies guidance and introduces no executable hooks or permission grants.

## Plan, delegate and resume work

| Skill | Example request | Further reading |
| --- | --- | --- |
| [`scope-agent-work`](plugins/kay-harness/skills/scope-agent-work/SKILL.md) | What should we settle before building this importer, and how can I review the result? | [Working with a coding agent](plugins/kay-harness/skills/delegate-work/references/working-with-a-coding-agent.md#start-with-the-review-even-when-working-alone) |
| [`delegate-work`](plugins/kay-harness/skills/delegate-work/SKILL.md) | Draft the assignments for two agents planning our event. Which work can start today? | [Working with a coding agent](plugins/kay-harness/skills/delegate-work/references/working-with-a-coding-agent.md) |
| [`manage-shared-resources`](plugins/kay-harness/skills/manage-shared-resources/SKILL.md) | Can we run the export and tests while keeping my preview usable? | [Shared resources · B08](plugins/kay-harness/skills/setup-kay-harness/references/behaviours/B08-preserve-shared-resources.md) |
| [`recover-tool-call`](plugins/kay-harness/skills/recover-tool-call/SKILL.md) | The submission timed out. Can we try again without paying twice? | [Should the agent retry a failed tool call?](plugins/kay-harness/skills/recover-tool-call/references/retrying-a-failed-tool-call.md) |
| [`resume-work`](plugins/kay-harness/skills/resume-work/SKILL.md) | Resume yesterday’s work. Which checks still hold after this morning’s edits? | [Resuming interrupted agent work](plugins/kay-harness/skills/resume-work/references/resuming-interrupted-agent-work.md) |

## Compare options, costs and trial results

| Skill | Example request | Further reading |
| --- | --- | --- |
| [`compare-alternatives`](plugins/kay-harness/skills/compare-alternatives/SKILL.md) | Both changes helped separately. Can we rely on them together? | [Combinations](plugins/kay-harness/skills/compare-alternatives/references/combinations.md) |
| [`plan-trials`](plugins/kay-harness/skills/plan-trials/SKILL.md) | The best of 40 options won by four points. How should we confirm that lead? | [Uncertainty](plugins/kay-harness/skills/plan-trials/references/uncertainty.md) |
| [`audit-review`](plugins/kay-harness/skills/audit-review/SKILL.md) | How many mistakes do our reviewers miss or introduce? | [Reviewers](plugins/kay-harness/skills/audit-review/references/reviewers.md) |
| [`estimate-work-cost`](plugins/kay-harness/skills/estimate-work-cost/SKILL.md) | What does a usable result cost and can retries exceed our cap? | [Pricing](plugins/kay-harness/skills/estimate-work-cost/references/pricing.md) |
| [`assess-reuse`](plugins/kay-harness/skills/assess-reuse/SKILL.md) | Should we build a shared report exporter or combine our existing tools? | [What to retain](plugins/kay-harness/skills/assess-reuse/references/retention.md) |

## Test and improve the agent’s instructions, tools and checks

| Skill | Example request | Further reading |
| --- | --- | --- |
| [`check-saved-choices`](plugins/kay-harness/skills/check-saved-choices/SKILL.md) | After the form changed, did the review stay with the right record? | [Settings and targets](plugins/kay-harness/skills/check-saved-choices/references/targets.md) |
| [`check-agent-eval`](plugins/kay-harness/skills/check-agent-eval/SKILL.md) | Could our grader pass an export of yesterday’s drawing? | [Have you ever seen this test fail?](plugins/kay-harness/skills/check-agent-eval/references/checking-what-an-agent-evaluation-proves.md) |
| [`test-agent-skill`](plugins/kay-harness/skills/test-agent-skill/SKILL.md) | Our skill only seems to help when named. How can we tell why? | [Testing whether an agent skill helps](plugins/kay-harness/skills/test-agent-skill/references/testing-whether-an-agent-skill-helps.md) |
| [`enforce-agent-rules`](plugins/kay-harness/skills/enforce-agent-rules/SKILL.md) | Which release rules need an editor, a validator or a publishing permission check? | [Which agent rules belong in code?](plugins/kay-harness/skills/enforce-agent-rules/references/enforcing-agent-rules-in-code.md) |
| [`review-workaround`](plugins/kay-harness/skills/review-workaround/SKILL.md) | The chart tool now converts units. Where do we still need a second review? | [When to retire a harness workaround](plugins/kay-harness/skills/review-workaround/references/retiring-a-harness-workaround.md) |
| [`tune-agent-instructions`](plugins/kay-harness/skills/tune-agent-instructions/SKILL.md) | Should we invite delegation in every request, one skill or the project instructions? | [Which rule should carry forward?](plugins/kay-harness/skills/tune-agent-instructions/references/rules.md) |

## Read, survey and write

| Skill | Example request | Further reading |
| --- | --- | --- |
| [`read-source`](plugins/kay-harness/skills/read-source/SKILL.md) | Which dates in this plan are commitments? | [Reading with progressive depth](plugins/kay-harness/skills/read-source/references/reading-with-progressive-depth.md) |
| [`survey-sources`](plugins/kay-harness/skills/survey-sources/SKILL.md) | Do these reports give independent estimates or do they all rely on one poll? | [Conducting a literature survey](plugins/kay-harness/skills/survey-sources/references/conducting-a-literature-survey.md) |
| [`audit-numbers`](plugins/kay-harness/skills/audit-numbers/SKILL.md) | Could the two missing outcomes still change whether we met the target? | [Incomplete results](plugins/kay-harness/skills/audit-numbers/references/incomplete-results.md) |
| [`test-explanation`](plugins/kay-harness/skills/test-explanation/SKILL.md) | How many failed jobs would have recovered without the patch? | [Choosing a repair](plugins/kay-harness/skills/test-explanation/references/choosing-a-repair.md) |
| [`reconcile-findings`](plugins/kay-harness/skills/reconcile-findings/SKILL.md) | Do the savings meet the threshold at each site or only across the portfolio? | [Combining findings · B06](plugins/kay-harness/skills/setup-kay-harness/references/behaviours/B06-preserve-decision-criteria.md) |
| [`write-for-skimming`](plugins/kay-harness/skills/write-for-skimming/SKILL.md) | Rewrite the pickup notice so parents can tell at a glance where to go. | [Writing for progressive comprehension](plugins/kay-harness/skills/write-for-skimming/references/writing-for-progressive-comprehension.md) |

`survey-sources` follows references back to the underlying evidence and looks for newer work. It includes academic search guidance for literature reviews. Outside academia, it fits questions where sources point to one another or share evidence.

## Test an unreleased checkout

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

For each changed behaviour try [both requests](tests/behaviour-pairs.md) on a client and record the outcomes. Check what changed against the [agreed evidence standard](docs/architecture-review-2026-12-18.md). Package tests check consistency and reachability. An ordinary procedure can still give the wrong advice.

Use the [sample requests and review criteria](tests/skill-cases.md) to check which skill a client selects and whether its guidance leads to a sound decision.

## Maintain and package the plugin

Follow the [project instructions](AGENTS.md). Edit approved definitions in `behaviours/`. After approval, refresh the copies in setup, review the [coverage map](plugins/kay-harness/skills/setup-kay-harness/references/coverage.md) and check for retired copies. Run from the repository root using PowerShell and Python 3.13 or newer with PyYAML.

```powershell
Get-ChildItem -File -Path behaviours/B*.md | Copy-Item -Destination plugins/kay-harness/skills/setup-kay-harness/references/behaviours
python -B tests/test_plugin.py -v
```

After the checks pass, inspect the plugin directory for unrelated files. Package only that directory. Choose a fresh output path.

```powershell
$archive = Join-Path $env:TEMP ("kay-harness-" + [guid]::NewGuid() + ".zip")
python -m zipfile -c $archive plugins/kay-harness
python -m zipfile -l $archive
```

The ZIP includes the portable manifest, the hidden Claude manifest and the shared skills. It excludes the marketplace and maintainer instructions. Recheck the [four client paths](tests/skill-cases.md#setup-and-updates) before claiming compatibility.
