# When should a check change the decision?

Start with what happens after a flag. An alarm worth reading may be a poor reason to rewrite a file. Honour required approvals and rule out unacceptable risks before weighing costs.

## Find what never reached review

Check input limits. Reconcile kept and discarded counts by reason, including blanks. Try near matches. Would excluding answers containing “no” remove every “not”? Look for whole missing groups before trusting coverage. For [fixed quotas](comparing-results.md#did-a-shortlist-improve-or-just-change), inspect replacements.

Could we identify eligible cases before seeing results? Rerunning only tasks where a skill helped still favours it. Recover all trials or qualify the claim and test tasks chosen in advance. To judge a selection rule, independently assess sampled rejects too, especially where a simpler rule differed. Use safe replays when admitting a reject could cause harm.

For shortcuts, specify what must survive. Keeping each group's winner preserves the single best under consistent ranking. It can lose second place. Move a known winner through every position across batch sizes and clients. A single missing guaranteed winner warrants investigation. Weigh losses by consequence. Time the exact method again.

## Set the cost of a miss before comparing alarms

Include close pairs and enough rare cases **after tuning** to estimate each rate. Show counts, uncertainty and always/never baselines. Restore the expected mix. With ten faults per thousand, catching nine and flagging 5% of sound results gives about 59 alerts, only 15% genuine. Check enough sound results to trust that estimate.

Compare final outcomes with unaided work by task type. Include handoffs, silent errors, repairs and checks people skip. Under the same false alarm limit, compare timely catches against the old threshold retuned on separate cases. With no threshold, try randomly dropping alerts in replay.

Before waiting, specify what next observation would clear or trigger action and the latest useful time. If the evidence would arrive too late, act within existing authority now. Weigh needless stops saved against extra misses through completion.

## Decide whether the reviewer, labels or key need repair

Match notes to the completed run and draft. Check the fact, existing answer and original brief. Fix omissions, challenge mistaken notes, surface buried answers and clarify newly revealed requirements. Separate disputed preferences for Kay. Try the easiest literal fix before sending feedback.

Without a reliable key, compare grader–expert and expert–expert agreement on all cases, including splits. Report individual rates before voting, missing responses, exact matches and decisions crossing the cutoff. Compare with shuffled pairings preserving each reader's totals. Seek known answers to expose shared errors.

If experts split repeatedly, clarify the boundary or allow both labels. Merge only where actions coincide. If experts agree against the key, show both answers in random order to someone who understands the decision. Repair a faulty key or teach the governing rule. Confirm on fresh cases.

## Audit passes as well as failures

Recheck by suspected cause regardless of score. Otherwise sample both sides blind and weight by group size. One side suffices for a known one-way error. After repairs, reuse an exact check for its exact claim. For broader claims plant a likely miss and audit passes using different evidence.

With independently measured, stable rates, estimate fault share as `(flagged share − false alarm rate) / (catch rate − false alarm rate)`. Show raw counts and uncertainty too. Recheck calibration on new versions. Near-equal rates, changed faults or impossible estimates undermine the correction.

## Decide who reviews which cases

- **Specialists.** By task type, compare generalist success with `p × right specialist success + (1−p) × wrong specialist success`, using routing accuracy p from evidence available at assignment. If specialists score 90% in their field and 40% outside, routing must beat 80% to improve on an 80% generalist. Keep doubtful cases with the generalist where that wins. Split mixed requests.
- **Optional help.** Compare doubt and observable triggers by the share of unaided errors reaching help for the same review budget. Sample unsent cases. On actual referrals weigh repairs against spoiled answers before giving a second reader final say. If overriding does harm, try flagging disagreements instead.
- **Timing.** For each stage, estimate fault probability × chance of detection × avoidable loss. Subtract review and false alarm costs. Choose the largest positive saving. A late check may catch more and save less work. Budget for repairs.
- **Multiple readers.** Replay veto, confirmation and majority rules on paired decisions. Confirmation alone cannot catch earlier misses. Check shared errors. Independent repeats favour the most likely answer, even a habitual mistake. Change the evidence and reverse the correct answer on equally hard cases before trusting votes.
- **Distinct duties.** Weigh each objection separately. Check who actually looked. Map past failures to owners and give uncovered problems a general reader. Compare with and without checklists, swapping readers. Count listed and unrelated faults caught and valid work flagged. Keep a narrow review's claim narrow.
