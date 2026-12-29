# B31 — Check what an addition would contribute before building it

## Intent

Identify the missing operation and whether solving it once will pay for the work of keeping it usable.

## When it applies

When considering another tool, reusable component, standard format or replacement for an existing approach.

## Expected behaviour

- Try existing parts together on an example that reveals which input each reads and which outcome it preserves. Vary the request on a held-back case.
- For a replacement or a backup that must work independently, test it alone. For an addition, compare the combination with current practice on the same cases. Inspect unique gains, lost capabilities and new failures.
- Count only uses that can benefit. Include setup, validation, exceptions, maintenance and switching costs. Compare a narrow fix with a reusable one and identify when the recommendation changes.

## Distinctions and exceptions

A fixed report can be enough for a single recurring request. A reusable operation may pay across several different reports. A recommendation to build leaves permission to implement open.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A report takes 60 minutes to automate and saves three minutes on each of ten eligible uses. | The automation still costs 30 extra minutes. Check whether the fixed report suffices. | Count all 30 requests even though 20 need a different operation. |
| Twenty-five uses qualify before the next rewrite, with no other costs and equal quality. | The same change now saves 15 minutes. Show which assumption would erase the saving. | Reject reuse on the earlier estimate without checking who benefits. |

## Source lessons

**Direct guidance.** The sources distinguish what a sequence can already do, the value added by a component and the demand that can repay the investment.

- [What can a pair of tools do together?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/combining-tools.md)
- [How big should a reusable building block be?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/sizing-reusable-components.md)
- [It does well alone. What does it add to what you already have?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/what-does-it-add-to-what-you-have.md)
- [When does an exception deserve a standard component?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/when-to-standardize-an-exception.md)
- [How sure is the break-even point?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/how-sure-is-the-break-even-point.md)
- [When is one common plug worth having?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/when-is-one-common-plug-worth-it.md)
- [Switch now, later or never?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/switch-now-later-or-never.md)
