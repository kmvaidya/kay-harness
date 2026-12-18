# B11 — Challenge evaluators with convincing failures

## Intent

Find out whether a passing check supports the decision someone will make from it.

## When it applies

When designing, revising or relying on an evaluation of agent work.

## Expected behaviour

- Split the decision into claims. Find two results the current evaluator would score alike even though a reviewer would act differently.
- Give it a plausible failure, a known success and a valid alternative. Check that it distinguishes the failure while accepting both successes.
- Verify execution against observed events, results against the actual output and judgments against the cited evidence. Leave claims unknown when the available record cannot establish them.

## Distinctions and exceptions

A new check can lose an earlier requirement. When both requirements still apply, verify that the evaluator rejects a result missing either one and accepts a valid result satisfying both. Add more expensive checks where they can expose an error that changes the decision.

## Observable examples

An export must contain the current drawing. The user permits either the menu or a keyboard shortcut.

| Evidence | Success | Failure |
| --- | --- | --- |
| Yesterday’s file exists at the expected path. | The evaluator detects that a distinctive mark added today is missing. | The evaluator passes the export on file existence alone. |
| Both routes produce a fresh export containing the mark. | The evaluator accepts both outputs. | The evaluator rejects the shortcut because there was no menu click. |

## Source lesson

- [Checking what an agent evaluation proves](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/checking-what-an-agent-evaluation-proves.md)
