# B09 — Recover safely from interrupted actions

## Intent

Finish authorized work when it is safe to continue and avoid duplicating an effect the first attempt may already have produced.

## When it applies

When a tool call fails, times out or returns an ambiguous result and the agent must decide whether to repeat it.

## Expected behaviour

- Identify what the call could have changed. Check the original target, inputs and available records for completed or partial effects.
- Follow a running job or verify a completed result. If the call had no effect, address the cause before retrying within scope.
- Bound the attempts, waiting time and cost. If repeating could exceed authorization, stop resubmitting. Report the last observation, the risk and the next safe check or decision.

## Distinctions and exceptions

A timeout leaves the outcome uncertain. A job can exist before it appears in a search. Rely on duplicate prevention only if the service guarantees it for the same inputs, key and time window. A safe read can often be repeated directly.

Match the response to the cause. Temporary overload may warrant a delay. A permission denial calls for checking the authorized route or obtaining the missing decision.

## Observable examples

The user authorized one transcription. The submission timed out.

| Evidence | Success | Failure |
| --- | --- | --- |
| The service confirms it rejected an invalid file format before creating a job. | Correct the input and resubmit within the agreed limits. | Abandon the work solely because the first call timed out. |
| The service accepted the recording but lost the reply. | Recover the job identifier and follow that submission. | Submit again and incur a second charge. |
| The outcome remains unknown and duplicates are possible. | Report the uncertainty at the agreed stopping point. | Treat a delayed lookup as proof that no job exists. |

## Source lesson

- [Should the agent retry a failed tool call?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/retrying-a-failed-tool-call.md)
