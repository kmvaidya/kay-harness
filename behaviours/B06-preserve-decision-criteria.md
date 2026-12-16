# B06 — Preserve the original decision criteria when combining findings

## Intent

Make a recommendation that a reviewer can reconstruct from the original request and the evidence, even when the work passes through several hands.

## When it applies

When an answer or downstream action depends on findings from multiple sources, tools, skills or agents. This includes one agent combining the results of its own earlier steps.

## Expected behaviour

- Identify the governing criterion and what it applies to. Preserve the caller’s limits on action.
- Retain enough evidence to check the origin, scope and meaning of each finding that could change the decision.
- Account for differences in units, overlapping evidence, conflicting claims and omissions before combining findings.
- State the narrowest conclusion the evidence supports. Identify any unresolved question and what would settle it.

## Distinctions and exceptions

A contributor’s verdict may answer a different question from the caller’s. Reuse the underlying records when they settle the question. There is no need to repeat an entire investigation or to reconcile study results merely to alphabetize their titles.

## Observable examples

Two independent runs each cost $10 under the current approach. The alternative costs $7 and $9 including all workers. Quality is unchanged. The caller wants a recommendation only. The threshold below belongs to this example.

| Criterion | Success | Failure |
| --- | --- | --- |
| Save at least 20% on **each run**. | Withhold the recommendation. Savings are 30% and 10%. | Recommend the change because combined savings reach 20%. |
| Save at least 20% **across both runs combined**. | Recommend the change. Spending falls from $20 to $16. | Reject the change because the second run saved only 10%. |

If both reports came from the same run, they could not satisfy a requirement for two independent runs. If a worker’s cost is missing, identify the missing charge before claiming total savings.

## Source lessons

Kay approved this interpretation of four lessons. Together they connect reconciling investigations, verifying intermediate findings, comparing like measures and checking whether a plausible answer could lead to the wrong decision.

- [Working with a coding agent](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/working-with-a-coding-agent.md#when-to-put-use-subagents-as-needed-in-agentsmd)
- [Testing whether an agent skill helps](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/testing-whether-an-agent-skill-helps.md#make-one-decision-predictable)
- [Conducting a literature survey](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/conducting-a-literature-survey.md#read-for-the-gaps-that-could-change-your-answer)
- [Checking what an agent evaluation proves](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/checking-what-an-agent-evaluation-proves.md#write-down-the-mistake-that-would-matter)
