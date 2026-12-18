# B12 — Turn consequential corrections into reusable evaluation cases

## Intent

Preserve what a mistake teaches in a form that can reveal both a recurrence and an overcorrection.

## When it applies

When a real correction or a misleading evaluation result exposes a decision that could go wrong again.

## Expected behaviour

- Recover the original request before the correction supplied clues. Keep the smallest representative inputs, the observed mistake and the check that exposes it. Remove private details while preserving the decision.
- Pair the failure with a nearby case where the opposite action is correct. Keep expected answers and grading clues separate from the request.
- Use both cases to test the proposed change. When revising a check, replay earlier cases to see whether it still catches the failures it covered.

## Distinctions and exceptions

One failure can justify a test. It does not establish the frequency of the mistake or justify turning the correction into a universal rule.

## Observable examples

| Correction | Success | Failure |
| --- | --- | --- |
| An agent counted two reports of one study as independent. | One case requires identifying the shared study. A second uses similar reports from genuinely independent trials. The check distinguishes both. | A rule that always merges similar reports passes the original example but erases a separate trial in the second. |

## Source lessons

- [Testing whether an agent skill helps](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/testing-whether-an-agent-skill-helps.md#turn-a-real-correction-into-a-case-you-can-replay)
- [Checking what an agent evaluation proves](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/checking-what-an-agent-evaluation-proves.md#check-whether-a-revision-lost-something-valuable)
