---
name: scope-agent-work
description: Scope an agent’s assignment or review its handoff, including solo work. Decide what to clarify before implementation and how to demonstrate the result.
---

Start with the review. What should someone be able to try, observe and decide? Inspect the existing implementation first. Point out the behaviour a reference gets right and how to test it in use. A toolbar icon needs to be recognizable at its actual size. An interactive control also needs a click.

## Find the choice that could change the design

Lead with the data model, interfaces and user-visible decisions. Leave routine mechanics open. Match the exercise to what the person knows.

- **Known requirement** — State it and give a way to verify it.
- **Unresolved choice** — Try a concrete case where the options behave differently. Ask the question that would most change the plan. Unless the user has delegated that decision, wait for their answer before doing work that depends on it. Continue independent work within scope.
- **Recognizable preference** — Show alternatives on the same input. Identify what drove the choice and try that criterion on a new example.
- **Unfamiliar problem** — Demonstrate a failure and explain what to look for. Can the person spot it in another example?

If future uses suggest a larger design, explain its cost and which decision it changes today. Keep implementation within the agreed scope. See the [recording import example](../delegate-work/references/working-with-a-coding-agent.md#look-beyond-the-immediate-request-without-expanding-the-job).

## Carry the decision through review

For a narrow fix, specify the behaviour that must remain compatible. Carry the spec and prototype into implementation. Record departures, reasons and consequences. Diagnose recoverable obstacles and keep independent work moving. Where authorization is needed, settle the specific action and target.

Review the actual diff. Show what changed, where to try it and what remains unresolved. Can someone who missed the work predict what happens on a fresh case? Try it together. If the prediction fails, revisit the explanation or the rule.
