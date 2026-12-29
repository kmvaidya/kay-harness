# B34 — Continue only the work that remains valid when a step fails

## Intent

Preserve useful independent results while keeping a missing condition from turning into a misleading success or an unsafe action.

## When it applies

When a batch, workflow or handoff can lose an item, a required check or information needed by a later step.

## Expected behaviour

- Identify which outcomes depend on each missing item. Distinguish an optional extra, a limit, a required input and one part of an indivisible change.
- Complete independent work within scope. Hold affected actions and conclusions when the missing part changes their meaning or removes a required protection. Keep inseparable effects together.
- State what succeeded, what is missing and how to proceed. Verify that refusal or missing information leads to a usable next step, even when more than one step can fail.

## Distinctions and exceptions

Report inconclusive checks separately and follow the agreed rule for that outcome. A required yes must still be obtained. A clearly labelled subtotal may answer a narrower question. It cannot certify a full total. An alternative path must still honour required approvals and constraints.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| Eleven branches supplied figures. The user wants the available figures now. | Provide the subtotal for 11 of 12 and name the missing branch. | Suppress every usable figure. |
| A payout requires the certified total for all 12 branches. | Hold the payout and identify the missing evidence. Continue independent reconciliation. | Use the subtotal as though the missing branch reported zero. |

## Source lessons

**Direct guidance.** The lessons distinguish optional items from limits and require a workable response when a step cannot be completed.

- [Go on without it, or stop?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/one-bad-item-in-a-batch.md)
- [What happens to someone who can't finish this step?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/when-someone-cannot-finish-a-step.md)
- [Nobody is there to say yes. What should the job do?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/when-nobody-is-there-to-say-yes.md)
- [The check found nothing. Does the work go ahead?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/when-the-safety-check-breaks.md)
