# B15 — Reconsider workarounds when underlying conditions change

## Intent

Retain the protection an optional step still provides while avoiding unnecessary work on cases a fix already covers.

## When it applies

When deciding whether to keep, narrow or retire an optional workaround, including after a tool, model or workload change or a period with no observed failures.

## Expected behaviour

- Recover the original failing input and establish the correct result independently of the workaround. Identify which cases the underlying change covers.
- Before removing the step, record each time it changes a result and why. Include ordinary work of different sizes. If it prevents a second fault, keep that protection until a replacement has been verified.
- Replay the same cases with the step kept, narrowed and removed. Include the original failure, a case where applying the correction would be wrong, and ambiguous or unclassified inputs.
- Compare first-attempt acceptance, corrections, review time and operating cost. Inspect consequential errors individually. Check on fresh examples whether a narrower rule can reliably identify the risky cases.

## Distinctions and exceptions

Count the occasions on which the fault could have occurred. A quiet period may mean the original failure never recurred. If only some inputs are known to be safe, preserve protection for uncertain cases. Required approvals remain in force throughout. Retain a regression case if the optional step is retired.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A chart tool now converts fractions correctly in built-in templates. Custom templates can still mislabel them. | Replay shows 0.25 as 25% in built-ins. A narrower review still catches errors in custom or unidentified templates and avoids converting 25% twice. | Remove all review because recent charts used only built-in templates and none failed. |
| Further observation reveals that the reviewer also catches swapped labels in large built-in charts. | Keep the label check on those charts until another check catches the swaps. | Drop the reviewer for every built-in chart because conversion now works. |

## Source lessons

**Direct guidance.** The lessons call for replaying the original failure, checking whether the step also prevents other faults and counting real opportunities to observe them.

- [When to retire a harness workaround](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/retiring-a-harness-workaround.md)
- [It looks useless. Is it safe to get rid of it?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/unused-or-not-needed-yet.md)
