# Outlook and Microsoft 365

Use the member's already authorized Microsoft mail connector, organization CLI or Microsoft Graph client. There is no assumed universal `m365` command or bundled login. Inspect the actual tool schema or help; do not invent commands. Prefer the host's approved direct tools over browser automation.

## Verify the target and capabilities

Confirm the tenant/account and exact mailbox. `/me` means the signed-in user, not a shared mailbox. For an authorized shared mailbox use its explicit `/users/{mailbox-id-or-UPN}` target and verify delegated access. Never silently substitute the signed-in user's Inbox.

Read-only discovery normally needs message-read access, such as `Mail.Read`; message/folder mutations require write access such as `Mail.ReadWrite`. Shared access and tenant consent must match the actual mailbox. Creating master categories separately needs `MailboxSettings.ReadWrite`. If category access for a shared mailbox is unavailable, do not create the category in the wrong user's master list. Offer an approved folder-only design or a manual category-setup step.

Verify separately: folder listing/creation, message reading/modification/move, category listing/creation and readback. Do not request `Mail.Send` for this skill. If the connector is read-only, complete the recommendation and manual checklist instead.

## Discovery and approved setup

The following are Graph v1.0 operation shapes for a client the member already authorizes, not shell commands or permission to execute them. Replace `/me` with the verified `/users/{mailbox}` prefix where appropriate.

| Operation | Shape |
|---|---|
| List root folders | `GET /me/mailFolders` |
| List children | `GET /me/mailFolders/{folder-id}/childFolders` |
| Read bounded folder sample | `GET /me/mailFolders/{folder-id}/messages?$top=15` |
| List master categories | `GET /me/outlook/masterCategories` |
| Create approved root folder | `POST /me/mailFolders` with `displayName` |
| Create approved child folder | `POST /me/mailFolders/{parent-id}/childFolders` with `displayName` |
| Create approved category | `POST /me/outlook/masterCategories` with `displayName` and a valid color preset |

Honor the sample cap across pagination and retrieve all pages needed to inventory folder/category names, without confusing the two limits. Expand nested folders by parent ID. Use minimal message fields, then fetch relevant content only within the sample permission.

Recommend stage folders or an explicitly chosen category-based design that keeps Inbox mail in place. If using folders, `90 Filed` can contain a few approved reference children. A slash-delimited display name does not create a hierarchy; create real parent/child folders. Store every verified object ID, full path and category name in the private profile. Folder-creation and category-creation approval is separate from email sorting approval.

Sources: [folder organization](https://learn.microsoft.com/en-us/graph/outlook-organize-messages), [root folder creation](https://learn.microsoft.com/en-us/graph/api/user-post-mailfolders?view=graph-rest-1.0), [child folders](https://learn.microsoft.com/en-us/graph/api/mailfolder-post-childfolders?view=graph-rest-1.0), [master category creation and permissions](https://learn.microsoft.com/en-us/graph/api/outlookuser-post-mastercategories?view=graph-rest-1.0).

## Approved message changes

Snapshot the message ID, internetMessageId, conversationId, parentFolderId, categories, flag, isRead, lastModifiedDateTime and changeKey/ETag when exposed, plus relevant content and thread membership. Include the same ID preference throughout a run. Ordinary message IDs can change after a move; use returned IDs for readback. `Prefer: IdType="ImmutableId"` supports stable IDs within the same mailbox when the client can request it. It is not a promise across archive mailboxes or export/import. See [immutable IDs](https://learn.microsoft.com/en-us/graph/outlook-immutable-id).

For an approved category change, `PATCH /me/messages/{message-id}` with a `categories` array. Build it from the current categories plus approved additions, minus explicitly managed removals. That array replaces the property's value, so do not overwrite unrelated categories. Omit `isRead`, `flag`, `importance` and other properties unless the exact additional change was reviewed. See [message updates](https://learn.microsoft.com/en-us/graph/api/message-update?view=graph-rest-1.0).

For an approved move, `POST /me/messages/{message-id}/move` with `destinationId`. Moving to Action, Waiting or a reference folder removes that message from its current folder, including Inbox. Show that effect in the proposal. A conversation ID does not turn a message move into a conversation-wide move. See [message move](https://learn.microsoft.com/en-us/graph/api/message-move?view=graph-rest-1.0).

Use the provider's conditional-write support when the actual operation and client support it. Do not assume a version token makes every endpoint conditional. Without a documented guarantee, pre-read, keep the pilot small and read back. A category patch followed by a move is two operations, not an atomic transaction. Record each response immediately; on partial failure, stop, inspect actual state and reconcile before another attempt. Verify destination, categories, flags and read state against the approved result.
