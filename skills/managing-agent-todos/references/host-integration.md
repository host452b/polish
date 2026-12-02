# Host Integration Recipes (`managing-agent-todos`)

Mount `scripts/todo_engine.py` (pure Python 3.10+ stdlib, zero pip dependencies) in three ways depending on whether you control the host agent runtime.

## 1. Universal `stdio` MCP Server (Devin CLI, Claude Code, Codex, Cursor, Windsurf, OpenCode, Zed)

Expose `todo_write` and `todo_read` as native JSON-Schema tools so models invoke structured tool calls without spawning visible `bash` scripts on every step:

```json
{
  "mcpServers": {
    "agent-todos": {
      "command": "python3",
      "args": [
        "/abs/path/to/managing-agent-todos/scripts/todo_engine.py",
        "--state-dir",
        ".agent-todos",
        "mcp"
      ]
    }
  }
}
```

- Auto-approve `mcp__agent-todos__todo_write` and `mcp__agent-todos__todo_read` in your client's `permissions.allow` list because both mutate only `.agent-todos/<session>__<agent>.json`.
- Add `.agent-todos/` to your global `.gitignore` (`~/.config/git/ignore`) so runtime state never pollutes commits.

## 2. Lifecycle Hooks (`Stop` Completion Gate + `PostCompaction` Recovery)

Wire `todo_engine.py hook` into `.devin/hooks.v1.json` or `.claude/settings.json` so the agent cannot silently exit mid-plan or forget remaining items after context compaction:

```json
{
  "Stop": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": "python3 /abs/path/to/managing-agent-todos/scripts/todo_engine.py --state-dir .agent-todos hook"
        }
      ]
    }
  ],
  "PostCompaction": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": "python3 /abs/path/to/managing-agent-todos/scripts/todo_engine.py --state-dir .agent-todos hook"
        }
      ]
    }
  ]
}
```

### Why `PostCompaction` injects at the tail instead of `system`

`hookSpecificOutput.additionalContext` appends `<todo_state>` at the conversation tail after compaction rather than mutating the top-level `system` prompt, preserving 100% byte-prefix Prompt/KV-Cache reuse across turns.

## 3. Custom Python / TypeScript Agent Harness Integration

Import `todo_engine` directly or invoke the CLI in your tool dispatcher:

```python
from pathlib import Path
from todo_engine import TodoStore, evaluate_lifecycle_hook, render_todo_tree

store = TodoStore(Path(".agent-todos"))

# Tool handler for `todo_write`
state = store.update(session_id, tool_args, agent_id=agent_id, step=turn_index, require_evidence=True)
tool_output = render_todo_tree(state)

# Before accepting `tool_calls == []` as final completion:
gate = evaluate_lifecycle_hook({"hook_event_name": "Stop", "session_id": session_id, "stop_hook_active": False}, store)
if gate.get("decision") == "block":
    inject_tool_or_user_feedback(gate["reason"])
```
