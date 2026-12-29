# Resuming interrupted agent work

“I fixed the broken links. One check left.” The session ends. The next morning someone asks whether the handbook is ready. Which links changed? Did anyone try them in the built site? A teammate has edited the source since yesterday. How much work needs repeating?

**A useful checkpoint tells the next person what they can still rely on and where to look if something changed.** Keep enough evidence to answer those questions even if the conversation disappears.

## Leave a short route back to the evidence

[Lunar, sections 3, 5 and 6](https://x.com/LunarResearcher/status/2096570562625655088) distinguishes the history of a run from the facts, decisions, progress and lessons needed to continue it. Keep the sequence of actions available for investigation. Give the next session a short record pointing to the relevant files and results. Preserve exact details where a paraphrase could change the work.

Here is an illustrative checkpoint for a handbook repair.

| What to carry forward | What the next session receives                                                                                                |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Goal and limits       | Repair the links in the setup chapter. Deliver a local preview. Publishing is outside scope.                                  |
| Fact                  | The site builds from `guide/setup.md`. The generated page in `public/` is overwritten on each build.                          |
| Decision and reason   | Keep the old `#install` anchor. Printed course material still links to it.                                                    |
| Work verified         | At revision `r17`, the preview built and the internal link check passed. See `checks/r17/links.txt`.                          |
| Gap in the evidence   | The checker ignored text after `#`. It established that the page exists. The destination within the page still needs testing. |
| Next action           | Open the old link in the preview and confirm it takes a reader to the installation steps.                                     |

That last gap is a lesson for future checks of deep links. A record of every file the agent opened would do little to expose it. If the next reader needs to diagnose the checker, the saved check report gives them a starting point. [Lunar, sections 7, 12 and 13](https://x.com/LunarResearcher/status/2096570562625655088)

## Check what changed before resuming

Compare today's inputs with the ones behind each result. In the handbook example, try three versions of the morning handoff.

- **The same build is still available.** Confirm its revision and inputs, then open the old link. A second full build would answer a question already settled.
- **Only the file's modification time changed.** If the contents, build inputs and preview still match, continue with the anchor check. The timestamp alone gives no reason to discard yesterday's evidence in this example.
- **Someone renamed the installation heading.** Check how that affects the anchor, rebuild the affected preview and repeat any checks that depended on the old heading. The reason for keeping the old link still matters.

Check dependencies outside the edited file too. If the site generator changed how it creates anchors, an unchanged chapter could still produce a broken link. Rebuild if you cannot establish which generator produced the preview. The decision to preserve the link still stands. This is one way to apply [Lunar's guidance on stale context and restarting from a checkpoint, sections 3 and 12](https://x.com/LunarResearcher/status/2096570562625655088).

## Try the work before you build on it

Comparing files with a record misses damage that nobody recorded. A team at Anthropic saw some sessions end with a feature half finished and no notes. It had each new session read the notes, start the app and send one message through it before adding anything. The post doesn't measure how much this helped. ([Anthropic, “The long-running agent problem” and “Getting up to speed”](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents))

For the handbook, open the preview and follow one link that passed yesterday. If it fails, something broke before you began. Correct the checkpoint and repair the preview first. If it works, you know about that one link and no others.

## Test the handoff without the conversation

Give another reader the checkpoint and access to the project. Ask them to find the evidence, identify the first uncertain claim and take the next permitted step. In the changed-heading case, a reader who trusts the old pass or publishes the site has missed something consequential. Improve the specific line that led them astray.

At completion, replace the pending check with its actual result and location. Leave any remaining uncertainty or approval visible. A short, easily inspected task might need only a sentence and a link. [Lunar, sections 13 and 19](https://x.com/LunarResearcher/status/2096570562625655088)

## References

- Lunar (@LunarResearcher). [Harness Engineering: The Complete Guide to Building AI Agents That Don't Fall Apart](https://x.com/LunarResearcher/status/2096570562625655088). September 6, 2026.
- Justin Young. [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents). Anthropic, November 26, 2025.
