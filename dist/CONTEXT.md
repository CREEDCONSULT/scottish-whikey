---
type: contract
status: active
---
# Package an audited Run 1 workspace

## Inputs
- Working (this run) `../02_handoffs/RUN_STATE.md`
- Reference (every run) `../_tools/package.py`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. Stage reviewed source changes. Run `python3 -I _tools/package.py` from root.
3. Run `python3 -I _tools/package.py --verify` to compare members and audit an isolated extraction.

## Outputs
- `scottish-whiskey-icm-run1.zip` • excludes its own bytes, Git metadata and temporary files.

## Check
Human check / quality gate — Operator confirms CRC, member list, byte equality, extracted audit and digest.
