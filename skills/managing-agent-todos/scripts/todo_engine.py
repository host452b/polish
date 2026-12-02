#!/usr/bin/env python3
"""Zero-dependency universal cross-agent todo state machine, tree renderer, lifecycle hooks, and stdio MCP server."""

from __future__ import annotations

import argparse
import copy
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from typing import Any, TextIO

VALID_STATUSES = ("pending", "in_progress", "blocked", "completed", "cancelled")
UNFINISHED_STATUSES = {"pending", "in_progress", "blocked"}
SAFE_KEY_RE = re.compile(r"^[A-Za-z0-9._-]{1,80}$")


class TodoValidationError(ValueError):
    """Raised when a todo transition violates state-machine invariants."""


def empty_state() -> dict[str, Any]:
    return {"version": 1, "updated_at": "", "items": [], "snapshots": {}}


def _sanitize_key(raw: str, fallback: str = "default") -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", (raw or "").strip()).strip("_")
    return cleaned[:80] if cleaned and SAFE_KEY_RE.fullmatch(cleaned[:80]) else fallback


def _normalize_item(raw: dict[str, Any], default_id: str, existing: dict[str, Any] | None = None) -> dict[str, Any]:
    base = dict(existing) if existing else {}
    item_id = str(raw.get("id") or base.get("id") or default_id).strip()
    if not item_id or not SAFE_KEY_RE.fullmatch(item_id):
        raise TodoValidationError(f"Invalid todo item id: {item_id!r}")

    content = str(raw.get("content") if "content" in raw else base.get("content") or "").strip()
    if not content:
        raise TodoValidationError(f"Todo item {item_id!r} requires non-empty content")

    status = str(raw.get("status") if "status" in raw else base.get("status") or "pending").strip()
    if status not in VALID_STATUSES:
        raise TodoValidationError(f"Todo item {item_id!r} has invalid status {status!r}; expected one of {VALID_STATUSES}")

    parent_id = str(raw.get("parent_id") if "parent_id" in raw else base.get("parent_id") or "").strip()
    reason = str(raw.get("reason") if "reason" in raw else base.get("reason") or "").strip()
    evidence = str(raw.get("evidence") if "evidence" in raw else base.get("evidence") or "").strip()
    shortfall_reason = str(
        raw.get("shortfall_reason") if "shortfall_reason" in raw else base.get("shortfall_reason") or ""
    ).strip()

    planned_count = raw.get("planned_count") if "planned_count" in raw else base.get("planned_count")
    done_count = raw.get("done_count") if "done_count" in raw else base.get("done_count")
    if planned_count is not None:
        planned_count = int(planned_count)
        if planned_count < 0:
            raise TodoValidationError(f"Todo item {item_id!r} planned_count must be >= 0")
    if done_count is not None:
        done_count = int(done_count)
        if done_count < 0:
            raise TodoValidationError(f"Todo item {item_id!r} done_count must be >= 0")

    return {
        "id": item_id,
        "parent_id": parent_id,
        "content": content,
        "status": status,
        "reason": reason,
        "evidence": evidence,
        "planned_count": planned_count,
        "done_count": done_count,
        "shortfall_reason": shortfall_reason,
    }


def _validate_items(items: list[dict[str, Any]], *, require_evidence: bool = False) -> None:
    seen_ids: set[str] = set()
    in_progress_by_parent: dict[str, list[str]] = {}

    for it in items:
        iid = it["id"]
        if iid in seen_ids:
            raise TodoValidationError(f"Duplicate todo item id: {iid!r}")
        seen_ids.add(iid)

        status = it["status"]
        if status in {"blocked", "cancelled"} and not it.get("reason"):
            raise TodoValidationError(f"Todo item {iid!r} marked {status!r} requires a non-empty 'reason'")

        if status == "completed":
            if require_evidence and not it.get("evidence"):
                raise TodoValidationError(f"Todo item {iid!r} marked 'completed' requires non-empty 'evidence'")
            planned = it.get("planned_count")
            done = it.get("done_count")
            if planned is not None:
                actual = 0 if done is None else done
                if actual < planned and not it.get("shortfall_reason"):
                    raise TodoValidationError(
                        f"Todo item {iid!r} completed with done_count={actual} < planned_count={planned}; "
                        "finish remaining items or supply 'shortfall_reason'"
                    )

        if status == "in_progress":
            scope = it.get("parent_id") or "__root__"
            in_progress_by_parent.setdefault(scope, []).append(iid)

    for scope, active_ids in in_progress_by_parent.items():
        if len(active_ids) > 1:
            raise TodoValidationError(
                f"At most one item may be 'in_progress' per scope ({scope}): got {active_ids}"
            )


def apply_todo_op(
    prev_state: dict[str, Any] | None,
    payload: dict[str, Any],
    *,
    require_evidence: bool = False,
) -> dict[str, Any]:
    state = copy.deepcopy(prev_state) if prev_state else empty_state()
    op = str(payload.get("op") or "set").strip().lower()
    if op not in {"set", "patch"}:
        raise TodoValidationError(f"Unsupported op {op!r}; expected 'set' or 'patch'")

    raw_items = payload.get("items")
    if not isinstance(raw_items, list):
        raise TodoValidationError("'items' must be a list of todo objects")

    prev_items: list[dict[str, Any]] = state.get("items") or []
    prev_by_id = {it["id"]: it for it in prev_items}
    next_seq = len(prev_items) + 1

    if op == "set":
        new_items: list[dict[str, Any]] = []
        for idx, raw in enumerate(raw_items, start=1):
            if not isinstance(raw, dict):
                raise TodoValidationError("Each entry in 'items' must be an object")
            cand_id = str(raw.get("id") or f"t{idx}").strip()
            new_items.append(_normalize_item(raw, cand_id, prev_by_id.get(cand_id)))

        new_ids = {it["id"] for it in new_items}
        dropped_unfinished = [
            it["id"] for it in prev_items if it["status"] in UNFINISHED_STATUSES and it["id"] not in new_ids
        ]
        if dropped_unfinished:
            raise TodoValidationError(
                f"Refusing to silently drop unfinished todo item(s) {dropped_unfinished}; "
                "keep them or transition to 'cancelled' with a 'reason'"
            )
    else:
        ordered_ids = [it["id"] for it in prev_items]
        merged_by_id = {it["id"]: dict(it) for it in prev_items}
        for raw in raw_items:
            if not isinstance(raw, dict):
                raise TodoValidationError("Each entry in 'items' must be an object")
            raw_id = str(raw.get("id") or "").strip()
            if not raw_id:
                while f"t{next_seq}" in merged_by_id:
                    next_seq += 1
                raw_id = f"t{next_seq}"
            existing = merged_by_id.get(raw_id)
            norm = _normalize_item(raw, raw_id, existing)
            if raw_id not in merged_by_id:
                ordered_ids.append(raw_id)
            merged_by_id[raw_id] = norm
        new_items = [merged_by_id[iid] for iid in ordered_ids]

    _validate_items(new_items, require_evidence=require_evidence)
    state["items"] = new_items
    state["updated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return state


def render_todo_tree(state: dict[str, Any], *, ascii_only: bool = False) -> str:
    items: list[dict[str, Any]] = state.get("items") or []
    if not items:
        return "Todo list is empty"

    completed_cnt = sum(1 for it in items if it["status"] == "completed")
    total_cnt = sum(1 for it in items if it["status"] != "cancelled")
    lead = "*" if ascii_only else "⏺"
    header = f"{lead} Updated todo list ({completed_cnt}/{total_cnt} completed)"

    glyphs = (
        {"completed": "[x]", "in_progress": "[~]", "pending": "[ ]", "blocked": "[!]", "cancelled": "[-]"}
        if ascii_only
        else {"completed": "✓", "in_progress": "⏺", "pending": "○", "blocked": "!", "cancelled": "–"}
    )
    pipe = "|" if ascii_only else "│"
    elbow = "`-" if ascii_only else "└"

    by_id = {it["id"]: it for it in items}
    children_map: dict[str, list[dict[str, Any]]] = {}
    roots: list[dict[str, Any]] = []
    for it in items:
        pid = it.get("parent_id") or ""
        if pid and pid in by_id:
            children_map.setdefault(pid, []).append(it)
        else:
            roots.append(it)

    lines = [header]

    def _format_item(it: dict[str, Any]) -> str:
        mark = glyphs[it["status"]]
        cnt_str = ""
        if it.get("planned_count") is not None:
            done_v = 0 if it.get("done_count") is None else it["done_count"]
            cnt_str = f" [{done_v}/{it['planned_count']}]"
        suffix = ""
        if it["status"] == "completed" and it.get("evidence"):
            suffix = f" ({it['evidence']})"
        elif it["status"] in {"blocked", "cancelled"} and it.get("reason"):
            suffix = f" ({it['status']}: {it['reason']})"
        return f"{mark} [{it['id']}] {it['content']}{cnt_str}{suffix}"

    for r_idx, root_item in enumerate(roots):
        kids = children_map.get(root_item["id"], [])
        is_last_root = r_idx == len(roots) - 1 and not kids
        prefix = elbow if is_last_root else pipe
        lines.append(f"{prefix} {_format_item(root_item)}")
        for k_idx, kid in enumerate(kids):
            is_very_last = r_idx == len(roots) - 1 and k_idx == len(kids) - 1
            k_prefix = elbow if is_very_last else pipe
            lines.append(f"{k_prefix}   {_format_item(kid)}")

    return "\n".join(lines)


class TodoStore:
    """Atomic per-(session_id, agent_id) state store with step snapshots for revert."""

    def __init__(self, root_dir: Path) -> None:
        self.root_dir = Path(root_dir)
        self.root_dir.mkdir(parents=True, exist_ok=True)

    def _path_for(self, session_id: str, agent_id: str = "main") -> Path:
        sid = _sanitize_key(session_id, "default")
        aid = _sanitize_key(agent_id, "main")
        return self.root_dir / f"{sid}__{aid}.json"

    def load(self, session_id: str, *, agent_id: str = "main") -> dict[str, Any]:
        path = self._path_for(session_id, agent_id)
        if not path.is_file():
            return empty_state()
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            return empty_state()

    def save(self, session_id: str, state: dict[str, Any], *, agent_id: str = "main") -> Path:
        path = self._path_for(session_id, agent_id)
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=str(path.parent))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                json.dump(state, fh, ensure_ascii=False, indent=2)
            os.replace(tmp_name, path)
        finally:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
        return path

    def update(
        self,
        session_id: str,
        payload: dict[str, Any],
        *,
        agent_id: str = "main",
        step: int | None = None,
        require_evidence: bool = False,
    ) -> dict[str, Any]:
        prev = self.load(session_id, agent_id=agent_id)
        snapshots = dict(prev.get("snapshots") or {})
        updated = apply_todo_op(prev, payload, require_evidence=require_evidence)
        if step is not None:
            snapshots[str(int(step))] = copy.deepcopy(updated["items"])
        updated["snapshots"] = snapshots
        self.save(session_id, updated, agent_id=agent_id)
        return updated

    def revert(self, session_id: str, *, to_step: int, agent_id: str = "main") -> dict[str, Any]:
        state = self.load(session_id, agent_id=agent_id)
        snapshots = dict(state.get("snapshots") or {})
        key = str(int(to_step))
        if key not in snapshots:
            raise TodoValidationError(f"No todo snapshot recorded for step {to_step}")
        state["items"] = copy.deepcopy(snapshots[key])
        state["snapshots"] = {k: v for k, v in snapshots.items() if int(k) <= int(to_step)}
        state["updated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.save(session_id, state, agent_id=agent_id)
        return state


def evaluate_lifecycle_hook(event_payload: dict[str, Any], store: TodoStore) -> dict[str, Any]:
    event = str(event_payload.get("hook_event_name") or "").strip()
    session_id = str(event_payload.get("session_id") or "default").strip()
    state = store.load(session_id)
    items = state.get("items") or []
    if not items:
        return {}

    if event == "Stop":
        if event_payload.get("stop_hook_active"):
            return {}
        unfinished = [it for it in items if it["status"] in {"in_progress", "pending"}]
        if unfinished:
            open_ids = ", ".join(f"[{it['id']}] {it['content']} ({it['status']})" for it in unfinished[:4])
            return {
                "decision": "block",
                "reason": (
                    f"Unfinished todo items remain: {open_ids}. "
                    "Complete them, or transition genuinely blocked items to status='blocked' with a non-empty 'reason' before stopping."
                ),
            }
        return {}

    if event in {"PostCompaction", "PostCompact", "SessionStart"}:
        active = [it for it in items if it["status"] in UNFINISHED_STATUSES]
        if not active:
            return {}
        tree = render_todo_tree(state, ascii_only=True)
        return {
            "hookSpecificOutput": {
                "hookEventName": event,
                "additionalContext": f"<todo_state>\nsession_id: {_sanitize_key(session_id)}\n{tree}\n</todo_state>",
            }
        }

    return {}


MCP_TOOLS_SCHEMA: list[dict[str, Any]] = [
    {
        "name": "todo_write",
        "description": (
            "Create or incrementally update the structured session todo list. "
            "Use op='set' to initialize the plan (3+ steps) and op='patch' to update item statuses by stable id "
            "without resending unchanged items. Keep at most one item 'in_progress' per scope; provide 'reason' "
            "when marking an item 'blocked' or 'cancelled'."
        ),
        "inputSchema": {
            "type": "object",
            "required": ["op", "items"],
            "properties": {
                "session_id": {"type": "string", "description": "Session identifier (defaults to 'default')."},
                "agent_id": {"type": "string", "description": "Agent/subagent identifier (defaults to 'main')."},
                "op": {"type": "string", "enum": ["set", "patch"], "description": "'set' for full plan, 'patch' for delta updates."},
                "require_evidence": {"type": "boolean", "description": "Require non-empty 'evidence' on completed items."},
                "items": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["status"],
                        "properties": {
                            "id": {"type": "string", "description": "Stable short ID, e.g. 't1', 't2'."},
                            "parent_id": {"type": "string", "description": "Optional parent item ID for subtasks."},
                            "content": {"type": "string", "description": "Actionable task description."},
                            "status": {"type": "string", "enum": list(VALID_STATUSES)},
                            "evidence": {"type": "string", "description": "Verification proof when status='completed'."},
                            "reason": {"type": "string", "description": "Required explanation when status='blocked' or 'cancelled'."},
                            "planned_count": {"type": "integer", "minimum": 0},
                            "done_count": {"type": "integer", "minimum": 0},
                            "shortfall_reason": {"type": "string"},
                        },
                    },
                },
            },
        },
    },
    {
        "name": "todo_read",
        "description": "Read the current structured todo tree for a session and optional subagent.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "session_id": {"type": "string"},
                "agent_id": {"type": "string"},
                "ascii_only": {"type": "boolean"},
            },
        },
    },
]


def serve_mcp_stdio(store: TodoStore, *, stdin: TextIO = sys.stdin, stdout: TextIO = sys.stdout) -> None:
    for raw_line in stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue

        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}

        if req_id is None:
            continue

        if method == "initialize":
            result: dict[str, Any] = {
                "protocolVersion": params.get("protocolVersion", "2024-11-05"),
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "managing-agent-todos", "version": "1.0.0"},
            }
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": MCP_TOOLS_SCHEMA}
        elif method == "tools/call":
            tname = params.get("name")
            args = params.get("arguments") or {}
            sid = str(args.get("session_id") or os.environ.get("AGENT_SESSION_ID") or "default")
            aid = str(args.get("agent_id") or "main")
            try:
                if tname == "todo_write":
                    st = store.update(
                        sid,
                        {"op": args.get("op", "set"), "items": args.get("items", [])},
                        agent_id=aid,
                        require_evidence=bool(args.get("require_evidence", False)),
                    )
                    tree = render_todo_tree(st, ascii_only=bool(args.get("ascii_only", False)))
                    result = {"content": [{"type": "text", "text": tree}], "isError": False}
                elif tname == "todo_read":
                    st = store.load(sid, agent_id=aid)
                    tree = render_todo_tree(st, ascii_only=bool(args.get("ascii_only", False)))
                    result = {"content": [{"type": "text", "text": tree}], "isError": False}
                else:
                    result = {"content": [{"type": "text", "text": f"Unknown tool: {tname}"}], "isError": True}
            except TodoValidationError as exc:
                result = {"content": [{"type": "text", "text": f"TodoValidationError: {exc}"}], "isError": True}
        else:
            stdout.write(
                json.dumps({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}})
                + "\n"
            )
            stdout.flush()
            continue

        stdout.write(json.dumps({"jsonrpc": "2.0", "id": req_id, "result": result}, ensure_ascii=False) + "\n")
        stdout.flush()


def main() -> int:
    default_dir = Path(os.environ.get("AGENT_TODO_DIR", ".agent-todos"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, default=default_dir, help="Directory storing per-session todo JSON files")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_apply = sub.add_parser("apply", help="Apply a JSON set/patch operation from --json or stdin")
    p_apply.add_argument("--session", default="default")
    p_apply.add_argument("--agent", default="main")
    p_apply.add_argument("--step", type=int, default=None)
    p_apply.add_argument("--require-evidence", action="store_true")
    p_apply.add_argument("--ascii", action="store_true")
    p_apply.add_argument("--json", dest="json_payload", default="")

    p_show = sub.add_parser("show", help="Render the current todo tree")
    p_show.add_argument("--session", default="default")
    p_show.add_argument("--agent", default="main")
    p_show.add_argument("--ascii", action="store_true")

    p_rev = sub.add_parser("revert", help="Revert todo state to a recorded step snapshot")
    p_rev.add_argument("--session", default="default")
    p_rev.add_argument("--agent", default="main")
    p_rev.add_argument("--to-step", type=int, required=True)
    p_rev.add_argument("--ascii", action="store_true")

    sub.add_parser("hook", help="Evaluate Stop / PostCompaction lifecycle hook payload from stdin")
    sub.add_parser("mcp", help="Run zero-dependency stdio MCP server exposing todo_write and todo_read")

    args = parser.parse_args()
    store = TodoStore(args.state_dir)

    if args.cmd == "mcp":
        serve_mcp_stdio(store)
        return 0

    if args.cmd == "hook":
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
        out = evaluate_lifecycle_hook(payload, store)
        if out:
            print(json.dumps(out, ensure_ascii=False))
        return 0

    try:
        if args.cmd == "apply":
            raw_json = args.json_payload or sys.stdin.read()
            st = store.update(
                args.session,
                json.loads(raw_json),
                agent_id=args.agent,
                step=args.step,
                require_evidence=args.require_evidence,
            )
            print(render_todo_tree(st, ascii_only=args.ascii))
        elif args.cmd == "show":
            st = store.load(args.session, agent_id=args.agent)
            print(render_todo_tree(st, ascii_only=args.ascii))
        elif args.cmd == "revert":
            st = store.revert(args.session, to_step=args.to_step, agent_id=args.agent)
            print(render_todo_tree(st, ascii_only=args.ascii))
    except TodoValidationError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
