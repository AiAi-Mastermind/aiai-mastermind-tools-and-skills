# Gmail and Google Workspace

Use the member's authorized tool and its current help. When the host requires `gog`, use `gog`; do not replace it with raw API calls or a different connector. The examples below were checked against gog v0.44.0. CLI availability does not mean an account is authenticated.

## Read-only discovery

With gog, list connected account identities using `gog auth list`, without printing token material. Confirm the chosen account with the member. Always pass the explicit account; never rely on a default when more than one exists. Verify current syntax before use:

```sh
gog gmail --help
gog -a 'member@example.invalid' --readonly --json gmail labels list
gog -a 'member@example.invalid' --readonly --json gmail search 'in:inbox newer_than:30d' --max 15
gog -a 'member@example.invalid' --readonly --json gmail thread get 'THREAD_ID'
```

Addresses and IDs here are placeholders, not configured accounts. Adjust the query to the approved dates, locations and exclusions. Count unique conversations across queries and stop at the agreed sample cap. Do not use `--all` to bypass it. Fetch only related replies in the approved scope; do not download attachments. Use a tool path that preserves unread state.

`gmail.readonly` is suitable for discovery. `gmail.labels` manages label definitions but does not by itself grant message sorting. Applying labels normally needs `gmail.modify`, which also permits more than sorting, including sending. Do not describe it as a no-send OAuth scope. Where available, combine a no-send runtime guard, command allowlist and a read-only runtime flag during discovery. The skill's instructions are not an OAuth security boundary. Obtain authorization before changing scopes. See [Google's scope reference](https://developers.google.com/workspace/gmail/api/auth/scopes).

## Approved structure

Use USER labels, for example `10 Action`, `20 Waiting`, `30 Reading`, `90 Filed`, and member-approved topic labels such as `Topic/Finance`. Reference children can be `90 Filed/Finance`. These examples are optional, not required categories.

Inventory existing exact names and IDs first. Reuse matching labels. For a nested hierarchy, create the parent and child labels separately and read back their IDs. Do not use reserved SYSTEM names for custom labels.

Only after approval of the setup plan:

```sh
gog -a 'member@example.invalid' --gmail-no-send --json gmail labels create '10 Action'
```

Repeat only for approved missing labels. Setting up names does not approve sorting existing mail.

## Approved sorting

Prefer message-level operations, even when the review table groups messages into conversations. For each approved message, compute the exact label delta: add the reviewed stage/topic labels; remove only conflicting skill-managed stage labels. Preserve unrelated labels, stars, importance and UNREAD.

A label does not move mail out of Inbox. `INBOX` removal is archiving and must appear explicitly in the reviewed row. Default to keeping Inbox membership until the member chooses otherwise. A child label does not automatically apply the parent's label; add both only if the approved mapping calls for both.

Gog supports message label changes through `gmail batch modify`; check `--help`. Use a one-message operation initially so verification and failure handling remain precise. Literal names containing commas should use repeated `--add-label` / `--remove-label` flags instead of a comma-separated string. After approval, a typical operation is:

```sh
gog -a 'member@example.invalid' --gmail-no-send --json gmail batch modify 'MESSAGE_ID' --add-label 'LABEL_ID'
```

Thread-level modification affects all existing messages in the conversation. New replies do not inherit that modification. If using a thread operation, recheck the full member-message list and obtain approval for that exact scope. Mixed or newly changed threads need a refreshed proposal.

Store message IDs, thread IDs, per-message label IDs, relevant content/thread fingerprints, history ID when exposed and human signals before writing. Re-read before each change and verify afterward, including unchanged UNREAD status. Gmail label modification has no transaction covering the whole consultation; a recheck cannot guarantee no concurrent activity between calls. Stop on a mismatch. These details follow [Google's label semantics](https://developers.google.com/workspace/gmail/api/guides/labels).
