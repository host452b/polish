---
name: parallel-swarm
description: Use when the user explicitly requests concurrent workers in this session for independent slices or competing attempts (/swarm). 明确要求并发分工。
---

# parallel-swarm

Start only when the user explicitly requests concurrent agents and the host permits delegation.
For ordinary batch work, continue without workers.

Resolve the user's model choice for every worker before you start any worker.
Keep writes separate. Return one report with evidence instead of raw worker logs.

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
4. **Pin verification provenance:** For code checks or measurements, specify the commit SHA(s) and measurement method (sample count, unit, order).
   Require each worker to repeat these details in its report.

### Choose models before dispatch

1. Check the host's available models, reasoning levels, and support for individual worker settings without starting workers.
   If the host lacks worker tools, use the sequential fallback in Phase B. Skip the model question.
2. Show the worker count and a short plan in the user's language.
   List each worker's ID, task, proposed model, and reasoning effort.
   Label inherited settings, host defaults, and unknown values explicitly.
3. Ask one question for the whole group if any worker still needs a model.
   Offer the parent settings and available alternatives only when the host supports them.
   Accept one model for everyone or different models by worker ID or role.
   Treat explicit choices in the current request as answers. Ask only about missing or incompatible choices.
   A request for parallel work alone does not select a model.
4. Wait for the user's answer before starting **any** worker. Silence or a timeout never selects a default.
   Apply the proposed settings if the user accepts the plan.
   If the user names only a model, use that model's default effort unless the user specified another level.
   If the host cannot apply a choice, explain the limitation. Ask for a supported alternative before dispatch.
   Never substitute a model or change a requested effort silently.

Example after showing the plan for workers A, B, and C:

> 这 3 个子任务用什么模型？可以回复“全部跟主模型”，也可以一次指定“A、B 用模型甲，C 用模型乙，推理强度 High”。

## 2. Phase B: Fan Out

1. **Apply the choices from Phase A** through the host's worker settings, not just the worker brief.
   Use inheritance only when it matches the user's choice.
   For Codex hosts that require a fresh context for overrides, use `fork_turns="none"` with the selected settings.
   Dispatch the workers in one parallel batch.
   Reuse each worker's settings on retries. Ask before adding workers or changing settings outside the user's choice.
   Without worker tools, process bounded slices sequentially. Save a compact summary file per slice.
   Label the report as a sequential fallback.
2. **Make every brief self-contained:** Include goal, exact slice or race arm, scope limits, verification steps, writable output path (if any), and this return contract:
   - Terminal status MUST be one of `PASS`, `ISSUES`, or `BLOCKED` backed by concrete evidence (`file:line`, command output, exit code).
   - A worker reporting `ISSUES` MUST list **every** provable defect in its slice, not stop at the first one.
   - Echo pinned SHA(s) and measurement method when specified.
3. **Handle dropouts gracefully:** If a worker times out or crashes, continue aggregating the remaining `N-1` workers and record the dropout explicitly.

## 3. Phase C: Aggregate

1. **Collect terminal results only** — do not dump raw worker transcripts into the main thread.
2. **Check provenance:** Reject results if the host reports a model or effort that conflicts with the user's choice.
   Mark that slice as `GAP`. Report the mismatch.
   Discard results that omit the required SHA(s) or measurement method. Retry that worker **at most once**.
   On a second miss, mark that slice as `GAP`. A `GAP` or dropout **never** counts as `PASS`.
3. **Apply the shape rule:**
   - For **Partition**, check the status of every required slice (`PASS`, `ISSUES`, `BLOCKED`, or `GAP`).
   - For **Race**, apply the pre-declared rule (`first pass`, `rank all`, or `best-of`) without retroactively changing criteria.

## 4. Phase D: Report

Return one consolidated in-chat report with these exact sections:

1. **Result Table:** `Worker / Slice / Arm | Model / Effort | Status (PASS / ISSUES / BLOCKED / GAP) | Pinned SHA / Scope | Key Evidence`.
   Use host records for actual settings. Label choices as `requested, unverified` when the host provides no evidence.
2. **Issue One-Liners:** List each proven defect once with `file:line` or a reproducer.
3. **Gaps & Dropouts:** Any timed-out, unverified, or missing slices and what remains unchecked.
4. **Race Selection (if used):** Declared rule (`first pass` / `rank all` / `best-of`) and winning arm with evidence.
