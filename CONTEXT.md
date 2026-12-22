---
type: contract
status: active
---
# Operate the Scottish Whiskey pipeline

## Inputs
- Working (this run) `02_handoffs/RUN_STATE.md`
- Working (this run) `02_handoffs/OPEN_TASKS.md`
- Reference (every run) `AGENTS.md`
- Reference (every run) `01_governance/charter.md`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Select the contract for the current job in the router.
3. Read only its listed inputs. Work in sequence and apply its check before advancing.

## Outputs
- [Run journal](02_handoffs/RUN_LOG.md) and the selected stage’s output record.

## Check
Human check / quality gate — The operator follows the selected output back to a passing check for its own version.

## Episode sequence

- [Intake](00_intake/CONTEXT.md)

- [Qualify a story or sponsor brief](03_research/CONTEXT.md)
- [Choose the narrative and offer](04_editorial/CONTEXT.md)
- [Specify brand and character continuity](05_identity/CONTEXT.md)
- [Prepare shots and inspect assets](06_production/CONTEXT.md)
- [Package, distribute and verify receipt](07_release/CONTEXT.md)
- [Measure response and select a revision](08_measurement/CONTEXT.md)
- [Preserve a version and test restoration](09_archive/CONTEXT.md)
