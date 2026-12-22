---
type: decisions
status: tracking
---
# Decisions and review points

- [ASSUMPTION] A / Use an isolated local main until the exact remote is readable. Never infer an empty repository from a 404. Preserve any remote history and compare paths before integration.
- [ASSUMPTION] A / Use the GitHub-verified snapshot for the methodology. The 2026-12-22 Scottish Whiskey Founder Handbook v1.0 informs the pilot. Exclude private archives, source likenesses and client data from Git.
- [ASSUMPTION] A / Checkpoints carry the preceding committed SHA. Use the Git ref as the authoritative enclosing revision. Log push receipts in the following checkpoint to avoid recursive writes.
- [ASSUMPTION] A / Keep an offline recovery bundle separate from the deployment ZIP. Package all tracked workspace files except the archive itself.
