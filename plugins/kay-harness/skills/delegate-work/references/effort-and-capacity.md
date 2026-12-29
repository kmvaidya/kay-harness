# Would another helper improve the result?

Decide what evidence would distinguish competing explanations. A quick survey, tracing one cause across systems and separating interacting causes can warrant different effort. For a single investigation, use judgment. Ask for brevity directly if length is the issue. See the [model-specific examples](working-with-a-coding-agent.md#match-reasoning-effort-to-the-investigation).

## Estimate one job from the user's wait and everyone's work

For an even split among `n` similar workers, suppose they learn the task in parallel and you brief and review each in turn. You do none of the divided work.

- Estimate elapsed time as `parallel setup + work / n + n × your time per worker`.
- Estimate combined work as `work + n × (setup per worker + your time per worker)`. Compare both with working alone.

For 240 minutes of reading, 15 minutes of setup each and 5 minutes of your time per reader, four helpers take 95 minutes elapsed and 320 total. Seven take about 84 and 380. Is saving 11 minutes worth another hour of work? Adjust for shared briefings, scarce expertise and time you can spend on other tasks.

If one worker can prepare something reusable, weigh waiting against doing the same work several times. Verify the shared part and pass it on as soon as ready. Limit how long others wait. Where independent judgments matter, collect them before sharing opinions.

For uneven independent work, put long pieces near the front of a shared queue. Let free workers take the next piece. Monitor what's still waiting. Smaller pieces shorten the final wait but add handling. Keep fixed assignments when loads are predictable or continuity matters.

## Check recurring work against reviewer capacity

A helper working alone for 12 minutes and then getting 3 minutes of review needs a fifth of one reviewer's time. Five regularly staggered helpers need the reviewer's full attention. Allow for other duties, switching, bursts and uneven timing. Check waiting times and sample reviewed decisions to see whether faster reviews missed evidence.

For a steady queue, find the slowest stage. If four helpers deliver 20 items per hour and a fifth would bring that to 25, a reviewer handling 18 already has a growing backlog. More help can increase completed reviews only once review capacity exceeds 20. Keeping up with all five at full speed takes at least 25, with spare capacity for interruptions. Before recommending the change, compare actual accepted output, delay, review quality and total cost on matched shifts.

Multiply new requests per minute by minutes of work per request to estimate how many workers just keep up. Clearing a backlog takes spare capacity. If a full batch exceeds budget, finish the oldest independent items that fit. Isolate recurring failures, keep indivisible changes together and flag repeated deferrals. Record which arrivals went unchecked or were cancelled at shutdown.

## Compare defaults on representative work

- Match inputs, tools, permissions and lead settings. Compare solo with optional delegation, including cases where nobody asks for help. Check which mistakes went unassisted. Two solo runs leave the handoff untested. Try an assigned split separately if needed. Include a small correction.
- To test effort, keep delegation fixed. Change only the lead's effort or one worker's, keeping the brief fixed. Verify the model and effort each actually received or mark them unknown. After changing models, try a distinctive prior effort to detect inheritance or reset. Recheck the pair for each way of setting it.
- Check completion, decision quality and what evidence reached the lead. Record elapsed time, everyone's combined work, tokens and total cost separately. Repeat close comparisons before choosing a default. Recheck after a model or client change.

## Which step sets the wait?

Measure from the request to useful output and completion. Check unexplained gaps for queues, retries and display time. Recalculate the longest chain of dependencies after each proposed change. Halving a two-minute check alongside a five-minute check saves nothing if both are required and run independently. Time them together to detect contention.

Compare startup waits plus actual output divided by pace on matched jobs, including slow cases. Measure pace using just the output after first delivery over the interval from first to last. A faster writer may produce more and finish later. Recheck accuracy before shortening answers or combining steps.
