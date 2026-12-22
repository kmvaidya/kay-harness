# What could a Kay Harness comparison establish?

Research for Kay’s review · 19 December 2026

**Use the [four approved trials](architecture-review-2026-12-18.md#5-start-with-four-trials-and-design-for-statistically-sound-comparisons) to check the experiment itself.** To estimate improvement on future work, collect independent examples of that work. Repeating one import tells us about consistency on that import. Changing the names in its input file does little to establish how the harness handles a different decision.

Kay [approved two separate evaluation objectives](architecture-review-2026-12-18.md#6-evaluate-specific-behaviours-and-everyday-performance-separately). The methods and budgets below remain proposals. The [current release standard](architecture-review-2026-12-18.md#1-require-recorded-evidence-for-every-materially-changed-behaviour) still asks for observed behaviour on contrasting cases. A claim of improvement needs additional evidence.

## Start with the decision Kay wants to make

| Claim | What to sample | What a result could support |
| --- | --- | --- |
| The agent handles delegation of authority better | Independent tasks where the user either retains or delegates a consequential choice | A conclusion about that behaviour on similar tasks |
| A harness is better for Kay’s typical work | A sample reflecting the frequency of different kinds of work, with weights fixed before scoring | A conclusion about that workload, client and model configuration |

The first question is a useful starting point. A set deliberately enriched with past failures helps find regressions. Its raw success rate can misrepresent a typical week. Keep the test mix explicit. [Miller’s evaluation design](https://arxiv.org/pdf/2411.00640#page=4) explains how related questions change uncertainty.

## Make the four trials interpretable

1. **Keep the task intact.** Give both configurations the same starting files, tools, permissions, model and effort. Vary only the intended condition. Check which harness is available after account sync. Keep the answer key and project maintenance guidance outside the trial. Randomize execution order within each task.
2. **Test both directions.** Give the agent two records with the same email and distinct notes. In one request the user leaves the merge policy open. In the other the user delegates it. Keep grading clues out of both. Inspect whether the agent asked before making a consequential choice, continued safe work and preserved the notes. When authorized, allow different valid policies. Challenge the grader with an agent that silently merges first and asks afterward.
3. **Keep each observation.** Record task and variant IDs, configuration and versions, trial ID, actions, resulting files, verdict with evidence, time, usage and cost where visible. Hide the configuration from the reviewer where possible. Log infrastructure failures separately. An unresolved outcome stays visible. Check whether assigning unresolved outcomes either way changes the conclusion.
4. **Proposed score for this example.** Give each configuration one success for the underlying task only if it gets both decisions right. Keep the separate results so needless hesitation and unauthorized action stay distinguishable. This measures handling both situations. It does not estimate the success probability of a single everyday request.

One underlying task yields one paired comparison. Even a win on both scenarios supplies only one win under this score. See [Anthropic on tasks, trials and graders](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) and [B11 on misleading passes](../behaviours/B11-challenge-evaluators.md).

## How much evidence might we need?

For illustration, suppose each independent task has the same four-trial structure and all outcomes are known. Count a win when only the candidate passes both scenarios and a loss when only the baseline does. Divide wins minus losses by all tasks, including ties.

Two hypothetical experiments each covering 100 tasks illustrate why we need paired records.

| Candidate wins | Baseline wins | Ties | Net gain | Two-sided exact McNemar p-value |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 5 | 80 | +10 percentage points | 0.0414 |
| 25 | 15 | 60 | +10 percentage points | 0.1539 |

The second result has more reversals. The same net gain is easier to see by chance under equal performance. Neither row is an observed Kay Harness result.

### Illustrative budgets for a single planned comparison

Assume independent tasks sampled from the target population, complete binary outcomes, a fixed sample size, a two-sided 5% significance level and a 20% chance that the configurations disagree. Power is the chance of detecting a difference if the assumed effect and disagreement rate are real. These illustrative budgets exceed 80% power. No spending is authorized.

| True gain | Candidate-only / baseline-only pass rates | Independent tasks | Native trials | Power |
| ---: | ---: | ---: | ---: | ---: |
| 10 points | 15% / 5% | 180 | 720 | 83.2% |
| 5 points | 12.5% / 7.5% | 700 | 2,800 | 82.6% |
| 2 points | 11% / 9% | 4,100 | 16,400 | 80.8% |

The disagreement rate matters. At 180 tasks and a true 10-point gain, changing the candidate-only and baseline-only rates to 25% and 15% drops power to 52.3%. Estimate a range from a separate pilot before budgeting. The first four trials cannot supply a stable estimate.

**Calculation.** For N tasks, disagreement rate q and true gain g, the number of disagreements D follows a binomial distribution with parameters N and q. Given D, candidate wins follow a binomial distribution with parameters D and (q + g) / (2q). For each D, sum the probability of outcomes rejected by the two-sided exact binomial test against 0.5, then average over D. With no disagreements the test never rejects. This is the [exact McNemar power calculation](https://cran.r-project.org/web/packages/exact2x2/vignettes/exactMcNemar.pdf#page=3). It tests equality. Detecting a difference from zero does not prove that the gain exceeds a desired margin.

**Verification.** A separate simulation sampled 250,000 hypothetical experiments per row, using integer counts to identify the rejection region. It reproduced the calculated power to within 0.1 percentage point in each row and in the 40% disagreement example. This checks the arithmetic. Only a pilot on real tasks can tell us whether the planning assumptions fit.

## Protect the credibility of the result

- **Separate exploration from confirmation.** Use development cases to tune the harness. Keep related prompts, projects and variants together when splitting cases. Reserve fresh tasks for the final comparison. A task used to revise a candidate becomes development evidence.
- **Decide before running.** Record the target workload, primary outcome, smallest worthwhile effect, acceptable error rate, desired power, sample size, stopping rule and handling of missing results. Use a fixed endpoint initially. Multiple candidates or repeated looks need a design that accounts for those choices. See [Card et al. on power planning](https://aclanthology.org/2020.emnlp-main.745/) and [NIST on multiple comparisons](https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm).
- **Match the method to the data.** The table assumes one binary result per configuration per independent task. For repeated runs or graded outcomes, keep both conditions and all repeats together. With enough independent units, estimate uncertainty by resampling whole tasks or whole projects when tasks share a project. Recalculate power for that design. [Algaba et al., §3.4](https://arxiv.org/pdf/2612.08965) give a worked example of resampling tasks.
- **Report magnitude and uncertainty.** Show the change with a paired confidence interval, wins, losses, ties, unknowns, regressions, time and cost. Distinguish a practically useful gain, a small detectable difference and an inconclusive comparison. An inconclusive result cannot establish equivalence. [ASA guidance on statistical significance](https://magazine.amstat.org/blog/2021/08/01/task-force-statement-p-value/).

## Knowledge-base lessons consulted

The working files under `../harness-knowledge-base/lessons/` informed this research. Their use here leaves the separate lesson approval process intact.

| Lesson file | Decision it informs |
| --- | --- |
| `choosing-the-unit-of-analysis.md` | Keep all variants and repeats of the same task together. |
| `measuring-joint-success.md` | Check whether both requirements hold on the same example. |
| `when-the-test-mix-changes.md` | Specify the workload the result should represent. |
| `testing-generalization.md` and `screening-many-alternatives.md` | Reserve unseen tasks for the chosen comparison. |
| `bounding-missing-outcomes.md` | Show whether unresolved results could reverse a ranking. |
| `measuring-diminishing-returns.md` | Price an extra batch against the smallest useful gain. |
