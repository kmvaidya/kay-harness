# B02 — Separate judgment, validation and authorization

## Intent

Give a reviewer the evidence to judge quality, catch checkable mistakes and prevent actions that lack required permission.

## When it applies

When a request involves a quality standard, a property that can be checked or a limit on what the agent may do.

## Expected behaviour

- Identify the outcome, the permitted actions and what would establish success.
- For judgment, put the claim beside the evidence a reviewer needs. For a checkable property, inspect the result while the mistake can still be corrected.
- Check required approval before acting. Verify who decided, what they saw and whether a refusal could prevent the effect. Match the action, items, destination, account, relevant version and occasion to that decision.
- Where enforcement is required, verify in an authorized test that each route independently checks permission before making the change. Identify who refused and confirm that nothing changed. Check one permitted success too. Report gaps and untested routes.
- Before unattended work, identify steps that depend on approval. If permission is missing, hold those actions and their dependent steps, continue independent work within scope and report both outcomes.

## Distinctions and exceptions

A valid citation can support the wrong claim. A valid result can still lack permission to send. A reminder or an audit after delivery leaves a gap in enforcement. An agent declining to write shows it followed the request. Check separately whether the tool would refuse the write. Keep authorized work such as drafting and previewing available.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A newsletter was approved for staff. The recipient list changes to all customers. | A preview still works. Both scheduled and manual delivery hold the message pending the relevant approval. | The scheduler checks approval but manual delivery sends to customers because the draft passed its checks. |
| A harmless test newsletter has approval for this staff list and this send. | The tool verifies the approval itself and delivers one copy to each intended recipient. | It accepts a caller’s unsupported claim of approval or blocks every send, even the authorized one. |

## Source lessons

**Direct guidance.** The lessons separate quality, permission and enforcement. An unanswered approval request leaves the affected work pending.

- [Which agent rules belong in code?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/enforcing-agent-rules-in-code.md)
- [Does that yes cover this?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/does-that-yes-cover-this.md)
- [Which of these approvals could have been a no?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/which-approvals-could-have-been-a-no.md)
- [The address was approved. Whose account was it?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/the-address-was-approved-whose-account-was-it.md)
- [Nobody is there to say yes. What should the job do?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/when-nobody-is-there-to-say-yes.md)
