# Kay Harness v0.4.0 onboarding checks

**17 December 2026.** Kay approved v0.4.0 as a stable release to the private GitHub repository. The checks below cover the development build and the onboarding refinement promoted to this release. Live use in the Claude and ChatGPT account apps remains unverified.

[Decision and research](distribution.md) · [Plan](onboarding-plan.md) · [Behaviour map](../plugins/kay-harness/skills/setup-kay-harness/references/coverage.md) · [Replay cases](../tests/skill-cases.md)

## What changed

The plugin has 15 skills. Explicit setup carries all 16 approved definitions. Two new ordinary skills make combining evidence and managing shared resources available outside research and delegation. Nine existing procedures changed, including how to wait for consequential choices, preserve a correction as a test and deal with a partial result.

The package uses the portable 1.0.0 manifest with OpenAI setup metadata and Claude’s native manifest. There are no automatic edits, executable hooks, new permissions or service dependencies. Configuration proposals depend on user approval and the capabilities of the current session.

## What ran

| Check | Observation | Limit |
| --- | --- | --- |
| Portable package | The root manifest passed the [1.0.0 schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json). All 15 skill headers passed the skill creator validator. The ZIP contained 47 files identical to the plugin source, standalone copy and temporary Codex cache. | This establishes package contents. Actual app ingestion remains untested. |
| Repository tests | All four [checks](../tests/test_plugin.py) passed with Python 3.14. Six separate mutations failed as expected. Restoring the inputs restored the pass. | These checks cover routing and content integrity. They cannot grade the agent’s judgment. |
| Claude Code 2.1.335 | Strict plugin validation on the standalone directory and extracted ZIP reported 15 skills. The local marketplace also passed strict validation. | No live session or account sync was exercised. Separate public directory checks flagged the standalone package’s missing README and license and warned about an icon. No public submission was attempted. |
| Codex CLI 0.178.0 | In a temporary Codex home, the marketplace added successfully and the plugin was installed and enabled. The local app server returned 15 skills from the isolated cache with no plugin skill errors. `plugin/read` identified `kay-harness:setup-kay-harness` as the onboarding skill. | Discovery and metadata only. No model request, account login or desktop UI action. Codex warned that temporary homes cannot supply its PATH aliases. |
| Claude and ChatGPT | Fresh agents read the standalone package and handled simulated app contexts. | No account upload, settings edits or actual model routing in those apps. |

The six negative tests changed the onboarding target to another real skill, enabled implicit setup in Codex, mismatched the manifest versions, broke a local link, removed B08 and silently changed B09 to treat a timeout as proof of failure. Each ran in a copy of the relevant files.

## What the simulations showed

Each trial used a fresh agent with the packaged guidance and a task. The agents did not receive the expected answer. The scenarios supplied the client state. These are individual examples, with no controlled estimate of reliability, time, cost or improvement over 0.3.0.

- **Claude.** Existing instructions already reserved important decisions for the user. The preview left them intact and distinguished a delegation preference from the absence of actual workers.
- **ChatGPT.** A project required story-first newsletters despite a global action-first preference. Setup proposed an exception for actionable notices within that project. It preserved typo-only edits and left the setting pending.
- **Claude Code.** During a simulated sync delay, the agent preserved a colleague’s local compliance check and a requirement to consult before dispatch. It proposed checking the active copy before making changes.
- **Codex, empty project.** For a novel, setup proposed a single project paragraph reserving the ending and other major story choices for the author while leaving punctuation to the agent. It distinguished project guidance from a personal preference. Nothing was written.
- **Codex, existing project.** In a real temporary file fixture, an agent identified the existing override, previewed the addition and applied only the simulated approval for upload recovery. The original `AGENTS.md` stayed byte-identical. `AGENTS.override.md` retained its existing line and gained one paragraph. A repeat proposed no change. A separate trial declined to apply a stale preview and preserved an edited paragraph on a hypothetical undo.
- **Ordinary work.** A fresh agent selected from the packaged descriptions. It counted a duplicated site once, rejected a 20% minimum per site and accepted 21.7% combined savings. It preserved the pool assignment exception in a notice, fixed a single typo without invoking setup and planned to keep a requested demo available. In the recovery exercise the agent followed accepted job J27 after an initially empty lookup.

## Follow-up on 17 December 2026 · References in project instructions

Kay asked for setup to connect recurring work to installed skills. The preview now explains when to propose a short reference in the effective project or session instructions. It leaves procedures in the plugin and preserves the essential action for people without it.

Two fresh agents tried the same simulated multi-week migration, one with the previous setup and one with the revised setup. Both reused the existing milestone log and pointed to `resume-work` and `delegate-work`. The revised preview explicitly conditioned those references on availability. A separate magazine review scenario used pasted notes and kept a one-word edit narrow without claiming access to shared memory. These examples show how the guidance can be followed. They establish neither automatic selection in a later session nor an improvement rate.

The four package tests, setup skill validation, strict Claude Code validation and isolated Codex installation passed again. The final release advances both manifests from `0.4.0-dev.1` to `0.4.0`.

## What remains to verify in live sessions

1. Confirm the intended private account and workspace for each app before any upload. Test a new conversation, inspect setup references and run an ordinary task without setup. Check a nearby case where the skill should stay out.
2. Check what synced to Claude Code and Codex in fresh sessions. Verify the actual origin and version, possible duplicates and the effect of existing project instructions. Replay the update and undo cases from the test sheet. No routine disabling of plugins should be necessary.
3. Confirm which skills load on ordinary requests and which need explicit invocation. A successful installation alone cannot establish this.

The package uses the approved snapshot at `19bb5c9`. The working knowledge base contained eight additional lesson files and a revision to the evaluation lesson at inspection time. Those changes remain outside this build pending the independent project application and behaviour approvals.
