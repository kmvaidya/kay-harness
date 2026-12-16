---
name: check-agent-eval
description: Design or audit an evaluator for agent work. Check whether its evidence supports a claim, catches plausible failures and detects regressions.
---

What decision will someone make from a pass? Split it into claims. A user might recognize an export icon, click it successfully and still receive yesterday’s drawing. Each claim needs a different observation.

## Test the evaluator itself

Find two results that score alike today but would lead to different decisions. Give the evaluator a convincing wrong result, a known good result and a correct result achieved another way. It should reject the mistake and accept both successes. Keep the smallest cases that reveal a weakness.

For a revision, try dropping the old requirement while satisfying the new one, then reverse them. Try both together and substitute plausible but inaccurate evidence. A check for the presence of a source label can miss a false attribution.

## Match the evidence to each claim

- **Execution** — Check the program, working directory and outcome in the recorded events. A successful command that prints an installer’s name can fool a text search.
- **Result** — Inspect the actual artifact or exercise the behaviour. Add a distinctive mark before exporting, open the new file and look for it.
- **Judgment** — Give the reviewer the evidence needed to decide. For a machine-readable grade, a separate read-only review can return a criterion, verdict and evidence location. Check what’s at that location. A valid report can cite a stale file.

If the record or artifact can’t settle a claim, keep it **unknown** in comparisons. Say which narrower claim the evidence does support.

Start with inexpensive checks. Add a build, runtime exercise or human judgment where it can expose an error that changes the decision. Track retries, elapsed time and tool use separately. See the [worked evaluator tests](references/checking-what-an-agent-evaluation-proves.md) for examples of misleading passes and the observations that distinguish them.
