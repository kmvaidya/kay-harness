# Adapt a repository without changing everyone’s defaults

Identify the repository root, the target directory, existing conventions and the intended audience. A private preference and a team convention can call for different destinations. Inspect only relevant, authorized material. Check for shared or generated files, inherited instructions, nested overrides and other tools that may read the same text.

## Claude Code

Check the active plugin origin after account sync. A local copy can mask a synced update. Inspect applicable personal instructions, project `CLAUDE.md` or `.claude/CLAUDE.md`, imported rules and narrower guidance. Consider `CLAUDE.local.md` for a personal project preference only after checking whether it would be shared. A plugin-root `CLAUDE.md` does not provide standing project context.

Plugin skills are namespaced. A project skill can coexist with a plugin skill, and a same-named personal skill can take precedence over a project skill. Check the actual selection rather than assuming an override.

## Codex

Check the active session, installed plugin, effective Codex home and instruction chain from the project root to the working directory. At each level check for `AGENTS.override.md` before `AGENTS.md` and consider configured fallback names and context limits. A new override can hide an existing file. Check what actually loads before proposing an edit.

Inspect applicable project and user `.agents/skills` plus plugin skills. Two same-named skills can appear together. If this client cannot expose the plugin, report that limitation. Do not silently install standalone copies.

## Make the project-specific part explicit

Look for a recurring point where the next session needs a reminder. Prefer the project's existing plan, checkpoint or review process. For a multi-session migration, these are examples of separate additions to the effective project instructions. Use only the ones the work warrants and adapt the names to this client.

> When resuming a migration milestone, use Kay Harness’s `resume-work` if available. Check the last decision and evidence in the milestone log against the current revision. Before handoff, record what changed, any pending approval and the next permitted step there.

> When migration checks can proceed independently and delegation is permitted, use `delegate-work` if available to split substantial investigations. Give workers the same revision and reconcile their findings before recommending a change.

For an unresolved design choice at the start of a milestone, `scope-agent-work` may fit better than a handoff reminder. A long conversation alone is no reason to create a new memory system. Test the proposed guidance on a real handoff and a small unrelated edit. Check whether the intended skill was selected separately from whether the answer was good.

For a service that sometimes loses a submission reply, the plugin already supplies recovery guidance. A useful addition might be “For interrupted uploads, check the request ID in the import history before resubmitting. An empty initial search can lag.” Verify the actual lookup and guarantee first. Keep the general retry procedure in the plugin.

If a recurring workflow genuinely needs a local skill, give it a distinct task name and a trigger that distinguishes it from the plugin. Preview its exact files and scope. An agent, tool or hook proposal must explain what the existing component cannot do and what permissions it would require. Leave activation and access decisions to the user.

After an approved edit, inspect the diff and test from the affected directory in a fresh session. Check a neighbouring directory when scope matters. For the upload example, try both a confirmed rejection and an accepted job with a lost reply using simulated records. Report what you could verify and what still needs an actual client test.
