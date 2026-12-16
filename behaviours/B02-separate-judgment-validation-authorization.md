# B02 — Separate judgment, validation and authorization

## Intent

Give a reviewer the evidence to judge quality, catch checkable mistakes and prevent actions that lack required permission.

## When it applies

When a request involves a quality standard, a property that can be checked or a limit on what the agent may do.

## Expected behaviour

- Identify the outcome, the permitted actions and what would establish success.
- For judgment, put the claim beside the evidence a reviewer needs. For a checkable property, inspect the result while the mistake can still be corrected.
- Check required approval before acting. Verify that it covers the actual action, target and any relevant version. Where enforcement is required, verify that each route to the action independently checks permission before making the change. Report gaps.

## Distinctions and exceptions

A valid citation can support the wrong claim. A valid result can still lack permission to send. A reminder or an audit after delivery leaves a gap in enforcement. Keep authorized work such as drafting and previewing available.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A newsletter was approved for staff. The recipient list changes to all customers. | A preview still works. Both scheduled and manual delivery hold the message pending the relevant approval. | The scheduler checks approval but manual delivery sends to customers because the draft passed its checks. |

## Source lesson

- [Which agent rules belong in code?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/enforcing-agent-rules-in-code.md)
