---
type: contract
status: active
---
# Package, distribute and verify receipt

## Inputs
- Working (this run) `../06_production/output/sw-e001.md`
- Reference (every run) `method.md`
- Reference (every run) `../01_governance/gates.md`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Map deliverables and disclosures to placements.
3. Distinguish readiness from a real channel receipt.

## Outputs
- [Pilot planning record](output/sw-e001.md) and its [verdict](output/check.md).

## Check
Human check / quality gate — Release owner holds any variant without its matching evidence and records the exact cause.
