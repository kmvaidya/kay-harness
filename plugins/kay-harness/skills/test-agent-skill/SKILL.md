---
name: test-agent-skill
description: Test whether an agent skill helps, diagnose why it was missed or misused, or compare skill procedures on repeatable tasks.
---

Separate three questions. Can the agent follow the skill when named? Does it choose the skill for the right requests? Does offering it improve what the user receives?

## Save a decision that could go either way

Recover the ordinary request before anyone added hints. Keep the starting evidence, the mistake and the smallest check that reveals it. Replace private details. Add a nearby case where the opposite action is right. Keep the expected answer out of the prompt.

For example, two reports might describe one trial. Also try two similar reports from independent trials. Check the count and whether the recommendation preserves conflicting findings. See the [worked comparison](references/testing-whether-an-agent-skill-helps.md).

## Vary the request and availability separately

| Trial | What to learn |
| --- | --- |
| Ordinary request, skill available | Did the client offer it and did the agent choose it? |
| Same request, skill absent | What changes without it? |
| Same request with only the skill name added | Can the agent apply the procedure? |
| Ordinary request with incidental context | Does context change selection or the conclusion? |
| Nearby request outside scope | Does a spelling fix launch an investigation? |

Use fresh sessions. Match model, effort, tools, permissions, other guidance and starting files. Hide the condition from the outcome reviewer where possible. Save the answer, trace, skill version, artifacts, settings and inputs together. Score quality, process, clarity and efficiency separately. Count completed commands once. Record retries, elapsed time and total cost.

**Check delivery even on wins.** Inspect the list the client presented, the contents actually loaded and whether the changed step happened. Mark unobservable selection or execution **unknown**. If an old copy loaded, keep the run in the offer comparison. Verify delivery before crediting or dismissing the edit.

## Decide what to change

- **Only naming works** — Check availability. Try an equally clear unnamed request to isolate clues in the name.
- **Loaded but wrong** — Check access to the evidence. Trace the earliest point where the error could have been caught.
- **Both succeed** — Compare costs and unnecessary work. Test the opposite case.
- **Unwanted selection** — Narrow the trigger and repeat the ordinary request too.
- **Same grade, different decisions** — Keep the pair, revise the check and replay earlier cases. Record what it catches and costs.

To decide [whether to offer the skill](references/selection.md), include every run assigned the offer, even missed deliveries and ignored offers. Harder cases may prompt more use. After adding or relabelling a skill, retest intended requests and similar ones already handled well. Look for shortened or missing descriptions. Weigh gains and losses by frequency and consequence. One failure warrants a case but says little about frequency. Repeat close comparisons before changing defaults.

## Test a proposed procedure

Compare unaided successes, a plausible failure and another valid route. Change one thing at a time. Try unseen and incomplete cases. Leave the order open where several routes work. Check whether a broad request still surfaces unexpected evidence.

For a [decision that later steps rely on](references/designing-a-skill-from-runs.md#make-one-decision-predictable), pass through and verify the cited evidence. Allow an unresolved answer. A schema shapes the reply without verifying the steps taken. Split out a call only if inspection, retry or stopping is worth the cost and possible loss of context.

To test delegation, compare solo work with optional help at fixed lead settings. Check who did what and include worker costs. Two solo runs leave handoff untested. Test an assigned split separately on independent questions and on a case where one answer depends on another. To test effort, hold delegation fixed and vary one role at a time.
