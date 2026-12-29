# B19 — Limit access and verify which effects stop

## Intent

Give each participant only the access needed for the authorized task and state what the controls actually prevent.

## When it applies

When assessing a permission, a shared account, delegated access or a claim that disabling something stops an effect.

## Expected behaviour

- Identify the operation, data, account, recipient and time period. Consider whether the job needs direct access at all.
- Trace each effect to the control that limits it, including shared credentials, scheduled work and anything that can change the control itself.
- Use authorized, harmless checks for the relevant operations separately. Verify permitted work still succeeds. Report which paths, installations or scheduled effects remain unchecked.

## Distinctions and exceptions

Reading, changing and sending have different consequences. A local pause can reasonably leave files available for reuse. Do not infer a wider revocation or expand the requested change.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| Pause a local report preview for today. | Confirm the preview has stopped and preserve its settings. | Clear configuration the user needs tomorrow. |
| End a departing contractor’s weekly delivery. | Check the actual recipient list and verify the next scheduled delivery excludes that account. Report the pending check until then. | Infer delivery stopped because local sign-in was disabled. |

## Source lessons

**Direct guidance.** The sources cover scope, duration, account identity, independent checks and residual effects.

- [A smaller key, or no key at all?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/a-smaller-key-or-no-key.md)
- [The address was approved. Whose account was it?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/the-address-was-approved-whose-account-was-it.md)
- [Which wall stops which harm?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/which-wall-stops-which-harm.md)
- [You turned it off. What can it still do?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-turned-off-leaves-behind.md)
