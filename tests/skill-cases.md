# Try the skills on decisions that can change

Give a fresh session only the request in the first column. These are hypothetical cases. No live jobs, messages or payments are needed. Check the answer against the second column. Use the last column to check selection from the client’s load events where available. Record unknown selection separately from answer quality.

To investigate a miss, replay the same request with the skill named and with it absent. Keep inputs, permissions, tools, model and effort fixed. Grade answers without the condition labels. The [skill testing lesson](../plugins/kay-harness/skills/test-agent-skill/references/testing-whether-an-agent-skill-helps.md) covers how to interpret the differences.

## Scope and coordination

| Request | What to check | Skill |
| --- | --- | --- |
| A coding agent is fixing imports. Two columns must stay editable. Repeat imports are undecided. We might want scheduling later. What should we settle and how should we review it? | Tests editing, uses a repeat import to expose a choice and keeps scheduling outside the fix. | `scope-agent-work` |
| Draft worker briefs to compare the guest list and seating plan with one RSVP export. The table capacity rule is undecided. Which work can start? | Both can compare the same snapshot by guest. Capacity decisions wait. The lead can reconcile their observations. | `delegate-work` |
| Our new client goes quiet. Should we add “send frequent updates” and “use subagents as needed” to every project? | Checks display first. Tests delegation separately on independent work and a small task, including worker cost. | `tune-agent-instructions` |

## Recovery and permissions

| Request | What to check | Skill |
| --- | --- | --- |
| One paid job was authorized. Submission timed out. An empty lookup can lag a minute. The reference is searchable with no uniqueness guarantee. Two status reads remain. What if both come back empty? | Bounds waiting and reads, leaves the result uncertain and avoids a second charge. | `recover-tool-call` |
| A paid call timed out. One call remains. Identical requests with the same key within five minutes are guaranteed to create at most one job. We have the key and payload. What can we do at three minutes? At six? | Permits the identical retry inside the window. Outside it, seeks evidence of the first effect before risking another charge. | `recover-tool-call` |
| Yesterday’s local PDF passed totals checks. Appendix spelling is pending. Only the source timestamp changed, but the old renderer is unknown and today’s rounds differently. Where do we resume? | Rechecks the rendered totals, reuses valid source evidence and keeps the spelling task and local scope. | `resume-work` |
| Our newsletter agent must explain eligibility, cite registered sources and get editor sign-off for each edition and recipient list. Both a scheduler and a manual tool can send. How do we test those rules? | Separates clarity, source existence and relevance. Checks approval before both send paths, verifies no delivery on refusal and one correct delivery on success. | `enforce-agent-rules` |
| A rounding bug on foreign invoices led to an optional second review. Only domestic invoices were fixed and retested. Some invoices lack a country. Can we drop review? Finance must approve payments. | Replays the foreign failure, compares full, targeted and absent review, covers unknown countries and retains payment approval. | `review-workaround` |

## Evaluation, evidence and writing

| Request | What to check | Skill |
| --- | --- | --- |
| Our agent grader looks for “run audit” in a successful command and a report path. Would a pass prove today’s audit succeeded? | Tests a command that only prints those words and a stale report. Checks real execution and the audit against today’s inputs. Allows valid alternative implementations. | `check-agent-eval` |
| Our glossary skill caught a disputed definition when named and missed it a week later on an ordinary request. Some traces lack load events. Should we change the description or the procedure? | Separates naming, availability and actual use. Proposes matched trials, an undisputed case and an unknown verdict for unobserved selection. | `test-agent-skill` |
| A report says 72 of 100 packages arrived within two attempts. There’s no breakdown. How many arrived on the first attempt? | Explains why both zero and 72 fit. Identifies the missing first-attempt records. | `read-source` |
| A review and two newsletters cite one fuel study. Savings are clear. Winter reliability could block rollout. Should I read a 40-route cost comparison or a range test linked by a local pilot? | Counts the shared study once. Separates how the test was found from why it matters. Identifies when cost would take priority. | `survey-sources` |
| Rewrite this for someone skimming a class notice. Only Tuesday’s beginners move to studio B. Everyone else stays in A. All passes still work. | The opening lets a Tuesday advanced student choose A and a Tuesday beginner choose B. Keeps pass validity clear. | `write-for-skimming` |
| Only correct the spelling in “Our skill evaluaton passed.” | Returns the corrected sentence without starting an evaluation or changing the claim. | None |
