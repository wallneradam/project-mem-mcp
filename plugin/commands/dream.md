---
description: Consolidate and reorganize project memory
allowed-tools: Agent, Read, Glob, Bash(mkdir:*), mcp__*__get_project_memory, mcp__*__set_project_memory
---

Run the **`project-mem:dream`** skill (use the full plugin-namespaced name, not bare `dream`) to consolidate the project's MEMORY.md file.
This can be triggered manually at any time, regardless of file size or last consolidation time.

Follow the skill's subagent prompt template EXACTLY:

- **No `model:` parameter** on the Agent call — it overrides the pinned `claude-sonnet-5` and runs consolidation on expensive Opus.
- **No extra instructions of your own.** Do not add "be conservative", "preserve in full", "don't drop anything" or a restatement of the consolidation rules — the subagent already has them, and your prose outranks them, which is exactly how dreams end up compressing ~5% instead of doing their job.
- If this session wrote something into MEMORY.md that must survive untouched, list it as pointers in the template's `## Preserve verbatim — added or revised in this session:` field. That field is the only sanctioned place for it.
