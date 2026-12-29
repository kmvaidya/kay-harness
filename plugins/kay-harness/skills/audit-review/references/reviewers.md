# When should a reviewer change the decision?

## Distinguish noticing from acting

Set the acceptance rule first. Record findings before verdicts. Against independently confirmed defects, count the share noticed and the share of those acted on. Improve detection for missed faults. Inspect justified exceptions before tightening the rule for recorded faults that passed.

A high approval rate can reflect excellent submissions or little scrutiny. Check refusals. In a safe replay include realistic wrong requests and legitimate ones, including after trust has developed. Count harms allowed and valid work refused. A reviewer obeying a read-only request establishes compliance on that case. To verify enforcement, check whether the tool itself blocks an unauthorized write in isolation.

## Who should see the case?

| Question | Test |
| --- | --- |
| Ask on doubt or use an observable trigger? | At equal review cost compare the share of unaided errors reaching help. Sample unsent cases. Count final repairs and spoiled answers too. |
| Use a specialist? | By task type, estimate routing accuracy `p` from features available at assignment. Compare `p × right specialist success + (1−p) × wrong specialist success` with the generalist. At 90% in field and 40% outside, routing must exceed 80% to beat an 80% generalist before costs. Keep doubtful cases with the generalist where that wins. Split mixed requests. |
| When to add an optional check? | At each stage estimate fault probability × detection chance × avoidable loss. Subtract checking and false alarm costs. Prefer the largest positive saving. A later check can catch more and save less. Budget for repairs. Check before irreversible effects where required. |
| Should the second reader overrule? | On actual referrals measure first-reader accuracy `a`, share of mistakes repaired `r` and share of correct answers spoiled `s`. With equal stakes, the net gain before costs is `r(1−a) − sa`. Reweight unequal harms. Recheck if either reader or the referred mix changes. |

For example, a second reader repairing half the mistakes and spoiling one quarter of correct answers helps below two-thirds first-reader accuracy at equal stakes before costs. On 100 referrals with 40 initially right, that adds 30 and loses 10. With 80 right, it adds 10 and loses 20.

## What if reviewers disagree?

- **No reliable key.** Compare marker–expert with expert–expert agreement on all cases, including splits. Report individual rates before voting, exact matches, disagreements across the decision cutoff, split cases and missing responses. Compare with shuffled pairings preserving each reader's totals. Check known answers to expose shared mistakes.
- **One shared question.** Replay veto, confirmation and majority rules on the same decisions. Count valid cases blocked and faulty cases passed. Confirmation limited to flags cannot recover first-stage misses. Independent repeats of a binary choice strengthen the more likely answer, including a habitual error. Change the evidence and reverse the correct answer on equally hard cases.
- **Distinct responsibilities.** Check who looked. Map past faults to reviewers and assign uncovered questions to a general reader. Test with and without checklists, swapping readers. Plant an off-list mistake in a copy. Count listed faults, unrelated faults and valid work flagged. Keep a narrow review's claim narrow.
