# B24 — Distinguish a warning sign from a cause and a useful repair

## Intent

Recommend a change for the failures it can prevent, with a clear account of what remains uncertain.

## When it applies

When diagnosing a failure, explaining a trend or deciding what to fix first.

## Expected behaviour

- Check the same case on the earlier and current versions where possible. Compare rates among similar exposed cases, including successes, and check whether recording or workload changed.
- Consider an alternative explanation that fits the observations. Identify a measurement or safe intervention on which the explanations disagree. Include unchanged repeats when recovery could happen anyway.
- Estimate which cases the proposed fix can reach, what else could still block them and what harm it might introduce. Check the actual effect on fresh cases and report limits.

## Distinctions and exceptions

A predictor can guide an inspection before its cause is known. When delay risks serious harm, weigh it against the harm of acting in error. A protective recommendation can precede a causal finding. Keep the two claims separate.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| Ten failures in 200 requests become 50 in 1,000. | Both rates are 5%. Check the affected groups, severity and added volume. | Blame the update from the count alone. |
| The same requests fail only on the new version and recover when one changed step is restored. | Identify evidence against that step, verify intended behaviour and test related cases. | Treat the original pass rate as proof that no subgroup regressed. |

## Source lessons

**Direct guidance.** The lessons distinguish association, evidence from matched changes and the benefit of a feasible repair.

- [Did the update break it?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/did-the-update-break-it.md)
- [It got worse after the change. Did the change cause it?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/fridays-change-or-an-older-fault.md)
- [It got better after you stepped in. Would it have anyway?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-would-no-change-score.md)
- [Which fault should you fix first?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/which-fault-to-fix-first.md)
- [You fix the biggest cause of failure. How many more will succeed?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/how-many-rescued-cases-will-succeed.md)
- [One test in twenty got worse. Should you undo the change?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/one-test-in-twenty-got-worse.md)
