# Working with a coding agent

A video editor needs editable subtitles. The first version plays beautifully. Then you trim half a sentence and the remaining words appear a second late. What would you have wanted the agent to show you before building the feature?

## Start with the review, even when working alone

Try this brief on a ten-second clip.

> Let an editor correct one word and trim through a spoken sentence. Show me the caption before the cut, after the cut and in the exported video. Tell me which timing rule you chose and where I can try it.

The brief leaves the implementation open. It tells the agent what evidence the reviewer needs. The same idea works for a single icon. Give the agent the neighboring icons, point out the shape that must remain recognizable and ask for a rendering at the actual 24-pixel toolbar size. If the button is interactive, try it. A screenshot establishes little about what happens after a click. [OpenAI, GPT-6.2 in Codex, introduction and visual references](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)

## Choose what will help the person decide

Thariq Shihipar describes four kinds of knowledge in [Finding your unknowns](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns). They call for different ways of working together.

| Situation                                | Try this                                           | What would settle it?                                                   |
| ---------------------------------------- | -------------------------------------------------- | ----------------------------------------------------------------------- |
| The requirement is known                 | State that captions must remain editable.          | Correct one word after import.                                          |
| A choice is unresolved                   | Ask what should happen when a cut divides a word.  | Agree on the timing rule before choosing the data model.                |
| The person can recognize a preference    | Render two treatments of the same frame.           | Identify what drove the choice, then try that criterion on a new frame. |
| The person lacks the vocabulary to judge | Demonstrate a caption that disappears too quickly. | Ask the person to identify the same problem in another clip.            |

Say what you already know and where you need help judging. Shihipar could test synchronized graphics with a prototype. To judge color treatments he needed someone to teach him what to look for. Asking for another ten versions would have left that gap open.

### Look beyond the immediate request without expanding the job

Suppose a user asks to import a recording. The roadmap also calls for transcription and rendering. All three jobs can outlive the window that starts them. An agent could point out that a shared job queue might let them resume after interruption. It should explain the extra work of tracking state and preventing duplicate jobs.

Ask what decision that observation changes today. A resumable import might justify recording a stable job ID now. An occasional short import might need only a retry button. Leave the queue for later until the workload warrants it. This example applies Shihipar’s brainstorming approach. A future use is a reason to surface an option, with the implementation still subject to the agreed scope.

## Spend attention on consequential choices

Inspect the code first. If a working example gets a retry sequence right, point to the code and name the behavior to preserve even across languages. Lead a plan with the data model, interfaces and user-visible decisions. Ask about the unresolved choice most likely to change them. Leave routine mechanics to the agent. Carry the spec and prototype into implementation and record any departure, its reason and its consequences. [Shihipar, interviews, references and implementation notes](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)

A timed-out check calls for diagnosis. A choice about deleting someone’s data calls for specific authorization covering the action and target. Keep independent work moving. Anthropic saw Fable 5.2 stop early more often at lower effort. If a run stops after a recoverable obstacle, check incomplete work and retry behavior before adding a standing instruction. Keep approval for consequential actions. [Anthropic, finishing work and approvals](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)

## Match reasoning effort to the investigation

A short answer can require a long investigation. The [GPT-6.2 guide](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) suggests Medium for a quick survey, High for tracing one cause across systems and Extra High for interacting causes. Ask what evidence could distinguish the competing explanations.

The [Fable 5.2 API guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) starts at `high`, then tests neighboring settings on representative tasks. `medium` may suit interactive planning. Reserve `xhigh` for a measured gain and `max` for exploring the ceiling when cost permits. Recalibrate after a model change. Ask for a concise answer directly when length is the problem.

To test worker settings, hold the lead and its brief fixed. Change the effort of one worker. Check whether the lead still receives the observation that changes the diagnosis. Compare the quality of the decision, completion, time and combined token use. A useful suggestion in one session cannot tell you whether extra reasoning caused it.

## When to put “Use subagents as needed” in AGENTS.md

For GPT-6.2 Astra and Sol in Codex, [OpenAI’s guidance on parallel work](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) gives the lead discretion to delegate independent work. If that opportunity recurs across the project, try this in `AGENTS.md` or the equivalent core instruction file.

> Use subagents as needed. Split the work only when substantial parts can proceed independently. Reconcile the findings before recommending a change.

Choose one home for the invitation. For a one-off investigation, put it in the request. If only the export diagnostic needs it, put it in that skill. If investigations, reviews and research all benefit, the project file can save you from repeating it in every prompt.

For drifting subtitles, one worker can trace how the editor records timestamps while another checks the conversion to frames during export. Give both the same failing clip and ask where the times first disagree. If the second worker needs a timing rule the first has yet to establish, settle the rule first.

Repeat the same investigations with and without the project line. Did the lead find evidence it otherwise missed and use it to explain the failure? Was the gain worth the time and combined cost? Also try correcting one caption. A single agent can handle it. Narrow or remove the standing invitation if it adds coordination without improving the result.

The [GPT-6.2 guide on Ultra](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) says Codex can already decide when to bring in subagents at that setting. Check the default again when changing models or clients. [Anthropic’s Fable 5.2 tests](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) found that the model delegated readily in a coding product that encouraged it. Review existing invitations and worker costs before adding another.

## Leave a shared computer usable

Two investigations can be independent and still compete for the same machine. A person editing video may need to play the clip while agents work. Here is an instruction adapted from the [GPT-6.2 guide on shared machines](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra).

> Coordinate builds and tests across workers. Leave CPU and memory available for the person using the computer. If a demanding job needs the whole machine, let it run alone. When you finish, stop background jobs you started that are no longer needed and remove your own unused temporary files.

Try it with a preview server already running. Have the agent start a separate test server, render a temporary clip and save a final export. At handoff, the original preview should still work and the export should open. Check that the test server has stopped and the scratch clip is gone. If the user asked for a live demo, keep the requested server running and say how to stop it.

## Keep project instructions lean

Before adding a line to `AGENTS.md`, ask what a competent agent would miss after reading the code, tests and documentation. Keep the convention or workflow the project depends on. Leave routine implementation choices to the agent. ([OpenAI’s guidance on keeping `AGENTS.md` lean](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra))

For the video editor, keep the location of the external reference clip and the playback check required for every export. Drop the list of components already visible in the source tree. Keep the details of tracing timestamps in the export skill, even if the permission to delegate applies project-wide. A preference for mail lookups that leave the active window in focus belongs in personal instructions.

Apply the same test to inherited notes. An old “never retry” can turn yesterday’s sensible precaution into today’s stalled export. Find out what made a retry risky, keep any necessary approval for that action and let routine recovery proceed. ([Anthropic’s guidance on accumulated caution](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2))

Also check the authority implied by the prompt. Anthropic found that describing Fable 5.2 as a long-term owner encouraged consolidation, sometimes with unrequested behavior changes omitted from the summary. A narrow fix needs a scope and a compatibility condition. Review the actual diff. [Anthropic, code ownership](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)

## Diagnose the harness before changing the prompt

When a long run goes quiet, the model may have sent an update that the client discarded. In Anthropic’s Fable 5.2 integration, intermediate progress can arrive in a `thinking` block whose text is empty under the default display setting. Check the display setting and renderer first. If a person still waits through long stretches without news, count consecutive tool steps with no visible update and request a brief finding after such a stretch. A useful update tells the reader what changed or what decision is approaching. An unattended run has less need for narration. ([Anthropic’s prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2))

A model migration calls for the same kind of diagnosis. Replay familiar long tasks, identify a specific failure, change one instruction, and compare outcomes and cost. A visible token allowance can change how much Fable spends. An old instruction to treat a prior answer as settled can make it less willing to catch its own error. A strict sentence-length rule can make related ideas harder to follow. Each has an observable consequence you can check before carrying it forward. ([Anthropic’s prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2))

Some failures belong to the integration itself. With Fable 5.2, changing earlier messages, tools, or system instructions can invalidate preserved thinking and cause the Messages API to reject a resumed request. Keep ordinary history append-only and use supported mechanisms for compaction or instruction updates. A refusal has its own stop reason and may include a category. Inspect those fields so the caller can report what happened. Where a user needs an account of the reasoning, the guide describes supported summaries. These details apply to the documented Claude integration. For another runtime, inspect its own response format and conversation rules. ([Anthropic’s prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2))

## Check the handoff on a fresh case

Show the reviewer the trim, the exported clip and any unresolved decision. Then ask them to predict what a different cut would do before playing it. If their prediction differs from the result, revisit the explanation or the rule. A reviewer who missed the entire work session should still be able to make that decision. [Shihipar, explainers and quizzes](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)

## References

- Thariq Shihipar, Anthropic. [A field guide to Claude Fable 5: Finding your unknowns](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)
- Anthropic. [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
- OpenAI. [Prompting GPT-6.2 in Codex](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)
