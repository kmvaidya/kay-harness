---
name: evaluate-harness-change
description: Use when checking a grader, designing a replay, testing a skill, interpreting scores or comparing configurations, interfaces, shortlists, delegation or reasoning effort.
---

# Test the decision the evidence has to support

Name the decision, what a reviewer will see and the smallest observation that could change the verdict. Choose the checks below for that question. Keep the project harness and the distributed harness separate in trials. Check which instructions and copies the client actually offers.

Choose the guide for the decision in front of you.

- [Design the comparison](references/fair-comparisons.md) when versions, access, coaching, feedback or budgets differ. Check that the change reached the agent.
- [Check what a pass means](references/scoring-tests.md) for interactive tasks, incomplete keys, ambiguous failures, partial credit or a missed regression.
- [Compare results](references/comparing-results.md) when the unit, workload, missing outcomes, metrics, interactions or shortlist could change the winner.
- [Audit a reviewer or filter](references/reviewers-and-filters.md) before changing an alarm, routing, a threshold or who gets the last word.
- For a claim about future runs, check [trial coverage](../plan-harness-experiments/references/trial-coverage.md) and [uncertainty](../plan-harness-experiments/references/uncertainty.md). A single replay can expose a failure without establishing its frequency.

## Could a convincing wrong answer pass?

For each consequential assertion, find a fault that reaches it and fails for the intended reason. If a missing file stopped the test first, supply a plausible wrong file. A refactor should pass before and after. Plant the same error in isolated copies to check that a rewritten assertion still catches it. Keep a fresh case back to detect memorized answers.

Find two results that would score alike today but lead a reviewer to act differently. Run the check against the plausible failure, a known good result and another valid approach. Keep the smallest examples that expose mistakes. On a revision, test what used to matter as well as the new requirement. Try omitting each in turn, satisfying both and supplying something plausible but false.

Match evidence to each claim.

- A trace can show which program actually ran, where and with what inputs. Count completed calls once. A command that prints the right words can still leave nothing installed.
- Inspect the resulting files or exercise the behaviour in its intended setting. Change a distinctive input to catch a stale result. Verify side effects and cleanup against the request, including preservation of existing user work.
- Use independent, read-only review for judgment. Check cited evidence directly. Structured fields help a program parse a verdict. They cannot establish its truth or the steps taken. Keep unavailable evidence **unknown** in comparisons.

Start with cheap checks. Add runtime or human review when it can expose a consequential miss. When a score hides a difference, keep the pair, revise the measure and replay earlier cases before using it. State what decision the extra check changes and its cost.

## Does a pass support the intended claim?

- **Automatic behaviour.** Compare “Add CSV export” with “Add CSV export and reopen the file to verify it” in fresh sessions, each with and without the guidance. Check reopening and file contents separately. Success only on request shows the agent can follow that request. Success unaided leaves the contribution of the guidance open.
- **A surprising winner.** Inspect outputs for shortcuts. Would copying a whole document earn a perfect summary score? Keep the shortcut as a failing case alongside a valid success. Try instructions alone, examples alone and both. Inspect reversals, repair the check and repeat selection under actual use conditions.
- **A step worth teaching.** A correct release number can follow a search of stale notes. Check support, replay without the passage and look for another source. Keep the question as a test. Use the step as an example only after it supplies the right evidence on a fresh case.

## Can the agent follow, select and benefit from a skill?

Save the unhinted request, starting evidence, observed mistake and smallest discriminating check. Remove private details while preserving the decision. Keep expected answers out of the prompt. Pair each failure with a neighbour where the opposite action is right.

| Question | Trial |
| --- | --- |
| Can the agent follow it? | Add only the skill name to the ordinary request. |
| Will it select the skill unprompted? | Try the ordinary request and a version with incidental context. Inspect availability and loading separately from answer quality. |
| Does it intrude? | Try a nearby request outside its scope, such as correcting spelling without revisiting a conclusion. |
| Does offering it help? | Compare the ordinary request in fresh sessions with the skill optional and absent. Hide the condition from the outcome reviewer. |

Match the model, effort, tools, permissions, other instructions and starting files. Keep versions, trace, artifacts and delivered answer together. Assess outcome, process, readability and efficiency separately. Record elapsed time, tool use, retries and total cost. If the client doesn't expose loading, report selection unknown.

If only naming works, check availability and try an equally clear unnamed request. If it loads but fails, check access to the necessary evidence before changing the steps. If both conditions succeed, compare cost and try the opposite case. After narrowing a trigger, repeat the positive case too.

## Which part of the procedure earns its cost?

Before prescribing an order, compare observable paths through the same task, including unaided runs. Locate where evidence went missing. Test one change against a cheaper explanation or fix, then try unseen and incomplete inputs. Leave order open when several routes preserve the decision. Include a broad request that could reveal a better question or a missing measurement.

Where later work depends on an intermediate decision, pass on the underlying evidence and verify it before proceeding. Treat missing or unsupported conclusions as unresolved. Split out another call only if independent inspection, retry or stopping is worth the cost and potential loss of context.

## Isolate delegation and effort

Compare solo work with optional delegation on the same task, holding the lead and its settings fixed. Check who actually did what and which evidence reached the lead. If neither run delegated, test an assigned split separately when needed. Include dependent as well as independent work. To compare effort, fix delegation and vary just the lead or one worker, holding the brief fixed. Keep elapsed time, review minutes, tokens and operating cost separate. Include all workers.

Repeat close comparisons. A single miss can motivate a test. Report what the cases showed and what they leave open about frequency, other clients and future work.
