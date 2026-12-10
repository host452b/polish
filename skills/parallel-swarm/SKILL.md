---
name: parallel-swarm
description: >-
  Use when fanning out N concurrent workers in the current session to audit
  packages, verify disjoint slices, run parallel exploration, or race
  independent attempts and consolidate results into one compact report without
  bloating main context (/swarm, 并发分片扫描、多工蜂批量核查). For designing
  multi-agent software architectures use orchestrating-multi-agent-workflows; for
  cross-model debate or artifact grafting use model-council.
---

# parallel-swarm

Fan out N concurrent workers with self-contained briefs, enforce provenance and write isolation, and return one consolidated report so raw worker logs never overwhelm the main context window.

## 0. Track Four Phases

Open a task/todo list with one item per phase before spawning any worker:

1. **Frame**
2. **Fan out**
3. **Aggregate**
4. **Report**

## 1. Phase A: Frame

1. **State the done predicate** and the exact summary schema the swarm must deliver.
2. **Choose the swarm shape:**
   - **Partition:** Split work into disjoint slices (e.g., one package, service, module, or test suite per worker). Every required slice must return a terminal status.
   - **Race:** Send N workers on identical briefs to explore approaches or reproduce an elusive behavior.
   - **Mixed:** Partition across slices while racing multiple arms on high-risk slices.
   - For **Race** or **Mixed**, declare the selection rule upfront before spawning: `first pass`, `rank all`, or `best-of`.
3. **Enforce write isolation:** Read-only audits need no write target. Any worker that writes files must get its own dedicated output path or isolated git worktree (`superpowers-using-git-worktrees`). Never let two workers write the same path or branch.
4. **Pin verification provenance:** When workers verify code or run measurements, every brief must name the exact **commit SHA(s)** and **measurement method** (sample count, unit, order) and require the worker to echo them in its report.

## 2. Phase B: Fan Out

1. **Dispatch in one parallel batch** using the host's native concurrent/background subagent capability (e.g., background subagents or parallel task workers). If the host lacks subagent tools, fall back to bounded sequential slices writing compact per-slice summary files, and label the report as sequential fallback.
2. **Make every brief self-contained:** Include goal, exact slice or race arm, scope limits, verification steps, writable output path (if any), and this return contract:
   - Terminal status MUST be one of `PASS`, `ISSUES`, or `BLOCKED` backed by concrete evidence (`file:line`, command output, exit code).
   - A worker reporting `ISSUES` MUST list **every** provable defect in its slice, not stop at the first one.
   - Echo pinned SHA(s) and measurement method when specified.
3. **Handle dropouts gracefully:** If a worker times out or crashes, continue aggregating the remaining `N-1` workers and record the dropout explicitly.

## 3. Phase C: Aggregate

1. **Collect terminal results only** — do not dump raw worker transcripts into the main thread.
2. **Enforce the provenance gate:** Drop any result that omits the pinned SHA(s) or required measurement method from its brief, and respawn that worker **at most once**. On a second miss, mark that slice **`GAP`**. A `GAP` or dropout **never** counts as `PASS`.
3. **Apply the shape rule:**
   - For **Partition**, confirm every required slice is accounted for (`PASS`, `ISSUES`, `BLOCKED`, or `GAP`).
   - For **Race**, apply the pre-declared rule (`first pass`, `rank all`, or `best-of`) without retroactively changing criteria.

## 4. Phase D: Report

Return one consolidated in-chat report with these exact sections:

1. **Result Table:** `Slice / Arm | Status (PASS / ISSUES / BLOCKED / GAP) | Pinned SHA / Scope | Key Evidence`.
2. **Issue One-Liners:** Deduplicated list of confirmed defects with `file:line` or reproducer.
3. **Gaps & Dropouts:** Any timed-out, unverified, or missing slices and what remains unchecked.
4. **Race Selection (if used):** Declared rule (`first pass` / `rank all` / `best-of`) and winning arm with evidence.
