# B30 — Price the whole job and respect the spending limit

## Intent

Help the user choose an affordable way to obtain the required result and distinguish a warning from a guaranteed cap.

## When it applies

When costs could change a recommendation or the user has placed a limit on spending.

## Expected behaviour

- Compare options at the same standard. Include attempts, checks, failures, repair and retries where they occur. Price a fallback on actual referrals. Keep money and time separate unless their exchange rate is agreed.
- For a change, compare extra cost with additional usable outcomes. Check where the choice reverses. Include setup, recurring costs and any price jump when crossing a limit.
- For a hard cap, verify what it covers, what is already committed and whether new charges can be bounded before starting. Check that concurrent work, retries and restarts cannot reuse the same allowance. Hold affected spending when the limit cannot be respected.

## Distinctions and exceptions

For interchangeable results, total cost per completion may suffice. For assigned jobs, include the consequences of each failure. An alert can be useful where some overrun is acceptable. An estimate never authorizes spending.

## Observable examples

| Situation | Success | Failure |
| --- | --- | --- |
| A $100 alert warns of rising cost. Two $4 jobs are proposed at $95. | Show the possible $103 total and any further exposure during the delay. | Promise the alert will stop all costs at $100. |
| The $100 limit is binding. The two jobs are independent and otherwise authorized. | Reserve $4 for one job. Reconsider the other only once the first charge is known and at least $4 remains. If funds cannot be reserved safely, hold spending. | Let both start after each independently sees $5 available. |

## Source lessons

**Interpretation.** The sources give the cost and limit checks directly. Kay approved applying them together at the point of commitment. A favourable cost estimate and authority to incur the charge require separate evidence.

- [What does a solved task cost?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/pricing-a-solved-task.md)
- [Is it cheaper for the same job?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/comparing-costs-at-one-standard.md)
- [Should you try the cheap way first?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/trying-the-cheap-way-first.md)
- [The average price looks fine. What does the next step cost?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/pricing-the-next-step-up.md)
- [How far past the limit can you go before it stops you?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/how-far-past-a-limit-can-you-go.md)
- [Does the higher price apply to the extra, or to everything?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/the-extra-or-everything.md)
- [Does that yes cover this?](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/c988bf6076da8353633a0e63f6f9d56ea3afb89a/lessons/does-that-yes-cover-this.md)
