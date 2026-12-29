# What could reverse the comparison?

Choose the checks that bear on the claim. A pair of cases can reveal a regression. Estimating everyday benefit takes a sample of the work Kay expects.

## Choose the unit and workload before scoring

Should each task count equally, or each item? Passing 2 of 2 checks on one task and 2 of 8 on another gives 62.5% average task coverage and 40% pooled coverage. Save the breakdown. When estimating uncertainty by resampling, draw whole independent tasks or projects with replacement, keeping both conditions, variants and repeats together. Recompute the chosen mean or pooled ratio on each draw.

Show counts and rates within each group. Check how tasks were classified. Three facts may require only two searches. Compare versions on the same cases with common weights. For deployment, try plausible future weights. A lead of 6 points on routine tasks and a loss of 14 on unfamiliar ones gives a lead of `6 − 20p` points at unfamiliar share `p`. The choice flips at 30%. Small groups make that threshold uncertain.

## Check what each score leaves open

- **Both requirements matter.** Record both judgments on each case and count joint passes. With only rates `a` and `b` on the same cases, the joint rate lies between `max(0, a+b−1)` and `min(a,b)`. Two 80% scores allow 60–80% joint success. Track justified abstentions separately. Apply any agreed error limit before comparing usefulness.
- **Some outcomes are missing.** A timeout can fail a deadline and leave correctness unknown. With `s` successes and `m` unknowns among `n` planned binary outcomes, use `[s/n, (s+m)/n]`. Bound A minus B from A’s low minus B’s high to A’s high minus B’s low. If zero is possible, review cases that could decide the ranking. These bounds address missing records alone. Sampling uncertainty remains.
- **Metrics disagree.** Say what each measures. Join changes by case, separating rejection from uncertainty. Inspect reversals and some unchanged results, including cases both metrics favour. Hide version names and test an independent consequence on fresh cases, such as exactly which files survived. If that cannot settle it, report the conflict.

## Isolate the change that matters

**Two edits interact.** When one stage changes what another receives, cross old and new versions on the same inputs. Replay saved outputs through both downstream versions. Hold content fixed to test format. Compare one edit’s effect with each version of the other stage. The difference between those effects measures interaction. Compare both edits together with the original for the actual gain, then check fresh cases and cost.

**Two checks cover for each other.** In an isolated copy, plant a fault each could catch. Leave the first check out while testing removal of the second. A harmless result from removing either alone can conceal a failure when both go. Preserve required controls in real work.

**A new setting.** Map tested and missing combinations, such as model and task family. Test the joint change closest to actual use. Two separate successes leave that combination open. Freeze the procedure and grader, hold out whole families and compare on matched cases and budgets. Report paired uncertainty separately from results after retuning. To locate a transfer failure, have each target rank the same candidate pool and run both winners on both targets against a common baseline. Check pool quality before generating more.

**Live feedback.** Compare a fixed plan, a simple fallback rule and model judgment. Give the last two the same feedback, checks, actions and time. Freeze both before testing unseen sources. Count correct results, safe stops and silent errors separately. Show denominators, preparation, compute and interventions. If one bad file triggers review of a batch, count affected batches too.

**Presentation.** Render both layouts from the same records. Verify values, units, rounding, ties, omissions and identical advice. Otherwise limit the claim to the combined change. Balance versions across readers, one version of each case per reader. Record time to a correct decision, mistakes and unfinished attempts.

## Did a shortlist improve or just change?

With exactly `k` distinct choices from the same `n` eligible items, average selection across all items stays at `k/n`. Identify additions and displaced items. Judge both against the same independent criterion. If slots can stay empty, also count slots filled and choices meeting the criterion.

For agreement, divide shared items by distinct items in the union for each pair (Jaccard overlap), then average those fractions. Report pairs of empty lists separately. Compare with repeat runs and random draws matching the pool, quotas and eligibility rules. Separate searches can expose different candidates. Even perfect agreement can miss the same decisive source.
