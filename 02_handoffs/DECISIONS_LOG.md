---
type: decisions
status: tracking
---
# Decisions and review points

- [ASSUMPTION] A / Use an isolated local main until the exact remote is readable. Never infer an empty repository from a 404. Preserve any remote history and compare paths before integration.
- [ASSUMPTION] A / Use the GitHub-verified snapshot for the methodology. The 2026-12-22 Scottish Whiskey Founder Handbook v1.0 informs the pilot. Exclude private archives, source likenesses and client data from Git.
- [ASSUMPTION] A / Checkpoints carry the preceding committed SHA. Use the Git ref as the authoritative enclosing revision. Log push receipts in the following checkpoint to avoid recursive writes.
- [ASSUMPTION] A / Keep an offline recovery bundle separate from the deployment ZIP. Package all tracked workspace files except the archive itself.
- [ASSUMPTION] C / Use The Meeting as an uncommissioned pilot. Namespace episodes SW-E to distinguish persona SW-001. Hold production while identity evidence is missing.
- [ASSUMPTION] D / Preserve Dante’s appearance with a distinct wardrobe and delivery. Neutral English performance for planning. Review accent, wardrobe, palette, public naming and commercial clearance before locking the brand.
- [ASSUMPTION] D / Use private external references and no paid generation by default. Slot file names describe prospective Run 2 outputs. They are neither live inputs nor existing assets.

- 2026-12-22T11:53:20Z | R02 | Native transport TLS verification failed. Used authenticated connector, compared file tree IDs and checked published blobs. Remote SHA is canonical. Local SHA is a recovery identifier.
