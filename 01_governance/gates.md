---
type: rule
status: active
---
# Decide whether work advances

Use the most restrictive applicable row. A planning pass means a useful next-stage specification exists. It grants no permission to generate or publish.

| Gate | Evidence to examine | Decision and repair |
|---|---|---|
| G0 Intake | Audience, single objective, source, relationship, owner | Editor removes unsupported statements or holds the claim |
| G1 Canon | Approved likeness and adaptation rights, visual direction, reference ID | Founder signs exact reference version. Keep face-dependent items blocked if unavailable |
| G2 Production | Scope, intended placements, licensing and actual spend vs cap | Producer stops unapproved costs. Simplify or substitute an authorized technique |
| G3 Review | Actual artifact version and source cards | Reviewer scores the cut. Regenerate only affected shots and invalidate dependent exports |
| G4 Delivery | License window, disclosure, approval receipts, version digest | Founder and required client approver inspect exact deliverable. Hold conflicting rights |
| G5 Observation | Platform receipt, timestamp, native metric definitions | Analyst rejects unsupported comparisons and schedules matched capture |
| G6 Close | File inventory, receipts, expiry, tested recovery | Custodian restores a sample and compares its digest |

## Cut assessment
Score 0–5 per criterion. Zero means absent or wrong, three means intelligible with visible defects, five means correct across all relevant frames. Identity 25, story 20, movement 15, product accuracy 15, sound and captions 15, rights and disclosures 10. Sum weight × score / 5. For silent or unbranded pieces score accuracy of depicted props and intentional silence. A proposed 90/100 minimum applies to finished cuts. A missing permission, false claim, distorted logo, visible personal data, absent required disclosure or broken playback always blocks. Still assets use their slot tests.

## Done
A reviewer records artifact ID, revision, decision, UTC and evidence. A nonhuman check writes a sibling `check.md` starting with `pass` or `fail: reason`. Isolate each generation attempt so one verdict cannot certify another. A human signs the review record. Failed checks stop downstream use of that version. Planning records may describe subsequent steps while actual delivery remains on hold.
