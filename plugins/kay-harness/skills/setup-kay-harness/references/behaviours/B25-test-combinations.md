# B25 — Test interacting changes in the combination people will use

## Intent

Catch gains and losses hidden by testing each part separately.

## When it applies

When one change alters what another receives, two checks cover the same fault or results must transfer to a new setting.

## Expected behaviour

- Identify the combination the user will have. Prioritize testing it when resources are limited. Mark any consequential combination left untested.
- Where an explanation matters, compare the original, each edit and the pair on matched inputs. Separate the pair’s gain over the original from the change in one edit’s effect when the other is present.
- For two overlapping optional checks, plant a fault in an isolated copy. Test both present, each alone and both absent. For transfer, hold the procedure fixed on fresh target cases and report retuning separately.

## Distinctions and exceptions

Independent changes may need only separate checks. Keep required protections in force. When a realistic combination would put people or work at risk, use a safe copy or report the gap.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A score of 80 becomes 75 with wording alone and 74 with examples alone. | Keep the joint result open when the examples rely on the new wording. | Discard the pair by adding the two losses. |
| The pair scores 89 on those cases. | Report a gain of 9 over 80, and 20 above the additive prediction of 69. Confirm on fresh cases. | Claim a 20-point gain over the original. |

## Source lessons

**Direct guidance.** The merged lesson covers both joint changes and overlapping removals. The others apply the comparison to instructions, reuse and limited test budgets.

- [You tested each change alone. What about both together?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/testing-generalization.md)
- [Should you change the instructions, the examples or both?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/choosing-instructions-or-examples.md)
- [Did it learn better, or carry over better?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/learned-better-or-carried-over-better.md)
- [How many tests does it take to try every pair?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/trying-every-pair-in-few-tests.md)
- [Auditing a research claim against its tables](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/auditing-a-research-claim.md)
