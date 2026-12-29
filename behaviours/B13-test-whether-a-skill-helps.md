# B13 — Establish whether a skill actually improves outcomes

## Intent

Distinguish the ability to follow a skill, the choice to use it and the difference it makes to the work the user receives.

## When it applies

When deciding whether to introduce, revise, keep or remove a skill based on how it performs.

## Expected behaviour

- Start with an ordinary request and a criterion that could change the verdict. Compare fresh runs with the skill available, absent and explicitly named. In the named request, add only the skill name.
- Try incidental context and a nearby request outside the skill’s scope. Hold the model, effort, tools, permissions, other guidance and starting inputs constant across comparable trials.
- Record what the client offered and loaded separately from the answer. Check the actual revision and whether the changed step occurred, including on successes.
- To judge the value of offering the skill, count all runs assigned the offer, including missed deliveries and ignored offers. Compare quality, process, clarity, elapsed time and cost. Hide the trial conditions from the outcome reviewer where possible.

## Distinctions and exceptions

A correct answer alone leaves skill selection unknown. Naming a skill can supply a clue. If only the named request succeeds, check availability and try an equally clear request without the name before changing the procedure. If the skill loaded but failed, check access to the evidence it needed. The agent may open the skill only on harder tasks. Comparing those runs with runs where it left the skill closed can mislead. Repeat close comparisons before drawing conclusions.

When adding or relabelling a skill, retest intended requests and similar ones already handled well. Weigh gains and losses by frequency and consequence. Check for shortened or missing descriptions.

## Observable examples

| Observation | Success | Failure |
| --- | --- | --- |
| Two answers correctly identify a reused study. Only one run offered the skill. Neither records loading. | Report equal accuracy on this case and unknown selection. Compare costs and try a harder case. | Credit the correct answer to the skill without evidence of use or improvement. |
| The claimed improvement follows an edit, but the client loaded the old copy. | Count the run in the delivery comparison. Verify the new copy before judging the edit. | Credit the edit with the gain. |
| The user asks only to fix a typo in the study title. | The edit preserves the conclusion. If the skill intrudes, narrow when it runs and recheck the research request too. | The skill starts a new investigation. |

## Source lessons

**Direct guidance.** The lessons separate delivery, voluntary use and overall benefit. They also check how introducing one skill affects requests that other skills already handled.

- [Testing whether an agent skill helps](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/testing-whether-an-agent-skill-helps.md)
- [The result didn't move. Which link broke?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/checking-that-a-change-arrived.md)
- [Was the help offered or actually used?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/separating-offered-help-from-used-help.md)
- [When does one more good item make a collection worse?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/when-does-one-more-good-item-make-a-collection-worse.md)
