# B22 — State what incomplete or separate results can establish

## Intent

Make a decision when all feasible completions agree and expose the missing evidence when they disagree.

## When it applies

When outcomes are missing, observation stopped early, or separate totals hide whether the same cases met multiple conditions.

## Expected behaviour

- Keep all intended cases visible. Distinguish a known failure on the criterion from an unknown outcome. Preserve lower bounds from work stopped at a limit.
- Give the best and worst results consistent with the record. For a joint requirement, count successes on the same cases or bound the overlap.
- Compare the bounds with the decision threshold. If the answer can change, identify which unresolved cases or paired records matter.

## Distinctions and exceptions

Bounds on the observed cases leave uncertainty about future performance. A deadline miss can be known even while the eventual result remains unknown.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| Of 100 assigned items, 74 passed, 16 failed and 10 are unresolved. The minimum is 70. | The possible total is 74–84. This batch already clears 70. | Delay the decision until all 10 are resolved. |
| The minimum is 80 on the same batch. | Keep the verdict open. Six more passes suffice and five more failures rule it out. | Use 74 out of 90 observed items to certify 80 out of 100. |

## Source lessons

**Direct guidance.** The lessons give bounds for missing outcomes, paired requirements and incomplete observation.

- [Could the missing numbers change the winner?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/bounding-missing-outcomes.md)
- [How often are both requirements met?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/measuring-joint-success.md)
- [What can a cut-off sample still tell you?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-a-cut-off-sample-can-tell-you.md)
- [Everyone met the target. Why does the whole still fail?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/counting-failed-checks-or-failed-jobs.md)
