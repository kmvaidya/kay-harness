---
name: estimate-work-cost
description: Estimate cost per usable result, price retries and upgrades, or check whether a proposed job can stay within a spending limit, including concurrent attempts.
---

Establish the required result, quality checks, unacceptable failures and deadline. Compare what each option actually delivers at that standard. Keep time and money separate unless their exchange rate is agreed. An estimate grants no spending authority.

## Price the result the user needs

- **Interchangeable successes.** Divide all spending on comparable work by accepted completions. Include attempts, checks and failures. Report zero completions explicitly. For assigned jobs include detection, repair and consequences for each failure.
- **A cheaper first attempt.** Add the quick run and its check to the referral rate times the average fallback cost **on referrals**. Measure recovery on real misses. Try equal retry opportunities. Favour careful work first for irreversible errors, unreliable detection or a tight deadline.
- **An upgrade.** Divide extra cost by net additional usable results of equal value. Check gains and losses, including results spoiled by the change. If the first search is already paid for, charge a second search in full against unique additions. A net loss needs a different justification.

Include setup and recurring costs. [Check volume, price jumps and where the choice reverses](references/pricing.md).

## Can the spending limit hold?

Identify what counts, over which tasks and period, how much is already spent or committed and what can still be billed. Does the budget reach a safe stopping point? For an alert, show the exposure from charges in flight and during the response delay. An alert can suffice when overrun is acceptable.

For a binding cap, verify an upper bound for the whole attempt, including tools, storage and retries. Check authorization separately. Verify that checking available funds and reserving that bound happen together across workers. Reserve for each new attempt. Reconcile the actual bill before releasing unused funds. Preserve unresolved charges across timeouts and restarts. Hold affected spending on an unknown bound, an unreliable reservation or a discrepancy.

At $95 committed under a $100 cap, two $4 jobs could reach $103. At most one can reserve $4. Reconsider the second only once at least $4 is available. Check simultaneous starts, a lost reply and a restart with simulated charges. State what the actual controls can guarantee.
