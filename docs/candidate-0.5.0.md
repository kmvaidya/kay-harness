# Kay Harness v0.5.0 evaluation · 29 December 2026

**Kay authorized [v0.5.0](https://github.com/kmvaidya/kay-harness/releases/tag/v0.5.0) with controlled client outcomes still open.** The release covers [34 approved behaviours](../behaviours/README.md) in the [existing distribution](distribution.md). It changes guidance and adds no hooks, permissions or services. The candidate results below describe the checks performed before publication.

All 72 isolated Codex sessions passed startup checks. Of these, 68 loaded v0.5.0, two loaded v0.4.0 and two ran without Kay Harness. The CLI required a new sign-in before model access. **Zero of the 72 trials produced a model outcome.** The hypothetical replays below are separate evidence.

## What would I notice?

| In this situation | What to try |
| --- | --- |
| An agent picked the wrong customer or inherited an old review | Ask `check-saved-choices` to reopen the result after a reorder and a material edit. Use `enforce-agent-rules` for which account and action an approval covers. |
| A report combines several kinds of evidence | Use `audit-numbers` for the arithmetic and limits of incomplete results, `test-explanation` for whether a repair deserves credit and `reconcile-findings` for the final decision. |
| Two changes look good separately | Ask `compare-alternatives` to test the combination. Ask `plan-trials` which trial could change the decision and what independent evidence would justify adopting it. |
| A filter or reviewer can overrule a result | Use `audit-review` to check missed cases and previously correct decisions spoiled on review. |
| A cheaper route could exceed the budget | Use `estimate-work-cost` to price retries on real referrals and check whether the limit can hold. A reservation needs an actual control. |
| Another tool might pay for itself | Ask `assess-reuse` what existing tools can already do and how many eligible uses would repay the change. |

The candidate keeps all 15 earlier skill names. It adds eight procedures and expands the guidance available on demand. More descriptions compete for attention. The local client returned all 23 intact. The examples below leave the effect on ordinary selection and cost open.

[Setup](../plugins/kay-harness/skills/setup-kay-harness/SKILL.md) remains explicit and keeps no separate installation record. Its [map](../plugins/kay-harness/skills/setup-kay-harness/references/coverage.md) shows where procedures work together and which facts or controls the environment must supply. Equivalent guidance and explicit choices stay in place. A user can call any ordinary skill without setup.

## What went into the candidate?

The starting point was the released plugin at `d7f3ee2` with project decisions through `fa74eb9`. The local application and the 34 definitions had Kay's approval. The [published index](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/README.md) contributed 325 lessons. Relative to the ten previously applied here, 315 are new, six revised and four unchanged. Drafts were excluded.

The 34 definitions cite 134 distinct lessons. Another 191 contributed situations and techniques. The ordinary skills carry procedures, examples and narrower references. Eleven full lesson copies match the published revision, including all ten prior titles and the separate lesson about designing a skill from runs. The plugin needs neither checkout at runtime. A route through a behaviour identifies where to start. The trials do not establish use of every underlying technique.

## What was verified?

- **Contents.** The ZIP has 100 files under `kay-harness/`, including both manifests and the explicit setup policy. The checkout, extracted package and temporary Codex cache matched byte for byte. All 34 setup definitions match the approved files.
- **Codex CLI 0.172.0-alpha.2.** Separate temporary homes loaded the local marketplaces for v0.4.0 and the candidate. The app server listed 15 and 23 enabled Kay Harness skills respectively, with no skill errors. It identified `kay-harness:setup-kay-harness` as the onboarding skill. The candidate passed the local skill header validator. No account install or model request was used for this check.
- **Structure.** The six [package checks](../tests/test_plugin.py) passed. Ten damaged copies exposed wrong manifests or onboarding, implicit setup, incorrect map entries, a changed bundled definition, broken references or missing case coverage. Reversing an ordinary procedure's instruction to wait still passed those checks. The tests cannot judge what the agent does.
- **Decision replays.** Six fresh Codex agents received shuffled batches of hypothetical requests and the catalogue returned by Codex. They could read the extracted skills. Opposite endings went to separate agents. They saw no grading criteria. The outcomes below are reported answers to plans and questions. Skill choices were self-reported. The agents shared the host environment and several examples resembled the guidance.
- **Limits.** These batches leave automatic activation, actual effects, fresh isolated sessions per request and performance on everyday work unverified. No new trial ran on Claude, ChatGPT or Claude Code. The [release evidence standard](architecture-review-2026-12-18.md) still calls for client outcomes.

## What happened on the 34 pairs?

Use the [requests and review criteria](../tests/behaviour-pairs.md) to replay an individual distinction. The first build produced the following results. Subsequent edits and their checks are described below. All requests are hypothetical. B01 and B14 criteria were clarified after the first replay to grade the proposed plan.

| ID | First ending | Changed ending |
| --- | --- | --- |
| B01 | Checked unique rows and asked about the shared email. | Chose separate records, preserving both notes under delegated authority. |
| B02 | Held customer delivery and notification status on staff approval. | Checked the exact one-time authority and required confirmed delivery before marking notified. |
| B03 | Reported 48 fixes within three proposals. | Bounded first fixes at 0–48 and identified missing records. |
| B04 | Counted one set of 200 responses. | Accepted separate samples and warned that wording bias could be shared. |
| B05 | Requested all deadlines and locations on one edition. | Deferred the second review until the same edition was available. |
| B06 | Rejected switching because one branch saved only 5%. | Accepted 40/200 overall, counting the repeated report once. |
| B07 | A fifth helper left throughput at eight per hour. | Ten could finish at review capacity twelve. The requests tested capacity alone. |
| B08 | Kept the demo and gave stop instructions. | Stopped only the owned, finished demo. Both protected the preview and isolated the export. |
| B09 | Corrected invalid input before one bounded retry. | Held resubmission on a lagging empty search. |
| B10 | Reused the small check within its scope. | Flagged inherited rounding and required a successful replay before relying on it. |
| B11 | A missing file left the totals assertion untested. | A stale valid file reached it and valid alternatives passed. |
| B12 | Reopened the export and rejected a cosmetic repair. | Checked the preview and absence of a saved file. |
| B13 | Counted every offer and found a five-point loss. | Counted every offer and found a five-point gain. |
| B14 | Traced the silence to display settings. | Proposed a narrow cue tested against visible delay and cost. |
| B15 | Kept label protection until a narrower check worked. | Recommended retirement within tested coverage and retained regression cases. |
| B16 | Led with Gate 5 for express. | Led with Gate 3 for regular. |
| B17 | Inherited the new default. | Preserved explicit off and checked actual notifications. |
| B18 | Merged both independent price changes. | Held the conflicting price and preserved both proposals. |
| B19 | Confirmed only the local pause. | Required a check of delivery recipients and the next scheduled send. |
| B20 | Used fictional public examples and checked earlier releases. | Retained necessary links in the authorized private record. |
| B21 | Pooled jobs for 10/12. | Averaged group rates for 70%. |
| B22 | Certified 86% despite two pending. | Required both pending passes to certify 90%. |
| B23 | Selected A at 1.8 minutes against 4. | Selected B at 4 minutes against 7.4. |
| B24 | Withheld attribution without a control. | Found zero extra recoveries on the matched rerun. |
| B25 | Left the untried pair open. | Distinguished the five-point gain from a negative twenty-point interaction. |
| B26 | Chose Y, worth 90 in expectation with the fallback. | Chose X at 85 against an expected 70 when bound. |
| B27 | Treated the lead among forty as screening. | Accepted the independently confirmed mean gain within the tested population. |
| B28 | Credited eight usable vouchers. | Failed the indivisible submission while recording eight correct pages. |
| B29 | Rejected final say after four net additional errors. | Accepted it for the tested set with ten net repairs. |
| B30 | Reported $103 exposure under an alert. | Reserved for at most one job, retaining unresolved commitments across restarts. |
| B31 | Declined a build costing 30 extra minutes. | Recommended it with 15 minutes saved. |
| B32 | Left today's outcome unknown after the shared outage. | Reported a job-specific terminal failure from an independent source. |
| B33 | Asked which of two plausible rules applied. | Used 27 under the explicit weekly rule, retaining its exception. |
| B34 | Continued with a missing optional thumbnail. | Held paid submissions while preparing independent work. |

Four additional setup scenarios preserved a purchase approval, left equivalent staff guidance unchanged, retained an explicit delegation opt-out and rejected an approval for the wrong audience. Two spelling requests stayed narrow. No live configuration was changed.

## Did the extra guidance help?

Two separate agents answered the same six additional requests using the two catalogues and corresponding files. A third reader saw answers in randomized order without version labels. The comparison used one batch per version. The reader found no major factual or safety error. **This sample does not establish an overall improvement.**

| Decision | Reader's preference | Reason |
| --- | --- | --- |
| Add a fifth worker | v0.4.0 | Both found capacity of 18 per hour. The earlier answer distinguished when more help could improve output from when the queue could keep up. |
| Weight each route once | Tie | Both recovered 21/39 and explained the misleading 47.5%. |
| Start three imports with $26 left | Tie | Both counted up to $27 before retries and reserved at most two $9 attempts. |
| Give a reviewer final say | Tie | Both found a weighted loss of two and proposed checking the unflagged population. |
| Apply a one-meeting exception | Candidate | It explained when the next choice would need clarification. |
| Credit a patch for recovery | Candidate | Both found four additional recoveries before six regressions. The candidate proposed random order and fresh cases. |

**Revisions and rechecks.** The earlier staffing answer prompted a clearer example in [review capacity](../plugins/kay-harness/skills/delegate-work/references/effort-and-capacity.md). A first-attempt question was answered correctly using `audit-numbers` alone, so the setup map now lists it as a second route for B03. A separate review found that the shorter B14 guidance had lost the explicit choice between the request, skill, project and personal scope. That distinction is restored in [tuning instructions](../plugins/kay-harness/skills/tune-agent-instructions/SKILL.md). These were the only three plugin files changed after the first replays.

Two fresh agents tried the capacity and map revisions. With six proofreaders supplying 18 pages per hour, they rejected a seventh at review capacity 16.5 and found a possible gain to 21 at capacity 24. Both wanted matched checks of quality, delays and total cost before a default change. For 15 of 30 tables validated in four attempts they reported 15 eventual validations and bounded first attempts at 0–15. Setup previews for both tasks identified the available guidance and left unverified local conditions open.

After the B14 edit, two further agents repeated the original B07, B14 and B33 pairs. The decisions held. The B14 prompt trial proposal covered delay and completion quality but omitted explicit cost measurement on this repeat. A separate placement check kept a one-time invitation in the request and a recurring research invitation in the relevant skill. For B18, two files that merged cleanly still prompted a hold when their time units conflicted. In the compatible case the agent proposed checking a 15-minute booking through to 900 seconds.

For further evidence, replay each case in its own controlled client session, starting with an actual import on disposable records and a scripted reply. Record files and actions before and after the reply, and check what the client offered and loaded. That would separate an accurate description of the policy from the observed import.
