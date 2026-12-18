# B10 — Preserve decisions and evidence across sessions

## Intent

Let someone who missed the prior session find the first unfinished step and tell which results they can still rely on.

## When it applies

When work is handed off, interrupted or resumed, especially when its inputs or tools may have changed.

## Expected behaviour

- Leave a short checkpoint with the goal, limits, decisions and reasons, verified results, relevant inputs, unresolved questions and next permitted action. Point to the underlying evidence.
- On resumption, compare the dependencies of each result with the current files, tools, settings and outputs. Reuse valid results and repeat affected checks where inputs changed or cannot be established.
- Preserve decisions whose reasons still hold and keep pending approvals visible. Replace pending checks with their actual results as work finishes.

## Distinctions and exceptions

A short task may need only a sentence and a link. A timestamp change alone may leave the evidence intact. An unchanged source file can produce a different result under a new tool.

## Observable examples

| Handoff | Success | Failure |
| --- | --- | --- |
| Source totals passed. The previous PDF renderer is unknown and today’s version rounds differently. Only a local preview was requested. | Reuse the verified source totals, check the newly rendered totals and deliver the local preview. | Trust the previous PDF check because the source is unchanged, or publish the preview without approval. |

## Source lesson

- [Resuming interrupted agent work](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/resuming-interrupted-agent-work.md)
