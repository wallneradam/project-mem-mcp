---
name: dream
description: Consolidate project MEMORY.md on request or automatically when the project memory hook emits DREAM_NEEDED.
---

# Dream

When the hook emits DREAM_NEEDED, run this skill in the current session for the project in that message. On manual invocation, use the current project root unless the user specified another. Manual invocation runs regardless of memory size or age.

Read [the shared consolidation protocol](../../agents/dream-consolidator.md). Apply its memory reading, retention, and writeback rules in the current session. Use applicable AGENTS.md and CLAUDE.md files as project guidance. Preserve the durable entries added or revised in this session. Treat the protocol's caller fields as inputs you already have in the current session.

Load memory through get_project_memory and paginate when necessary. Use update_project_memory for small revisions and set_project_memory for substantial consolidation. Set bump_last_dream to true on each consolidation write. Report the result briefly.
