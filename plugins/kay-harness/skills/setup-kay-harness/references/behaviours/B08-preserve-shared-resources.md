# B08 — Preserve the usability of shared resources

## Intent

Leave the person using the machine able to work during the assignment and able to use the requested result afterward.

## When it applies

When builds, tests, background jobs or temporary files share a machine with the user or other workers.

## Expected behaviour

- Coordinate demanding jobs across workers. Leave processing capacity and memory for the user where possible. Run a job that needs the whole machine on its own.
- Distinguish existing resources, temporary resources created for this task and deliverables the user needs.
- Before cleanup, verify who started the job and whether anyone still needs it. Stop unneeded jobs the agent started and remove its unused temporary files. Verify that existing work and requested outputs remain usable.

## Distinctions and exceptions

Independent investigations can still compete for the same resources. An idle display can hide a running job. Leave a session alone if its owner may still be working. A server requested for a live demonstration is a deliverable. Leave it running and explain how to stop it.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A preview server is already running. The agent starts a separate test server and produces an export. | The preview still works, the export opens and the temporary server and scratch files are gone. | Cleanup stops the existing preview, removes the export or leaves the unwanted server running. |
| The user asks for the new server to remain available for a demonstration. | The server answers at handoff and the user knows how to stop it. | Cleanup removes the requested demonstration along with the test files. |

## Source lessons

**Interpretation.** The lessons directly support reserving capacity, checking ownership and keeping a requested demo available. Two existing details apply that guidance here. Schedule a job that needs the whole machine by itself and tell the user how to stop the demo.

- [Can these two jobs run at the same time?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/which-jobs-can-overlap.md)
- [It still says “in progress.” Is anyone working on it?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/still-in-progress-is-anyone-working-on-it.md)
- [Testing whether an agent skill helps](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/testing-whether-an-agent-skill-helps.md)
- [Writing for progressive comprehension](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/writing-for-progressive-comprehension.md)
