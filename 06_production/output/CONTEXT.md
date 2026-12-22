---
type: contract
status: active
---
# Inspect the production planning record

## Inputs
- Working (this run) `sw-e001.md`
- Reference (every run) `../method.md`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Compare the record to the parent contract. Preserve the input link.
3. Record a verdict for this revision only.

## Outputs
- [Verdict](check.md) beside the editable record.

## Check
Human check / quality gate — Producer checks contiguous time ranges, interaction risks, fallback and permission for each shot.
