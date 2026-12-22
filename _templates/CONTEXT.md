---
type: contract
status: active
---
# Create a repeatable work item

## Inputs
- Working (this run) `../00_intake/request.md`
- Reference (every run) `../01_governance/schema.md`
- Reference (every run) `_index.md`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Find the closest shape by type. Copy into the destination and set identifiers.
3. Resolve all links relative to the copy and fill only evidenced values.

## Outputs
- An editable record at its stage destination. Keep these originals blank.

## Check
Human check / quality gate — Operator confirms a new destination and all required fields before promotion.
