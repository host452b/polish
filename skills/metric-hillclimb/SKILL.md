---
name: metric-hillclimb
description: >-
  Use when iteratively optimizing a single quantitative metric (throughput,
  latency, memory, build time, eval score) via repeated hypothesis, edit,
  measurement, and keep-or-revert cycles toward a target (指标爬坡优化、持续压测提速、迭代刷分).
  For auditing a single benchmark claim use benchmark-checklist; for AI agent
  post-training or harness evolution routing use evaluating-evolving-agents.
---

# metric-hillclimb

Supervise an iterative optimization loop against one measurable metric with strict experimental integrity.

**Core discipline:** *One hypothesis, one measurement, keep past noise or revert in full.* Never stack untested changes, never claim a speedup from code inspection, and never relax the metric or test gate to manufacture a win.

## 1. Ground Workload, Metric & Stop Predicate

1. Trace the target path and name the realistic workload dimensions that move the result (data size, history length, state shape, concurrency).
2. Pick a concrete workload case that reproduces the user's complaint. If no case reproduces it, fix the reproduction before hillclimbing.
3. Lock **three parameters** upfront (use the user's numbers when supplied; otherwise state and confirm defaults once):
   - **Primary metric & direction** (e.g., p95 latency lower-is-better, completed requests/sec higher-is-better).
   - **Regression gate:** The functional test suite / correctness check that must remain green after every change.
   - **Checkable stop predicate:** Pair a quantitative target with a **minimum iteration floor** (e.g., `>= 40% faster than baseline AND >= 8 iterations`) so a lucky noisy jump cannot end the loop early.

## 2. Build, Prove & Freeze the Measurement Harness

1. Build one repeatable command that emits the primary metric plus **error count** and **work-done count**.
2. **Prove sensitivity:** Run contrasting realistic workloads (the target case vs. an easier case) and confirm the harness clearly separates them. If it cannot distinguish them, fix the workload or metric first.
3. **Audit before freezing:** Check the harness against `benchmark-checklist` (completed work inside the timer, matched warmup/build mode/concurrency, repeated alternating samples using median of `N` rather than a single run).
4. **Freeze the harness** for the rest of the run. Record the baseline metric (median + spread) and one green run of the regression gate before any code edit.

## 3. Maintain a Gitignored Decision Ledger

Create a `decision.tsv` outside tracked git files (e.g., `/tmp/hillclimb-<slug>/decision.tsv` or a gitignored path) with one row per attempt:

```text
id	hypothesis	change	before	after	delta	tests	verdict	note
```

Read `decision.tsv` before forming each new hypothesis so the loop never repeats a disproved idea.

## 4. Run the Hypothesis-Measure-Keep/Revert Loop

For each iteration:

1. **Ground the hypothesis in architecture or profiling:** State a specific causal mechanism (`"eliminate per-row regex compilation inside parseRow which accounts for 34% of CPU samples"`), never vague guesses (`"try memoizing something"`).
2. **Execute one isolated edit:** Make the smallest clean change testing that hypothesis. When multiple independent hypotheses are live and the host supports background subagents, fan them into isolated git worktrees (see `superpowers-using-git-worktrees`) and measure each against the same frozen harness.
3. **Measure and gate:** Run the frozen harness (before vs. after under matching conditions) and run the regression gate.
4. **Keep or revert immediately:**
   - **Keep** ONLY when the metric moves clearly past measurement noise AND the regression gate stays green. Correctness and simplicity outrank the number: **revert** a win that breaks behavior, and **keep** a simplification that holds the metric (Laziness Protocol).
   - Commit each accepted win as one clean, single-purpose commit (`git add <files>`, never `git add -A`).
   - **Revert in full** when the metric regresses, stays inside noise, or fails tests. Never keep a tweak that "might help later."
5. **Log the attempt** to `decision.tsv` whether `kept` or `reverted`.

## 5. Break Plateaus & Stop Cleanly

- **On a stall (3+ consecutive reverts):** Do not tweak constants endlessly. Pivot optimization category (algorithm / data layout / allocations / I/O batching / concurrency), combine complementary near-misses, re-profile on the new baseline, or test a deeper structural change.
- **Stop condition:** End when the stop predicate passes, or when remaining ideas are marginal relative to risk/complexity. Never weaken the stop predicate to declare victory. If blocked by an external bottleneck or noisy environment, surface it explicitly rather than spinning.

## Output Contract

Report in this exact order:

1. **Metric & Stop Predicate:** Primary metric, workload, stop predicate, and frozen harness command.
2. **Result:** `baseline -> final` with units, `%` delta, sample count/spread, and regression gate status.
3. **Iteration Summary:** Total runs (`kept` vs. `reverted`) plus one line per accepted commit (`SHA | mechanism | delta`).
4. **Artifacts & Next Idea:** Path to `decision.tsv` and the single highest-leverage untried hypothesis if pushed further.
