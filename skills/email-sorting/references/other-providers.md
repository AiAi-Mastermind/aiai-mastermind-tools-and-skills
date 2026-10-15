# Other email providers

The classification and feedback process can work with another provider, but folder writes require that provider's authorized tooling. Do not assume Gmail label semantics or Microsoft category semantics apply.

Verify account identity and read-only behavior first. Inventory existing folders/tags and document which operations are actually available. Map the business's approved stages and topics to native features. If there are no categories, propose stage folders with a small reference hierarchy rather than pretending category support exists.

For an IMAP-based tool, explicitly verify that reading content does not mark it seen, that identifiers remain meaningful after moves, and that the tool can move without using a delete/expunge workaround. Do not construct copy/delete sequences under this skill. If these guarantees are missing, stay read-only and give the member manual sorting instructions.

A read-only export supplied by the member can support recommendations and calibration. It cannot prove current mailbox state or authorize changes to live messages. Never use stale exported IDs as a live apply plan.

Use the provider's current official documentation and the host's approved connection method. Do not install a new integration or collect credentials just to avoid reporting a missing capability. Say which part works, which part is manual, and what would be needed for an approved direct connection.
