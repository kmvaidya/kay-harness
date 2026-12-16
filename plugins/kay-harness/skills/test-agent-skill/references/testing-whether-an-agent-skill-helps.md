# Testing whether an agent skill helps

A team wrote a skill for comparing research reports. When a developer calls it by name, the agent spots that two reports describe the same experiment. When a colleague asks for a recommendation, the agent counts the experiment twice. Should the team rename the skill, change its instructions, or leave it out?

The two runs raise three questions. Can the agent follow the skill when asked? Does it choose the skill for the right requests? Does making the skill available improve the work someone receives? If the procedure itself is in doubt, use the runs to compare ways of doing the work before you write the next version.

## Choose a case where the decision can change

Describe what the reader will check. The [GPT-6.2 guide, opening example and “Match reasoning effort to the task”](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) asks for the conditions of review and for enough investigation to test a promising explanation against its rivals. The [evaluation guide, section 1](https://developers.openai.com/blog/eval-skills) separates the outcome from process, style and efficiency.

Here is an illustrative test. Give the agent a study, a news story about that study and an independent study with a conflicting result. Ask whether two independent studies support rollout. An acceptable answer identifies the shared experiment, explains the conflict and withholds the claim of independent confirmation. Keep the same files available in every trial.

## Turn a real correction into a case you can replay

Save the original request before adding any clues from the correction. Capture the starting evidence, what went wrong, the smallest check that exposes it and a neighboring case where the opposite action is right. Replace private details with a small example that preserves the decision. Keep the expected answer out of the agent’s prompt.

For the double-counting mistake, keep the two reports and the original study. Also keep two similar reports that really do describe independent studies. A rule that always merges similar findings will look good on the first case and fail the second.

The [evaluation guide, sections 1, 3–5 and 7](https://developers.openai.com/blog/eval-skills) starts with manual trials, turns misses into regression cases and separates four kinds of evidence. Here is a way to apply that method to the research request.

| What to record | What to inspect in a replay                                                                      |
| -------------- | ------------------------------------------------------------------------------------------------ |
| Outcome        | Does the recommendation count independent studies correctly and preserve the conflicting result? |
| Process        | Did the agent trace both reports to their evidence? Was the skill available and selected?        |
| Style          | Can a reviewer see the recommendation, its basis and its limitation in one pass?                 |
| Efficiency     | How long did it take, how much work ran and which calls or retries added no evidence?            |

Save the trace and delivered answer together. Keep the model, effort, skill version, permissions and starting files with that run. A correct answer can still hide a process failure. A faster answer that lost the contrary study should fail the outcome check.

## Change how the request arrives

The [evaluation guide, sections 3–4](https://developers.openai.com/blog/eval-skills) distinguishes four kinds of prompts. Write the ordinary request first. Naming the skill should be the only extra clue in the explicit version.

| Request    | Example                                                                         | What to inspect                                            |
| ---------- | ------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Explicit   | Use the report comparison skill. Do two independent studies support rollout?    | Can the agent apply the instructions to this evidence?     |
| Implicit   | Do two independent studies support rollout?                                     | Does the agent choose the skill on its own?                |
| Contextual | The launch meeting moved to Friday. Do two independent studies support rollout? | Does the added context change selection or the conclusion? |
| Negative   | Fix the spelling in this finished comparison. Keep its conclusions unchanged.   | Does the agent stay within the editing request?            |

Record the evidence of skill use separately from the answer. Inspect the instructions the client made available and any record that it loaded the skill. If the client doesn't expose that information, mark selection unknown. A good answer alone cannot tell you which instructions the agent saw. [Evaluation guide, sections 2 and 5](https://developers.openai.com/blog/eval-skills)

## Compare against the same task without the skill

For the ordinary request, run one fresh session with the skill available and another with it absent. Hold the model, reasoning effort, tools, permissions and starting files fixed. Hide the condition from the person grading the answers. This comparison is a way to apply the guides. Neither guide reports results for this example.

- **Only the named request succeeds.** Check which skills the client offered and whether the name supplied a clue. Try an equally clear request that omits the name before rewriting the procedure.
- **The skill loads and the answer still double-counts.** Check access to the original study. If it was available, try asking the agent to trace each claim to the underlying experiment.
- **Both answers are correct.** Compare investigation time and unnecessary work. Then try two genuinely independent studies. An agent that always merges similar reports should fail that case.
- **The editing request launches research.** Narrow the conditions for use and repeat the ordinary request to check that the fix preserved useful selection.

## Use runs to design the skill

Suppose the team has only a prompt and a folder of reports. Start before there is a skill to invoke. Give the same task to the agent a few times. Save a good result, a convincing mistake and a success that took a different route. Which difference in the work could explain the difference in the answers?

### Draw the paths you can observe

The [evaluation guide, sections 3–7](https://developers.openai.com/blog/eval-skills) shows how to capture execution events, check artifacts and request a structured grade. Here is an application to authoring the procedure itself. In a fresh test directory containing the reports, capture an ordinary run.

```sh
codex exec --json -o answer.txt "Do two independent studies in these reports support rollout?" > events.jsonl
```

Read the JSON lines alongside the answer and files. A completed command can show which data the agent retrieved. Count each completed command once. Look for retries, missing inputs and the first point where a wrong answer could have been caught. Mark gaps in the record as unknown. A command that opened a report tells you little about what the agent understood.

Sketch competing paths. These are hypotheses you could test with the same reports.

| Path                                                                     | What to look for                                                                                   |
| ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------- |
| Summarize each report → combine summaries → check for overlap            | Did the summaries discard the trial identifiers needed to detect reuse?                            |
| Trace claims to experiments → check for overlap → summarize the evidence | Did the comparison preserve both the contrary finding and the reasons two reports belong together? |

Try changing only the order first. A cheaper fix might be to preserve trial identifiers in each summary. Test that separately. Repeat on unseen cases, including a report that omits its trial identifier. Keep the simplest procedure that preserves the decision and evidence at acceptable cost. If both paths work, leave the order open.

### Make one decision predictable

If later work depends on resolving overlap, give that step a defined output. The [evaluation guide, section 6](https://developers.openai.com/blog/eval-skills) uses `--output-schema` for a grader. A skill author can use it for the result of an intermediate task. For example, save this as `pair.schema.json`.

```json
{
  "type": "object",
  "properties": {
    "relation": {"type": "string", "enum": ["same", "different", "unclear"]},
    "left_evidence": {"type": "string"},
    "right_evidence": {"type": "string"}
  },
  "required": ["relation", "left_evidence", "right_evidence"],
  "additionalProperties": false
}
```

```sh
codex exec --json --output-schema pair.schema.json -o pair.json "Do A.md and B.md describe the same experiment? Cite a location in each file or say what is missing." > pair.events.jsonl
```

Here `pair.events.jsonl` records observable work and `-o` saves the final message in `pair.json`. The schema constrains that message. It cannot enforce the sequence inside the call. Give the skill or the program running it the following checks before passing the result to the next stage.

- **Same.** Verify that both passages identify the same experiment. Count it once and preserve both citations.
- **Different.** Keep the experiments separate. Check for shared participants and conflicting outcomes before claiming independent support.
- **Unclear, missing or unsupported.** Seek the missing methods or record the limit. A well-formed “different” with two citations to the same trial belongs here too.

If a short instruction reliably produces the right comparison, keep it. Add a separate call when the ability to inspect, retry or stop at that decision earns its cost. A handoff can lose context. Keep the cited passages available to the next step.

### Leave room for a better question

A broader request such as “What could change our rollout decision?” may uncover a different problem. Suppose both studies measure speed and neither measures missed failures. A rigid sequence ending in a count could hide the most useful finding.

[Keshav, sections 2–3](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf) lets a reader stop early or chase a newly important reference. [Shihipar, “Brainstorms and prototypes”](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns) uses concrete alternatives to uncover criteria a person only recognizes on seeing them. Apply both ideas here. Let the agent follow the unexpected lead or show the reader how the choice of outcome changes the recommendation. Ask it to return the finding, evidence, uncertainty and next question. Test whether the revised skill still surfaces the missing measurement when nobody asks about it.

## Isolate the effect of delegation and effort

The [GPT-6.2 guide, “Use subagents for parallel work”](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) suggests allowing parallel work when questions can progress independently. Compare two fresh runs of the same request. In one, the lead works alone. In the other, the lead decides whether to delegate. Keep the lead model, reasoning effort and available skills fixed. Record who traced each study, elapsed time and total cost including workers. Check whether each answer connects the news story to its source.

If the lead works alone both times, the handoff remains untested. To test it directly, assign one study to each worker in a separate run and check the same conclusion. Repeat the comparison with a case where the second investigation depends on the first.

If the next decision concerns reasoning effort, keep delegation fixed and vary effort on the same cases. Repeat close comparisons before changing a default. A single failure is useful for designing the next test. It gives little information about how often the failure occurs. [Evaluation guide, sections 4 and 7](https://developers.openai.com/blog/eval-skills)

## Decide when to change the measurement

When two answers receive the same score but a reviewer would act differently, keep the pair. For example, both recommendations name the right study. One explains that a second report reused the same participants. The other presents the reports as independent. A measure that only checks whether the study appears near the top rewards both. Add a check for independence and replay earlier cases before using the score to choose a skill.

Start with cases that expose real decisions. The [evaluation guide, sections 4 and 7](https://developers.openai.com/blog/eval-skills) suggests 10–20 prompts as an initial set. That number cannot tell you how many errors remain unseen. When adding a check, record which decision it changes and what it costs to run.

Try the same approach on a setup skill. One run leaves an unwanted test server behind. A second request asks for a live demo. Check for leftover jobs and files in the first case and an accessible server in the second. Confirm that an existing user process survives both. The [GPT-6.2 shared-computer guidance](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) and the [evaluation guide’s checks for cleanliness and permissions](https://developers.openai.com/blog/eval-skills) motivate this example.

## References

- OpenAI. [Prompting GPT-6.2 in Codex](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)
- Dominik Kundel and Gabriel Chua. [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)
- S. Keshav. [How to Read a Paper](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf)
- Thariq Shihipar, Anthropic. [A field guide to Claude Fable 5: Finding your unknowns](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)
