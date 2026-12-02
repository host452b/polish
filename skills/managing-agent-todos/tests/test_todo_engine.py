#!/usr/bin/env python3
"""TDD unit suite for universal cross-agent todo engine, MCP stdio server, and lifecycle hooks."""

from __future__ import annotations

import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import todo_engine as te  # noqa: E402


class TodoEngineStateMachineTest(unittest.TestCase):
    def test_set_assigns_stable_ids_and_enforces_single_in_progress(self) -> None:
        state = te.empty_state()
        updated = te.apply_todo_op(
            state,
            {
                "op": "set",
                "items": [
                    {"content": "Inspect schema", "status": "in_progress"},
                    {"content": "Write tests", "status": "pending"},
                ],
            },
        )
        self.assertEqual([it["id"] for it in updated["items"]], ["t1", "t2"])

        with self.assertRaises(te.TodoValidationError) as ctx:
            te.apply_todo_op(
                updated,
                {
                    "op": "set",
                    "items": [
                        {"id": "t1", "content": "Inspect schema", "status": "in_progress"},
                        {"id": "t2", "content": "Write tests", "status": "in_progress"},
                    ],
                },
            )
        self.assertIn("in_progress", str(ctx.exception))

    def test_rewording_same_id_succeeds_while_dropping_unfinished_id_fails(self) -> None:
        state = te.apply_todo_op(
            te.empty_state(),
            {
                "op": "set",
                "items": [
                    {"id": "t1", "content": "Draft plan", "status": "in_progress"},
                    {"id": "t2", "content": "Run checks", "status": "pending"},
                ],
            },
        )
        reworded = te.apply_todo_op(
            state,
            {
                "op": "set",
                "items": [
                    {"id": "t1", "content": "Draft detailed implementation plan", "status": "in_progress"},
                    {"id": "t2", "content": "Run unit and lint checks", "status": "pending"},
                ],
            },
        )
        self.assertEqual(reworded["items"][1]["content"], "Run unit and lint checks")

        with self.assertRaises(te.TodoValidationError) as ctx:
            te.apply_todo_op(
                reworded,
                {
                    "op": "set",
                    "items": [
                        {"id": "t1", "content": "Draft detailed implementation plan", "status": "in_progress"},
                    ],
                },
            )
        self.assertIn("t2", str(ctx.exception))

    def test_blocked_and_cancelled_require_non_empty_reason(self) -> None:
        state = te.apply_todo_op(
            te.empty_state(),
            {"op": "set", "items": [{"id": "t1", "content": "Deploy staging", "status": "in_progress"}]},
        )
        with self.assertRaises(te.TodoValidationError):
            te.apply_todo_op(state, {"op": "patch", "items": [{"id": "t1", "status": "blocked"}]})
        with self.assertRaises(te.TodoValidationError):
            te.apply_todo_op(state, {"op": "patch", "items": [{"id": "t1", "status": "cancelled"}]})

        blocked = te.apply_todo_op(
            state,
            {"op": "patch", "items": [{"id": "t1", "status": "blocked", "reason": "Waiting on staging token"}]},
        )
        self.assertEqual(blocked["items"][0]["status"], "blocked")
        self.assertEqual(blocked["items"][0]["reason"], "Waiting on staging token")

    def test_patch_updates_subset_and_appends_discovered_followup(self) -> None:
        state = te.apply_todo_op(
            te.empty_state(),
            {
                "op": "set",
                "items": [
                    {"id": "t1", "content": "Step 1", "status": "in_progress"},
                    {"id": "t2", "content": "Step 2", "status": "pending"},
                    {"id": "t3", "content": "Step 3", "status": "pending"},
                ],
            },
        )
        patched = te.apply_todo_op(
            state,
            {
                "op": "patch",
                "items": [
                    {"id": "t1", "status": "completed", "evidence": "exit_code=0"},
                    {"id": "t2", "status": "in_progress"},
                    {"id": "t4", "content": "Step 4 follow-up", "status": "pending"},
                ],
            },
        )
        self.assertEqual([it["status"] for it in patched["items"]], ["completed", "in_progress", "pending", "pending"])
        self.assertEqual(patched["items"][2]["content"], "Step 3")
        self.assertEqual(patched["items"][3]["id"], "t4")

    def test_provable_completion_gate_enforces_evidence_and_planned_counts(self) -> None:
        state = te.apply_todo_op(
            te.empty_state(),
            {
                "op": "set",
                "items": [
                    {"id": "t1", "content": "Audit 11 repositories", "status": "in_progress", "planned_count": 11, "done_count": 0}
                ],
            },
        )
        with self.assertRaises(te.TodoValidationError):
            te.apply_todo_op(
                state,
                {"op": "patch", "items": [{"id": "t1", "status": "completed", "done_count": 11}]},
                require_evidence=True,
            )
        with self.assertRaises(te.TodoValidationError):
            te.apply_todo_op(
                state,
                {"op": "patch", "items": [{"id": "t1", "status": "completed", "done_count": 9, "evidence": "9 checked"}]},
                require_evidence=True,
            )

        with_shortfall = te.apply_todo_op(
            state,
            {
                "op": "patch",
                "items": [
                    {
                        "id": "t1",
                        "status": "completed",
                        "done_count": 9,
                        "shortfall_reason": "2 archived repos skipped by policy",
                        "evidence": "9/9 active repos passed",
                    }
                ],
            },
            require_evidence=True,
        )
        self.assertEqual(with_shortfall["items"][0]["status"], "completed")

    def test_tree_renderer_supports_nested_subtasks_and_ascii_mode(self) -> None:
        state = te.apply_todo_op(
            te.empty_state(),
            {
                "op": "set",
                "items": [
                    {"id": "t1", "content": "Prepare workspace", "status": "completed", "evidence": "ok"},
                    {"id": "t2", "content": "Run test matrix", "status": "in_progress", "planned_count": 4, "done_count": 2},
                    {"id": "t2a", "parent_id": "t2", "content": "Unit suite", "status": "completed", "evidence": "14 passed"},
                    {"id": "t2b", "parent_id": "t2", "content": "Integration suite", "status": "in_progress"},
                    {"id": "t3", "content": "Open pull request", "status": "pending"},
                ],
            },
        )
        unicode_tree = te.render_todo_tree(state, ascii_only=False)
        self.assertIn("Updated todo list (2/5 completed)", unicode_tree)
        self.assertIn("[t2] Run test matrix [2/4]", unicode_tree)
        self.assertIn("[t2a] Unit suite", unicode_tree)

        ascii_tree = te.render_todo_tree(state, ascii_only=True)
        self.assertIn("[x] [t1]", ascii_tree)
        self.assertIn("[~] [t2]", ascii_tree)
        self.assertIn("[ ] [t3]", ascii_tree)

    def test_store_isolates_subagents_and_supports_step_revert(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            store = te.TodoStore(Path(tmp))
            s_main = store.update("sess-1", {"op": "set", "items": [{"id": "t1", "content": "Main task", "status": "in_progress"}]}, step=1)
            store.update("sess-1", {"op": "set", "items": [{"id": "s1", "content": "Worker task", "status": "in_progress"}]}, agent_id="sub-a")

            self.assertEqual(store.load("sess-1")["items"][0]["id"], "t1")
            self.assertEqual(store.load("sess-1", agent_id="sub-a")["items"][0]["id"], "s1")

            store.update("sess-1", {"op": "patch", "items": [{"id": "t1", "status": "completed", "evidence": "done"}]}, step=2)
            self.assertEqual(store.load("sess-1")["items"][0]["status"], "completed")

            reverted = store.revert("sess-1", to_step=1)
            self.assertEqual(reverted["items"][0]["status"], s_main["items"][0]["status"])

    def test_lifecycle_hooks_gate_premature_stop_and_reinject_after_compaction(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            store = te.TodoStore(Path(tmp))
            store.update(
                "sess-hook",
                {
                    "op": "set",
                    "items": [
                        {"id": "t1", "content": "Implement parser", "status": "completed", "evidence": "ok"},
                        {"id": "t2", "content": "Run test suite", "status": "in_progress"},
                    ],
                },
            )
            stop_out = te.evaluate_lifecycle_hook(
                {"hook_event_name": "Stop", "session_id": "sess-hook", "stop_hook_active": False},
                store,
            )
            self.assertEqual(stop_out.get("decision"), "block")
            self.assertIn("t2", stop_out.get("reason", ""))

            # Loop-breaker: when stop_hook_active is already True, do not infinite-loop!
            loop_safe = te.evaluate_lifecycle_hook(
                {"hook_event_name": "Stop", "session_id": "sess-hook", "stop_hook_active": True},
                store,
            )
            self.assertEqual(loop_safe, {})

            # PostCompaction tail re-injection keeps system prompt prefix untouched
            compact_out = te.evaluate_lifecycle_hook(
                {"hook_event_name": "PostCompaction", "session_id": "sess-hook"},
                store,
            )
            ctx = compact_out["hookSpecificOutput"]["additionalContext"]
            self.assertIn("<todo_state>", ctx)
            self.assertIn("[t2] Run test suite", ctx)

    def test_mcp_stdio_jsonrpc_server_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            store = te.TodoStore(Path(tmp))
            requests = [
                {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
                {
                    "jsonrpc": "2.0",
                    "id": 3,
                    "method": "tools/call",
                    "params": {
                        "name": "todo_write",
                        "arguments": {
                            "session_id": "mcp-s1",
                            "op": "set",
                            "items": [
                                {"id": "t1", "content": "Wire MCP server", "status": "in_progress"},
                                {"id": "t2", "content": "Verify roundtrip", "status": "pending"},
                            ],
                        },
                    },
                },
                {
                    "jsonrpc": "2.0",
                    "id": 4,
                    "method": "tools/call",
                    "params": {"name": "todo_read", "arguments": {"session_id": "mcp-s1"}},
                },
            ]
            in_buf = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
            out_buf = io.StringIO()
            te.serve_mcp_stdio(store, stdin=in_buf, stdout=out_buf)

            responses = [json.loads(line) for line in out_buf.getvalue().splitlines() if line.strip()]
            self.assertEqual(len(responses), 4)
            tool_names = [t["name"] for t in responses[1]["result"]["tools"]]
            self.assertIn("todo_write", tool_names)
            self.assertIn("todo_read", tool_names)
            self.assertFalse(responses[2]["result"].get("isError", False))
            self.assertIn("[t1] Wire MCP server", responses[3]["result"]["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()
