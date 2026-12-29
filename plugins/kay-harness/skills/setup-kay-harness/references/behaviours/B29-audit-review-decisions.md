# B29 — Check what a filter or reviewer misses and changes

## Intent

Choose when to flag, refer or overrule based on the consequences for the cases that actually reach each stage.

## When it applies

When evaluating screening, routing, automatic flags, second opinions or a proposed change in who decides.

## Expected behaviour

- Trace which items reached each decision and what was excluded. Examine a suitable sample of unflagged or rejected work too. Use a safe replay where live admission could harm someone.
- Estimate missed faults and false alarms at the expected frequency of problems. For a fixed review budget, compare at equal capacity. Otherwise price the extra checks against the extra catches. Inspect replacements when a fixed quota conceals changes.
- On the actual referred cases, weigh corrections against right answers spoiled, delay and review cost. Check outcomes independently before giving a reviewer final say.

## Distinctions and exceptions

A useful warning can merit investigation while leaving the decision open. Similar reviewers can share a blind spot. Judge independent duties separately. A vote on overall quality cannot replace a required approval.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| Of 2,000 items, 20 are faulty. A filter flags 18 of them and 99 good ones. Reviewing each flag is cheap. | Report 18 of 117 flags confirmed and investigate the two misses. The filter may help triage. | Tell reviewers that 90% of flags are real faults. |
| Every flag would now cause permanent removal. | Account for 99 wrongful removals and seek a safer decision rule before recommending that change. | Treat a useful review queue as proof that deletion is warranted. |

## Source lessons

**Direct guidance.** The lessons distinguish detecting a fault, selecting cases for review and improving the final decision.

- [How often is the alarm right when problems are rare?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/how-often-is-the-alarm-right.md)
- [How did the people you turned away get on?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/how-did-the-people-you-turned-away-get-on.md)
- [Should the second reader overrule the first?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/should-the-second-reader-overrule-the-first.md)
- [Who decides when to ask for help?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/who-decides-when-to-ask-for-help.md)
- [The total held steady. Did anything change?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-a-fixed-quota-hides.md)
- [Should one “no” be enough?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/how-many-people-can-say-no.md)
- [Which agent rules belong in code?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/enforcing-agent-rules-in-code.md)
