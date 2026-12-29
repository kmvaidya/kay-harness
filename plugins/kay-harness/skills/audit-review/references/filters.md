# Who disappears before review?

## Audit selection in both directions

Estimate expected removals. Reconcile actual counts by reason and input limit. Try known inclusions, exclusions and near matches. Would deleting sentences containing “no” erase every “not”? Search the survivors for a group that should still appear.

For a suspected cause, recheck affected items regardless of score. Otherwise sample passes and failures at random, hide first marks and weight the corrected rates by the size of each group. Inspect values as well as verdicts. Checking one side can suffice for a known one-way error. Appeals alone cannot measure overall accuracy.

Compare chosen cases with those passed over, using outcomes elsewhere or a safe independent replay. Check whether selection itself changed the opportunities people received. For suspected bias, count only cases with a choice and account for how many alternatives of each kind were available. Did better options lose? Confirm on fresh cases and check for overcorrection after a change.

A shortcut keeping each group's winner preserves the overall winner under a consistent ranking. It can lose second place. State the promise. Move a known winner through every position across small, large and uneven batches. Investigate even one lost guaranteed winner. Price the other losses and time the exact method again.

## Did a shortlist improve or just change?

With exactly `k` distinct choices from the same `n` eligible items, mean selection across items stays at `k/n`. Check replacements and which choices meet the goal.

For Jaccard overlap, divide shared items by distinct items in the union for each pair, then average those fractions. Report pairs of empty lists separately. For two independent uniform choices of two from four, the expected overlap is `(0 + 4/3 + 1)/6 = 7/18`. Compare observed overlap with repeat runs and random lists matching the pool, quotas and eligibility. Separate searches can expose different pools. Even perfect agreement can miss the decisive item.

## What does an alert mean here?

Start with expected volume `N` and fault share `p`. Estimate the catch rate `c` among faults and the false alarm rate `f` among sound items.

- Expect `Npc` true alerts and `Np(1−c)` misses.
- Expect `N(1−p)f` false alerts. Divide true alerts by **all** alerts for the share confirmed when any are raised.

Include enough ordinary items to estimate false alarms and enough faults to estimate catches. Show counts, uncertainty and always/never baselines. Compare old and new at the agreed false alarm limit. If no threshold exists, try randomly dropping alerts in replay. Check how often catches arrive in time.

With independently calibrated stable rates, estimate fault share from observed flagged share `q` as `(q−f)/(c−f)`. Show raw counts and sensitivity to uncertain rates. Recheck calibration on new versions. Near-equal rates, changed faults or impossible estimates undermine the correction.

If a check also guided repairs, reuse it for its exact claim. For broader claims, plant a likely miss and audit passed work with different evidence.

## Will the next stage cope?

Measure each layer on what it receives. At 1,000 items, falling from 99% handled to 98% doubles referrals from ten to twenty. Include bypass traffic, outages, waiting work and decisions people skip. Check capacity during recovery. Compare limits or gradual restart where needed. Sample apparently settled items for silent errors.

Before waiting for another observation, specify what would clear the alert, what would trigger action and the latest useful time. Count needless stops saved and extra misses through completion. If the evidence would arrive too late, decide now within existing authority.
