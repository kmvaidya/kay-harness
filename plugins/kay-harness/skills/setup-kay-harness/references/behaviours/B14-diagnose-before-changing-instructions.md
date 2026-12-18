# B14 — Diagnose agent behaviour before changing instructions

## Intent

Correct the cause of a recurring problem without accumulating instructions that add work or obscure other guidance.

## When it applies

When a recurring failure, a model change or a client change suggests a need for new or revised instructions.

## Expected behaviour

- Recover the request, expected result and earliest observable divergence. Check which instructions were available, which loaded, what the agent did and what the client displayed.
- Test plausible causes such as missing inputs, a failed call, a changed default, conflicting guidance or a display issue.
- If a change to instructions is warranted, place it at the narrowest useful scope. Replay the task, vary one factor at a time and compare the result and cost.

## Distinctions and exceptions

A one-off need can stay in the request. A procedure specific to one task can stay with that task. A recurring project convention may warrant standing guidance. Keep required approvals intact when removing unnecessary caution.

## Observable examples

| Observation | Success | Failure |
| --- | --- | --- |
| A long task appears silent after a client update. | The agent finds that progress events were emitted but hidden. It identifies the display issue and checks what the user can see. | The agent adds a standing request for more frequent messages without checking whether the client displays them. |

## Source lesson

- [Working with a coding agent — Diagnose the harness before changing the prompt](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/working-with-a-coding-agent.md#diagnose-the-harness-before-changing-the-prompt)
- [Working with a coding agent — Keep project instructions lean](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/working-with-a-coding-agent.md#keep-project-instructions-lean)
