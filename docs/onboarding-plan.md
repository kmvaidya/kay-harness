# Plan for the first plugin with setup

Try the [distribution decision](distribution.md) on a fresh install, on an existing project and after an update. The user should be able to preview the smallest useful change, decide whether it belongs in a personal or shared setting and repeat setup without accumulating instructions.

1. **Package the same harness for four clients.** Preserve the plugin identity and local marketplace. Add the portable manifest with a setup entry, keep Claude's native manifest and use a development version distinct from the committed 0.3.0. Check the two against each other.
2. **Deliver B01–B16.** Map each expectation to a concrete procedure. Close gaps in existing skills and bundle the approved definitions under the setup skill. Keep the editable originals in `behaviours/`. Verify that packaged references match them, work offline and stay independent of this repository's own harness.
3. **Make onboarding deliberate and repeatable.** Provide explicit invocation, app and repository guidance, targeted previews, approval before edits and checks for stale, unavailable or conflicting state. Leave hooks, permission grants, account changes and live installations outside development.
4. **Test the package and the decisions.** Validate a standalone copy and challenge the checks with missing or stale content. Exercise available native clients in isolation. Try setup with a clean context, a partially configured one and a repeated run. Check B05, B09 and B16 plus a decision where B06 changes the answer. Distinguish client observations from simulated tasks.
5. **Report the evidence and remaining gaps.** Include reproduction steps and an inspectable local package. Keep release, commit, account uploads and any lab review separate.
