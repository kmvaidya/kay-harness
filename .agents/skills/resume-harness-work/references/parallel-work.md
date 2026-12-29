# Which work can start now?

Start with what Kay could inspect if work stopped early. Settle shared decisions that could undo the work. Then follow the dependencies to a usable result.

## Can a question wait?

Map plausible answers to actions. Skip an optional question if every answer leads to the same step or finding out costs more than the largest plausible mistake. Two clearly labelled counts may settle an ambiguity if both are permitted and safe to share. Ask the smallest question that separates the actions when options may be missing, confusion would matter or someone will rely on the choice. **Keep required approvals.** A reply approving local guidance leaves distribution open.

While waiting, do authorized work common to all answers. State when a reply can still help (deadline less remaining dependent work, including checks) and what stays open without it. For a routine detail, start a speculative lookup only within scope if easy to discard. Even a correct guess saves at most the shorter of the wait and the lookup. Weigh that against wasted calls and delays to other work.

Match replies to the exact question and version. Set aside premature or ambiguous answers. Test corrections and reversed arrival order. Clearing a displayed result leaves replies in flight. Reject outdated replies on a version change or, for expensive results, compare every relevant input before reuse. File historical results under their original versions.

## What can run together?

List what each job reads and changes, including decisions, output names and shared services. Order conflicting jobs by which version the reader needs. Two reviewers can read one draft. An edit during review requires a fixed copy and rechecking affected conclusions. Independent atomic additions can coexist where replacing a shared total would lose an update. Compare serial and concurrent runs for interference.

For uneven independent work, let free workers claim the next piece from one monitored queue. Start long pieces early. Balance handling per piece against waiting for the longest last piece. Fixed assignments suit predictable loads or work needing continuity.

For an even split with `n` similar workers, estimate elapsed time as `parallel setup + work / n + n × serial review and briefing per worker`. Compare with working alone and add up everyone's time too. For recurring requests, one full-time reviewer fills up near `1 + independent time / review time` helpers per cycle. Twelve minutes alone then three minutes with the reviewer gives five helpers under regular arrivals. Include switching costs, other duties and bursts. Check review quality before adding more.

## Will anything useful finish?

At likely stopping times, compare finished, tested pieces against the cost of switching tasks. Batch when setup dominates. For one deliverable, save a rough whole first if useful and safe. Keep qualifications with claims through required checks. To test pacing, vary stated deadlines without cutting trials off and compare completion times and quality.

If nobody waits, foreground work may suffice. Otherwise start a background summary while free space still covers growth during a slow run plus reserve. Replace only the unchanged portion it saw. Preserve later arrivals and revisit edits within that portion.

Multiply arrivals per minute by minutes per check. Workers need spare capacity beyond that load to clear a backlog. Starting earlier only postpones sustained overload. Test bursts too. If a whole batch exceeds budget, finish the oldest independent items that fit and isolate repeated failures. Keep indivisible actions intact. Flag repeated deferrals, cancellations and which arrivals went unchecked.

## Does the combined change still work?

Compare each edit with the shared original, including deletions. Keep compatible one-sided and identical changes. Resolve competing edits and unexplained removals explicitly. Rerun both regressions on the combination. Even edits in separate files can break a shared interface.

Count intervening changes during each check. Estimate typical exposure from change rate × duration, then inspect busy periods. Serialize when cheap, test groups together or separate independent tracks. Defer testing until after integration only if a broken combination can be withdrawn before anyone relies on it. Verify the exact version before any irreversible step.

## Which improvement would save time?

Measure from request through [first correct use](../../write-harness-guidance/SKILL.md#when-can-someone-act-on-a-partial-answer) and completion. Find unexplained waits in queues, retries and display. Recalculate the longest dependent chain after each proposed change. Shortening a parallel two-minute check beside a five-minute check saves nothing if both must finish. Time them together. If combining calls, retest accuracy on both branches.

Compare startup waits plus actual output divided by pace on matched tasks, including slow cases. Measure pace using only output after the first delivery over the interval from first to last. Faster generation can lose on longer replies. Check quality before shortening them.

For productivity, count accepted outcomes, joining repeats and repairs. Compare by size assigned from baseline effort without seeing the run, and inspect unfinished large jobs. Keep elapsed time, worker hours and tokens separate. A plain count suits equally valued deliveries.
