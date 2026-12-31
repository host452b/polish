---
name: parallel-swarm
description: Use when the user explicitly requests concurrent workers in this session for independent slices or competing attempts (/swarm). 明确要求并发分工。
---

# parallel-swarm

Start only when the user explicitly requests concurrent agents and the host permits delegation.
For ordinary batch work, continue without workers.

Start workers only with models and counts the user authorized for this run.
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
   If the host lacks worker tools, report the limitation before doing any worker tasks.
   Use the sequential fallback only if the user permits the current model to do those tasks.
2. Show the total and a short plan in the user's language.
   Group worker IDs and tasks by proposed model, count, and reasoning effort.
   Label inherited settings and host defaults explicitly.
3. Ask one question for all missing or incompatible choices. Wait for the answer before starting **any** worker.
   Accept one model for all workers, counts or ratios per model, or assignments by worker ID or role.
   Use complete instructions in the current request without asking again.
   Only explicit choices or acceptance of a specific plan authorize models.
   Silence, timeouts, and requests for parallel work alone grant no model access.
4. Map each choice to an exact model ID that the host supports.
   Exclude every other model, including parent and fallback models.
   Use the model's default effort if the user names only a model.
   Preserve any effort the user specified or accepted.
5. Convert ratios to whole worker counts. Assign exactly one model to each worker ID.
   Honor explicit task assignments first. Allocate the remaining IDs in order within each model's count.
   Check every model count and the total before dispatch.
   Stop if the counts do not sum to the total or any worker lacks a unique assignment.
   Ask about ambiguous IDs, fractional counts, or conflicting assignments before starting anyone.
   Never round a split or fill missing slots with a default model.

> 这 10 个子任务用哪些模型，各几个？可以回复“模型甲和模型乙各一半”或“甲 7 个，乙 3 个”。

For an equal split of ten, assign workers 1–5 to model A and 6–10 to model B.
An equal split of nine needs a decision about the extra worker.

## 2. Phase B: Fan Out

1. **Check the entire plan before the first start.** Require host settings that enforce each exact model and requested effort.
   If the host cannot guarantee a choice, stop before dispatch. Explain the limitation and ask for a supported alternative.
   Never rely on a prompt, an automatic router, or a fallback that could select another model.
   Use inheritance only if the host guarantees the authorized settings.
   For Codex hosts that require a fresh context for overrides, use `fork_turns="none"` with the selected settings.
   Dispatch in parallel within the host's concurrency limit. Keep one allocation across all batches.
   Check each start request against the exact model ID and remaining count in the plan.
   Reserve each slot once before dispatch. Never reuse a slot after a worker starts.
   Pause pending starts if a model becomes unavailable or the host reports a mismatch.
   Wait for explicit permission before any substitution, redistribution, or additional start.
   For an authorized sequential fallback, process bounded slices locally. Save a compact summary file per slice.
   Label the report as a sequential fallback.
2. **Make every brief self-contained:** Include goal, exact slice or race arm, scope limits, verification steps, writable output path (if any), and this return contract:
   - Instruct each worker to work directly without starting other agents.
   - Terminal status MUST be one of `PASS`, `ISSUES`, or `BLOCKED` backed by concrete evidence (`file:line`, command output, exit code).
   - A worker reporting `ISSUES` MUST list **every** provable defect in its slice, not stop at the first one.
   - Echo pinned SHA(s) and measurement method when specified.
3. **Handle dropouts gracefully:** If a worker times out or crashes, continue aggregating the remaining `N-1` workers and record the dropout explicitly.

## 3. Phase C: Aggregate

1. **Collect terminal results only** — do not dump raw worker transcripts into the main thread.
2. **Check provenance:** Reject results if the host reports a model or effort that conflicts with the user's choice.
   Mark that slice as `GAP`. Report the mismatch.
   Discard results that omit the required SHA(s) or measurement method. Retry **at most once** with the same worker and settings.
   A replacement worker requires explicit authorization, even for the same model.
   On a second miss, mark that slice as `GAP`. A `GAP` or dropout **never** counts as `PASS`.
3. **Apply the shape rule:**
   - For **Partition**, check the status of every required slice (`PASS`, `ISSUES`, `BLOCKED`, or `GAP`).
   - For **Race**, apply the pre-declared rule (`first pass`, `rank all`, or `best-of`) without retroactively changing criteria.

## 4. Phase D: Report

Return one consolidated in-chat report with these exact sections:

1. **Result Table:** `Worker / Slice / Arm | Model / Effort | Status (PASS / ISSUES / BLOCKED / GAP) | Pinned SHA / Scope | Key Evidence`.
   Compare authorized and actual worker counts by model. List any unstarted workers.
   Use host records for actual settings. Label choices as `requested, unverified` when the host provides no evidence.
2. **Issue One-Liners:** List each proven defect once with `file:line` or a reproducer.
3. **Gaps & Dropouts:** Any timed-out, unverified, or missing slices and what remains unchecked.
4. **Race Selection (if used):** Declared rule (`first pass` / `rank all` / `best-of`) and winning arm with evidence.
