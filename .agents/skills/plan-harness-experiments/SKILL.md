---
name: plan-harness-experiments
description: Use when choosing the next trial, estimating uncertainty, screening configurations, comparing search strategies, testing controls or pricing additional work and reuse.
---

# Choose a trial that could change the decision

What can Kay keep if the trial disappoints? Name the outcome, smallest worthwhile gain and available budget. For a single proposed change with a known check, go straight to [evaluating it](../evaluate-harness-change/SKILL.md).

- [Assess uncertainty](references/uncertainty.md) before setting a threshold, choosing sample size or acting on an apparent lead after repeated comparisons.
- [Choose trial coverage](references/trial-coverage.md) for pilots, repeat failures, repairs, multistep jobs and gaps between checks.
- [Compare costs](references/costs.md) when pricing a successful result, a retry, a switch or a reusable component.

## Choose the next candidate

With a reliable test, equal costs, equally valuable points and a retained baseline `b`, weight each gain `max(0, score − b)` by its probability and sum. A rare large win can beat a certain small gain. If the choice is binding, include losses. Check whether plausible changes in odds or cost reverse the choice. Retest noisy winners against the baseline on fresh tasks.

## Find where the search loses good options

Trace the controls to the configurations they can produce. A single switch enabling every skill together cannot isolate one skill. For generated instructions, a fruitless search leaves reachability open. Save proposals. Try independently chosen controls at the same budget with the same model, examples and grader. Include a handwritten alternative.

For independent draws with equal hit probability `p`, the chance of at least one hit in `n` tries is `1 − (1 − p)^n`. Near-duplicates may share failures. Independently assess every candidate in a sample of whole pools. How often did a qualifying option appear? When present, how often did the selector find one? Diversify proposals for the first problem and check the grader for the second.

## Reserve confirmation before screening

Set aside unseen tasks and the cost of full rechecks first. Keep related variants together. Screen alternatives on shared cases, including rare failures early. Give survivors fresh batches at each stage. Recheck some discarded options for missed winners. Freeze the selection before the unseen test. A perfect score among many contenders can arise by chance.

Compare guided and random search with the same generator, target, examples, controls, scoring and duplicate policy. Match trials to test guidance, then match total spending to decide which search to use. For example, if guidance costs five trials, save the random choice after 20 trials and again at 25 to compare with 20 guided trials. Count cases per trial, repeated proposals, calls, tokens, time and one-time or recurring setup. Repeat whole searches with different seeds. Compare winners on the same unseen tasks and report variation across searches.

## Decide whether to buy another batch

For each task, compare shorter and longer prefixes of one randomized sequence with the method fixed. Divide the gain by the actual number of extra observations. Include losses and collection and processing costs. Keep budget and benefit separate if units differ. Estimate uncertainty across independent tasks, preserving pairs.

Stop expanding if even the plausible upper gain falls short. If the interval crosses the threshold, more independent tasks may help. Test the stopping rule on fresh tasks. Target a subgroup only if recognizable before spending.

## Check what else the control changed

- **Longer evidence.** Keep the title, snippet, position and competitors fixed. Compare omission with the original passage and a replacement of equal length. Unrelated filler can contradict the title. Try a matching passage from the same source. Change the question so the replacement answers it. Does selection follow the useful evidence?
- **Encoder memory.** For full attention over `n` equal sequences of length `L`, separate encoding reduces score entries per head per layer from `(nL)²` to `nL²` only if computation skips other blocks. Masking an allocated square preserves its size. Measure peak memory and exact results on self-contained records and on separate amendments that overturn them. Try grouping related records if delayed comparisons lose corrections. Separate encoding says nothing about statistical independence.
