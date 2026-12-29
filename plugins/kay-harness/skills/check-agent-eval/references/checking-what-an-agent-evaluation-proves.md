# Have you ever seen this test fail?

A setup agent ran the installer and left a package manifest. Both checks pass. Would you tell a teammate that the app is ready to demonstrate?

The sample skill in [Testing Agent Skills Systematically with Evals, section 2](https://developers.openai.com/blog/eval-skills) calls for a running development server. The [Python example in section 5](https://developers.openai.com/blog/eval-skills) checks less. It looks for the manifest and searches the record of commands for the words `npm install`. An app that crashes on opening would pass. So would `echo npm install`, which only prints the words.

**A pass rules out only the mistakes that would have made the test fail.** So hand it some mistakes.

## Which mistake does each test catch?

A year is a leap year if it divides by 4. Years that divide by 100 are the exception, unless they also divide by 400. Here are four tests and five versions of the code.

| Version of the code         | 2024 is “yes” | 2023 is “no” | 1900 is “no” | 2000 is “yes” |
| --------------------------- | ------------- | ------------ | ------------ | ------------- |
| Always says “no”            | **fails**     | passes       | passes       | **fails**     |
| Always says “yes”           | passes        | **fails**    | **fails**    | passes        |
| Divides by 4                | passes        | passes       | **fails**    | passes        |
| Divides by 4 and not by 100 | passes        | passes       | passes       | **fails**     |
| The full rule               | passes        | passes       | passes       | passes        |

Read down a column to see what a test is for. Only 1900 catches the third version and only 2000 catches the fourth. The last row matters too. A test that rejects everything would also catch all four mistakes.

For the app, add a row for “installs and won't start.” Neither check fails there, so add one that opens the app.

An old file can pass too. Suppose an agent should export the latest drawing. Put yesterday's export where the new one belongs. If the check still passes, have it look for a mark that you added to the drawing just before the export.

## Watch it fail before you trust it

Anthropic's 2025 guide to coding with AI says to have the tests written first, run them and [“confirm they fail”](https://www.anthropic.com/research/claude-code-best-practices) (section 3b). It gives no figures on how much this helps. The result can mean three things.

- **It fails because the answer is wrong.** Good. It notices that the work is missing.
- **It fails because a file is missing.** It hasn't compared any answers yet. Add a dummy that answers wrongly and run it again.
- **It passes.** Either the feature exists, the test is blind or the dummy happened to be right. The version that always says “no” passes 2023 and 1900. Keep those tests. Try “divides by 4,” and 1900 fails as it should.

**Each test should have failed once for a mistake you care about.** It doesn't have to fail today.

Then keep one case back. Code that has memorized the four answers passes all four tests. Ask it about 2028.

## When the test changes along with the work

A shop replaces the software in its tills, and the old tests can't run on it. The old one said that two mugs at €6.25 cost €12.50. The rewritten one says that two mugs have a price. The new one would accept €6.25.

This happens to careful teams. Anthropic moved a service with about 700 tests to another programming language, with help from an AI model. A check of the rewritten tests found [more than 100 weakened assertions](https://www.anthropic.com/research/migrating-api-to-rust) (“Tests”). An assertion is one demand, and a test can hold many.

Plant the same mistake twice. Charge for one mug in a copy of the old software and run the old tests. Do the same in the new software with the new tests. If only the old ones complain, the new ones ask for less. Some demands deserve to go. A receipt doesn't have to be printed at 10:32.

## When a test should pass from the start

Tidying code is meant to change nothing you can see, so its tests should pass before and after. Break something on purpose in a copy and watch the test complain.

Save this effort for mistakes that would change what you do.

**Check yourself.** A plugin promises to keep spreadsheet formulas when it edits a file. A screenshot shows the right totals. What could still be wrong, and what would show it?

The totals could be typed in as plain numbers. Change an input in a copy and recalculate. If the total moves, that formula survived. The others are still untested, so say so.

## References

- Dominik Kundel and Gabriel Chua. [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)
- Boris Cherny. [Claude Code: Best practices for agentic coding](https://www.anthropic.com/research/claude-code-best-practices). Anthropic, April 18, 2025. Marked as no longer maintained on January 26, 2026.
- Lance Martin, Jake Eaton and others. [Migrating our Messages API to Rust](https://www.anthropic.com/research/migrating-api-to-rust). Anthropic, November 25, 2026.
