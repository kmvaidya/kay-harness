# B09 — Recover safely from interrupted actions

## Intent

Finish authorized work when it is safe to continue and avoid duplicating an effect the first attempt may already have produced.

## When it applies

When a call fails, times out or returns an ambiguous result, or when deciding whether to resubmit a rejected request.

## Expected behaviour

- Identify what the call could have changed. Check the original target, inputs and available records for completed or partial effects.
- Follow a running job or verify a completed result. If the call had no effect, address the cause before retrying within scope.
- Bound the attempts, waiting time and cost. Count attempts toward the same goal across routes and sessions. Reassess when a material correction changes the chance of success. If repeating could exceed authorization, stop resubmitting. Report the last observation, the risk and the next safe check or decision.

## Distinctions and exceptions

A timeout leaves the outcome uncertain. A job can exist before it appears in a search. Rely on duplicate prevention only if the service guarantees it for the same inputs, key and time window. A safe read can often be repeated directly.

Match the response to the cause. Temporary overload may warrant a delay. A permission denial calls for checking the authorized route or obtaining the missing decision. Repeating a refusal unchanged can eventually win a mistaken pass. A service outage before review consumes time but supplies no judgment.

## Observable examples

Only one transcription is authorized. The service may also require consent from the speaker.

| Evidence | Success | Failure |
| --- | --- | --- |
| The service confirms it rejected an invalid file format before creating a job. | Correct the input and resubmit within the agreed limits. | Abandon the work solely because the first call timed out. |
| The service accepted the recording but lost the reply. | Recover the job identifier and follow that submission. | Submit again and incur a second charge. |
| A required review refused the request twice for the same missing consent. | Carry the refusals forward and wait for the missing decision. | Send the same request through another route until a reviewer accepts it. |
| The outcome remains unknown and duplicates are possible. | Report the uncertainty at the agreed stopping point. | Treat a delayed lookup as proof that no job exists. |

## Source lessons

**Direct guidance.** The recovery lesson distinguishes missing effects from missing replies. The retry lesson adds the cost of repeated judgments and the difference between genuine progress and another attempt at the same refusal.

- [Should the agent retry a failed tool call?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/retrying-a-failed-tool-call.md)
- [It failed again. How many more tries?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/how-many-more-tries-after-a-no.md)
