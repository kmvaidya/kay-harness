---
name: tune-agent-instructions
description: Review project agent instructions, decide where to invite delegation, calibrate reasoning effort or diagnose agent behaviour before changing a prompt or migrating models.
---

Recover the request and expected behaviour. Locate the first observable divergence. Which guidance was available, which loaded, what did the agent do and what did the client display? Check missing inputs, failed calls, changed defaults and conflicting instructions before adding guidance.

## Keep instructions where they apply

For a project file such as `AGENTS.md`, ask what a capable agent would miss after reading the code, tests and docs. Keep essential conventions and checks. Put workflow details in the relevant skill, personal preferences in personal instructions and one-off needs in the request. Check the reason behind inherited restrictions. Preserve required approvals while allowing routine recovery. For narrow fixes, spell out scope and compatibility and inspect the diff for unintended changes.

Before adding a standing invitation to delegate, check existing invitations and the model and client defaults. Where can substantial parts of the work advance independently? Choose one home based on how widely that opportunity recurs. Ask the lead to reconcile findings before recommending a change.

Compare the same investigations with and without the invitation. Did workers find evidence the lead used? Include time and worker costs, and try a small task that one agent can handle. Narrow or remove an invitation that adds coordination without improving the result.

## Match effort to the investigation

Identify the evidence that separates competing explanations. A brief answer can take a long investigation. If length is the issue, ask for brevity directly. A single investigation may need only a judgment about effort.

Before changing a default, compare representative tasks under matched conditions. Vary delegation or effort separately. For worker effort, hold the lead and brief fixed, vary one worker and check whether the decisive observation reaches the lead. Two solo runs leave handoff quality untested. Compare decision quality, completion, elapsed time, tokens and total cost including every worker. Repeat close comparisons and recalibrate after a model change.

See the [model-specific examples](../delegate-work/references/working-with-a-coding-agent.md#match-reasoning-effort-to-the-investigation) before applying advice about particular effort levels or delegation defaults.

## Check the client before revising a prompt

For a silent run, check what the client receives and displays. If someone is waiting, measure consecutive tool steps without a visible update and try a short finding or upcoming decision after such a stretch. An unattended job may need less narration.

For interrupted requests or refusals, inspect the runtime’s conversation rules and response fields. See the [Fable 5.2 integration example](../delegate-work/references/working-with-a-coding-agent.md#diagnose-the-harness-before-changing-the-prompt) for display, history and stop reasons specific to that client and model.

For early stops, check which work remained incomplete and how the agent handled recovery. When migrating models, replay familiar long tasks, isolate a specific failure, change one instruction and compare outcomes and cost.
