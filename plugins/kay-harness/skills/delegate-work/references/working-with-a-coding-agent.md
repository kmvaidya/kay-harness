# Working with a coding agent

A video editor needs editable subtitles. The first version plays beautifully. Then you trim half a sentence and the remaining words appear a second late. What would you have wanted the agent to show you before building the feature?

## Start with the review, even when working alone

Try this brief on a ten-second clip.

> Let an editor correct one word and trim through a spoken sentence. Show me the caption before the cut, after the cut and in the exported video. Tell me which timing rule you chose and where I can try it.

The brief leaves the implementation open and names the evidence the reviewer needs. For an icon, ask to see it at its actual toolbar size, beside its neighbors. If it is a button, click it. A screenshot can’t show what happens next. [OpenAI, GPT-6.2 in Codex, introduction and visual references](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)

## Choose what will help the person decide

Thariq Shihipar describes four kinds of knowledge in [Finding your unknowns](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns).

| Situation                                | Try this                                           | What would settle it?                                                   |
| ---------------------------------------- | -------------------------------------------------- | ----------------------------------------------------------------------- |
| The requirement is known                 | State that captions must remain editable.          | Correct one word after import.                                          |
| A choice is unresolved                   | Ask what should happen when a cut divides a word.  | Agree on the timing rule before choosing the data model.                |
| The person can recognize a preference    | Render two treatments of the same frame.           | Identify what drove the choice, then try that criterion on a new frame. |
| The person lacks the vocabulary to judge | Demonstrate a caption that disappears too quickly. | Ask the person to identify the same problem in another clip.            |

Say what you already know and where you need help judging. Shihipar could test synchronized graphics with a prototype. Several color treatments didn’t help, so he asked to learn what to look for.

### Look beyond the immediate request without expanding the job

A user asks to import a recording, and the roadmap also calls for transcription. An agent could point out that a shared job queue would let both resume after an interruption, and what it would cost. Ask what that changes today. A stable job ID may be worth recording now, while the queue waits. The agreed scope still decides what gets built.

## Spend attention on consequential choices

Inspect the code first. If a working example gets a retry sequence right, point to it and name the behavior to preserve. Lead a plan with the data model, interfaces and user-visible decisions. Ask about the unresolved choice most likely to change them. Leave routine mechanics to the agent. Have it record any departure from the plan and why. [Shihipar, interviews, references, plans and notes](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)

Deleting someone’s data calls for approval that names the action and the target. A timed-out check calls for diagnosis. Anthropic’s Fable 5.2 sometimes stops at ordinary obstacles like that, more often at low and medium reasoning effort. If your agent does this, add the text that its guide gives for the system prompt. In Anthropic’s test at medium effort, a version of that text about halved the sessions that ended with unfinished work the agent could have continued, and used about 30% more output tokens. The agent also asks less often, so keep your own confirmation step for risky actions. [Anthropic, finishing work and approvals](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)

## Match reasoning effort to the investigation

A short answer can require a long investigation. The [GPT-6.2 guide](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) suggests Medium for a quick survey, High for tracing one cause across systems and Extra High for interacting causes.

The [Fable 5.2 API guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) starts at `high`, then tests neighboring settings on representative tasks. Recalibrate after a model change. If length is the problem, ask for a shorter answer.

If a lead agent hands work to helpers, change one helper’s effort and nothing else. Check whether the lead still receives the observation that changes the diagnosis. Compare time and tokens too. One useful suggestion cannot tell you whether extra reasoning caused it.

## When a long run goes quiet

First check whether updates reach the screen. Fable 5.2 can send its progress in [a `thinking` block whose text is empty at the default display setting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2). Rewording the prompt won’t repair that.

If updates arrive and someone still waits too long, have your program ask for a few words after several silent steps. In Anthropic’s tests that [roughly halved the longest silence](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2). A run nobody watches needs less.

## Check the handoff on a fresh case

Show the reviewer the trim, the exported clip and any unresolved decision. Then ask them to predict what a different cut would do before playing it. If the prediction is wrong, revisit the explanation or the rule. [Shihipar, explainers and quizzes](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)

## References

- Thariq Shihipar, Anthropic. [A field guide to Claude Fable 5: Finding your unknowns](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)
- Anthropic. [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
- OpenAI. [Prompting GPT-6.2 in Codex](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)
