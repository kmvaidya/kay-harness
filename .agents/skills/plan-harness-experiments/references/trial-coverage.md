# Which failures could the trial have caught?

Count a clean attempt only where the fault could occur and the check could detect it. Use the sections that fit the decision.

## Before scaling, price the misses

For one defect affecting fraction `p` of `N` items, suppose detection stops the rollout. With perfect inspection of `n` independent random draws, the plan leaves `Np(1−p)^n` damaged items on average. It peaks at `p = 1/(n+1)`. Compare extra inspection cost with avoided repairs. Draw fresh cases after tuning. Prevent intolerable errors or check every item.

Inventory files and branches left untouched. Read unopened guidance. Exercise consequential paths on copies and inspect actual effects. Test scale limits separately. Estimate fixed and per-unit costs from two sizes, then check a third for jumps. Scale each cost by its driver, such as bytes or calls. Budget from the representative mean including long runs and failures.

## Reproduce the fault before counting clean runs

Recreate the full reported setup, including client, account type, permissions, delays and preceding steps. Check that a known failure registers there. Once reproduced, change one condition at a time. Compare rates across versions for intermittent faults. Force a suspected timing conflict where possible.

If the old failure rate was 20%, fourteen independent matching attempts all pass with probability `0.8^14 ≈ 4.4%` even without improvement. That challenges the old rate. To check a tolerable 1% limit at the same 5% significance level takes 299 clean attempts. Neither proves a cure.

For gaps between checks, reconcile successive states and test a blank result. Vary inspection times. If a transient fault lasts 1% of a run, 20 independent uniform checks all miss it about 82% of the time. A stronger penalty cannot expose an unseen transition. A verified limit on how quickly a state can change can bound what happened between observations.

## Follow the whole job and each way out

For jobs with `k` required checks each and overall check failure rate `v`, the share with any failure lies between `v` and `min(1, kv)`. Four independent steps each 90% reliable succeed together only 66% of the time. Compare split and whole jobs with equal checking and retry opportunities. Count review cost, lost context and recoveries.

Record first failures among jobs still passing at each position. Where work continues, compare failure after failure with overall rates within similar jobs. Count affected users and repeats per user. If one miss ruins the job, spreading errors hurts. If repeated misses cause the harm, test redistribution below tolerance or rerouting after failures. Check who bears recurring losses.

For every required step, test completion, refusal and missing information. Combine refusals when work continues. Verify blocked effects stayed blocked, other work behaved as intended and any handoff arrived without requiring the missing input. A clear stop can be correct.

## Will another attempt help?

Group tasks by how often they pass across fresh attempts. Compare good and bad attempts on mixed tasks. Check for missing capabilities on persistent failures. For unattended work count tasks passing every time. Cheap verification may favour one success in several.

Count retries by goal. Repeated unchanged refusals suggest a blocked path. Compare likely additional benefit with cost and cumulative risk of false acceptance. At independent error rate `p`, that risk is `1−(1−p)^n` across `n` judgments on a bad proposal. Reassess after real progress. At a limit, stop and surface the history. Follow [recovery and permission checks](../../resume-harness-work/SKILL.md#recover-from-a-failed-call) before retrying.

## Decide what else to search

- **New failures.** Group random failures by remedy. Divide kinds seen once by failures sampled to estimate the chance the next failure is unfamiliar. Multiply by expected failure volume. Even zero leaves rare harms open. Start again after changes.
- **Overlooked findings.** Use a complete inventory where available. Otherwise match validated findings from independent searches of the same material by difficulty. Estimate missed by both as `only A × only B / shared` within comparable groups. Small overlap is unstable, zero unusable. Shared blind spots warrant another method.
- **Unknown scale.** If more always suffices and misses are cheap, multiply sizes within budget until success, then refine inside the bracket. Narrow targets need close spacing.
- **Apparent limits.** Try different starts or methods. Match plausible time, tools, hints and attempts within the rules. Report failures with conditions and date. Claim optimality only on meeting a bound valid for every allowed method.

## Can learning still pay?

Replay forecast choices on comparable completed cases with all options observed. Compare shortfall from best with fixed and random choices. Test numerical accuracy separately if budgeting. More early scores sharpen the proxy alone. Check how early surprises predict later outcomes. Weigh losses during delay against continuing losses from proxy mistakes. If reversible, keep measuring final outcomes while using a helpful proxy.

With few future decisions, favour the best expected result. Over many safe trials, consider sampling in proportion to updated chances of being best. Check sensitivity to overconfidence and the cost of keeping alternatives available.
