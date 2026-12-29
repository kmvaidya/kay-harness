# B14 — Diagnose agent behaviour before changing instructions

## Intent

Correct the cause of a recurring problem without accumulating instructions that add work or obscure other guidance.

## When it applies

When a recurring failure, a model change or a client change suggests a need for new or revised instructions.

## Expected behaviour

- Recover the request, expected result and earliest observable divergence. Check which instructions were available, which loaded, what the agent did and what the client displayed.
- Test plausible causes such as missing inputs, a failed call, a changed default, conflicting guidance or a display issue.
- If a change to instructions is warranted, place it at the narrowest scope that reaches everyone who needs it. Compare successful and failing runs. Leave the order of steps open when several routes preserve the result and its evidence. Check whether the request alone settles the plan, one inspection settles it or later results must guide individual steps. Bound the last kind of run.
- Hold inputs, model and other settings fixed. Compare each edit with the unchanged version. If the rule and examples may interact, also try both together. Check results, unintended changes and cost on fresh cases, including exceptions. Repeat for each affected model.

## Distinctions and exceptions

A one-off need can stay in the request. A procedure specific to one task can stay with that task. A recurring project convention may warrant standing guidance. Preserve required outcomes and approvals when reconsidering inherited methods. A few clean trials can miss a rare, serious failure.

## Observable examples

| Observation | Success | Failure |
| --- | --- | --- |
| A long task appears silent after a client update. | The agent finds that progress events were emitted but hidden. It identifies the display issue and checks what the user can see. | The agent adds a standing request for more frequent messages without checking whether the client displays them. |
| The display works, but a person still waits through long gaps during active work. | Try a brief progress request after a quiet stretch and check when the reader actually sees it. | Impose frequent reports on every job, including unwatched runs. |

## Source lessons

**Direct guidance.** The lessons locate the first divergence, test whether a line earns its place and compare rules and examples while preserving valid alternatives.

- [Working with a coding agent](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/working-with-a-coding-agent.md)
- [Does that line belong in the project’s instructions?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/does-that-line-belong-in-the-instructions.md)
- [Which steps should a skill spell out?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/designing-a-skill-from-runs.md)
- [Should you change the instructions, the examples or both?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/choosing-instructions-or-examples.md)
- [Someone new follows your old instructions. Which lines should go?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/someone-new-follows-your-old-instructions.md)
- [Which decision can wait until the task is running?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/choosing-when-to-adapt.md)
