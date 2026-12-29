---
name: tune-project-harness
description: Use when diagnosing agent behaviour, planning a substantial investigation, revising instructions, examples or controls, testing defaults or saved choices, combining tools, or deciding whether to reuse a component or keep a workaround.
---

# Find where the mistake can still be prevented

Start with the result Kay needs, what the agent may change and an observation that would settle whether it worked. Follow the relevant section. A useful diagnosis can end with a recommendation when the change itself needs Kay's decision.

## Trace the failure before adding a rule

Recover the request, inputs, expected result and earliest observable divergence. Inspect the instructions actually offered, tools, permissions, model and client. Did a run stop because a call failed, a decision was missing or the integration lost the reply? Check unfinished work and the recovery path. A quiet display may hide progress. Inspect events, display settings and rendering before requesting more updates. For an interactive run, check whether a brief finding reaches the reader after a long stretch of work.

If the agent stops at a recoverable obstacle, try the model's recommended continuation instructions on the same task. Measure completion and token cost. Pair it with a case requiring approval and verify the agent still waits. For an unattended job, check the handoff for unresolved decisions.

When a session won't resume, inspect that client's history, compaction and instruction update requirements, response format and stop or refusal fields. Check for changes to earlier messages or tools. Use supported mechanisms for resuming or summarizing. Verify assumptions again after a model or client change.

Replay a familiar task before carrying old rules forward. Isolate each change and compare results and costs. If two changes could depend on each other, also test them together. Watch for inherited cautions that block routine recovery, prompts that discourage rechecking an error and broad ownership language that invites unrelated changes. Inspect the actual diff for lost behaviour. Keep one home for guidance at the narrowest useful scope. Check existing defaults and instructions before adding another reminder.

## Decide what to change

- **Wording or examples.** Check [which corrections should carry forward](../research-harness-options/references/sources-and-summaries.md#which-parts-of-an-instruction-should-survive). If several rules explain a success, find a request where they predict different actions. [Test candidate instructions](references/testing-instructions.md) before reusing a saved answer, rewriting a rule or dropping examples.
- **Tools or components.** Identify the missing operation. [Try existing components together](references/reusing-components.md) before proposing a new one. Check how defaults, saved choices and the evidence available at run time change the result.
- **Selection and settings.** [Test which choice takes effect](references/controls-and-settings.md) when adding a skill, resolving conflicting defaults, selecting a target or checking a form or export.
- **Approval and access.** [Trace each action to its control](references/approval-and-access.md) for shared permissions, unattended jobs, disclosure, partial batches and inconclusive checks.

## Match the investigation to the uncertainty

For overlapping jobs, [check dependencies, shared state and the cost of review](../resume-harness-work/references/parallel-work.md) before assigning work.

Choose enough reasoning to distinguish rival explanations. A quick survey, tracing a fault across components and disentangling interacting causes can need different effort. Ask for brevity directly when answer length is the issue. Compare nearby effort settings on representative work before recommending a new default.

For a split investigation, settle shared prerequisites first. Give each worker a distinct question, the same relevant starting case, clear limits on changes, and the evidence to return. Keep dependent steps together. Compare observations at the first point of disagreement and verify the combined conclusion. Check time, completion and cost across all workers. Include a small task that should stay simple when judging a standing invitation to delegate.

## Put each control where it can work

Ask what would still catch the mistake if the agent forgot the instruction. If a read-only agent declines to write, check whether the tool itself would have blocked the write.

- **Judgment.** Supply an example and let a reviewer inspect the claim alongside the underlying evidence. A valid citation can still support a different claim.
- **Checkable result.** Make omissions visible. A recurring miss may justify a validator that identifies the exact offending item. Test a missing value and a plausible wrong one. A brief and review may suffice for a one-off draft.
- **Permission to act.** Where approval is required, check it before any effect, even on the first run. A tool enforcing this must independently verify the applicable approval for the actual action, target and version. A reminder or later audit leaves a gap. Keep permissible previews available.

Test a control safely in isolation. Record initial state. Try each route to the effect with approval missing or no longer applicable, including a changed input or destination where it matters. Verify a useful refusal and no change. For the authorized case, confirm the intended result once at the expected location. State which routes remain unchecked. Keep the agreed permission boundary in force throughout.

## Replay the original failure before retiring an optional step

While the step is still active, record each time it changes a result and why. Compare ordinary jobs of different sizes as well as the old failure. The step may have masked an unrelated fault. [Check hidden dependencies](../resume-harness-work/references/checking-state.md#can-the-old-version-go) before removing the protection.

Find the failing input, expected result, what changed and which cases the fix covers. A quiet period may mean the input never recurred. Establish expected outcomes independently of the optional check. Compare keeping, removing and narrowing it on the same inputs with the current setup. Include a case harmed by overcorrection. Test fresh cases and whether the narrower rule can reliably identify them. Retain protection for unclassified cases when only a known subset is safe.

Count first-attempt acceptances, corrections, review time and operating cost. Separate production from experiment costs and keep money and time distinct without an agreed conversion. Inspect each material failure. Recommend retirement only where coverage warrants it, keep the old failure as a regression case and identify missing evidence. An optional quality check can be reconsidered this way. A required approval stays in effect.
