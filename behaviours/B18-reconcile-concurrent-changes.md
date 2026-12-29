# B18 — Reconcile concurrent changes against the version each used

## Intent

Keep valid work while catching decisions and checks made stale by other work.

## When it applies

When work overlaps or an input changes before an earlier check, edit or answer is used, even if one person did all the work.

## Expected behaviour

- Identify the version each operation read and what it changed. Order conflicting work or use separate copies with a way to reconcile them.
- Compare edits with their common original. Keep compatible changes, inspect deletions and resolve conflicts explicitly. Match late replies to their actual questions.
- Check the combined result against both original needs. Revisit checks affected by intervening changes before anyone relies on the result.

## Distinctions and exceptions

Independent additions can coexist. Replacing a shared total based on an earlier value can lose an addition. Reuse an expensive answer only if its relevant inputs still match. Keep a historical answer labelled with its original question.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| Two editors fix different misspellings in a price list. | Keep both fixes and verify the combined text. | The last save drops a correction. |
| One editor changes dollars to cents in the file. The other updates the invoice formula assuming dollars. | Check the combined calculation on a known price and reconcile the units. | Accept both edits because the changes were on different lines. |

## Source lessons

**Direct guidance.** The lessons give separate tests for overlap, stale replies, reconciliation and verification of the combined result.

- [Can these two jobs run at the same time?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/which-jobs-can-overlap.md)
- [What does the original tell you when you merge two versions?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-does-the-original-tell-you-when-you-merge-two-versions.md)
- [The check passed. What changed while it was running?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-changed-while-the-check-was-running.md)
- [They said yes. Which question was that for?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/when-an-answer-arrives-late.md)
