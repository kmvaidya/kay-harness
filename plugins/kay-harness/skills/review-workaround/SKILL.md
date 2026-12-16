---
name: review-workaround
description: Decide whether to keep, narrow or retire an optional workaround in an agent harness by replaying the failure it was added to prevent.
---

Find the original failure and expected result. What has changed in the model, tools or workload? Which inputs does that change cover? A quiet month may just mean nobody supplied the problem input.

Keep required permissions and approvals in force throughout the comparison. A record of good results can inform an optional quality check. It grants no additional authority.

## Compare three choices on the same work

Prepare expected results independently of the workaround. Use the current agent and tools to replay the same inputs with the workaround everywhere, nowhere and only where it might still help. Include the original failure and a nearby case where applying the correction would be wrong.

Inspect the final results against the expectations. Count first-attempt acceptances and corrections. Separate routine review time from the cost of running the experiment. Report operating cost and time separately unless a conversion was agreed. Which individual error would change a decision even if the average looks good?

## Check that a narrower rule can find the risky cases

Try fresh inputs and missing or ambiguous labels. In the [chart example](references/retiring-a-harness-workaround.md#try-a-narrower-rule-alongside-removal), only built-in charts are known to convert units correctly. A chart with no type still needs review.

If the trial never exercised the original failing input, get that evidence before deciding. Keep the workaround where it still prevents consequential errors. Narrow it when those cases can be identified reliably. If the underlying fix covers the relevant cases, consider retiring the extra step and keeping the old failure as a test. Limit conclusions to the cases tested.
