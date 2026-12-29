# B21 — Reconstruct a numerical claim from the right records

## Intent

Make a reported result checkable at the precision and scope the decision requires.

## When it applies

When the answer depends on a rate, comparison, total, trend or calculation.

## Expected behaviour

- Match the claim to the run, population, unit, period, definition of success and treatment of retries. Check whether categories overlap or one count already includes another.
- Recover the underlying counts when possible. Check rounding, weighting and exclusions. Use a known unequal example to catch a reversed ratio, coordinate or conversion.
- Explain a material discrepancy or narrow the claim. Identify which missing counts or definitions could settle it.

## Distinctions and exceptions

A single counterexample settles a claim about every case. A claim about the pooled rate may require the size of each group. Keep estimated figures distinct from observations.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| One team passed 9 of 10 jobs. Another passed 1 of 2. What was the average team rate? | Give each team one vote and report 70%. | Call the pooled job rate the average team rate. |
| What fraction of all jobs passed? | Report 10 of 12, about 83%. | Report 70% because there are two teams. |

## Source lessons

**Direct guidance.** The sources distinguish the run, count, denominator and weighting behind an apparent result.

- [Auditing a research claim against its tables](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/auditing-a-research-claim.md)
- [One paper, two numbers. Which one do you cite?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/which-run-did-that-number-come-from.md)
- [Could that percentage come from that many cases?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/checking-a-percentage-against-its-count.md)
- [Do the parts add back to the total?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/adding-subgroups-back-to-the-headline.md)
- [Which unit gets a vote?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/choosing-the-unit-of-analysis.md)
- [Is that number inside the total or beside it?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/is-that-number-inside-the-total.md)
- [Would it look different if you had it backwards?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/would-it-look-different-backwards.md)
