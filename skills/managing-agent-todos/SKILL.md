---
name: managing-agent-todos
description: "Use when building, wiring, or running a structured, anti-drop task checklist across any coding agent or custom harness, especially when tasks span 3+ steps, batch item counts must be verified before completion, context compaction wipes in-flight plans, or an agent lacks a native todo_write tool (通用 Agent 待办状态机、防漏项与假完成门禁、MCP/Hook 进度树). For scanning unfinished sessions across closed terminal windows, use takeover-agent-sessions; for KV-cache prompt layout design, use architecting-agent-context."
---

# Managing Agent Todos (`managing-agent-todos`)

Provide an ID-stable, delta-patchable, evidence-gated task state machine (`scripts/todo_engine.py`, zero third-party dependencies) for both custom agent harnesses and off-the-shelf CLI/IDE agents.

## When to Use vs. Skip

- **Use** when a task requires 3+ distinct steps, tracks a batch denominator (`planned_count`), delegates sub-steps across subagents, or runs inside a custom harness / CLI without a hardened native todo tool.
- **Skip** for single-step edits, trivial lookups, or purely conversational questions. If the host CLI already provides a built-in `todo_write` / `TodoWrite` / `update_plan` tool and you only need basic in-session progress display without count/evidence gates or MCP wiring, use the host's built-in tool directly.

## Workflow

1. **Select the integration surface.**
   - **In-session CLI execution (immediate use):** Call `python3 "<skill-dir>/scripts/todo_engine.py" --state-dir /tmp/agent-todos apply` to initialize and render the progress tree.
   - **Persistent MCP + Lifecycle Hook wiring (for a custom harness or CLI setup):** Follow [`references/host-integration.md`](references/host-integration.md) to register the `stdio` MCP server (`todo_write` / `todo_read`) and attach the `Stop` + `PostCompaction` hooks.
   *Completion criterion:* Target `--state-dir` (kept outside tracked git files or gitignored) or MCP/Hook config path confirmed.

2. **Initialize the plan with `op: "set"` and stable short IDs.**
   Break complex work into specific, verifiable items (`t1`, `t2`, ...), set **at most one** item per scope (`root` or `parent_id`) to `in_progress`, and attach `planned_count` whenever a step processes a known batch size (e.g., 11 repositories, 4 test suites):

   ```bash
   python3 "<skill-dir>/scripts/todo_engine.py" --state-dir /tmp/agent-todos apply --session "$SESSION_ID" --json '{
     "op": "set",
     "items": [
       {"id": "t1", "content": "Write failing unit tests for parser", "status": "in_progress"},
       {"id": "t2", "content": "Audit all 11 repositories", "status": "pending", "planned_count": 11, "done_count": 0},
       {"id": "t3", "content": "Run full verification gate", "status": "pending"}
     ]
   }'
   ```

   *Completion criterion:* Command exits `0` and prints the `Updated todo list (0/N completed)` tree with unique IDs and at most one `in_progress` item per scope.

3. **Advance state via `op: "patch"` with concrete completion evidence.**
   Update only changed items by `id` rather than resending the entire array:
   - Mark an item `completed` **immediately** after finishing it, supplying `--require-evidence` and a concise verifiable `evidence` string (command exit code, test count, or commit/MR ID).
   - When `planned_count` is set, `done_count` must reach `planned_count` or include an explicit `shortfall_reason` before `status="completed"` is accepted.
   - Never silently omit an unfinished `id` (`pending`, `in_progress`, `blocked`). To drop obsolete work or pause on an external blocker, transition that `id` to `cancelled` or `blocked` with a non-empty `reason`.

   ```bash
   python3 "<skill-dir>/scripts/todo_engine.py" --state-dir /tmp/agent-todos apply --session "$SESSION_ID" --require-evidence --json '{
     "op": "patch",
     "items": [
       {"id": "t1", "status": "completed", "evidence": "unittest 9 passed (rc=0)"},
       {"id": "t2", "status": "in_progress", "done_count": 4}
     ]
   }'
   ```

   *Completion criterion:* Every transition passes `TodoValidationError` checks (`rc=0`), reworded items retain their `id` without false-positive drop alerts, and subagents pass `--agent <subagent_id>` so parallel workers never clobber `main`.

4. **Enforce the `Stop` completion gate and `PostCompaction` tail recovery.**
   Before ending a multi-step run (or via the automated `Stop` / `PostCompaction` hook in `todo_engine.py hook`):
   - Verify `todo_engine.py show --session "$SESSION_ID"` has zero leftover `pending` or `in_progress` items (any genuinely blocked item must carry `status="blocked"` + `reason`).
   - On context compaction, re-inject `<todo_state>` at the **conversation tail** (`additionalContext`), never by mutating the static `system` prompt.
   *Completion criterion:* `todo_engine.py show` confirms all items are `completed`, `cancelled` (with `reason`), or `blocked` (with `reason`), and `python3 "<skill-dir>/scripts/test_todo_engine.py"` exits `0` when modifying the engine.

## State-Machine Guardrails

| Anti-Pattern | Enforced Engine Behavior |
| --- | --- |
| Silently omitting a tough `pending` item on the next update | `op: "set"` raises `TodoValidationError` listing the missing unfinished IDs |
| Rewording an item's description mid-task | Succeeds cleanly because identity tracks `id` rather than raw prose string equality |
| Marking a 10-repo sweep `completed` after checking 3 repos | Rejected unless `done_count >= planned_count` or `shortfall_reason` is recorded |
| Marking `blocked` or `cancelled` with no explanation | Rejected unless `reason` is non-empty |
| Infinite `Stop`-hook block loop | `evaluate_lifecycle_hook` checks `stop_hook_active` and yields `{}` on re-entry |
