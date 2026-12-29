# Which agent rules belong in code?

An agent drafts a release note. Every change links to a ticket, the tests pass and the draft is already on the public site. The team wanted an editor to approve it first.

The team could add “remember to ask” to the prompt. **If the agent forgets this sentence, what can still prevent the mistake?**

A sentence makes the mistake less likely. A limit in the software around the model, often called the harness, takes the mistake out of reach. [Lunar, sections 2, 4 and 9](https://x.com/LunarResearcher/status/2096570562625655088) suggests spelling out the outcome, the limits on action and the evidence for success. Here the requested outcome is a draft an editor can review. Publishing it is a separate action.

## Split the instruction into decisions

Consider the team's rule, “Explain the customer impact, cite the ticket for every change and publish only the approved draft.” Each part needs a different kind of control.

| Decision                                | Where it belongs in this example                                                                           | How to check it                                                                                                           |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Will a customer know what to do?        | Give the writer an example and ask an editor to judge the explanation.                                     | Can the editor tell which users need to change a setting?                                                                 |
| Does every listed change have a ticket? | Give each entry a ticket field. Check the field against the project's ticket list when building the draft. | Remove a ticket from one entry. The check should identify that entry.                                                     |
| Does the ticket support the claim?      | Show the reviewer the claim beside the ticket text.                                                        | Substitute a real ticket about a different feature. The field check can still pass.                                       |
| May this version go live?               | Have the publishing tool check the approval for this draft and destination before it writes.               | Edit the approved draft or change the destination. The previous approval should no longer suffice under this team's rule. |

Choose the point where a mistake is still avoidable. A report of an unapproved publication arrives too late. [Lunar, sections 7, 9 and 11](https://x.com/LunarResearcher/status/2096570562625655088)

## “Read-only” can be a request

Codex, OpenAI's coding assistant, can hand parts of a job to helpers. Its guide shows one described as a “Read-only codebase explorer” and told “Do not edit files.” The same guide says such instructions [“can ask an agent to avoid edits, but they don't create a separate read-only sandbox.”](https://learn.chatgpt.com/docs/agent-configuration/subagents) A helper gets the permissions of the session that started it, edits included. Some features can be switched off for one helper.

Shared permissions have the same effect among people. Four relatives use one login to sort a photo album. One has to delete duplicates, so all four can delete. **Everybody gets the most that anyone needs.** Give the others a view-only link. With helpers, investigate while the session is read-only, then change the setting for the step that writes.

## Test the place where the change happens

Try the publishing rule in a test site. Attempt an unapproved publication and look at who refuses.

| What happens       | What you learned                                                                           |
| ------------------ | ------------------------------------------------------------------------------------------ |
| The page changes   | The rule was a request.                                                                    |
| The agent declines | It obeyed this time. Send the same request to the publishing tool yourself.                |
| The tool refuses   | There is a limit on this route. If a second tool can put the draft live, try that one too. |

The middle row is the trap. An agent that obeys and an agent that is locked out look the same until the first one misreads you.

Then approve that exact draft and confirm that it appears once at the intended location. The tool should look up the editor's decision itself, so that a request that only claims to be approved is refused. On refusal, it should name the missing condition and leave the site unchanged. This exercise applies [Lunar's tool and verification guidance, sections 4 and 8](https://x.com/LunarResearcher/status/2096570562625655088).

## Decide how much machinery is justified

For a one-off private draft, a short brief and a review may cover the risk. A recurring omission can justify a template or an automated check. If an action requires approval, enforce that before the tool can act, even on the first run. [Lunar, sections 9, 16 and 19](https://x.com/LunarResearcher/status/2096570562625655088)

A limit can also block the job. A helper that checks a program by running its tests may need to write temporary files. Give it a scratch folder and keep the rest closed.

**Check yourself.** A clinic's front desk shares one login. A temporary worker is told to look up phone numbers and nothing else. A month passes without a problem. Does that show she can't change an appointment?

It shows only that nobody has noticed her doing so. Try to change one with her login, on a test patient.

## References

- Lunar (@LunarResearcher). [Harness Engineering: The Complete Guide to Building AI Agents That Don't Fall Apart](https://x.com/LunarResearcher/status/2096570562625655088). September 6, 2026.
- OpenAI. [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents). ChatGPT and Codex documentation, undated.
