---
name: setup-kay-harness
description: Use only when the user explicitly asks to set up, review, update or undo Kay Harness adaptations for this app or repository. Preview what the plugin already covers and what would change.
---

# Set up Kay Harness for the way the user works here

Run only on an explicit setup request. Installation, opening a project, a mention of Kay Harness or a routine work request triggers no configuration. **Start with a preview.** If the user asks only for advice, stop at advice.

## Establish the destination

Identify the client, active mode, account or workspace and intended scope from available evidence. A desktop app can contain both ordinary chats and coding sessions. Resolve an ambiguity that would materially change who is affected before acting. Limit inspection to relevant settings, files and capabilities available with the user's permission.

- [Claude or ChatGPT](references/apps.md) — distinguish personal preferences from project guidance and from remembered context.
- [Claude Code or Codex](references/repositories.md) — inspect the effective instructions and plugin for the target directory. Check whether a change would be shared.

Record the active plugin source and version when visible. Distinguish a component being packaged, available, selected and effective. If evidence is inaccessible, say what remains unknown and how to check it. Never infer missing guidance from lack of access. Respect explicit choices such as a disabled feature. Check whether an apparent default was ever chosen. A one-off correction or an inferred preference alone cannot justify a standing rule.

## Find the smallest useful change

Use the [behaviour map](references/coverage.md). For full setup, account for every row. For a limited request stay within the requested behaviours and scope. Read the linked definitions for proposed changes, conflicts or uncertain matches. Retain the conditions and exceptions. Identify which parts the plugin supplies, any existing instruction that already works and the local evidence or control still needed. For example, advice on spending can be available even when a shared reservation across workers cannot be verified. Examples illustrate decisions rather than defaults.

1. Reuse effective guidance and plugin capabilities. Compare meaning as well as names. A selectable procedure alone does not provide continuous coverage.
2. When a recurring workflow needs a skill at a predictable decision, propose a short reference in the instructions the client reads for that project or at session start. Name the trigger, the available Kay Harness skill and the outcome to preserve. Keep the procedure in the plugin. Leave one-off needs in the request.
3. Propose a local specialization only if a distinct task, input or constraint requires it. Identify when to select it and when the plugin still applies. Avoid shadow copies, broader permissions and routine plugin disabling.

Use the name the client exposes. Avoid cache paths and blanket instructions to load skills on every session. Make the essential action clear even to a collaborator without the plugin. If a skill is absent or unverified, use a self-contained instruction where useful, explain the gap and avoid promising automatic invocation.

Lead with the most consequential unresolved choice. Show the exact proposed text or diff, destination, audience, effect and how to undo it. Keep the summary short by grouping unchanged behaviours. Separate unknowns and limitations from actual gaps. Offer alternatives when the choice changes the user's workflow. Wait for approval of the specific change and target before writing. A request to review or install the plugin grants no permission to change settings.

## Apply and verify only what was approved

Recheck the account, item and current content against the preview, including any changes since the user answered. If they changed materially, show a revised preview first. Preserve unrelated instructions and user edits. Use an authorized editor when available. Otherwise give the exact steps and mark the change pending. Never grant permissions, run hooks, install tools or publish changes as a side effect of setup.

Read the result back in the intended client where possible. Check what took effect, including any explicit off or narrower override. Try a realistic request and a nearby case that should go the other way in a fresh context where possible. Report observed results separately from checks still needed. When an action is interrupted, inspect what already took effect before repeating it.

On a repeat visit, compare the current intent, effective plugin and local changes. Keep no separate setup history. Flag references to retired skills and show how to preserve the intended outcome. Equivalent guidance needs no writes. If an update covers a former gap, test both cases again before proposing to retire the workaround. For undo, show only the attributable changes, preserve later edits and obtain approval for removal. If ownership is unclear, leave it intact.
