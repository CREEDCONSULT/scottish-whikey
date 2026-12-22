---
type: contract
status: active
---
# Start the visual kit

## Inputs
- Working (this run) `../05_identity/output/sw-e001.md`
- Working (this run) `../06_production/output/sw-e001.md`
- Reference (every run) `kickoff.md`
- Reference (every run) `manifest.md`
- Reference (every run) `../01_governance/schema.md`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Match a slot to actual prerequisite evidence.
3. Use the prompt in a fresh execution context and keep media out of Run 1.

## Outputs
- [Execution prompt](prompt.md) and per-slot targets in the manifest.

## Check
Human check / quality gate — The owner can identify the first eligible asset and every blocked identity dependency.
