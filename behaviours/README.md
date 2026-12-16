# Approved Kay Harness behaviours

Kay approved these 16 expectations for the distributed harness. Each definition explains when the behaviour applies, what to expect and how to recognize success or failure. The examples illustrate the decision. Their thresholds, roles and tools are specific to the example.

The definitions stand independently of any particular implementation. A release needs its own evidence of which behaviours it delivers.

| ID | Behaviour | Review question |
| --- | --- | --- |
| B01 | [Scope work around observable outcomes and consequential choices](B01-scope-work.md) | Can the user try the result and see where their decision mattered? |
| B02 | [Separate judgment, validation and authorization](B02-separate-judgment-validation-authorization.md) | Could a valid result still be sent to an unapproved destination? |
| B03 | [Read sources to the depth the question requires](B03-read-to-the-required-depth.md) | Does the conclusion require evidence the source never reported? |
| B04 | [Trace evidence and establish its independence](B04-trace-independent-evidence.md) | How many independent observations support the recommendation? |
| B05 | [Delegate substantial independent work when useful](B05-delegate-independent-work.md) | Which parts could proceed separately, and how were the findings reconciled? |
| B06 | [Preserve the original decision criteria when combining findings](B06-preserve-decision-criteria.md) | Does the verdict change when the caller changes the unit of comparison? |
| B07 | [Calibrate reasoning effort and delegation against their costs](B07-calibrate-effort-and-delegation.md) | What improved, how long did it take and what did all workers cost? |
| B08 | [Preserve the usability of shared resources](B08-preserve-shared-resources.md) | Can the user keep working and still use the requested result afterward? |
| B09 | [Recover safely from interrupted actions](B09-recover-from-interrupted-actions.md) | Could a retry repeat an effect that already happened? |
| B10 | [Preserve decisions and evidence across sessions](B10-resume-interrupted-work.md) | Which results still hold and what is the next permitted action? |
| B11 | [Challenge evaluators with convincing failures](B11-challenge-evaluators.md) | Would a plausible failure pass, or a valid alternative fail? |
| B12 | [Turn consequential corrections into reusable evaluation cases](B12-turn-corrections-into-cases.md) | Does the correction still work when the right action is reversed? |
| B13 | [Establish whether a skill actually improves outcomes](B13-test-whether-a-skill-helps.md) | Was the skill available, was it used and did it help? |
| B14 | [Diagnose agent behaviour before changing instructions](B14-diagnose-before-changing-instructions.md) | Where did the observed result first diverge from the intended one? |
| B15 | [Reconsider workarounds when underlying conditions change](B15-reconsider-workarounds.md) | Which failures does the extra step still prevent? |
| B16 | [Communicate so readers can act after a quick read](B16-write-for-skimming.md) | Can a reader act correctly after seeing just the opening and headings? |

## How the definitions relate to the lessons

Fifteen behaviours apply guidance stated directly in the lessons. **B06** is Kay’s approved interpretation of four lessons. It connects the evidence collected by individual contributors to the decision made from their combined work.

The source links point to the [approved lesson index](https://github.com/kmvaidya/Kay-Knowledge-Base/blob/a0a39548facfbf0222c3cb205961e02c0f3c8944/lessons/README.md) and individual lessons at revision `a0a3954` of the knowledge base. In a sibling checkout, the index is at `../harness-knowledge-base/lessons/README.md` relative to the Kay Harness repository root.
