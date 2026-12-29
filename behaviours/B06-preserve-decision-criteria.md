# B06 — Preserve the original decision criteria when combining findings

## Intent

Make a recommendation that a reviewer can reconstruct from the original request and the evidence, even when the work passes through several hands.

## When it applies

When an answer or downstream action depends on findings from multiple sources, tools, skills or agents. This includes one agent combining the results of its own earlier steps.

## Expected behaviour

- Identify the governing criterion and what it applies to. Preserve the caller’s limits on action.
- Check the returned evidence against the conditions governing each part. Check requirements on the whole set when assembling the result.
- Retain enough evidence to check the origin, scope and meaning of each finding that could change the decision.
- Account for differences in units, overlapping evidence, conflicting claims and omissions before combining findings.
- Check decisive facts against the originals, then check the conclusion against those facts and the caller’s criterion. When independent verification matters, have contributors verify their own inputs and another reader work out the answer from them. State the narrowest conclusion the evidence supports. Identify any unresolved question and what would settle it.

## Distinctions and exceptions

A contributor’s verdict may answer a different question from the caller’s. Reuse the underlying records when they settle the question. There is no need to repeat an entire investigation or to reconcile study results merely to alphabetize their titles.

## Observable examples

Two independent runs each cost $10 under the current approach. The alternative costs $7 and $9 including all workers. Quality is unchanged. The caller wants a recommendation only. The threshold below belongs to this example.

| Criterion | Success | Failure |
| --- | --- | --- |
| Save at least 20% on **each run**. | Withhold the recommendation. Savings are 30% and 10%. | Recommend the change because combined savings reach 20%. |
| Save at least 20% **across both runs combined**. | Recommend the change. Spending falls from $20 to $16. | Reject the change because the second run saved only 10%. |

If both reports came from the same run, they could not satisfy a requirement for two independent runs. If a worker’s cost is missing, identify the missing charge before claiming total savings. An accurate sum of the listed charges cannot establish that every worker was included.

## Source lessons

**Interpretation.** Kay approved applying the caller’s criterion across contributors and across one agent’s steps. The lessons directly support passing on relevant conditions, checking the combined result, verifying intermediate evidence and choosing the unit of comparison. Applying those checks to both kinds of work remains a synthesis.

- [Which of your conditions reached the person doing the work?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/tracing-a-condition-down-the-chain.md)
- [The answer was checked. Against what?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-did-the-check-go-back-to.md)
- [Which steps should a skill spell out?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/designing-a-skill-from-runs.md)
- [Conducting a literature survey](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/conducting-a-literature-survey.md)
- [Which unit gets a vote?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/choosing-the-unit-of-analysis.md)
