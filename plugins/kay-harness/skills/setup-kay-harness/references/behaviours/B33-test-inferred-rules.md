# B33 — Test a rule inferred from examples before carrying it forward

## Intent

Preserve the condition that made a choice right without turning incidental details into standing instructions.

## When it applies

When extracting a rule from past answers, examples, feedback or a correction.

## Expected behaviour

- Separate what was explicitly requested from a rule inferred from the record. Distinguish a one-time exception from an enduring correction. Clarify a consequential ambiguity before making it permanent.
- Find plausible alternative rules and a fresh case on which their predictions differ. Check whether examples supply the needed facts, preserve exceptions and explain which details matter.
- State the trigger, action, scope and exceptions of any proposed rule. Try a case where it should stay idle. Keep harmless variation open and retain safeguards where forgetting could cause serious harm.

## Distinctions and exceptions

A successful reconstruction cannot establish the exact historical wording. A clear instruction for one occasion can be followed immediately within scope. Turning it into a standing rule requires appropriate authority.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| Every earlier headline used a number that came first and was also the largest. | Try a story with 9 first and 27 later. Check the intended headline before adopting either rule. | Teach “always use the first number” from examples that cannot distinguish the rules. |
| “Use the short form today.” | Use it for this task. Leave future reports alone. | Save a global preference. |
| “Use the short form for weekly updates except incident reviews.” | Preserve both the recurring scope and the exception. Check a weekly incident review against the rule. | Shorten every report with a weekly date. |

## Source lessons

**Interpretation.** The lessons directly cover inferred instructions, competing rules and the scope of corrections. Kay approved requiring the same test of applicability for both reconstructed and explicitly revised rules.

- [“Keep it short this time.” Should that become a rule?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/deciding-which-corrections-last.md)
- [Learn a rule from examples by testing its predictions](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/learning-a-rule-from-examples.md)
- [Did a training example turn into a rule?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/spotting-examples-in-instructions.md)
- [Rebuilding a missing prompt from a successful result](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/rebuilding-a-missing-prompt.md)
- [Is your instruction too tight or too loose?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/too-tight-or-too-loose.md)
