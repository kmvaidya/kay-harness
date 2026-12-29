# B17 — Preserve explicit choices as defaults and targets change

## Intent

Keep a choice attached to what the person actually decided.

## When it applies

When reading, saving or restoring settings, answers, selections or reviews across edits.

## Expected behaviour

- Distinguish a missing answer, an untouched suggestion, an explicit off and a measured zero. Determine which default or override actually takes effect.
- Identify the item and the version the choice covered. Resolve ambiguous matches before a consequential change. Keep an earlier review with its original evidence.
- Check what survived saving and reopening in the intended reader. Try a changed default, reordered items and a material edit where each could matter.

## Distinctions and exceptions

A reversible display preference may start with a sensible suggestion. A prefilled answer cannot establish permission. A correction outside the material reviewed can leave a decision valid.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A task moves down one row. Its figures are unchanged. | The review moves with the task. | The next task inherits the checkmark. |
| The task stays put and its figures change. | Retain the earlier review and show the revision as pending. | The old checkmark approves the new figures. |

## Source lessons

**Direct guidance.** The lessons distinguish unanswered fields, explicit overrides, item identity and changes to the evidence behind a choice.

- [What does an empty box mean?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/choosing-defaults.md)
- [Two settings cover the same case. Which one counts?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-an-override-replaces.md)
- [Which user choices should survive the next update?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/preserving-user-choices.md)
- [Should you call it by name, number or code?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/name-number-or-code.md)
- [Can you get back what you saved?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/can-you-get-back-what-you-saved.md)
