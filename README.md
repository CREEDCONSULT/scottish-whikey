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
