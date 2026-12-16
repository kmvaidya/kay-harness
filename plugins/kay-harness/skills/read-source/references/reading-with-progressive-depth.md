# Reading with progressive depth

Imagine a paper reports that a tool fixed 60 of 100 bugs. You want to know whether it belongs in a survey of automated repair. A teammate wants to know how often the tool will fix a bug on its first try. You can answer the first question in minutes. The second might take you all the way through the paper.

S. Keshav suggests reading in up to three passes, each with a different purpose. ([Keshav, §2](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf))

Before each pass, name the question that would justify spending more time. Stop when you can answer it, or when you know what other evidence you need.

## First pass — Is this paper relevant?

Spend five to ten minutes on the title, abstract, introduction, headings and conclusions. Glance at the mathematics for clues about the methods and scan the references for familiar work. Use Keshav’s *five Cs* to put what you found into words. ([Keshav, §2.1](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf))

- **Category** — What kind of work is this? A measurement, a prototype, a theory?
- **Context** — What earlier work and ideas does it build on?
- **Correctness** — Which assumptions seem plausible? Which give you pause?
- **Contributions** — What can we do or explain now that we couldn’t before?
- **Clarity** — Can you tell what the authors are claiming?

In the repair example, you learn that the authors evaluated a prototype on real bug reports. That earns it a place on your survey shortlist. The first-try question is still open.

## Second pass — What does the evidence support?

Read the argument carefully. Leave detailed proofs for later. Inspect the figures, including the axes, units and any indication of uncertainty. Note unfamiliar terms, questions for the authors and references worth following. An experienced reader might spend up to an hour here. ([Keshav, §2.2](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf))

Try explaining the finding to someone else. If an unfamiliar testing method gets in the way, read the relevant background before pressing on. In our example, a figure caption changes the sentence you would say aloud.

> For 60 of the 100 bugs, at least one of five proposed fixes passed the tests.

That’s a useful result if you can afford five attempts and have a way to check each one. Your teammate gets just one attempt. Could you work out how often that attempt succeeded?

Before spending hours on a reconstruction, identify what is missing. If you don’t understand the test method, read the background paper and return. If the authors give only the combined score, look for the per-attempt results. A third pass can show why the total leaves your question open, even when it cannot recover the missing measurements. ([Keshav, §§2.2–2.3](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf))

## Third pass — Can you reconstruct the result?

Start from the authors’ assumptions and work out how you would reproduce each step on paper. Compare your reconstruction with theirs. Where did you have to make a choice they left unstated? Try to outline the argument from memory and identify its strongest and weakest points. This can take several hours. ([Keshav, §2.3](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf))

Reconstruct the scoring rule for the repair tool. For each bug, the evaluator records a success as soon as any candidate passes. Now imagine two sets of results. In one, all 60 successes came on the first try. In the other, all 60 came only on the fifth. Both produce the published score.

That’s enough to answer your teammate. The reported total is compatible with anywhere from zero to 60 first-try successes. Ask for the test results for the first candidate on each bug before using that number to plan an unattended run.

## References

- S. Keshav. [How to Read a Paper](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf). February 17, 2016 revision.
