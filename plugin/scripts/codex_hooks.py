"""Adapt project memory hooks to Codex event inputs and outputs."""

import json
import sys
import tempfile
from pathlib import Path
from uuid import UUID

from check_dream import dream_needed


SAVE_RULES = (
    "Persist durable project architecture, decisions, and gotchas via "
    "update_project_memory as you discover them. Keep personal preferences, "
    "secrets, and transient status out of project memory. Prepend a concise "
    "dated Recent Sessions entry after non-trivial work. Use the MCP tools "
    "for all MEMORY.md writes."
)


def context(event: str, message: str) -> None:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": event,
        "additionalContext": message,
    }}))


def main(action: str, event: dict) -> int:
    if action == "prime":
        context("SessionStart", SAVE_RULES)
        return 0

    try:
        session_id = UUID(event.get("session_id", ""))
    except (ValueError, TypeError, AttributeError):
        return 0

    marker = Path(tempfile.gettempdir()) / f"project-memory-codex-{session_id}"
    if action == "guard":
        if not marker.is_file():
            print("Only the main session may write project memory. Report discoveries to the parent.",
                  file=sys.stderr)
            return 2
        return 0

    if action == "read":
        try:
            marker.touch(exist_ok=False)
        except FileExistsError:
            return 0
        project_dir = event.get("cwd")
        if project_dir:
            context("UserPromptSubmit", f"{SAVE_RULES}\n\n"
                    f"Before starting work, load project memory with get_project_memory "
                    f"for {project_dir}. If it exceeds the token budget, use head_only "
                    "and paginate. A missing memory file is normal for a new project.")
    elif action == "dream":
        tool_input = event.get("tool_input")
        project_dir = tool_input.get("project_path") if isinstance(tool_input, dict) else None
        if isinstance(project_dir, str) and Path(project_dir).is_absolute():
            size = dream_needed(project_dir)
            if size is not None:
                context("PostToolUse", f"DREAM_NEEDED: project memory at {project_dir} "
                        f"is {size} bytes. Run the plugin's dream skill now for that project.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], json.load(sys.stdin)))
