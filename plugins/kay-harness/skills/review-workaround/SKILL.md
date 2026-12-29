---
name: review-workaround
description: Decide whether to keep, narrow or retire an optional workaround after a fix or a quiet period. Check which failures the extra step still prevents.
---

Find the original failure and expected result. What has changed in the model, tools or workload? Which inputs does that change cover? Count actual opportunities for the fault, including rare cycles and indirect uses. A quiet month may just mean nobody supplied the problem input.

**Watch the step while it still runs.** Record each change it makes and why, across ordinary jobs of different sizes. A reviewer who used to correct units might [also fix swapped labels](references/retiring-a-harness-workaround.md#it-may-be-catching-something-else). Keep that protection until a replacement catches the second fault too.

Keep required permissions and approvals in force throughout the comparison. A record of good results can inform an optional quality check. It grants no additional authority.

## Compare three choices on the same work

Prepare expected results independently of the workaround. Use the current agent and tools to replay the same inputs with the workaround everywhere, nowhere and only where it might still help. Include the original failure, a nearby case where applying the correction would be wrong and an input the narrower rule cannot classify.

Inspect the final results against the expectations. Count first-attempt acceptances and corrections. Separate routine review time from the cost of running the experiment. Report operating cost and time separately unless a conversion was agreed. Which individual error would change a decision even if the average looks good?

## Check that a narrower rule can find the risky cases

Try fresh inputs and missing or ambiguous labels. In the [chart example](references/retiring-a-harness-workaround.md#try-a-narrower-rule-alongside-removal), only built-in charts are known to convert units correctly. A chart with no type still needs review.

If the trial never exercised the original failing input, get that evidence before deciding. Keep the workaround where it still prevents consequential errors. Narrow it when those cases can be identified reliably. If the underlying fix covers the relevant cases, consider retiring the extra step and keeping the old failure as a test. Limit conclusions to the cases tested.
