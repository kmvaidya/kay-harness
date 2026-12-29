# Which fault would this repair remove?

Turn the complaint into a repeatable check. Predict who should improve, when and by how much. Keep separate what raised the alarm, what caused the failure and what a repair would save.

## Did this change introduce the failure?

Before editing, check the affected path if the risk of serious harm or expected time saved justifies it. Estimate time saved as the chance of an inherited fault × extra time to diagnose it later. Recheck failures. If failure masks new damage, restore a working comparison before dependent work. Track named failures during independent work. Pair failures with retests and check for weakened tests.

- Run the same case before and after. A new failure implicates the change. Check intended behaviour. Two passes miss the complaint. If both fail, compare where each stopped and check shared dependencies and the test itself. An old fault can still violate an explicit promise to fix it.
- For a new feature, try an ordinary case that needs it. It should fail on the old version because the feature is missing and pass now. If both inputs still fail, find the last working step before blaming the special input.
- For equivalent processing, compare outgoing requests, replay one model reply through both versions and compare outputs, allowing effects only once. Script rare replies too. For a changed prompt or generator, sample each repeatedly instead.

## Could we diagnose it without seeing the data?

Before recording anything, check which possible values the evidence would reveal. Even length gives away yes versus no. If permitted and safe, compare step, first differing position and both lengths. Otherwise use only a safe match flag or seek authorized local inspection. Reproduce several plausible causes on invented inputs. One pattern can hide several faults and one fault can leave several patterns. Seek a safe distinguishing observation and recheck rates on continuing, comparable inputs after repair.

## What would have happened anyway?

- Rerun the original on selected failures. Include past passes to catch losses and account for missing follow-ups. One recovery carries more weight if success was otherwise impossible. A lucky pass leaves serious harm unresolved.
- Check prior trends, one-time steps and seasonality. Prefer comparable concurrent controls, assigning rollout at random where feasible. For a cumulative ratio, double the run length at unchanged behaviour. If it moves, compare with a perfect run of that length or measure waste directly, such as old text stored again per turn.
- Map each suspect to dates, versions, exposed groups and actual repair arrival. Check unexposed groups and repeat unusual subgroup findings. More failures can reflect more arrivals, closer inspection or chance. Compare rates among similar arrivals under similar load. Predict residual failures after rollback if it only reduces exposure.

## Is this a useful warning or a reason to change?

Define the suspected habit first. Check successes and failures alike, blind to outcome where possible. Record the first verified success briefly and tally repeats unless instructions and counts already exist. Assess losses against the gain available to lose.

Join cause and outcome by case. Inspect close pairs, other changes and dependence on one row. Repeat exceptions. A shared condition may be essential, interact with another or raise risk against an unexposed group. Check false alarms at local prevalence.

Sorted tasks and variance explained help predict within the observed range. Check how widely each factor varied. Test feasible changes on the same tasks repeatedly. Shortening wording and removing advice need separate trials. Include cheap repairs even with little warning value. Try each alone, then omit it from the full set to see what other parts cannot replace.

## How much could the repair buy?

- Separate task type from error type. Use counts for workload, failures per opportunity for routing and excess above a comparable baseline for special difficulty. Compare harm separately. Apply each criticism to every viable option, add a rival’s concern and count only costs added to Kay’s setup.
- Bound direct impact by exposed share × possible movement. For savings use old spending share × discount. Removing text after storage can save only future charges. Check spillovers, work volume and quality. Reconcile independently supported amounts with the gap, allowing overlaps and interactions. Investigate material differences beyond rounding or ordinary variation.
- List all faults per case. If either alone blocks success, a single repair saves only cases without another blocker. If both are needed, either repair may suffice. Check net extra passes per rescue against individual transitions. Below one, seek remaining faults and new losses. Above one beyond noise, check counts and other gains. Fixed capacity can hide rescues.

## Did we fix the whole class?

Track which cases fail across repeats. Persistent misses suggest a missing rule. Scattered ones suggest variability. Keep the original as a regression test. Sample sibling exceptions independently, or enumerate a short list. A lone typo or dominant exception may justify a narrow patch. For systematic omissions, test access to the full rule on fresh relatives.
