# B13 — Establish whether a skill actually improves outcomes

## Intent

Distinguish the ability to follow a skill, the choice to use it and the difference it makes to the work the user receives.

## When it applies

When deciding whether to introduce, revise, keep or remove a skill based on how it performs.

## Expected behaviour

- Start with an ordinary request and a criterion that could change the verdict. Compare fresh runs with the skill available, absent and explicitly named. In the named request, add only the skill name.
- Try incidental context and a nearby request outside the skill’s scope. Hold the model, effort, tools, permissions, other guidance and starting inputs constant across comparable trials.
- Record what the client offered and loaded separately from the answer. Compare quality, process, clarity, elapsed time and cost. Hide the trial conditions from the outcome reviewer where possible.

## Distinctions and exceptions

A correct answer alone leaves skill selection unknown. Naming a skill can supply a clue. If only the named request succeeds, check availability and try an equally clear request without the name before changing the procedure. Repeat close comparisons before drawing conclusions.

## Observable examples

| Observation | Success | Failure |
| --- | --- | --- |
| Two answers correctly identify a reused study. Only one run offered the skill. Neither records loading. | Report equal accuracy on this case and unknown selection. Compare costs and try a harder case. | Credit the correct answer to the skill without evidence of use or improvement. |
| The user asks only to fix a typo in the study title. | The edit preserves the conclusion. | The skill starts a new investigation. |

## Source lesson

- [Testing whether an agent skill helps](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/testing-whether-an-agent-skill-helps.md)
