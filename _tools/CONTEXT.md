---
type: contract
status: active
---
# Check the working tree

## Inputs
- Working (this run) `../AGENTS.md`
- Reference (every run) `links.py`
- Reference (every run) `index.py`

Load only these inputs. Skip unrelated campaigns, prior versions and raw media.

## Process
1. Stop on a missing input or failed upstream check. Record the affected ID.
2. From root run `python3 -I _tools/links.py`.
3. Use `python3 -I _tools/index.py 01_governance` to rebuild the governance catalog.

4. Run `python3 -I _tools/audit.py` to check contracts, cursor, chain and asset dependencies.
5. Run `python3 -I _tools/test_run1.py` in a pristine Run 1 checkout to test failure paths.
6. Follow the [distribution contract](../dist/CONTEXT.md) after staging.

## Outputs
- [Governance catalog](../01_governance/_index.md) and recorded validation result.

## Check
Human check / quality gate — Operator verifies zero broken paths and an index rebuilt from headings. Upstream scripts retain their [license](LICENSE).
