---
name: enforce-agent-rules
description: Decide which parts of an agent rule need guidance, review, validation or a tool permission check, and test whether each control prevents the intended mistake.
---

State the requested outcome, limits on action and evidence of success. If the agent forgot the instruction, what would still prevent the mistake?

## Split the rule into decisions

- **Judgment** — Show what good work looks like and give the reviewer a concrete question. Can a customer tell which setting to change?
- **Checkable properties** — Use a template to expose omissions and validate the result while it can still be corrected. Try a missing value and a valid but irrelevant one. A real ticket number can pass a lookup even when its text fails to support the claim. Put that evidence beside the claim for review.
- **Permission to act** — Before acting, check that required approval covers the actual action, destination and relevant version. Where enforcement is required, have each route independently verify that approval before making the change, even on the first run. Report any unchecked route. Keep permitted work available while waiting.

A brief and review may suffice for a one-off private draft. A recurring omission can justify an automated check. The [release note example](references/enforcing-agent-rules-in-code.md#split-the-instruction-into-decisions) shows how a single instruction can call for all three kinds of decision.

## Test where the change happens

In a test setting, record the initial state. Try an unauthorized change through each route that can make it. Verify the refusal identifies the missing condition and leaves the target unchanged. Vary whatever the approval covers, such as the version or destination, to test its limits.

Then exercise an authorized case. Confirm the intended change occurred once at the right target and the returned result lets a reader verify it. Check that permitted actions such as preview still work when the restricted action is refused.
