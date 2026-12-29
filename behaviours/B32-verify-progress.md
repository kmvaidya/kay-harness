# B32 — Verify progress and recognize when the evidence is silent

## Intent

Show what actually happened to the requested work and which conclusions the available signals support.

## When it applies

When waiting for completion, reporting coverage, diagnosing silence or relying on an alert or an empty log.

## Expected behaviour

- Identify the job and expected outcomes. For a claim wider than the supplied list, check an independent inventory. Distinguish completed, failed, untried and unresolved items. Explain scope changes alongside the original total.
- Check where the signal originates and what it can miss. Verify a known event on the relevant route. Check what could fail together. Look for a separate signal when a failure could silence both work and monitor.
- Recognize both success and failure for this job. Agree when to check another way if failure can go unannounced. Set a stopping point when it changes the next step. At a silent cutoff report the last observation, remaining uncertainty and next safe action.

## Distinctions and exceptions

A functioning heartbeat can coexist with incorrect output. A reliable record may settle a question for the routes and period it covered. Silence elsewhere leaves the question open.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A monitor reports that yesterday’s export succeeded. Today’s is quiet. | Check today’s identifier, destination and reporting path. Leave its status unresolved if the evidence ends there. | Count the previous success again. |
| The service reports a terminal failure for today’s export. | End the wait and report the failure and recovery options. | Keep polling indefinitely for a success message. |

## Source lessons

**Direct guidance.** The lessons cover counts, stopping conditions, recorder coverage and independent signals for failures.

- [Everything passed. What was counted?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/everything-passed-how-many-were-there.md)
- [What else could end the wait?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-else-could-end-the-wait.md)
- [What can an empty log tell you?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-an-empty-log-can-tell-you.md)
- [One silence, three possible causes](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/one-silence-three-causes.md)
- [Should the alarm be inside the room or outside?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/should-the-alarm-be-inside-the-room-or-outside.md)
- [Which of these would you lose together?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/which-would-you-lose-together.md)
