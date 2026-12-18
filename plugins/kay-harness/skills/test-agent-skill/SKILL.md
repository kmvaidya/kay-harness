---
name: test-agent-skill
description: Test whether an agent skill helps, diagnose selection or instruction failures, or compare possible skill procedures using repeatable tasks.
---

Separate three questions. Can the agent follow the skill when named? Does it select the skill for the right requests? Does making it available improve what the user receives?

## Preserve the decision in a replay

Start with the ordinary request before anyone supplied hints. Save the starting evidence, the mistake and the smallest check that reveals it. Replace private details while preserving the decision. Add a neighbouring case where the opposite action is right. Keep the expected answer out of the prompt.

For example, two reports might describe the same trial. Also try two similar reports that really are independent. Check that the recommendation counts the trials correctly and preserves conflicting findings.

## Vary the request and availability separately

| Trial | What to learn |
| --- | --- |
| Ordinary request, skill available | Did the client offer the skill and did the agent select it? |
| Same request, skill absent | How does the result change without it? |
| Same request with only the skill name added | Can the agent apply the procedure? |
| Ordinary request with surrounding context | Does context change selection or the conclusion? |
| Nearby request outside scope | Does a spelling fix launch an investigation? |

Use fresh sessions. Hold model, effort, tools, permissions, other guidance and starting files fixed across the comparison. Hide the condition from the grader. Save the answer alongside the trace, settings, inputs and skill version. Record outcome, process, style and efficiency separately. Count each completed command once and track retries, elapsed time and cost.

Check the client’s available instructions and load events. Mark unobservable selection or execution **unknown**. A good answer alone can’t establish skill use.

## Decide what to change

- **Only naming works** — Check availability and try an equally clear unnamed request to isolate clues in the name.
- **Loaded but wrong** — Check access to the evidence. Find the earliest observable point where the error could have been caught.
- **Both succeed** — Compare cost and unnecessary work. Test the case that requires the opposite choice.
- **Unwanted selection** — Narrow the trigger and repeat the ordinary request too.
- **Same grade, different decisions** — Keep the pair, change the check and replay earlier cases. Record what the new check catches and costs.

For a new procedure, compare unaided runs first. Trace a success, a plausible failure and an alternate success. Change one thing at a time and try unseen cases. Leave the order open when several methods work. Test whether a broader request still surfaces unexpected evidence.

If later work depends on a decision, verify its supporting evidence before continuing. Allow an unresolved answer. Use the [worked handoff](references/testing-whether-an-agent-skill-helps.md#make-one-decision-predictable) to weigh the cost of a separate call against the ability to inspect or retry it. A schema constrains the answer, leaving the internal sequence unverified.

When [testing delegation or reasoning effort](references/testing-whether-an-agent-skill-helps.md#isolate-the-effect-of-delegation-and-effort), vary one at a time. Compare solo work with optional delegation. Check who actually did the work and include worker costs. Two solo runs leave handoff untested. To test it directly, assign independent questions in a separate trial. Also try a case where one answer depends on the other.

Repeat close comparisons before changing defaults. One failure gives you a useful case and little evidence of its frequency.
