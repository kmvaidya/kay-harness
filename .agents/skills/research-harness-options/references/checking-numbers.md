# Can we reproduce the number that decides the choice?

Write the claim in terms of cases, outcomes and conditions. Separate reported figures from estimates. If every plausible reading clears the same threshold, a labelled range may suffice. For replication or a close decision, trace the discrepancy.

## Which counts belong together?

Match each figure to [the run and the claim](../SKILL.md). Pool results only for disjoint cases measured alike. Different instructions can justify citing two scores separately. Their gap alone cannot isolate the wording.

- Does total input include reused text? Check the definition or try a known large reuse. Subtract each included item only once, even if categories overlap.
- To check a simple tally, round the neighbouring whole counts back to the printed precision. Check a column, since matches become easy when the step of `100/n` points is small. Test exclusions, weighting and partial credit. For summaries of the same repeats, start with tasks passing every try, subtract their contribution to smaller subsets of tries and check which whole counts fit all rows. Keep multiple solutions open.
- Rebuild means using each group’s share of the denominator, such as pages for errors per page. Medians need the underlying distribution. Check whether one split stands for many. With two distinct group means, solve `overall mean = p × A + (1 − p) × B` for the implied share. Compare across rows. Rounding can swamp small differences.

## Would a reversed convention or missing step pass?

Start with one worker to isolate local errors. Then combine unequal totals so doubling one cannot pass. Test at real scale for congestion. Check printed formulas with unequal, non-unit inputs against a known constraint such as probabilities summing to one. Verify implementation separately.

Choose a distinctive shared landmark off the diagonal to expose swapped coordinates, or a rate far from one to expose reciprocals. Check the actual handoff. Recheck every affected entry after a reversal. Preserve disputed labels until confirmed.

Change units and shift any arbitrary zero. Report differences in units, percentage points between percentages and relative changes against a meaningful nonzero baseline. Work back to the value a claim requires and verify independently. A probability starting at positive `b` can grow at most `1/b` times. Check odds or event counts for a larger multiplier.

## How many improvements did we see?

- Convert point changes back to net credit. Four passes’ worth of partial credit could involve many attempts. Compare unchanged repeats and retest extreme rows before claiming frequency changed. One verified serious incident merits attention.
- Factor measures over the same cases. If calls and corrections per task both double, corrections per call stay flat. Subtract fixed points before describing gains in earned credit.
- For missing results, [bound both rates](../../evaluate-harness-change/references/comparing-results.md) and resolve only cases that can change the ranking unless the margin matters. Similarly, if an extra review loses even at zero cost, stop pricing it.
- Reconcile summed gains minus summed losses with pair count × mean difference. Then apply a preset tie margin for noisy scores. Bound cases affected by concentrating or spreading lost marks. Count individual wins, average additive costs and inspect unacceptable losses separately.

## Which groups moved the result?

Rebuild each total with its own group shares. Apply new rates at old shares first to isolate the arithmetic contribution of changing rates. Reversing the order can change the split. If the change itself affects group membership, such as who opens a skill, use that split for diagnosis. Define groups beforehand to estimate effects.

Show each group’s weighted contribution and the rest. Check empty groups and [where workload changes the winner](../../evaluate-harness-change/references/comparing-results.md). Target a rollout only if worthwhile groups are identifiable in advance and gains hold on fresh cases. Protect rare high-cost cases.

For equal totals and equally many eligible recipients, compare running sums from largest down. A list never below the other is at least as uneven by measures respecting equalizing transfers. If sums cross, state which measure matters. Count safety violations separately.

## Who disappears at a limit?

- Test a session spanning a report boundary. Selecting only jobs started and finished within one window loses long jobs. Count completions once or carry open jobs. Check the first window, track revisions for reopened work and reconcile opening backlog + arrivals with completions + remaining backlog.
- Count timeouts as missed deadlines. Keep stopped times as lower bounds with counts and limits. Earlier thresholds remain observable, the full mean has a floor and the extreme tail may be unknown. Dropping whole records can bias earlier comparisons. Extend observation for a random sample if needed.
- Replay caps on all starts including slow days. Check missing endings, whole jobs interrupted and cost per success. Warn before stopping and plan recovery. For variable lengths consider silence plus a step limit against loops.
- At each layer measure misses among actual arrivals. A drop from 99% handled to 98% doubles onward traffic at fixed volume. Check discarded cases, direct traffic and outage loads against capacity. Limit bypass and phase in recovery.
