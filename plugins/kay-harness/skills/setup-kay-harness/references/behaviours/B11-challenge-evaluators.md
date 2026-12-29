# B11 — Challenge evaluators with convincing failures

## Intent

Find out whether a passing check supports the decision someone will make from it.

## When it applies

When designing, revising or relying on an evaluation of agent work.

## Expected behaviour

- Split the decision into claims. Find two results the current evaluator would score alike even though a reviewer would act differently.
- Give it a plausible failure, a known success and a valid alternative. Check that it distinguishes the failure while accepting both successes. For a score, try a blank or unchanged input too. If a convincing error beats a valid answer, revise the measure before setting a threshold.
- For each consequential claim, plant a fault in a copy and check that the test fails for that reason. If a missing file stops the test early, supply a well-formed file with the wrong contents. Keep a fresh case back.
- Verify execution against observed events, results against the actual output and judgments against the cited evidence. Leave claims unknown when the available record cannot establish them.

## Distinctions and exceptions

For a refactor, expect the unchanged behaviour to pass before and after. If a test was rewritten, plant the same error in copies of both versions. If only the old test catches it, check whether the requirement still applies.

When two requirements apply, verify that the evaluator rejects a result missing either one and accepts a valid result satisfying both. Add more expensive checks where they can expose an error that changes the decision.

## Observable examples

An export must contain the current drawing. The user permits either the menu or a keyboard shortcut.

| Evidence | Success | Failure |
| --- | --- | --- |
| A rewritten test fails when the export is missing. | Try a stale export against both versions. If only the old test rejects it, restore the check for freshness. | Treat a missing-file error as proof that the new test checks the drawing. |
| Yesterday’s file exists at the expected path. | The evaluator detects that a distinctive mark added today is missing. | The evaluator passes the export on file existence alone. |
| Both routes produce a fresh export containing the mark. | The evaluator accepts both outputs. | The evaluator rejects the shortcut because there was no menu click. |

## Source lessons

**Direct guidance.** The lessons distinguish a failure that reaches the claim from an early stop, and an acceptable result from a required step. They also show how an easy shortcut can expose a misleading score.

- [Have you ever seen this test fail?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/checking-what-an-agent-evaluation-proves.md)
- [The answer is right. Does the route matter?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/marking-the-result-or-the-route.md)
- [What does 73 out of 100 mean?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/scoring-an-expert-and-a-blank.md)
- [Testing whether an agent skill helps](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/testing-whether-an-agent-skill-helps.md)
