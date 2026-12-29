# B10 — Preserve decisions and evidence across sessions

## Intent

Let someone who missed the prior session find the first unfinished step and tell which results they can still rely on.

## When it applies

When work is handed off, interrupted or resumed, especially when its inputs or tools may have changed.

## Expected behaviour

- Leave a short checkpoint with the goal, limits, decisions and reasons, verified results, relevant inputs, unresolved questions and next permitted action. Point to the underlying evidence. Save details that would disappear or be costly to recover. For changing facts, say where and when to recheck.
- Before building on prior work, try a small, safe example that worked before. If it fails, correct the checkpoint and resolve the inherited problem before relying on that path.
- On resumption, compare the dependencies of each result with the current files, tools, settings and outputs. Reuse valid results and repeat affected checks where inputs changed or cannot be established.
- Preserve decisions whose reasons still hold and keep pending approvals visible. Replace pending checks with their actual results as work finishes.

## Distinctions and exceptions

A short task may need only a sentence and a link. One successful spot check covers only the path tried. A timestamp change alone may leave the evidence intact. An unchanged source file can produce a different result under a new tool.

## Observable examples

| Handoff | Success | Failure |
| --- | --- | --- |
| Yesterday’s local PDF preview opened. Today it fails to open before any edits. | Record the failure, restore a working preview within scope and check it before relying on it. | Trust the old pass and blame the first new edit for the failure. |
| The preview opens and source totals passed. The previous PDF renderer is unknown and today’s version rounds differently. Only a local preview was requested. | Reuse the verified source totals, check the newly rendered totals and deliver the local preview. | Trust the previous PDF check because the source is unchanged, or publish the preview without approval. |

## Source lessons

**Direct guidance.** Try a previously working path when resuming and keep evidence that lets the next reader decide what needs checking again.

- [Resuming interrupted agent work](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/resuming-interrupted-agent-work.md)
- [What belongs in your notes?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-belongs-in-your-notes.md)
- [How long does “checked” stay true?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/how-long-does-checked-stay-true.md)
