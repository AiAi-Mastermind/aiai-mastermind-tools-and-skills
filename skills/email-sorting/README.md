# Email Sorting

A business-neutral skill for organizing email around the way you work. Keep using Gmail or Outlook and talk directly to your AI assistant.

The first run asks about your workflow, reads a small email sample with your permission, recommends folders and categories, and learns from your corrections. It creates the approved structure when your connected tools support writes. Each sorting batch is proposed for human review before anything moves.

The starting stages are **10 Action**, **20 Waiting**, **30 Reading** and **90 Filed**. You can change the names, reuse your existing setup and choose topics and reference folders that fit your business.

## What you need

An agent that loads Agent Skills, such as Claude Code or Codex, and your own authorized email connection. Gmail/Google Workspace and Outlook/Microsoft 365 have provider guides. Other providers use the same consultation with a capability check. This package contains instructions and a local workspace initializer, not an email login service or a standalone mail client.

A read-only connection is enough for analysis and recommendations. Creating folders/categories and applying sorting need a write-capable tool and your separate approval. A web-chat mail connector may support reading only; uploading this skill does not give it new permissions. No paid classifier, fixed model, model router or additional app is required.

## Install

Download this skill folder or clone the [community repository](https://github.com/AiAi-Mastermind/aiai-mastermind-tools-and-skills). Copy the **whole** `email-sorting` folder into your agent's skills directory, such as `~/.claude/skills/` for Claude Code or `~/.codex/skills/` for Codex. If an existing version is installed, have your agent preserve private configuration and review the update instead of overwriting it blindly.

A ZIP containing the skill folder is also provided here. For agents that accept skill ZIP uploads, use that package and then verify which mail tools the host actually exposes.

Then start a fresh agent session and say:

> Use the email-sorting skill to set up my email workflow. Ask which account and what you can inspect, review an agreed sample read-only, and recommend folders and categories for my business. Let me correct your recommendations. Create only the setup I approve, and ask separately before sorting any mail.

The agent follows [SETUP.md](SETUP.md). Your account details, rules, samples, approvals and receipts stay in a separate private local workspace. Do not put them into this shared folder or repository.

## Use it afterward

- "Propose how to sort my next 15 conversations. Don't change anything yet."
- "In proposal P, revision 2, apply only rows 1, 3 and 5."
- "That work is still open. Update my rule and show me the revised proposal."

The skill does not send, reply, draft, delete or change read state. It does not enable scheduled runs, server rules or automatic filing. There is no universal accuracy claim: review the pilot on your own fresh emails and keep checking decisions that could hide unfinished work.

MIT license, as provided by the repository's [LICENSE](LICENSE).
