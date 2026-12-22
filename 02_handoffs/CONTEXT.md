---
type: contract
status: active
---
# Resume an interrupted run

## Inputs
- Working (this run) `RUN_STATE.md`
- Working (this run) `OPEN_TASKS.md`
- Reference (every run) `../01_governance/continuity.md`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Compare recorded checkpoint to Git and any receipts.
3. Resume one task, append its evidence and advance the cursor.

## Outputs
- [Journal](RUN_LOG.md), [state](RUN_STATE.md), [queue](OPEN_TASKS.md)

## Check
Human check / quality gate — The receiving agent matches the next ID to the first active or pending checkbox and confirms the prior output exists.
