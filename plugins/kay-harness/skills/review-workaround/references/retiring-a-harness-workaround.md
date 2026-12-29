# When to retire a harness workaround

A team added a second review to every chart an agent produces. Months ago the agent sometimes labeled a series of fractions as percentages without converting the values. Today the charting tool performs the conversion itself. The reviewer has caught nothing for a month. Can the team drop that step?

Two explanations fit the quiet month. The tool may have fixed the error, or nobody may have asked for the kind of chart that still breaks. **Replay the failure that justified the extra work before deciding whether to keep it.**

## Recover the reason for the workaround

A harness includes the tools, rules and checks around an agent. [Lunar, sections 14–16](https://x.com/LunarResearcher/status/2096570562625655088) recommends turning observed failures into improvements and revisiting those improvements when models, tools or tasks change. The same example that justifies adding a step can later help you decide whether to remove it.

In this illustration, an input fraction of `0.25` appeared as `0.25%` on a chart. A correct chart shows `25%`. Find the old example and its expected result. Check which part of the workflow changed and which inputs that change covers. Here, the new conversion runs for built-in charts. A custom template can still supply its own labels.

## Try a narrower rule alongside removal

Replay the same inputs with the current tool and agent. Prepare expected labels from the underlying values and units before the trial. Compare the final charts with those labels independently of the optional reviewer. Include a case where the input already represents a percentage, so a second conversion would be wrong. [Lunar, sections 7–8 and 15](https://x.com/LunarResearcher/status/2096570562625655088)

Here is a hypothetical replay. The time column counts the extra review during chart production. It excludes the time spent running the experiment.

| Review policy across the same ten charts | Built-in charts correct | Custom charts correct | Extra review time |
| ---------------------------------------- | ----------------------: | --------------------: | ----------------: |
| Review every chart                       |                  8 of 8 |                2 of 2 |        20 minutes |
| Remove the extra review                  |                  8 of 8 |                1 of 2 |         0 minutes |
| Review custom charts only                |                  8 of 8 |                2 of 2 |         5 minutes |

Removing the review loses a correct result. Restricting it to custom charts saves 15 minutes on this batch while preserving all ten results. Try that narrower rule on fresh templates. In particular, check that the system can tell a custom chart from a built-in one. What happens when a template arrives without a type? If only built-in charts are known to handle the conversion, keep reviewing unclassified charts until you can identify them.

## It may be catching something else

Replaying the old failure answers one question. Is that failure gone? The workaround may also have been preventing a mistake that nobody knew about.

In December 2024 Anthropic patched its software because it sometimes lost the most likely next word. The following August the team traced the cause, repaired it and took the patch out. [The patch had also been hiding a second fault](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues) in a nearby step, which could lose the same word for a different reason. With the patch gone, it began to reach users (“A closer look at the XLA compiler bug”).

The first repair was real, so a replay of the December case could have passed. **Before you remove a workaround, keep it running for a while and record every time it changes a result.** If your reviewer corrects a chart for any reason other than fractions, the step has a second job. Then compare the two versions on a wide sample of ordinary work of different sizes, along with the old failure.

## Count the work that people can accept

[Lunar, section 18](https://x.com/LunarResearcher/status/2096570562625655088) suggests measuring accepted outcomes alongside the time and cost of getting them. Record the number accepted on the first attempt, corrections, review minutes and operating cost. Keep minutes and money separate unless you have agreed how to value the time. Look at the failures individually. One wrong chart can change a decision even when the overall acceptance rate looks good.

If the new tool handles every relevant case reliably, consider retiring the extra review and keeping the old failure as a test. If it helps only on certain inputs, target those inputs. If the test has never exercised the original failure, collect that evidence before drawing a conclusion. Ten charts cannot establish how often future work will fail.

This example concerns an optional quality check. If an editor's approval is required for publication, a run of correct charts gives no authority to remove that requirement. Keep it in force while comparing ways to prepare the charts. [Lunar, sections 9 and 15](https://x.com/LunarResearcher/status/2096570562625655088)

## References

- Lunar (@LunarResearcher). [Harness Engineering: The Complete Guide to Building AI Agents That Don't Fall Apart](https://x.com/LunarResearcher/status/2096570562625655088). September 6, 2026.
- Sam McAllister. [A postmortem of three recent issues](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues). Anthropic, September 17, 2025.
