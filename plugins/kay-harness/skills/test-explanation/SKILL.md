---
name: test-explanation
description: Diagnose a failure or trend, check whether a change caused it, distinguish competing explanations or estimate which repair could prevent the most harm.
---

# What would have happened without the change?

State what changed, who experienced it and what you would expect without the suspected cause. A warning can justify inspection before the cause is clear. Weigh the risk of delay against the harm of a mistaken intervention. A cheap rollback may protect users while you investigate. Removing a safeguard could do more harm. Explain any protective recommendation separately from the evidence for a cause.

## Could the fault have appeared in this test?

Reproduce the reported conditions together, including version, account, workload and earlier steps. A clean run counts only if it could reveal the fault. Compare the same case on earlier and current versions where possible. Once the failure appears, vary one condition at a time.

| Result | What to check |
| --- | --- |
| Only the new version fails | Check intended behaviour. Try restoring the suspect step in a safe comparison and test related cases. |
| Both fail | Find the last working step. Check shared dependencies and the test itself. An old fault may still violate a promise to fix it. |
| Both pass | Look for a missing condition or an intermittent fault. Track which cases fail across repeats. |
| Only the old version fails | Check whether the new result meets the requirement and whether recovery happens anyway. |

For a new feature, try an ordinary input that needs it. This should fail on the old version because the feature was missing and pass now. If even that fails now, check the common path before blaming the unusual input.

## Which observation separates the explanations?

Ten failures in 200 requests and 50 in 1,000 both give 5%. Higher volume alone fits those counts. Among requests that reached the step, compare rates for similar cases under similar load and scrutiny. Include successes, compare severity and look for recording changes. Undoing a change that only increased exposure may leave the old failure rate intact.

Name a rival that also fits. [Test the step where their predictions differ](references/rival-explanations.md). For variable outcomes, rerun selected failures unchanged to measure spontaneous recovery. Include past passes to catch regressions. Check missing follow-ups. For a trend, compare with similar cases still on the old version over the same dates, assigning rollout randomly where feasible.

## Would the repair help?

List all blockers on each affected case. If late preparation and a slow driver each suffice to spoil a delivery, improving driving saves only orders with no other blocker. If only the two delays together spoil it, either repair can help.

[Estimate the effect of feasible repairs](references/choosing-a-repair.md), including new harm. Verify which cases actually received the change. Compare individual improvements and losses on fresh cases. Report what remains unresolved and what evidence could change the recommendation.
