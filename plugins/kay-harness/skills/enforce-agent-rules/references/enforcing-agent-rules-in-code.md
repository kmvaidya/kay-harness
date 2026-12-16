# Which agent rules belong in code?

An agent drafts a release note. Every change links to a ticket, the tests pass and the draft is already on the public site. The team wanted an editor to approve it first.

The team could add “remember to ask” to the prompt. Try a more revealing test. **If the agent forgets this sentence, what can still prevent the mistake?**

The software around the model, often called the harness, controls which actions the agent can take and what evidence comes back. [Lunar, sections 2, 4 and 9](https://x.com/LunarResearcher/status/2096570562625655088) suggests spelling out the outcome, the limits on action and the evidence for success. In this example, the requested outcome is a draft an editor can review. Publishing it is a separate action.

## Split the instruction into decisions

Consider the team's rule, “Explain the customer impact, cite the ticket for every change and publish only the approved draft.” Each part needs a different kind of control.

| Decision                                | Where it belongs in this example                                                                           | How to check it                                                                                                           |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Will a customer know what to do?        | Give the writer an example and ask an editor to judge the explanation.                                     | Can the editor tell which users need to change a setting?                                                                 |
| Does every listed change have a ticket? | Give each entry a ticket field. Check the field against the project's ticket list when building the draft. | Remove a ticket from one entry. The check should identify that entry.                                                     |
| Does the ticket support the claim?      | Show the reviewer the claim beside the ticket text.                                                        | Substitute a real ticket about a different feature. The field check can still pass.                                       |
| May this version go live?               | Have the publishing tool check the approval for this draft and destination before it writes.               | Edit the approved draft or change the destination. The previous approval should no longer suffice under this team's rule. |

A template makes omissions visible. A check can reject an incomplete draft. A permission check can prevent an unauthorized change. Choose the point where a mistake is still avoidable. A report that catches an unapproved publication after the fact arrives too late. [Lunar, sections 7, 9 and 11](https://x.com/LunarResearcher/status/2096570562625655088)

## Test the place where the change happens

For this publishing tool, the caller supplies a draft version and a destination. The tool looks up the editor's decision independently. On refusal it identifies the missing condition and leaves the site unchanged. On success it returns the published version and location so a reader can check what went live. Keep preview generation available while approval is outstanding.

Try the rule in a test site. Record the page version, attempt an unapproved publication and inspect the page again. Then approve that exact draft and confirm it appears once at the intended location. If a second tool can put the same draft live, run the refusal test through that route too. A restriction on one button only covers that button. This exercise applies [Lunar's tool and verification guidance, sections 4 and 8](https://x.com/LunarResearcher/status/2096570562625655088).

## Decide how much machinery is justified

For a one-off private draft that stays in the editor, a short brief and a review may cover the risk. A recurring omission can justify a template or an automated check. If an action requires approval, enforce that condition before the tool can act, even on the first run. Use the permissions agreed for your task. The release team’s rule is one example. [Lunar, sections 9, 16 and 19](https://x.com/LunarResearcher/status/2096570562625655088)

## References

- Lunar (@LunarResearcher). [Harness Engineering: The Complete Guide to Building AI Agents That Don't Fall Apart](https://x.com/LunarResearcher/status/2096570562625655088). September 6, 2026.
