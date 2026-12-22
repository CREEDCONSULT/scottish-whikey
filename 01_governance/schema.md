---
type: rule
status: active
---
# Metadata contract and copy rules

All authored product records use YAML frontmatter with one key per line. Use quoted UTC strings, UTF-8, relative links and lower-case kebab-case filenames. IDs stay stable across revisions. Machine verdicts begin with the ICM verdict line. Generated indexes, runner pointers, router, code and binary payloads use their native syntax. The editable sidecar carries media metadata.

## Records
Each copied template supplies type-specific fields. Fill nulls with evidence or state a reason in the body. Keep status draft while any required value is absent. Use a positive integer revision. A planning-record carries episode, phase and planning status. For a new episode copy the [stage record](../_templates/stage.md) into a separate episode directory in each stage’s output. Copy the [contract](../_templates/contract.md) alongside and replace the upstream path with the prior record’s exact path. Use a separate check per episode. The flat SW-E001 example is the first pilot only.

## Asset lifecycle
An asset ID is the manifest key. Version 1 has exactly the listed paths. Copy the [card](../_templates/asset.md) before work. Use the adjacent per-version folder for its [gate](../_templates/qa.md) and check. A later version gets a new v02 folder and references the prior immutable card. Use a separate review decision for every changed digest.

| Status | Necessary evidence |
|---|---|
| planned | Slot exists in manifest, no card yet |
| draft | Card identifies slot, owner, version and intended inputs |
| blocked | Named unmet prerequisite and next action |
| review | Artifact exists, technical fields filled, rights evidence and reviewer requested |
| approved | Matching SHA-256, passed check and named human approval with UTC and scope |
| superseded | Replacement ID and revision. Retain original evidence |

A failed check overrides any approval until repaired in a new version. Missing evidence never defaults to approved. Keep prompts free of credentials, private URLs and raw likeness data. Store a reference ID for sensitive permissions. Dates use UTC ISO 8601. Dimensions use pixels or vector viewBox. For handmade files record editor and version, omit generator-only settings with rationale. Positive costs require actual authorization and currency. For all slots record dependency IDs with their exact approved revisions. No imagery belongs to Run 1.
