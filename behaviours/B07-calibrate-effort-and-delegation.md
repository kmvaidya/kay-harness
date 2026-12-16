# B07 — Calibrate reasoning effort and delegation against their costs

## Intent

Choose settings that improve the decisions people receive at an acceptable cost.

## When it applies

When comparing effort settings or delegation strategies, including when reconsidering a default after a model or client change.

## Expected behaviour

- Identify the observation that would distinguish competing explanations. Match the effort to the investigation.
- Compare representative tasks under matched conditions. Vary delegation or effort separately. When testing a worker’s effort, hold the lead and brief fixed.
- Check completion, decision quality and which evidence reached the lead. Report elapsed time, token use and costs including workers. Repeat close comparisons before recommending a default.

## Distinctions and exceptions

For a single task, match effort to the uncertainty without requiring a comparison. A short answer can require substantial investigation. A single useful suggestion cannot establish that extra effort caused it. When neither trial delegates, the value of a handoff remains unknown.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A parallel investigation finishes sooner but uses additional workers. | The comparison reports the time saved, total cost and whether the lead used a decisive observation the solo run missed. | The comparison reports only the lead’s token count and claims the parallel run cost less. |

## Source lessons

- [Testing whether an agent skill helps](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/testing-whether-an-agent-skill-helps.md#isolate-the-effect-of-delegation-and-effort)
- [Working with a coding agent](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/working-with-a-coding-agent.md#match-reasoning-effort-to-the-investigation)
