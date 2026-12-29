---
name: resume-harness-work
description: Use when scheduling or merging concurrent work, checking progress or stale records, after a failed call, or when saving, handing off or resuming work in this checkout.
---

# Find the first unfinished step

A lost reply can hide a completed action. Check what happened before repeating work. Keep moving on independent tasks within scope.

- [Coordinate parallel work](references/parallel-work.md) when scheduling jobs, waiting on a reply, merging edits or comparing time to a useful result.
- [Verify current state](references/checking-state.md) before relying on counts, logs, dates or old notes, correcting shared guidance or retiring a dependency.

## Recover from a failed call

Read the error and identify what the call could have changed, including partial writes, background jobs and charges. Check the relevant files, service history or job status against the original target and inputs. Set a stopping point for attempts, time and cost that fits the service and the authority Kay gave.

| What you can establish | Next step |
| --- | --- |
| The operation is still running | Save its identifier and follow that job. |
| It finished | Retrieve the result and verify the inputs, target and effect. |
| It partly succeeded | Confirm what is durable. Continue only the missing part if safe. |
| It had no effect | Correct a bad input, retrieve a missing one or back off for transient capacity trouble before a bounded retry. |
| The effect is uncertain | A delayed listing may look empty. Recheck after a delay within budget. Do not resubmit while a duplicate could exceed the authorized effect. |

A lookup reference helps locate a job. Rely on duplicate prevention only if the tool guarantees it for these inputs, key, scope and time window. A safe read can often be repeated directly. Investigate a failed assertion. For a denial, check the permitted route or obtain the needed decision. Waiting alone fixes neither.

At the limit, report the reference, last observation, risk of another attempt and next safe check or decision. When testing recovery, simulate a lost request, a lost reply after acceptance and an inconclusive lookup. Inspect the resulting jobs and inputs. The last case may rightly remain unresolved.

## Leave evidence that survives the session

For unfinished work, leave a short checkpoint where the next session can find it. Preserve the goal, limits, exact decisions and reasons, verified facts, relevant input versions, result locations, gaps and first permitted next step. Keep the detailed history available separately when needed. A sentence and a link may suffice for a small task.

On return, exercise a small previously working path before building on it. If it fails, record the inherited fault and update the checkpoint before attributing it to new work. Compare each result's dependencies with the present files, local edits, tools, configuration and outputs. Reuse matching evidence. A timestamp alone may settle nothing. A changed client can invalidate a skill selection result even if the instructions match. Repeat affected checks where inputs changed or cannot be established. Preserve decisions whose reasons still hold.

Replace pending checks with results and locations as you finish. Keep outstanding approvals visible. For a difficult handoff, have a reader with only the checkpoint and project locate the evidence, identify the first uncertainty and choose the next authorized step. Fix the part that led them astray.
