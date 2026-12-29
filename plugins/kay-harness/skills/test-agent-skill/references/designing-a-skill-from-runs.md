# Which steps should a skill spell out?

A team wants a skill for comparing research reports. A skill is a saved set of instructions that an AI agent can load. So far the team has a prompt and a folder of reports. Someone could sit down and write twelve steps. Which of them would the agent have done anyway, which would help, and which would get in the way?

Watch some runs before you write the skill. Give the same task to the agent a few times. Save a good result, a convincing mistake and a success that took a different route. **Which difference in the work could explain the difference in the answers?**

## Draw the paths you can observe

The [evaluation guide, sections 3–7](https://developers.openai.com/blog/eval-skills) shows how to capture what an agent did, check the files it made and ask for a structured grade. The same tools help before a skill exists. The commands here use Codex, OpenAI's coding agent, from a terminal. Capture an ordinary run in a fresh directory that contains the reports. Codex expects a Git repository, so the extra flag lets it run in a plain folder.

```sh
codex exec --skip-git-repo-check --json -o answer.txt "Do two independent studies in these reports support rollout?" > events.jsonl
```

Read the events alongside the answer and files. Look for retries, missing inputs and the first point where a wrong answer could have been caught. Mark gaps in the record as unknown. A command that opened a report tells you little about what the agent understood.

Now sketch competing paths. These are guesses you could test with the same reports.

| Path                                                                     | What to look for                                                                                   |
| ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------- |
| Summarize each report → combine summaries → check for overlap            | Did the summaries drop the trial names needed to notice that two reports share an experiment?      |
| Trace claims to experiments → check for overlap → summarize the evidence | Did the comparison preserve both the contrary finding and the reasons two reports belong together? |

Try changing only the order first. A cheaper fix might be to keep trial names in each summary. Test that separately. Repeat on unseen cases, including a report that omits its trial name. Keep the simplest procedure that preserves the decision and the evidence at acceptable cost. **If both paths work, leave the order open.**

## Make one decision predictable

If later work depends on one step, give that step a defined output. The [evaluation guide, section 6](https://developers.openai.com/blog/eval-skills) uses `--output-schema` to make a grader fill in fixed fields. You can use it for a step in the middle of a task. For example, save this as `pair.schema.json`.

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
codex exec --skip-git-repo-check --json --output-schema pair.schema.json -o pair.json "Do A.md and B.md describe the same experiment? Cite a location in each file or say what is missing." > pair.events.jsonl
```

The schema shapes the final message in `pair.json`. The answer inside can still be wrong, so check it before passing it on.

- **Same.** Verify that both passages identify the same experiment. Count it once and keep both citations.
- **Different.** Keep the experiments separate. Check for shared participants before claiming independent support.
- **Unclear, missing or unsupported.** Seek the missing methods or record the limit. A tidy “different” with two citations to the same trial belongs here too.

If a short instruction reliably produces the right comparison, keep it. Add a separate call only when being able to inspect, retry or stop at that decision earns its cost.

## Leave room for a better question

Suppose both studies measure speed and neither measures missed failures. A rigid sequence ending in a count could hide the most useful finding.

[Keshav, sections 2–3](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf) lets a reader stop early or chase a newly important reference. [Shihipar, “Brainstorms and prototypes”](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns) uses concrete alternatives to uncover criteria a person only recognizes on seeing them. Do the same here. Let the agent follow the unexpected lead, or show the reader how the choice of outcome changes the recommendation.

Then test the finished skill on the same reports without mentioning the missing measurement. Run it several times, as you did before the skill existed. If the agent used to notice the gap in most runs and now rarely does, a step is probably too tight.

**Try it on a recipe for new cooks.** Three cooks make the same soup well and one burns the onions. All four chopped the vegetables in different orders. What belongs on the card? The heat and the color of the onions, since that is where the bad result split from the good ones. The chopping order made no difference, so leave it out.

## References

- Dominik Kundel and Gabriel Chua. [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)
- S. Keshav. [How to Read a Paper](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf)
- Thariq Shihipar, Anthropic. [A field guide to Claude Fable 5: Finding your unknowns](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)
