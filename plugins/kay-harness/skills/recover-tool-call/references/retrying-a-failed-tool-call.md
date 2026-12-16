# Should the agent retry a failed tool call?

An agent submits a recording for transcription. The request times out. A second attempt could rescue a job that never started or create a second paid job for the same recording. The timeout looks identical in both cases.

**Before repeating an action, find out what the first attempt could have changed.** A timeout tells you the caller stopped waiting. The next decision depends on what the tool promises and what you can observe.

## Distinguish a missing reply from a missing result

[Lunar, sections 4 and 10](https://x.com/LunarResearcher/status/2096570562625655088) recommends backing off after timeouts and designing tools so repeating an operation can leave the same result as doing it once. These suggestions work together. Waiting can help a busy service recover. Waiting alone cannot tell you whether it accepted your first request.

Suppose this service lets you look up a submission by a reference you chose before sending it. Here are possible outcomes for one authorized transcription.

| Evidence after the timeout                                          | Next action                                                                                                   |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| The service lists the job as queued or running.                     | Save its job ID and follow that job.                                                                          |
| The service reports completion.                                     | Retrieve the transcript and check that it belongs to the requested recording.                                 |
| The service confirms it rejected the request before creating a job. | Read the reason. Correct a bad input or wait for temporary capacity, then try again within the agreed limits. |
| The lookup is empty and recent jobs can take time to appear.        | Treat the outcome as unknown. Check again after a delay within the time budget.                               |

A reference can help you find a job. It prevents duplicates only if the service makes that guarantee. For example, a service might promise that repeating the same submission with the same key within a stated period returns the original job. Check those conditions before relying on them. If the effect remains unknown and another charge is possible, stop submitting and report the uncertainty. [Lunar, sections 4, 9 and 17](https://x.com/LunarResearcher/status/2096570562625655088)

## Choose a response that changes the situation

Read the failure before spending another attempt. A missing input calls for retrieving it. A test failure calls for examining the behavior it exposed. A permission denial calls for checking the permitted scope and finding an authorized route or obtaining the required decision. A delay addresses none of those causes. [Lunar, section 10](https://x.com/LunarResearcher/status/2096570562625655088)

For this example, suppose the user authorized one paid job. The agent can spend up to two minutes checking status, with at most three lookups. Choose limits that fit the service and the cost of waiting. Stop sooner if the job appears. When the limit expires, report the submission reference, the last observation, the risk of another submission and the decision still open. A new session can use that record to check the existing job. [Lunar, sections 10 and 12–13](https://x.com/LunarResearcher/status/2096570562625655088)

## Test both sides of the timeout

In a test service, drop the request once before it creates a job. Then accept a request and drop only the reply. Have the caller see the same error in both runs. Give the caller conclusive evidence that the first request created no job and that the second succeeded. It should resubmit only in the first case. Count jobs at the service and check their inputs.

Now hide the lookup and remove any guarantee against duplicate submissions. An honest unresolved result can be the right outcome. A test that requires a transcript in every run would reward taking a risk the user never authorized. This exercise applies [Lunar's verification approach, sections 7–8](https://x.com/LunarResearcher/status/2096570562625655088).

## References

- Lunar (@LunarResearcher). [Harness Engineering: The Complete Guide to Building AI Agents That Don't Fall Apart](https://x.com/LunarResearcher/status/2096570562625655088). September 6, 2026.
