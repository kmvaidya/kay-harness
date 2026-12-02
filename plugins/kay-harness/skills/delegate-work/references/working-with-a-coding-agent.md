# Working with a coding agent

A coding agent can build exactly what you ask for and still leave your problem unsolved. You may be discovering what you need as you go. The agent has to judge which questions it can answer from the evidence and when you need to try something for yourself.

## Choose an exercise that reveals what you still need to learn

Suppose you ask an agent to add subtitles to a video editor. You know the subtitles must be editable, so put that requirement in the brief. You also know you haven’t decided what should happen to the subtitles when someone trims a clip. Try the question on a ten-second clip with a sentence that crosses the cut. Deciding what the editor should do in that case may change how it stores timing information.

Some preferences only become clear when you see a result. If you can recognize a readable caption but can’t describe one, ask for a few renderings of the same frame. If you’ve never subtitled a video, choosing among mockups may itself be difficult. Ask an experienced editor or the agent to walk through a scene where captions disappear too soon to read. Once you can recognize the problem, you can give useful feedback on the design.

In his field guide to working with Claude, Thariq Shihipar calls these four situations *known knowns*, *known unknowns*, *unknown knowns*, and *unknown unknowns*. Asking for more detail only helps when the person already has that detail to give. In the guide’s video-editing example, a short prototype settled whether on-screen elements could line up with speech. When the author struggled to judge color treatments, a lesson in color grading helped him see what to look for. When someone can’t yet tell the agent what they need, what would help them decide—a sketch, a working sample, or an explanation?

## Give a reference and say how the result will be judged

A reference works best when the agent knows which property to preserve. For a feature with subtle retry behavior, point to the implementation that gets it right and identify the sequence of events to reproduce. Code can show what happens on a second failure even when the reference uses another language. For a visual task, an image can communicate hierarchy and proportion at a glance. Explain which details matter and where the finished work will appear.

The toolbar icon in OpenAI’s guide to GPT-6.2 in Codex makes a good review exercise. Give the agent the neighboring icons as context, have it render its candidate at 24 pixels, and see whether someone can recognize it there. If the shape blurs, simplify it and render it again. For an interactive component, exercise the intended action too. For the subtitle editor, trim the clip, play it back, and watch what happens to the word at the cut. A still image can look right even when the timing is wrong.

## Surface consequential decisions early and keep routine work moving

Before implementation, inspect what the code can tell you. Bring the person the unresolved question whose answer would most change the design. In a plan, put the data model, interfaces, and user-visible behavior where the reviewer can find them. Once those decisions are settled, a spec and a prototype can carry them into a fresh implementation session. When an edge case forces a departure, record what you found, the decision you made, and why. A temporary implementation note preserves the reasoning a later reviewer will need.

During implementation, the reason for a pause matters. A timed-out check calls for diagnosis and, when appropriate, a retry. A choice about deleting someone’s data calls for a decision by the person with authority over it. Ask about the specific action and continue any authorized work that is independent of the answer. A person granting approval can name both the operation and its target so the agent knows exactly what may proceed. Anthropic reports that its Claude Fable 5.2 model was particularly prone to ending a turn with unfinished work at lower effort settings. If the software that runs the agent (its harness) shows that behavior, make completion and recovery explicit and retain confirmation for consequential actions.

## Budget reasoning for the investigation behind the answer

A one-line diagnosis can take more work than a page of summaries. Specify what evidence would make the diagnosis credible. If two causes fit the symptom, ask the agent to follow the evidence far enough to distinguish them. The GPT-6.2 Codex guide suggests Medium for a survey, High for tracing a cause across systems, and Extra High when several interacting causes need investigation. The expected length of the final explanation tells you little about that choice.

For Fable 5.2 on the Claude API, Anthropic starts at `high` and compares nearby settings on representative tasks. Interactive planning may work well at `medium`, with higher effort reserved for unattended implementation. Compare completion, quality, elapsed time, and token use. Reserve `xhigh` for work where the gain is observable and `max` for rare cases where finding the model’s ceiling justifies the expense. If the answer is too long, specify what the reader needs to know. Effort primarily changes the work behind the answer. Recalibrate when changing models, even when the setting names look familiar.

## Delegate work that can advance independently

Suppose subtitles drift out of sync after export. One agent can inspect how the editor records timestamps while another checks how the exporter converts timestamps to frames. Ask each to trace the same sample clip so their findings can be compared. Each can answer a bounded question from existing evidence. Give each the question, the relevant context, and the result the lead agent needs. The lead can then check how the findings fit together. If the second assignment depends on a design decision from the first, starting both immediately buys little.

The two guides suggest different interventions. In Codex, explicitly permit subagents when work splits cleanly. A recurring research workflow can carry that permission in its skill. At Ultra, Codex can choose to delegate on its own. With Fable 5.2, first observe how much the harness already invites delegation and check the model and cost of each worker. If it delegates too readily, inspect standing instructions before tuning the tool description. On a shared machine, concurrent builds also compete for CPU and memory. Coordinate demanding runs and have each agent clean up its own temporary jobs and files.

## Put durable instructions where their scope is clear

Suppose the team checks every video export against a reference clip stored outside the codebase. Put the clip’s location and the review procedure in the project’s agent instructions, such as `AGENTS.md`, so the next contributor can perform the check. A preference to use a mail connector so a local app keeps keyboard focus belongs with the person who shares that machine. A workaround for one failed run belongs with the circumstances that justified it. Review inherited notes when a model repeatedly seeks permission for routine work. An old “never retry” can turn yesterday’s sensible precaution into today’s stalled export.

Ownership is another instruction whose scope changes the resulting code. Anthropic found that calling Fable 5.2 the long-term maintainer of a codebase made it much more likely to consolidate duplication. It also made additional edits, some of which changed behavior or went unmentioned in the summary. Give that latitude when the task calls for structural work. For a narrow fix, describe the behavior to repair and the compatibility it must preserve. Review the actual diff in both cases.

## Diagnose harness behavior before adding a prompt

When a long run goes quiet, the model may have sent an update that the client discarded. In Anthropic’s Fable 5.2 integration, intermediate progress can arrive in a `thinking` block whose text is empty under the default display setting. Check the display setting and renderer first. If a person still waits through long stretches without news, count consecutive tool steps with no visible update and request a brief finding after such a stretch. A useful update tells the reader what changed or what decision is approaching. An unattended run has less need for narration.

A model migration calls for the same kind of diagnosis. Replay familiar long tasks, identify a specific failure, change one instruction, and compare outcomes and cost. A visible token allowance can change how much Fable spends. An old instruction to treat a prior answer as settled can make it less willing to catch its own error. A strict sentence-length rule can make related ideas harder to follow. Each has an observable consequence you can check before carrying it forward.

Some failures belong to the integration itself. With Fable 5.2, changing earlier messages, tools, or system instructions can invalidate preserved thinking and cause the Messages API to reject a resumed request. Keep ordinary history append-only and use supported mechanisms for compaction or instruction updates. A refusal has its own stop reason and may include a category. Inspect those fields so the caller can report what happened. Where a user needs an account of the reasoning, the guide describes supported summaries. These details apply to the documented Claude integration. For another runtime, inspect its own response format and conversation rules.

## Hand off enough understanding for the next decision

Imagine reviewing the subtitle editor after the team has decided how trims should work. A report that says “All checks pass” still leaves the reviewer wondering what happens to a sentence that crosses the cut. A useful handoff explains the resulting behavior, points to the example that exercises it, and identifies any unresolved decision. Write for someone who has just opened the review and has never seen the tool calls. Implementation notes can supply the reasons for a surprising choice. A short demonstration can let a stakeholder judge its effect.

Shihipar uses a quiz before merging. When you hand a change to the person who will maintain it, ask them to predict what happens in a fresh example, then trace it together. If the subtitle editor handles the cut differently than they expected, you have a specific point in the explanation or the design to revisit.

## References

- Thariq Shihipar, Anthropic. [A field guide to Claude Fable 5: Finding your unknowns](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)
- Anthropic. [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
- OpenAI. [Prompting GPT-6.2 in Codex](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)
