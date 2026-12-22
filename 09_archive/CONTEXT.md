---
type: contract
status: active
---
# Preserve a version and test restoration

## Inputs
- Working (this run) `../08_measurement/output/sw-e001.md`
- Reference (every run) `method.md`
- Reference (every run) `../01_governance/gates.md`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Identify what can close and what must be retained as pending.
3. Trace the planning record to the originating brief and capture next review.

## Outputs
- [Pilot planning record](output/sw-e001.md) and its [verdict](output/check.md).

## Check
Human check / quality gate — Custodian can restore the record chain and distinguish a held plan from a published release.
