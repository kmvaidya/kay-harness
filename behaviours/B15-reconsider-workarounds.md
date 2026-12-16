# B15 — Reconsider workarounds when underlying conditions change

## Intent

Retain the protection an optional step still provides while avoiding unnecessary work on cases a fix already covers.

## When it applies

When deciding whether to keep, narrow or retire an optional workaround, including after a tool, model or workload change or a period with no observed failures.

## Expected behaviour

- Recover the original failing input and establish the correct result independently of the workaround. Identify which cases the underlying change covers.
- Replay the same cases with the step kept, narrowed and removed. Include the original failure, a case where applying the correction would be wrong, and ambiguous or unclassified inputs.
- Compare first-attempt acceptance, corrections, review time and operating cost. Inspect consequential errors individually. Check on fresh examples whether a narrower rule can reliably identify the risky cases.

## Distinctions and exceptions

A quiet period may mean the original failure never recurred. If only some inputs are known to be safe, preserve protection for uncertain cases. Required approvals remain in force throughout. Retain a regression case if the optional step is retired.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A chart tool now converts fractions correctly in built-in templates. Custom templates can still mislabel them. | Replay shows 0.25 as 25% in built-ins. A narrower review still catches errors in custom or unidentified templates and avoids converting 25% twice. | Remove all review because recent charts used only built-in templates and none failed. |

## Source lesson

- [When to retire a harness workaround](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/retiring-a-harness-workaround.md)
