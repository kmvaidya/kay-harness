---
name: research-harness-options
description: Use when interpreting a source, auditing a benchmark, tracing missing evidence, surveying literature, distinguishing causes or prioritizing fixes. Stay within any source limits Kay sets.
---

# Find the evidence that could change the answer

State the question and what would distinguish the strongest alternatives. If a connection between sources first raised the question, keep that lead. For a bounded lookup, stop once the requested fact is supported. For a recommendation, test the competing explanation that would change it.

- [Check the numbers](references/checking-numbers.md) when counts, totals, denominators or reporting periods could change the claim.
- [Test an explanation](references/testing-explanations.md) before relying on a model, guarantee, fitted curve or transferred rule.
- [Diagnose a cause](references/diagnosing-causes.md) when an update coincides with a failure or you need to estimate the effect of a fix.
- [Trace the sources and summaries](references/sources-and-summaries.md) when deciding whether to search again, read further, condense a passage or verify what survived a handoff.

## How far does this source take us?

Before each pass, name what remains unanswered. Stop when the evidence settles it or when you know which missing record to seek.

1. **Decide relevance.** Scan the title, abstract, introduction, headings, conclusions, clues to the methods and references. What kind of work is it? What does it build on? Are the assumptions plausible? What does it contribute? Is the claim clear? This may settle whether to include a paper on a shortlist.
2. **Check support.** Trace the claim to the argument, methods, figures or original records. Inspect axes, units, uncertainty, denominators, comparison groups and exclusions as applicable. Note unfamiliar methods and promising citations. Follow the needed background and try explaining the result in your own words, with the conditions intact.
3. **Reconstruct a disputed result.** Start from the assumptions and derive the steps independently. Compare with the source, exposing unstated choices and the strongest and weakest steps. See if two different histories fit the same observation. For instance, six successful tasks out of ten with retries could mean six first attempts worked or none did. A first-attempt estimate needs per-attempt evidence.

## Can the tables support the headline?

Match the number to its run. Identify who did the task, the comparator, exact instruction, model, split, extra training or retries, and how success was judged. Beating a model given human instructions says little about beating a human. Flag conflicting rows or captions. Equal scores alone cannot identify a shared run.

Recount distinct tasks, ties and exclusions. Test plausible readings separately. One row below a target defeats “every task”. If all rows fall below it, no weighted mean of them can reach it. If they straddle it, compare an equal vote per task with weighting by actual trial counts. Check whether integer counts could even round to the reported rates. Label estimates and ask for the missing counts or pooling rule when they could change the conclusion. Cite the narrowest claim the evidence supports.

## What would distinguish two explanations?

Construct two causes that fit the observations. A correct reply could come from a skill or the client's default. Look for a load event or a permitted request on which their predictions differ. With variable replies, repeats can reveal different rates. If both predict the same distribution on every available request, more repeats cannot decide. Identify the missing measurement or independently justified constraint. Even a unique answer may be sensitive to small measurement errors.

## When a survey is needed, follow the evidence in both directions

- Define what qualifies and which outcomes matter. For a literature survey, start with an academic search for a few recent, well-cited papers on the question, typically three to five. Use the first pass and related work to refine search terms. Read a relevant recent survey if one exists. Stop if it covers the decision. Otherwise pursue the missing part.
- Compare bibliographies and trace recurring references to the underlying experiments. Follow recurring authors to their current venues and scan recent proceedings for newer work. With project evidence, follow reports back to the runs they cite and forward to later replications or corrections.
- Record **how you found** each candidate separately from **why it matters**. Check relevance first, then methods and evidence for the retained set. Bring in missed pivotal sources and repeat as needed. Group reports sharing a run or dataset. Keep both citations, identify any partial overlap and preserve contrary results. Leave independence open where the records cannot settle it.
- Draft the answer while there are still gaps. Compare like measures. Detecting every faulty change can still miss individual failures on those changes. Pick the next source for the uncertainty it could resolve, even if another is cited more often.

### If a decisive source went missing

Follow the same version from search result to returned passage or table, citation and treatment in the conclusion. Check each separately. Record missing observations as unknown. A cited report may never have returned the relevant rows. An uncited result may still have changed the answer.

If the fact reached a contributor, [compare the separate notes with the merged text](references/sources-and-summaries.md#does-the-source-support-each-claim). Was the fact overwritten, blurred or still present in other words? Count what each proposed repair would recover.

To isolate selection, give both agents the same documents, passages and order with further search off. Then vary just the availability of the deciding table. Check the conclusion as well as the citations on fresh questions. If supplying the table helps, locate where it was lost in retrieval or extraction. If it arrived and the answer contradicts it, investigate interpretation.

## Which fix merits investigation first?

Check first for urgent obligations, common causes or unacceptable consequences that settle the priority. For comparable review costs, estimate exposed cases × consequence per case × failure rate under the same conditions. Calculate separately for comparable groups and add their scores. A test frequency only describes that scenario.

Find where the order flips. Against a score of 12, a one-point issue affecting 60 installations must fail more than 20% of the time to take priority. If only ten are exposed, even certain failure cannot do it. Check exposure before spending time refining a rate that cannot change the choice.

## Make the choice possible to challenge

Show which finding changed the recommendation, where to check it, the strongest alternative and why it lost on the same criteria. State what remains unknown and what would reverse the call. Check that a reader with only the briefing could reconstruct that choice. Surface any better question the evidence revealed, keeping implementation within Kay's scope.
