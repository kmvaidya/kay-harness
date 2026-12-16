# Checking what an agent evaluation proves

A setup agent ran the installer successfully and left a package manifest. Would you tell a teammate the app is ready to demonstrate?

The sample skill in [Testing Agent Skills Systematically with Evals, section 2](https://developers.openai.com/blog/eval-skills) calls for a running development server and two interface components. The [Python example in section 5](https://developers.openai.com/blog/eval-skills) demonstrates a smaller test with a program that prints a greeting. The installer and manifest checks can pass for either program. If your decision is whether to start the demo, try starting the app.

## Write down the mistake that would matter

Think of two outputs that would earn the same score today but lead you to make different decisions. Describe the smallest observation that separates them. The [GPT-6.2 guide, opening example and visual references](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) illustrates this with an icon. Fine detail can be beautiful in an enlarged preview and disappear at toolbar size.

Suppose an agent adds an export control to a drawing app. The team needs people to recognize the control at 24 pixels, activate it and receive the current drawing. These are three different claims. Here is how to test the checks themselves.

| Claim                                    | Give the evaluator a plausible failure                     | Evidence that can expose it                                                      |
| ---------------------------------------- | ---------------------------------------------------------- | -------------------------------------------------------------------------------- |
| People can recognize Export              | A detailed icon collapses into a dark square at 24 pixels. | Show the toolbar at actual size and ask a reader to choose Export without hints. |
| The control works                        | The correct icon appears on a button with no action.       | Activate it and observe whether a new download begins.                           |
| The download contains the latest drawing | The button returns a cached image from an earlier edit.    | Add a distinctive mark before exporting. Open the new file and check for it.     |

Also try a known good example and a correct implementation that takes a different route. An evaluator that rejects all three failures by rejecting every result is useless. Keep the smallest examples that reveal a mistake in the evaluation.

## Give each check the right evidence

The [evaluation guide, sections 5–6](https://developers.openai.com/blog/eval-skills) combines execution events, direct checks of files and a separate review of the result. In Codex, `codex exec --json` emits events as lines of JSON.

Give the [Python check in section 5](https://developers.openai.com/blog/eval-skills) two simulated command records, both marked complete with exit code zero. One runs `npm install`. The other runs `echo npm install`, which only prints the words. The check credits both because it searches the command text. To verify installation, check which program ran and in which directory. If the trace leaves that unclear, mark installation unknown. Test the app separately to see whether it works.

Use `--output-schema` on a separate, read-only grading run when another program needs predictable fields. For example, ask the reviewer for a criterion, verdict and evidence location. The following illustrative report has all three fields.

```json
{
  "criterion": "latest drawing exported",
  "verdict": "pass",
  "evidence": "downloads/drawing.png"
}
```

Now put yesterday’s drawing at that path. If the evaluator still passes it, the report is easy to parse and the check is too weak. Ask the reviewer to locate the distinctive mark or check it directly. If the file cannot be inspected, record that uncertainty. Keep it visible when comparing runs.

## Check whether a revision lost something valuable

Imagine you asked for reading recommendations. The earlier draft labeled how the writer found each article. The revision adds a column explaining why each article won a place. In the process it loses every origin label. A test for the new column alone would pass.

Keep one example with an origin but no comparison and another with a comparison but no origin. Check that both fail. A third example should include both. Then put a plausible but wrong source label on the third. If the grader cannot check the original record, report that the label is present and its accuracy is unknown. This applies the [evaluation guide’s regression cases and grading approach, sections 4–6](https://developers.openai.com/blog/eval-skills) to a report.

## Spend more when a cheap check misses a consequential error

Use fast checks for common failures. Add a build, a runtime exercise or a human judgment when it can catch something that would change the decision. Count retries, elapsed time and tool use separately so an expensive success remains visible. The [evaluation guide, sections 4 and 7](https://developers.openai.com/blog/eval-skills) suggests growing the suite from observed mistakes and adding heavier checks selectively.

For a fresh case, imagine a plugin that promises to preserve spreadsheet formulas during an edit. A screenshot of the right totals could hide hard-coded numbers. Change an input in a copy and recalculate. A test that sees the total change can distinguish those two cases. It still leaves other formulas untested. State the scope of the evidence when handing off the result.

## References

- OpenAI. [Prompting GPT-6.2 in Codex](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)
- Dominik Kundel and Gabriel Chua. [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)
