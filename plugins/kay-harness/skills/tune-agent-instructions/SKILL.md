---
name: tune-agent-instructions
description: Diagnose agent failures or silent runs, calibrate reasoning and delegation, revise prompts or project guidance, or decide which rule, example or correction should carry forward.
---

Recover the request and expected behaviour. Locate the first observable divergence. Which guidance was available, which loaded, what did the agent do and what did the client display? Check missing inputs, failed calls, changed defaults and conflicting instructions before adding guidance.

## Find the cause

For a silent run, inspect events, display settings and rendering. Check [where updates disappeared](../delegate-work/references/working-with-a-coding-agent.md#when-a-long-run-goes-quiet). If someone still waits through long gaps, try a short finding after a stretch of silent work. Measure when the reader sees it. An unattended job may need less narration.

For interruptions or refusals, inspect the client's history, compaction, allowed instruction updates, response format and stop reasons. For an early stop, trace unfinished work and recovery. Try the model's recommended continuation instructions on the same obstacle. Check completion and tokens alongside a case where the agent still needs approval.

When advice looks missing, try the request again unaided, then with the right page open. If only the page rescues it, test the index or search. If skilled readers with the page also struggle, check its wording. For a recurring oversight try a short reminder and check for false alarms and displaced errors. Route cases needing an unavailable capability to someone who has it.

## Decide what should persist

- Apply a clear instruction within its scope. Keep a one-off exception local. Clarify a consequential ambiguity before saving anything. For a standing correction keep the trigger, action, scope and exceptions together. Test a fresh case inside and one outside, keeping explicit decisions authoritative.
- Label a rule inferred from examples as a hypothesis. Find another rule that fits and [test where their predictions differ](references/rules.md). A successful reconstruction cannot establish the original wording.
- Ask what a capable agent would miss after reading the code, tests and docs. Choose the narrowest place every affected reader encounters. Leave a single request to delegate in that request. If only research tasks benefit, put the invitation in the research skill. A rule needed across workflows can belong in the project instructions. Keep a personal preference that applies across projects in personal guidance. Keep one current answer and link to it across paths. Test real questions from root and nested starts. Date superseded entries.
- Compare successful and failed runs before mandating steps. Specify where evidence is lost and leave valid alternatives open. Plan ahead if the request settles the steps. Inspect first if one look settles them. If later results determine the next step, bound the run and preserve the acceptance checks.

Hold the model, tools, inputs and other settings fixed. Compare the unchanged version, each edit alone and interacting edits together. Inspect actual outputs and diffs for new mistakes, overreach and cost. Recheck exceptions and fresh cases on each affected model. Keep safeguards against serious rare errors even after a few clean trials.

## Choose effort and delegation

For one job, identify the observation that separates competing explanations. Weigh time saved against briefing and review. A brief answer can need substantial investigation. Ask for brevity directly if length is the issue.

Before changing defaults, check existing invitations and [model-specific guidance](../delegate-work/references/working-with-a-coding-agent.md#match-reasoning-effort-to-the-investigation). Change the model with a distinctive previous effort setting and verify the combination actually used. Compare representative investigations and a small task. Vary delegation or effort separately. Keep the lead and brief fixed when varying one worker. Include optional trials where nobody delegated. These leave the handoff untested.

Check each worker's model and effort, the evidence the lead used, completion, elapsed time, total work, tokens and cost. Check [review capacity](../delegate-work/references/effort-and-capacity.md) for repeated work. Repeat close comparisons before recommending a default. Keep a useful recurring invitation in one place and have the lead reconcile findings.
