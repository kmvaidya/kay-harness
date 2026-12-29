# B26 — Choose the next trial by what it could change

## Intent

Spend the next unit of work where the result could improve the choice.

## When it applies

When choosing among trials, searching for a better option or deciding whether another batch is worthwhile.

## Expected behaviour

- Establish the available fallback, the cost of learning and how to recognize a useful result. Compare likely gains above what can be kept. Include losses when the decision is binding.
- When search stalls, check whether good candidates could be produced, whether they appeared and whether the selection method recognized them. Change the part that lost them.
- Weigh the likely benefit of more information over the remaining decisions against its cost and risk. Preserve resources for independent confirmation.

## Distinctions and exceptions

A fallback has value only if the user can keep it and the test can identify a better result. A fruitless search under one method leaves other methods open.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| At equal cost, keep 72 on a loss. Choose 74 for sure or a 20% chance of 90 and otherwise 60. The test is reliable and every point is worth the same. | Try the uncertain option. Keeping 72 on a loss gives 75.6 in expectation. | Count a loss to 60 even though the user keeps 72. |
| The result is binding. | Choose 74. The uncertain option now averages 66. | Value the uncertain option as though 72 were still available. |

## Source lessons

**Direct guidance.** These lessons separately address the value of a fallback, reachable candidates, losses during selection and the value of additional trials.

- [When is the riskier experiment worth running?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/choosing-the-next-experiment.md)
- [What options does a smaller search space rule out?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/testing-a-smaller-search-space.md)
- [How likely is a search to find one good candidate?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/finding-one-good-candidate.md)
- [When is another observation worth collecting?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/measuring-diminishing-returns.md)
- [How to screen many alternatives without fooling yourself](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/screening-many-alternatives.md)
- [Should you drop the weaker option, or just try it less?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/drop-it-or-try-it-less.md)
