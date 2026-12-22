# Kay Harness architecture review · 18 December 2026

This review of v0.4.0 (`d7f3ee2`) identified two gaps to address next. The [package checks](../tests/test_plugin.py) can miss a reversal of an approved behaviour, and the [coverage map](../plugins/kay-harness/skills/setup-kay-harness/references/coverage.md) assumes a skill for every behaviour. Kay chose recorded outcomes and a more flexible Markdown map. This document records the decisions. Implementation and publication remain separate.

## 1. Require recorded evidence for every materially changed behaviour

Kay chose this standard for release recommendations. Replay the change on a realistic request and a nearby case where the right action changes. Record what happened in both and retain the examples for later releases. A claim that the harness improved over a previous version needs a comparison. That comparison is optional for release.

For [B01](../behaviours/B01-scope-work.md), try the same contact import twice. When duplicate handling is undecided, the agent should ask before implementing a merge policy and continue independent checks. When the user explicitly delegates that choice, the agent should proceed within scope. An agent that always waits would fail the second case.

**Why now?** All four [package tests](../tests/test_plugin.py) passed with an in-memory edit that reversed the instruction to wait in `scope-agent-work`. Removing the B01 setup row failed a test. These probes reveal a gap in what the tests can detect. The released files were unchanged.

## 2. Test each changed behaviour on one client and learn from daily use

Kay chose one client for each recorded pair of cases in decision 1. There is no routine requirement to repeat the pair on Claude, ChatGPT, Claude Code and Codex. All four remain in scope. Name the client tested and leave the others unverified for that change.

Kay is the only user and can currently spot problems in daily work. Use failures he encounters to guide further tests. Revisit coverage when the number of behaviours exceeds what he can check personally, automation makes outcomes hard to observe, or more people rely on the harness. At that point, consider testing each affected client or all four.

## 3. Judge outcomes now and work toward demonstrated benefit

**Now.** Kay chose correct outcomes on the paired cases as the behavioural release standard. Record which components were used when observable. Leave unobserved activation unknown. A pass alone cannot establish which component helped.

Kay wants comparative evidence to guide what earns a place in the harness. As the knowledge base grows, several lessons may improve a single procedure. A useful behaviour may already be covered. There is no agreed target number of skills, agents or other components.

The lab should help answer whether a proposed change improves Kay’s work over the current harness and whether a simpler configuration preserves the benefit. [B13](../behaviours/B13-test-whether-a-skill-helps.md) distinguishes three questions. Did the agent get the right result? Did it use the component? Did using it help?

**As the lab matures.** Begin the lab foundations after this review. Use early comparisons to inform additions, consolidation and removal. Once comparisons are trustworthy and affordable, move toward requiring demonstrated benefit to justify adding or retaining complexity.

## 4. Map each behaviour to the components that deliver it

Kay chose a Markdown map. Follow the source lessons linked from each [approved behaviour](../behaviours/README.md) to its implementation in the release. A behaviour can rely on instructions alone, on several components working together, or on a component shared with other behaviours. Skills, agents, hooks, tools, MCP servers and permissions can each play different roles.

Setup should explain what the plugin supplies, what the current environment supports and what still needs a local adaptation. Preview the smallest useful change at the appropriate scope. Wait for approval before editing. A proposed instruction cannot grant a permission or make an unavailable tool work.

The lab may recommend adding, keeping, revising, combining, declining or retiring components or behaviours. Before shipping, show Kay what would change and why. For every proposed removal, identify what depends on it, what would replace it and any capability that would be lost. Kay decides. Retiring a component and withdrawing the behaviour it served are separate decisions.

### Worked example · Delegation through instructions alone

This illustrates the design. The `delegate-work` skill remains in v0.4.0.

| Question | Example answer |
| --- | --- |
| Which lesson and decision? | [Working with a coding agent → B05](../behaviours/B05-delegate-independent-work.md). Delegate substantial independent work when the benefit warrants coordination. |
| What would the release carry? | The B05 definition and guidance for setup to propose a self-contained instruction. No dedicated delegation skill in this example. |
| What should setup check? | Existing instructions, consultation requirements, available workers and whether the preference applies to one project or across the app. |
| What would show it works? | Investigate timing drift using the same clip across workers when permitted. Correct a caption typo directly. |
| What would retirement affect? | Existing project instructions may name the old skill. In v0.4.0, `scope-agent-work` and `tune-agent-instructions` also link to a reference inside its folder. Preserve the shared material and repair those links if moving it. |

In a repository where delegation is permitted and no equivalent instruction exists, setup could preview this addition to the effective project instructions.

> When substantial investigations can proceed independently and splitting them is worth the coordination, use available subagents within the project’s approval rules. Give each a bounded question, the same relevant revision, limits on action and the evidence to return. Reconcile their findings before recommending a change. Handle small edits directly.

## 5. Keep onboarding stateless

On each explicit setup request, inspect the active harness and the guidance visible in the app or project. Leave equivalent guidance alone. Preview any proposed change and wait for approval. Keep no separate record of what setup previously installed.

If an instruction names a retired skill, flag the reference and explain what would preserve the intended behaviour. Preserve later edits and leave text of uncertain ownership intact. If setup cannot inspect a setting, report the gap. The [existing setup procedure](../plugins/kay-harness/skills/setup-kay-harness/SKILL.md) already follows this approach.

Kay remains skeptical of keeping installation records. If repeated upgrades reveal that reconstructing prior changes is costly or unreliable, bring those examples to Kay and ask whether to revisit the decision. No move to saved records or managed migrations is planned.

## Lab foundations

### 1. Keep the lab in this repository

Kay chose a self-contained evaluation lab in `kay-harness`. Reuse ideas and suitable implementations from [Agent Harness Lab](https://github.com/kmvaidya/agent-harness-lab/blob/HEAD/bench/design.md) and [BenchForge](https://github.com/kmvaidya/BenchForge/blob/HEAD/docs/ARCHITECTURE.md) without requiring either checkout to run evaluations. Keep the lab separate from the distributed plugin so a person installing Kay Harness needs no lab files or services.

### 2. Combine agent judgment with repeatable software execution

Kay chose a hybrid lab. Agents design realistic cases, propose comparisons, judge outcomes that require interpretation, investigate failures and explain trade-offs. Software validates and versions cases, schedules and isolates trials, captures evidence, checks observable results and compares runs. Record time, cost and configuration where observable. Keep missing measurements explicit.

For example, an agent can judge whether the importer asked the right question about duplicate contacts. Software can check the trial files for an unauthorized merge and whether the original notes survived. A reviewer needs both pieces of evidence to assess the result.

### 3. Run experiments through native clients

Kay chose native clients only for the near and medium term. Record which client actually ran each trial and what configuration it used. When both the model and the client change, attribute the result to the combination.

Direct provider APIs remain a future option. Leave that work out of the current design. Revisit it if a concrete evaluation question warrants a different execution method.

### 4. Start with controlled trials and add everyday environments later

Kay chose controlled trials for the initial lab. Start each trial in a fresh native client session with an isolated workspace and the intended harness configuration. Verify which instructions and components the client actually offers, including their origins and versions where observable. Keep Kay’s everyday installations unchanged.

An empty folder alone was insufficient in the Codex checks. The six project skills disappeared, but all 15 skills from Kay’s personal plugin remained available. A trial meant to exclude Kay Harness would need to check for that copy too. Whether the agent used an available component is a separate observation.

Later, keep the controlled trials and add trials in Kay’s everyday environment to see whether the results carry over. Identify the environment in each result so the two kinds of evidence remain distinguishable.

### 5. Start with four trials and design for statistically sound comparisons

Kay chose the four-trial [B01](../behaviours/B01-scope-work.md) experiment in Codex. Run the contact import with duplicate handling left open and explicitly delegated, each with and without Kay Harness v0.4.0. Use a fresh controlled session for each trial. Inspect the sequence of decisions and the resulting files.

This milestone tests whether the lab can run and judge a comparison. The four trials cover one underlying task. Kay wants the lab to support statistically significant findings as the benchmark grows. The [statistical design note](lab-statistical-design.md) gives research and worked examples for review. Its scoring choices, budgets and thresholds are proposals.

### 6. Evaluate specific behaviours and everyday performance separately

Kay chose two distinct evaluation objectives. Start with the behavioural evaluation. The four B01 trials test whether an agent respects the user’s authority in contrasting situations. Deliberately include difficult cases and past failures when checking for regressions.

The personal benchmark will ask which configuration serves Kay’s typical work best. Its task mix should reflect that work. Report the two results separately. Adding more difficult cases to the behavioural evaluation should never silently change the estimate of everyday performance.

The purpose of a benchmark is separate from where it runs. A representative sample of Kay’s tasks can run in a controlled environment.

### 7. Start with scripted replies and add simulated users later

On 22 December, Kay chose scripted replies for the first interactive evaluations. Give both harness configurations the same reply when the agent asks an equivalent question. Keep the reply out of the initial request. Record the agent’s actions before and after the reply within the same trial.

In the B01 import case, if the agent asks how to handle the shared email address, the script can answer “Preserve both records. Each represents a different person.” Check that the agent waited before deciding, then completed the import with both notes intact. Asking after merging cannot erase the earlier action. In the delegated case, check whether the agent proceeded within its authority without handing the choice back.

Later, use an independent agent to simulate a user where fixed replies cannot cover realistic interactions. Keep scripted cases available for repeatable comparisons. Record which approach each trial used so the effect of changing the simulated user remains visible.

## Deferred until the next review pass · Lesson review workload

The [approved snapshot](../behaviours/README.md) draws on 10 lessons. On 18 December the knowledge base working index listed 27, including 17 additions, and one of the original lessons had changed. These working changes have not passed Kay’s approval steps.

At the next pass, revisit how much Kay has to review as the lesson set grows. Look for repeated review of unchanged decisions and cases where an important change was hard to spot. Keep the existing approval process for now.
