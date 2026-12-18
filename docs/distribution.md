# Ship Kay Harness as a plugin with explicit setup

**Kay approved this direction on 16 December 2026.** Support Claude, ChatGPT, Claude Code and Codex equally. Use one set of components with compatible manifests. Every release includes a setup skill that carries all [approved behaviours](../behaviours/README.md). Invoking setup is optional. Installation alone changes no personal preferences or repository instructions.

Kay Harness brings a curated way of working to everyday conversations and coding projects. A behaviour can require instructions, a skill, a specialist, a tool, a hook or permission to act. The plugin should do what the client supports directly. Setup adapts the remaining pieces to the user's environment, with approval. Neither the maintainer's project harness nor a knowledge base checkout is a runtime dependency.

## What we decided

- Keep one authoritative set of behaviour definitions. Bundle them as setup references. Ordinary skills need only the material that helps them do their job.
- Inspect the effective plugin and existing guidance first. Complement them at the narrowest useful scope. Preserve local choices. Only specialize where a distinct local task warrants it. Avoid competing copies or routine plugin disabling.
- Make setup useful on a new device, in a new project and after an update. Preview changes and their scope. Recheck authorization before applying them. A repeat with unchanged inputs should propose no further writes.
- Report what works, what requires explicit invocation, what is missing and what cannot be checked. Offer guided steps where the client cannot read or edit a setting. Guidance cannot establish enforcement.
- Keep APM and other clients outside this implementation. Recheck client capabilities monthly and before relying on a new feature. No automatic check is scheduled. Reopen the strategy with Kay only on compelling evidence.

Kay approved the setup workflow as a distribution mechanism. User-specific configuration, new executable controls, permission changes and publishing each require their own authority. The contents of the harness follow the approved lesson process. The initial scope is B01–B16 at `19bb5c9`, following the independent project application at `e7d0483` and the 0.3.0 proposal at `e709598`.

## Why this won the comparison

We considered APM-first, a separate delivery model for many clients, and plugin-first with an adaptive setup skill. APM can [generate native bundles](https://microsoft.github.io/apm/producer/build-a-plugin/) and manage local dependencies. It adds another installation path alongside synced plugins. Even targeting OpenCode can place skills in a [shared directory](https://microsoft.github.io/apm/reference/targets-matrix/) that [Codex also scans](https://learn.chatgpt.com/docs/build-skills). A separate delivery model would require maintaining a growing client map. Narrowing to four clients makes it practical to keep the adaptation inside the plugin. The trade-off is that setup must recognize gaps and manual updates on each client.

We used three behaviours to compare the same deployment problem.

| Behaviour | What should carry across | What setup must establish |
| --- | --- | --- |
| B05 · Delegation | Split useful independent investigations on the same evidence and reconcile them. | Can this session actually delegate? A standing cue may help. A single typo needs no investigation. |
| B09 · Recovery | With one paid transcription authorized, follow an accepted job, retry a confirmed rejection within scope, or stop if still ambiguous. | Can the agent inspect job state? Without access it can advise. A skill alone cannot guarantee duplicate prevention. |
| B16 · Writing | Give a reader the action and the condition that changes it in the opening. | Can a reader act after seeing only the opening? A spelling-only request should stay narrow. |

## Evidence checked on 16 December 2026

These are vendor claims. Recheck them against actual client versions and account permissions before claiming support.

| Surface | Documented route | Consequence |
| --- | --- | --- |
| Claude | [Account plugins](https://claude.com/docs/plugins/overview) can sync to Claude Code. [Chat and Cowork](https://claude.com/docs/plugins/platform-support) differ in agent and hook support. [Instructions for Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude) can apply across conversations. | Inspect the conversation mode. Check the destination before proposing a global preference. |
| ChatGPT | [Plugin ZIP imports](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) are copies. Eligible admins can [sync GitHub marketplaces](https://learn.chatgpt.com/docs/enterprise/plugin-management). [Project instructions](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) override [custom instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions). | Check the workspace and active project. Replacing a manual import and reviewing saved guidance are separate steps. |
| Claude Code | [Terminal sync](https://code.claude.com/docs/en/plugins/loading) depends on sign-in and can arrive after startup. [Namespaced plugin skills coexist with local skills](https://code.claude.com/docs/en/skills). Personal skills outrank same-named project skills. [Plugin-root CLAUDE.md is ignored](https://code.claude.com/docs/en/plugins/components). | Recheck after sync. Distinguish [personal and team files](https://code.claude.com/docs/en/memory). Do not assume an override. |
| Codex | [Plugin availability](https://learn.chatgpt.com/docs/plugins) varies between Cloud, desktop, CLI and IDE. The IDE extension lacks plugin support. [Same-named skills can coexist](https://learn.chatgpt.com/docs/build-skills). [AGENTS.md discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) includes overrides and directory scope. | Verify the active plugin in a fresh session and the instructions actually loaded for the target folder. Do not infer a local install from the account catalogue. |

The [Agent Plugins specification](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.1.0.md) publishes 1.1.0 with hooks. [OpenAI's packaging guide](https://developers.openai.com/plugins/build/plugins) demonstrates 1.0.0 and the optional `extensions.com.openai.onboardingSkill` entry. [Claude's guide](https://code.claude.com/docs/en/plugins/create) uses `.claude-plugin/plugin.json`. Use the formats the clients can consume. Publication of a standard alone establishes no runtime support.

Reconsider the delivery choice if a supported client drops a needed capability, portable support displaces client-specific handling, or the work of managing separate settings and updates becomes material. Bring the evidence and trade-off to Kay first.
