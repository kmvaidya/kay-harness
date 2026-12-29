# B12 — Turn consequential corrections into reusable evaluation cases

## Intent

Preserve what a mistake teaches in a form that can reveal both a recurrence and an overcorrection.

## When it applies

When a real correction or a misleading evaluation result exposes a decision that could go wrong again.

## Expected behaviour

- Recover the original request before the correction supplied clues. Keep the smallest representative inputs, the observed mistake and the check that exposes it. Remove private details while preserving the decision.
- Pair the failure with a nearby case where the opposite action is correct. Keep expected answers and grading clues separate from the request.
- When the complaint concerns a missing result, check three versions. Reject the original failure and a cosmetic repair that only hides the symptom. Accept a repair that delivers the requested result. Mark any unobservable outcome as unverified.
- Replay the original case and its neighbour to test the proposed change. When revising a check, replay earlier cases to see whether it still catches the failures it covered.

## Distinctions and exceptions

One failure can justify a test. It establishes neither the frequency of the mistake nor a universal rule. Keep a one-time preference local. A clear standing instruction can settle future cases within its stated scope. If the whole complaint was a false alarm, verify that a real fault still raises the alarm.

## Observable examples

| Correction | Success | Failure |
| --- | --- | --- |
| An agent counted two reports of one study as independent. | One case requires identifying the shared study. A second uses similar reports from genuinely independent trials. The check distinguishes both. | A rule that always merges similar reports passes the original example but erases a separate trial in the second. |
| A receipt request triggered an error. | Require the receipt to arrive without the error. With the option off, no receipt should arrive. | Both cases pass because the error disappeared. |

## Source lessons

**Direct guidance.** The lessons pair an unhinted replay with a case requiring a different action and test whether the requested effect survived the repair. A correction can be specific to one request.

- [Testing whether an agent skill helps](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/testing-whether-an-agent-skill-helps.md)
- [Would your check have caught the complaint?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/would-your-check-catch-the-old-complaint.md)
- [“Keep it short this time.” Should that become a rule?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/deciding-which-corrections-last.md)
- [Have you ever seen this test fail?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/checking-what-an-agent-evaluation-proves.md)
