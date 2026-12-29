# How much could the test rule out?

## Size the comparison for a worthwhile difference

For independent binary outcomes with similar rates averaging `p`, roughly `16p(1−p)/d²` cases per side give 80% power for gap `d` at a two-sided 5% level. Use proportions. From 70% to 80%, that is about 300 per side. Halving the gap roughly quadruples the work.

For paired or clustered data, plant realistic gains of different sizes in ordinary outputs. Repeat the full analysis, preserving pairs and independent groups. How often does it detect the worthwhile gain? A control given the answer can establish that a catch registers while leaving its feasibility open.

For a required rate, decide which mistake costs more. To limit false passes on independent trials with equal odds, choose the largest failure allowance whose cumulative binomial probability at the boundary fits that budget. Increase the sample if even zero failures is too lenient. Check how often a good method clears the bar and test separately any group that must pass.

## Count opportunities to fail

Recreate the reported conditions, including permissions, prior steps, load and timing. Check that a known failure registers. Force a suspected timing conflict where feasible. Compare like attempts across versions.

For independent matching attempts with failure probability `p`, all `n` pass with probability `(1−p)^n`. For a fixed test at 5%, challenging a 1% failure rate with no failures needs 299 attempts. Repeatedly extending a test until it passes changes the odds. Seek rare serious faults directly.

For a single defect affecting fraction `p` of `N` items, suppose detection stops rollout. Perfect inspection of `n` independent random draws leaves `Np(1−p)^n` damaged items on average, peaking at `p = 1/(n+1)`. Compare extra inspection with avoided repairs. Inspect unopened branches and test scale separately. After tuning draw fresh cases. Prevent intolerable harm or check every item.

Group random failures by remedy. Kinds seen once divided by failures sampled roughly estimates the chance the next failure is unfamiliar. Multiply by expected failure volume. Even zero leaves rare harms open. Reassess after changes.

## Test the difference directly

- **Paired pass or fail.** Verify disagreements, including omissions. Count wins and losses among independent cases where only one passed. Under equal odds, use a two-sided exact fair coin test on those splits. With only totals on identical cases, try the largest possible split count, the smaller of combined passes and combined failures. If inconclusive, get the pairs. To estimate absolute quality, sample agreements too.
- **Does one group benefit more?** Put an interval on the difference of gains, keeping shared cases paired. Separate significance verdicts or overlapping intervals cannot settle it.
- **Small enough to ignore?** Compare the whole interval with the agreed tolerance. A precise half-minute gain may be negligible. The same estimate with a range from five minutes lost to six saved leaves the choice open.
- **Only a paired t-test reported?** For an exact two-sided p-value and nonzero mean difference, divide its absolute magnitude by `T.INV.2T(p, pairs−1)` for the standard error. Centre the interval on the signed difference. For 95%, multiply the standard error by `T.INV.2T(0.05, pairs−1)` for the margin. Rounded inputs give estimates. Shared data can make this interval too narrow.

## Distinguish next-job variation from uncertainty in a mean

For independent comparable observations, the standard error of their mean is the sample standard deviation divided by the square root of their count. For a single future job inspect the spread of individual outcomes, including long delays. Report gains in units such as minutes or repairs.

Name what stayed fixed across repeats. Check signed offsets against a known result. A shared additive bias can cancel in differences while spoiling absolute estimates. For a guarantee, evaluate **every term** at local sample size, number of steps and plausible drift. Distinguish an average over calibration samples from protection for a particular sample at stated confidence. Compare the full bound with tolerance and show measured performance separately.
