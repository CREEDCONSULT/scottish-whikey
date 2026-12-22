---
type: rule
status: active
---
# Recover work and preserve history

## Transfer across runners
Codex, ChatGPT, Astra, Gemini and Claude read the same files. Read state then queue before work. Compare HEAD, clean status and the log. Match task ID, input revisions, outputs, unresolved gates and actual spend. One writer per item. If a tool died after writing, validate existing bytes and look up side-effect receipts before retrying. Do not replay a completed operation. Append an incident on divergent versions and reconcile the two edits in a fresh revision.

## Commit discipline
At each numbered build stage run the named checks, record results and UTC paths, update state and task markers, inspect staged changes for secrets and unintended files. Execute `git add -A && git diff --cached --check && git commit -m "run1(stage): summary" && git push` with real stage and summary. Verify the branch ref. Record prior commit in the next checkpoint. On network failure preserve local commits, mark remote work blocked and continue independent files. On rights or validation failure stop the affected branch and write the reason. Revert a published change with a new corrective commit. Never force-push.

## Remote recovery R01–R04
1. Check exact [destination](https://github.com/CREEDCONSULT/scottish-whikey.git) using authenticated repository metadata and `git ls-remote --symref https://github.com/CREEDCONSULT/scottish-whikey.git HEAD 'refs/heads/*'`. A failed request says nothing about emptiness. Clone to a separate folder. Read any remote state and queue first, then inventory paths, default branch, rules, history and case collisions.
2. With an empty remote, preserve the local chain and push main normally. With existing history, branch from its tip, compare file ownership, integrate the local commits in order without overwriting conflicting files. Respect protected branches. Run all checks after integration. Verify staged checkpoint visibility. Unblock R02–R04 in order as the dependencies pass.
3. Update handoffs, set the completion marker for the candidate final revision, regenerate and test distribution. Commit and push. Confirm published HEAD equals the candidate and the downloaded archive matches. If verification fails, reopen the queue immediately and restore a blocked state. Use the published ref as the final receipt.
4. During recovery retain earlier log entries. Never embed passwords or tokenized remote URLs. Keep the supplied recovery bundle until a clean checkout verifies.

## Mandatory transition after R04
Use `python3 -I _tools/run1_gate.py` in the clean Run 1 checkout. If Git transport is unavailable, verify the same checks through authenticated GitHub reads of the exact published main revision, including tree and archive identity. An inaccessible remote, mismatched revision or missing evidence keeps the transition closed. When all four checks pass, continue immediately under the owner’s Phase 2 instruction. Update the shared state and append the manifest queue then. Preserve the immutable Run 1 commit and distribution bytes.
