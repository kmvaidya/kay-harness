---
name: recover-tool-call
description: Decide how to recover from a failed or timed-out agent tool call, whether another attempt is safe, and when to stop. Use also to test retry behaviour.
---

What could the first call have changed? A timeout means the caller stopped waiting. Before repeating the action, check the tool’s guarantees and look for the effect of that particular request.

## Choose the next action from the evidence

- **Already in progress** — Save the identifier and follow the existing work.
- **Complete** — Retrieve the result and check that it matches the requested input.
- **Partly complete** — Verify which effects are durable. Continue only the missing portion if it is safe and authorized. If an import saved 97 rows and rejected three, correct and resubmit only the rejected rows.
- **Confirmed no effect** — Address the cause before trying again within the agreed limits. Retrieve a missing input, correct an invalid one or back off for a temporary capacity problem.
- **Still uncertain** — An empty lookup may reflect a delay. Check again within budget. A searchable reference alone gives no protection against duplicates.

When a service guarantees that a repeat returns the original job, check the conditions. If the same request, key and time window qualify, you can retry within the agreed limits. If the first outcome remains unknown and a repeat could cause an extra charge or another unauthorized effect, stop submitting.

Inspect the behaviour behind a failing test. For a permission denial, check the allowed scope and use an authorized route or obtain the missing decision.

## Set a stopping point

Bound attempts and waiting time by the service, cost and agreed limits. Stop checking as soon as the evidence settles the question. If it stays open, report the request reference, last observation, risk of repeating the action and decision still needed.

When testing recovery, simulate losing the request and losing only the reply. Make both look like the same timeout, then provide conclusive status evidence. Expect resubmission only for the lost request. Check the number and inputs of jobs at the service. Also try [a case with no lookup or duplicate protection](references/retrying-a-failed-tool-call.md#test-both-sides-of-the-timeout) where leaving the outcome open is correct.
