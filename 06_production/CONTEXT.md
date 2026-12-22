---
type: contract
status: active
---
# Prepare shots and inspect assets

## Inputs
- Working (this run) `../05_identity/output/sw-e001.md`
- Reference (every run) `method.md`
- Reference (every run) `../01_governance/gates.md`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Translate the selected look into ordered shots and fallbacks.
3. Mark assets requiring authorization and identify the first possible failure.

## Outputs
- [Pilot planning record](output/sw-e001.md) and its [verdict](output/check.md).

## Check
Human check / quality gate — Producer checks contiguous time ranges, interaction risks, fallback and permission for each shot.
