# Testing whether an agent skill helps

A team wrote a skill for comparing research reports. When a developer calls it by name, the agent spots that two reports describe the same experiment. When a colleague asks for a recommendation, the agent counts the experiment twice. Should the team rename the skill, change its instructions, or leave it out?

The two runs raise three questions. Can the agent follow the skill when asked? Does it choose the skill for the right requests? Does making the skill available improve the work someone receives?

## Turn a real correction into a case you can replay

Here is an invented test. Give the agent a study, a news story about it and an independent study with a conflicting result. Ask whether two independent studies support rollout. A good answer spots the shared experiment, explains the conflict and doesn’t claim independent confirmation.

Save the original request before adding any clues from the correction. Capture the starting evidence, what went wrong and the smallest check that exposes it. Keep the expected answer out of the agent’s prompt. Replace private details with a small example that preserves the decision.

Also save a neighboring case where the opposite action is right, such as two similar reports that really do describe independent studies. A rule that always merges similar findings will look good on the first case and fail the second.

The [evaluation guide, sections 1, 3–5 and 7](https://developers.openai.com/blog/eval-skills) separates four kinds of evidence. Here they are for the research request.

| What to record | What to inspect in a replay                                                                      |
| -------------- | ------------------------------------------------------------------------------------------------ |
| Outcome        | Does the recommendation count independent studies correctly and preserve the conflicting result? |
| Process        | Did the agent trace both reports to their evidence? Was the skill available and selected?        |
| Style          | Can a reviewer see the recommendation, its basis and its limitation in one pass?                 |
| Efficiency     | How long did it take, and which calls or retries added no evidence?                              |

A correct answer can still hide a process failure. A faster answer that lost the contrary study should fail the outcome check.

## Change how the request arrives

The [evaluation guide, sections 3–4](https://developers.openai.com/blog/eval-skills) distinguishes four kinds of prompts. Write the ordinary request first. Naming the skill should be the only extra clue in the explicit version.

| Request    | Example                                                                         | What to inspect                                            |
| ---------- | ------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Explicit   | Use the report comparison skill. Do two independent studies support rollout?    | Can the agent apply the instructions to this evidence?     |
| Implicit   | Do two independent studies support rollout?                                     | Does the agent choose the skill on its own?                |
| Contextual | The launch meeting moved to Friday. Do two independent studies support rollout? | Does the added context change selection or the conclusion? |
| Negative   | Fix the spelling in this finished comparison. Keep its conclusions unchanged.   | Does the agent stay within the editing request?            |

Record the evidence of skill use separately from the answer. If the client doesn't show which instructions it loaded, mark selection unknown ([sections 2 and 5](https://developers.openai.com/blog/eval-skills)).

## Compare against the same task without the skill

For the ordinary request, run one fresh session with the skill available and another with it absent. Hold the model, reasoning effort, tools, permissions and starting files fixed. Hide the condition from the person grading the answers. The guide reports no results for this comparison.

- **Only the named request succeeds.** Check which skills the client offered and whether the name supplied a clue. Try an equally clear request that omits the name before rewriting the procedure.
- **The skill loads and the answer still double-counts.** Check access to the original study. If it was available, try asking the agent to trace each claim to the underlying experiment.
- **Both answers are correct.** Compare time and unnecessary work, then try the two studies that really are independent.
- **The editing request launches research.** Narrow the conditions for use, then check that the ordinary request still selects it.

## Know when to change the measurement

When two answers get the same score but a reviewer would act differently, keep the pair. Suppose both name the right study and only one says that a second report reused its participants. A check for the study’s name rewards both. Add a check for independence and replay the earlier cases.

The [evaluation guide, sections 4 and 7](https://developers.openai.com/blog/eval-skills) suggests starting with 10–20 prompts. That number can’t show how many errors remain. One failure is a good reason to design the next test. It says little about how often the failure occurs, so repeat close comparisons before changing a default.

**Try it on a setup skill.** One run leaves an unwanted test server behind. Another request asks for a live demo. What would you check? Nothing is left over after the first, and the server answers in the second.

## References

- Dominik Kundel and Gabriel Chua. [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)
