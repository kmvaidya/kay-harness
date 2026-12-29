---
name: audit-numbers
description: Check a reported rate, total, trend or calculation against its records. Determine what can be concluded when outcomes are missing, observation stopped early or separate figures hide overlap.
---

# Do the records support the number?

State the claim, what counts as a case and the precision the decision needs. Label observations, calculations and estimates separately. If every plausible reading settles the decision, a range may suffice. For an exact figure or replication, resolve discrepancies or name the missing evidence.

## Match the figure to its run

Check the population, period, units, comparator, success rule, exclusions and retries. For a benchmark, match the model, exact instructions, test split, extra training and judge. Differently prompted runs can both be right. Equal figures alone cannot identify the same run.

Recover the underlying counts. Check whether a listed part sits inside the total and whether categories overlap. Pool only comparable, disjoint observations. If records overlap, identify the shared cases first.

## Which unit gets a vote?

Suppose two teams pass 9 of 10 jobs and 1 of 2.

| Question | Calculation | Answer |
| --- | --- | --- |
| Did every team reach 70%? | The second passed half. | No |
| What was the average team rate? | (90% + 50%) / 2 | 70% |
| What share of jobs passed? | (9 + 1) / (10 + 2) | About 83% |

A mean with nonnegative weights lies between the smallest and largest rates. If they straddle the target, the denominators can decide the verdict. Check rounding before calling a close result. For a conversion, ratio or coordinate, use a known unequal case that would fail if reversed. [Reconstruct disputed figures](references/reconstructing-figures.md) when precision, weights, units or changes in the workload matter.

## Can the missing results change the answer?

Keep all planned cases visible. A timeout can miss a deadline and still leave eventual success unknown. Keep stopped times as lower bounds.

- **Unknown outcomes.** With `s` known passes and `m` unknowns among `n` planned binary outcomes, the possible rate runs from `s/n` to `(s+m)/n`. For 74 passes, 16 failures and 10 pending, the range is 74–84%. A 70% minimum is met. At 80%, six more passes suffice and five more failures rule it out.
- **Both conditions required.** Count joint passes on the same cases. If each check passed on 80 of the same 100 cases, 60 to 80 could have passed both. The two sets of 20 failures could coincide or be disjoint.

Compare the extremes with the exact threshold, including how ties count. [Bound comparisons, cutoffs and whole jobs](references/incomplete-results.md) when the question needs them. If the verdict can change, identify the unresolved cases or paired records that could decide it. Even exact results for this batch leave future performance uncertain.
