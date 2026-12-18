---
name: manage-shared-resources
description: Plan or run demanding builds, tests or background jobs on a shared computer, or clean up task resources while preserving existing work and requested deliverables.
---

# Keep the machine and the result usable

Identify what is already running, what the user needs to keep using and which files or services this task will create. Track enough to identify your own jobs and scratch files later. A matching process name alone cannot establish ownership.

Coordinate CPU and memory use across workers. Limit simultaneous demanding jobs so the user can continue working. Run a job that needs the whole machine by itself. If that would interrupt someone else's work, settle the timing with the user.

On completion or interruption, stop only unneeded jobs you started and remove only your own unused temporary files. Leave uncertain resources alone. Check that prior work remains available, the requested output works and temporary jobs are gone.

For example, keep the user's preview running while testing a second server. Stop the second server after testing and open the export. If the user requested a live demonstration on the second server, verify it, leave it running and explain how to stop it.
