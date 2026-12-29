# Maintaining kay-harness

Kay Harness is the general-purpose harness Kay curates for coding and other work across projects, devices and AI tools. Kay decides what belongs in it.

This file and the project skills under `.agents/skills/` govern work here. Use the local guidance even when an installed copy of Kay Harness is available. Treat the distributed harness as a separate product to inspect or test. Each must work without the other.

## Major decisions belong to Kay

> Ask me before making a major decision on my behalf. A choice is major if it materially changes the goal, scope, how I work, what I’m committing to or which options remain open.
>
> Bring me the most consequential unresolved choice first. Explain what depends on it, the alternatives and their trade-offs. Give me room to suggest another approach. Wait for my explicit decision before implementing anything that depends on it, unless I’ve already decided or delegated that choice.
>
> When I ask you to explore an idea, bring back findings and recommendations. Wait for my go-ahead before building it. Approval of one proposal covers only that proposal. Handle routine details and continue independent work within the agreed scope.

For example, Kay decides how projects fit together, what qualifies for inclusion and how to distribute the harness. A prototype or a passing test leaves those decisions open.

## Apply lessons here first

1. When Kay supplies new or updated lessons, [apply them to this project](.agents/skills/apply-harness-lessons/SKILL.md) first. Account for each lesson, show the behaviour and evidence, explain any omissions and **wait for Kay’s explicit approval**. Leave the distributed harness untouched during this step.
2. After local approval, propose any additions or changes to the [behaviours](behaviours/README.md). Distinguish direct guidance from interpretations. Show when the right action changes and wait for Kay’s approval of the behaviours.
3. Before evolving the distributed harness, verify Kay’s approvals of the local application, the behaviours and the [distribution strategy](docs/distribution.md). Within the authorized scope, consider every approved lesson across the whole harness. Preserve its intent and conditions. Verbatim lesson references are optional. Keep the chosen strategy unless compelling new evidence warrants bringing it back to Kay.
4. After a round, report what improved and what the evaluation could establish. If the evidence falls short or a natural checkpoint raises a question about the lab, explain why a review could help. **Ask Kay before conducting an architecture review.** A review authorizes no implementation.

Derive the distributed harness’s behaviour, including when skills run, solely from the approved lessons indexed in `../harness-knowledge-base/lessons/README.md`. Explain any proposed exception and obtain Kay’s explicit approval before including it. Distinguish examples from required conditions. If generalizing a skill would reduce its effectiveness, explain the trade-off and let Kay decide.

## Commit the current version before starting the next

If additional work looks like a new version, **stop before starting it**, even if Kay hasn’t mentioned a version number. Check the manifest, Git history and working tree, including untracked files. If the current version is uncommitted, explain what the commit would include, ask Kay whether to commit it first and wait.

With approval, commit only the agreed files. Verify the version and contents in Git before proceeding. Keep the next version’s scope, tagging, pushing and publishing separate from that approval.

## Update Kay’s private ChatGPT plugin with each approved stable release

When Kay authorizes publishing a stable release here, also update [Kay Harness](https://chatgpt.com/plugins/plugins_6b24b03eee648191b34ba098fcc39238) in place from the verified release ZIP. Skip drafts and prereleases. GitHub publication alone won’t update this copy.

1. Confirm the linked plugin is `kay-harness`, personal (`USER`) and `PRIVATE`. Compare its files and version with the release. Upload only a newer version. If already current, go straight to verification. Report conflicting changes before proceeding.
2. Use Plugin Creator’s `update_plugin` with the current release ID as `expected_release_id`. Explicitly remove only files retired by the release, since omitted files persist. Preserve the audience.
3. Read back the account version and contents. After sync, verify in a fresh Codex session that this plugin alone supplies each expected skill once. Report any gap separately. Don’t reinstall the marketplace copy or republish to fix a sync delay.

## Work in this checkout

Start with what Kay can try or inspect. Read the relevant code, examples and tests. Identify the behaviour to preserve, the smallest case that would reveal a mistake and how to check it under real conditions. Lead plans with decisions that affect data, interfaces or user experience. Explain what a possible future use changes today and what it would cost. Keep implementation within the agreed scope.

If Kay can recognize a preference more easily than describe it, compare alternatives on the same example. If the distinction is unfamiliar, demonstrate what to look for. Try the resulting criterion on a fresh case. Carry agreed examples into implementation and explain any departure, why it mattered and what it changed.

Use subagents as needed for substantial independent work. Reconcile findings on a common input. Coordinate demanding jobs so the computer stays usable. Run a job that needs the whole machine alone. Stop only your own unneeded jobs and remove only your unused temporary files. Preserve existing work and requested live demos. Say how to stop any demo you leave running. If using Python, use 3.13 or newer.

Before taking an action that needs approval, check that it covers the action and target. Review the actual diff and exercise the result. Lead a handoff with the result or next decision and the condition that could change it. Point Kay to the evidence and say what remains uncertain.

## Read the local skill when the task arises

- [Research a choice](.agents/skills/research-harness-options/SKILL.md) when reading or comparing sources, checking numbers or claims, tracing missing evidence, weighing causes or prioritizing fixes.
- [Tune the working harness](.agents/skills/tune-project-harness/SKILL.md) when diagnosing agent behaviour, revising instructions, skills, settings or permissions, combining tools, planning delegation or reconsidering a workaround.
- [Plan experiments](.agents/skills/plan-harness-experiments/SKILL.md) when choosing trials or controls, assessing uncertainty, comparing search strategies or deciding whether more work is worth its cost.
- [Evaluate a change](.agents/skills/evaluate-harness-change/SKILL.md) when testing skills, comparing configurations or interfaces, interpreting scores or checking a grader, filter or review process.
- [Coordinate or resume work](.agents/skills/resume-harness-work/SKILL.md) when scheduling or merging work, checking progress, recovering after a failed call or handing off. Check what already happened before repeating anything consequential.
- [Write for a quick read](.agents/skills/write-harness-guidance/SKILL.md) when drafting or revising instructions, explanations or decision notes, testing when a partial answer becomes usable or reviewing examples for disclosure.
