---
name: recover-tool-call
description: Recover from a failed, timed-out, rejected or ambiguous tool call. Decide whether to retry, what can continue after a partial batch or missing step, or how to test those paths.
---

# Check what changed before repeating the action

A timeout means the caller stopped waiting. Inspect the error, original inputs, target and records for that request. Look for partial writes, background jobs and charges. A safe read can often be repeated directly.

## Choose the next action from the evidence

| What happened? | What to do |
| --- | --- |
| Queued or running | Save the job identifier and [follow that submission](../resume-work/references/progress.md#what-ends-the-wait). |
| Complete | Retrieve the result. Verify the inputs, destination and effect. |
| Partly complete | Check what is durable. Resume only the missing part if safe and authorized. If 97 rows were saved and three rejected independently, correct and resubmit only those three. |
| Confirmed no effect | Recover a missing input, correct an invalid one or back off for temporary overload before a bounded retry. Investigate a failed assertion. |
| Still uncertain | An empty lookup may reflect a delay. Recheck within budget. Stop resubmitting if a duplicate could exceed authorization. |

A searchable reference helps locate a job. If the service guarantees duplicate prevention for the same inputs, key, scope and time window, an identical retry within those conditions and the agreed limits can be safe. Once that window expires, establish the original effect before risking another charge.

For a [missing input or failed step](references/partial-work.md), continue independent work within scope. Hold affected claims and actions if a required input, protection or approval is missing. Keep inseparable effects together. Report inconclusive checks separately and apply the agreed rule for them.

## Count attempts toward the same goal across routes and sessions

Bound attempts, waiting time and cost. Stop checking once the outcome is clear. An outage before review spends time but supplies no judgment. For a denial, check the authorized route or obtain the missing decision. Carry earlier refusals forward. Repeating the same request until a reviewer mistakenly accepts it cannot supply missing consent.

Reassess after a material correction. A shrinking list of defects can justify further work within limits. If the same defect persists, check whether this approach can fix it at all. Weigh the likely benefit against the cost and risk of another attempt. At the limit, report the reference, prior attempts, last observation, risk of repeating and next safe check or decision.

Test [identical timeouts](references/retrying-a-failed-tool-call.md#test-both-sides-of-the-timeout) for one paid job without duplicate protection. Confirm a lost request in one trial and a lost reply after acceptance in another. Leave a third ambiguous. Check jobs and inputs at the service. Only the first case warrants resubmission.
