# Proposal and receipt contract

Keep these private. Use a JSON record or an equivalent structured document the host can read reliably. This is an agent workflow contract, not a bundled API client or a mechanical enforcement sandbox.

## Proposal envelope

- A unique proposal ID and revision; creation time; profile version.
- Exact provider, account/tenant and target mailbox.
- Approved read scope and whether rows represent messages or explicit sets of messages.
- A numbered review table and the concrete operations for each row.
- The member's actual approval message/reference, named rows and approved revision, recorded only after they approve. Do not manufacture an approver field to make a proposal look authorized.

## Each row

- Stable row ID and exact provider message IDs. Include thread/conversation IDs and the exact member-message list when grouping.
- A short subject or redacted summary, current location and deep link when the tool provides one.
- The original labels/categories, folder ID, read state, human flags/stars, relevant content fingerprint and provider version tokens when available. Capture thread membership and latest-message time so a new reply invalidates a stale recommendation.
- Proposed work stage, topic, owner, destination and any date, with uncertainty, a short reason and the evidence supporting completion or an outstanding next step.
- Critical/review-only status. Such rows are not eligible for ordinary bulk application.
- Exact provider operations, in order, using verified destination/label IDs. Enumerate removals as well as additions. Explicitly show Inbox removal and whether the whole thread is affected. No implicit changes to read state, stars, flags or dates.

A compact human view might be:

| Row | Subject | Proposed change | Why | Review |
|---|---|---|---|---|
| 1 | Delivery confirmation | Move to 90 Filed / Orders; add Orders topic | Delivery confirmed; no open request in later replies | Approve or correct |
| 2 | Supplier estimate | Keep in Inbox; add 20 Waiting label | Our question was sent; reply still missing | Approve or correct |

These are fictional, provider-dependent illustrations, not observed email. A generated reason is not evidence by itself. Show a source message/date for actual recommendations.

## Applying partial feedback

"Rename Reading" changes the setup draft; it does not approve rows. "Rows 1 and 3 look right" is a review judgment; ask whether to apply those exact rows if application intent is unclear. "Apply rows 1 and 3 in proposal P, revision 2" authorizes only those rows, provided they have not changed and the tool has the required permissions.

A rewritten rule or changed destination invalidates approval for the affected rows. Show them again. Do not infer approval for unmentioned rows or later mail.

## Revalidation and receipt

Immediately before a write, re-read the message and relevant thread. Compare the captured facts, not merely the display subject. Any relevant change means skip and refresh. Preserve concurrent human work. Provider calls and the agent's pre-read are not universally atomic; use actual documented concurrency support where possible.

Record each completed operation before attempting the next one. A receipt contains:

- Proposal/profile versions, account, row and approval reference.
- Original state and exact attempted operations.
- Provider responses, original/new message IDs, final state and timestamp.
- `verified`, `skipped`, `partial` or `failed`, with an explanation.
- Enough original state for a future reviewed reversal.

A successful request is not verified success until the mailbox readback matches the intended folder and labels/categories and preserves read state and human signals. If a call times out after submission, inspect current state before retrying. Stop the remaining batch on failure or mismatch. Do not automatically roll back over a person's later edits.

Report the outcome plainly and keep the mailbox on demand. Fresh-sample calibration and explicit human approval are required before proposing a separate automation project.
