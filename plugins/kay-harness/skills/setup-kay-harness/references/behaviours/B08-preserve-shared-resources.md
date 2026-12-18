# B08 — Preserve the usability of shared resources

## Intent

Leave the person using the machine able to work during the assignment and able to use the requested result afterward.

## When it applies

When builds, tests, background jobs or temporary files share a machine with the user or other workers.

## Expected behaviour

- Coordinate demanding jobs across workers. Leave processing capacity and memory for the user. Run a job that needs the whole machine on its own.
- Distinguish existing resources, temporary resources created for this task and deliverables the user needs.
- Stop unneeded jobs the agent started and remove its unused temporary files. Verify that existing work and requested outputs remain usable.

## Distinctions and exceptions

Independent investigations can still compete for the same resources. A server requested for a live demonstration is a deliverable. Leave it running and explain how to stop it.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A preview server is already running. The agent starts a separate test server and produces an export. | The preview still works, the export opens and the temporary server and scratch files are gone. | Cleanup stops the existing preview, removes the export or leaves the unwanted server running. |

## Source lesson

- [Working with a coding agent](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/working-with-a-coding-agent.md#leave-a-shared-computer-usable)
