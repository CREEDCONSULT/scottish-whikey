---
type: guide
status: active
---
# Scottish Whiskey • operator guide

Start a continuation by reading [state](02_handoffs/RUN_STATE.md) and then [queue](02_handoffs/OPEN_TASKS.md). Select the earliest active or pending task. A checked task is immutable history. A new defect gets a new correction entry. See [recovery](01_governance/continuity.md).

## Run 1
Follow [routes](AGENTS.md) from the repository root. Use Python 3.10+ with the standard library. Execute each contract in order, edit its Markdown result, then apply its check. The reference pilot is a planning exercise. The [boundary](01_governance/charter.md) defines what may leave this run.

## Run 2
Use the Run 2 row of the router. Read its kickoff and copy the execution prompt into a fresh session with this checkout. Preserve the Run 1 baseline as a separate Git revision. Start from the first unsatisfied dependency.

## Local checks
Run `python3 -I _tools/links.py`. Use the [tool guide](_tools/CONTEXT.md) for validation and packaging. To recover from the companion Git bundle, clone it into an empty directory with `git clone scottish-whiskey-run1.bundle sw-recovery`. Inspect the recorded handoffs before configuring the exact target as origin. ZIP users can validate directly after extraction.

## Copy a unit
Run `python3 -I _tools/new_episode.py SW-E002 00` for an unused episode. Replace the new intake’s example source with a real commission. Complete its fields, submit for review and record the decision. After approval set the record status to approved and write a sibling verdict with pass on its first line. Use the same command with 03, then 04 through 09 one at a time. Each call checks the prior record and refuses to overwrite. A human still verifies signed evidence. The audit and packaging scripts target the Run 1 baseline. Keep later work in its own revision.
