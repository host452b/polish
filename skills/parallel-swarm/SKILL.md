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

### Choose the worker context

Choose context independently of model and effort. Matching the parent model never implies sharing the conversation.

| Mode | What each worker receives | Codex setting |
| --- | --- | --- |
| Shared facts + handoff (default) | The same short fact pack plus a task brief in a fresh context | `fork_turns="none"` |
| Handoff only | A self-contained task brief in a fresh context, without a shared pack | `fork_turns="none"` |
| Full history | The parent conversation plus a task brief | `fork_turns="all"` |

Use **Handoff only** when tasks share no facts or the user requests separate inputs.
Use full history only when the user explicitly requests it.
If a task requires missing history, ask for the specific facts or permission to share the history.

### Choose models before dispatch

1. Check the host's available models, reasoning levels, and support for individual worker settings without starting workers.
   If the host lacks worker tools, report the limitation before doing any worker tasks.
   Use the sequential fallback only if the user permits the current model to do those tasks.
2. Show the total and a short plan in the user's language.
   Group worker IDs and tasks by proposed model, count, reasoning effort, and context mode.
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

### Prepare the handoff

1. For the default mode, write the shared facts once. Include the common goal, constraints, verified facts, and source references.
   Keep the same facts across models and batches. Exclude tentative conclusions, previous worker answers, and unrelated history.
2. Give every worker a brief with its ID, goal, scope, inputs, permitted output path, and verification steps.
   Specify read-only access when the task requires no writes.
   Include applicable user instructions and exact evidence references. Give competing workers the same problem and evidence.
   Never paste the conversation into a fresh context. If facts are missing, supply only the relevant details.
3. Include these instructions in every brief:
   - Work directly without starting other agents.
   - Return `PASS`, `ISSUES`, or `BLOCKED` with evidence such as `file:line`, command output, or an exit code.
   - For `ISSUES`, list every provable defect in your slice.
   - Repeat the pinned SHA(s) and measurement method when applicable.

## 2. Phase B: Fan Out

1. **Check the entire plan before the first start.** Require host settings that enforce each exact model and requested effort.
   If the host cannot guarantee a choice, stop before dispatch. Explain the limitation and ask for a supported alternative.
   Never rely on a prompt, an automatic router, or a fallback that could select another model.
   Check that the host supports the chosen context mode with each authorized model and effort.
   On Codex, always set `fork_turns` explicitly. Use `"none"` for both fresh modes, even with the parent model.
   Apply the authorized model and effort through the host's worker settings for both fresh modes.
   Use `"all"` only when the inherited model and effort match the authorized settings. Omit overrides for full history.
   If any combination fails, pause the entire batch. Ask for a compatible choice without changing models or exposing history.
2. **Send the prepared inputs** in each worker's initial message. Include the shared facts only in the default mode.
   Dispatch in parallel within the host's concurrency limit. Keep one allocation across all batches.
   Check each start request against the exact model ID and remaining count in the plan.
   Reserve each slot once before dispatch. Never reuse a slot after a worker starts.
   Pause pending starts if a model becomes unavailable or the host reports a mismatch.
   Wait for explicit permission before any substitution, redistribution, or additional start.
   For an authorized sequential fallback, process bounded slices locally. Save a compact summary file per slice.
   Label the report as a sequential fallback.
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

1. **Result Table:** `Worker / Slice / Arm | Model / Effort | Context mode | Status (PASS / ISSUES / BLOCKED / GAP) | Pinned SHA / Scope | Key Evidence`.
   Compare authorized and actual worker counts by model. List any unstarted workers.
   Use host records for actual settings. Label choices as `requested, unverified` when the host provides no evidence.
2. **Issue One-Liners:** List each proven defect once with `file:line` or a reproducer.
3. **Gaps & Dropouts:** Any timed-out, unverified, or missing slices and what remains unchecked.
4. **Race Selection (if used):** Declared rule (`first pass` / `rank all` / `best-of`) and winning arm with evidence.
