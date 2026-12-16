# Conducting a literature survey

Suppose your test suite takes an hour. You want to know whether you can run fewer tests after each code change without missing failures. Searching for “faster tests” brings up everything from buying more machines to splitting a test run across them. Which papers will help you decide what you can safely skip?

Start with a question precise enough to rule papers in or out. Then use the papers themselves to learn the field’s vocabulary, find earlier work and discover who is publishing new results.

## Find a few papers that can guide the search

Use an academic search engine to find three to five recent, highly cited papers on your question. Give each a quick first pass through the abstract, introduction, headings, conclusions and references. Then read the related work sections. If they point to a recent survey that covers your question, read it. That may be enough. ([Keshav, §§2.1 and 3](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf))

In this example, you might pick up the phrase *regression test selection*. Try it in your next search. Check whether a survey reports both how much testing time was saved and which failures the smaller suite missed. If it covers only speed, you’ve narrowed the search to the missing half of your question.

## Follow the references back and the authors forward

Compare the bibliographies. Set aside papers that appear repeatedly and look up the researchers whose names recur. Find out where they’ve published recently, then scan the latest conference proceedings for related work. This gives you a way to find new papers that the older bibliographies couldn’t have included. ([Keshav, §3](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf))

Keep a short note on why each paper matters. Imagine you find the following trail.

| Paper                      | What you find                                                                                  | What to do next                                                  |
| -------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| A and B                    | Both say a smaller suite caught every failure. Both cite C for that result.                    | Read C to see which failures it counted.                         |
| C                          | The selected tests caught every failure the full suite found across 80 changes in one project. | Look for the same comparison in other projects.                  |
| D, from recent proceedings | The authors ran a similar comparison on six other projects.                                    | Check whether they used the same definition of a missed failure. |

A and B helped you find an important experiment. Counting all three papers as independent confirmations would turn one experiment into three.

## Read for the gaps that could change your answer

Give the papers you collected two passes each. First establish relevance, then examine the methods and evidence closely enough to explain the results. If several papers rely on a key study you missed, bring it into the set and repeat. ([Keshav, §§2.1–2.2 and 3](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf))

Try writing your answer while the gaps are still visible. For example, “C found no missed failures in 80 changes to one project. Before combining that result with D’s, check whether D counted every failing test or only whether each faulty change triggered at least one failure.”

That distinction gives you a useful next step. A change that breaks three tests, only one of which you ran, counts as a detected change and two missed failures. Choose the measure that matches the decision you need to make.

## Show how one source changed the recommendation

Give the reader a way to challenge a choice. Name the question, show the most relevant alternative and point to the evidence that separates them. The [GPT-6.2 guide on reasoning effort](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) recommends following a promising explanation far enough to test its rivals. Here is a way to use that principle in a survey.

Suppose you have time to investigate one more source. A widely cited speed study compares timings on twenty projects. A less cited replication examines the failures a smaller suite missed on two projects. You already have good timing data. Which study would change your decision?

Choose the replication if missed failures remain the deciding risk. Show how you found it, what it adds and what it leaves open. Two projects may bear little resemblance to yours. If the decision changes to estimating a hardware budget, the larger timing study may deserve priority instead.

A graph can also turn up a source before you have a question. Suppose two reports link to the same dataset under different names. That observation raises a question about independence. Check the source and explain which experiments actually share data. Record the discovery route separately from the judgment to include it. A popular reference can help you find the evidence without increasing the number of independent results.

Ask a reader to reconstruct the choice using the briefing alone. Could they identify the alternative, explain why it lost and name a condition that would reverse the decision?

## References

- S. Keshav. [How to Read a Paper](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf). February 17, 2016 revision.
- OpenAI. [Prompting GPT-6.2 in Codex](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)
