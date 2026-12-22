---
type: contract
status: active
---
# Determine permission for a proposed task

## Inputs
- Working (this run) `../02_handoffs/RUN_STATE.md`
- Reference (every run) `charter.md`
- Reference (every run) `gates.md`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Classify the action and find its gate.
3. Record a decision with the affected version and owner.

## Outputs
- [Decision register](../02_handoffs/DECISIONS_LOG.md)

## Check
Human check / quality gate — The operator matches the proposed action to an explicit authority row and records its limit.
