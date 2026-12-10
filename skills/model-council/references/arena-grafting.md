# Track D: Artifact Arena (Parallel Candidates, Cross-Judge & Grafting)

Use Track D when a single attempt at a non-trivial code, API, architecture, or specification artifact risks locking in the wrong shape, and you want `N` parallel candidates to build real competing versions, score them blindly with a cross-vendor judge, pick the cleanest base, and graft the best ideas from losing candidates.

Open a task/todo entry per phase (`Frame`, `Fan out`, `Cross-judge`, `Pick`, `Graft`, `Verify`) before dispatching candidates.

## Phase A: Frame

Every candidate receives the **exact same prompt** (the contract):

1. **Name the concrete artifact** each candidate must produce (files, module, design doc, patch).
2. **Derive a private rubric** of 3–6 concrete, gradeable criteria for success on *this* task. Candidates **do not** see the rubric; the Chair and Cross-Judge use it in Phases C–D.
3. **Select runners** via `council_runner.py probe` across distinct model families (minimum 2 runners; typically 3). For generation-bound rather than judgment-sensitive work, you may repeat one strong family across distinct design constraints.
4. **Isolate outputs:** Give every candidate its own writable location — an isolated git worktree where possible (see `superpowers-using-git-worktrees`), otherwise `/tmp/arena-<slug>/candidate-<n>/`. Never let two candidates share a writable tree.

## Phase B: Fan Out

Spawn all `N` candidates in parallel (`run_in_background: true` or parallel CLI dispatch) with:
- The identical task prompt and shared neutral Fact Pack (Section 2 of `SKILL.md`).
- Each candidate's private output path / worktree.
- Instructions to produce both the **artifact** and a **short rationale** naming the alternatives it considered and rejected.

If a candidate produces no output or times out, proceed with `N - 1` and record the dropout.

## Phase C: Cross-Judge (Blind Cross-Vendor Review)

After Phase B finishes, spawn **one read-only judge** from a **different model vendor/family than the Chair/parent** (using `council_runner.py probe` or an external CLI seat):
- Label candidates neutrally by path (`candidate-1`, `candidate-2`, ...) without model names.
- Provide the private rubric from Phase A.
- Instruct the judge to score every candidate criterion-by-criterion with concrete evidence and recommend one base.
- If no cross-vendor model is available in the environment, skip Phase C and state explicitly that cross-judge did not run.

## Phase D: Pick a Base

Read every candidate artifact end-to-end before choosing. Score each against the rubric criterion-by-criterion (not holistic feel), then compare your scorecard with the cross-judge's verdict:
- **Agreement** confirms the pick.
- **Disagreement** signals either bias or an ambiguous rubric — re-read both rationales before deciding.
- Pick the base a future maintainer can extend most easily without breaking invariants. On a tie, prefer the cleaner boundary and smaller surface area (Laziness Protocol).

## Phase E: Graft

Inspect each losing candidate once more for specific wins worth porting into the chosen base (usually 1–2 targeted ideas per candidate, not a wholesale blend):
- Fold each graft in **by hand** so the final artifact stays coherent under one unified mental model — never paste fragments mechanically.
- **Convergence:** If candidates independently converged on one shape, note the consensus and ship it without forced grafting.
- **Wild divergence:** If candidates pulled in incompatible directions, Phase A was under-specified — tighten the contract and re-run rather than averaging incompatible designs.

## Phase F: Verify

Verify the synthesized artifact with real execution (tests, typecheck, build, or runnable reproducer — see `superpowers-verification-before-completion`). If verification catches a defect the arena missed, check whether Phase A was mis-specified (re-frame) or a losing candidate caught it (return to Phase E to graft the fix). Do not paper over it.

## Track D Output Contract

Deliver:
1. **Synthesized Artifact** at the target workspace path.
2. **Synthesis Note:** Chosen base and why, cross-judge verdict (or explicit note that Phase C was skipped), each graft with its source candidate, rejected ideas and why, any convergence/dropouts, and exact verification command + observed result.
