---
name: deslop-code
description: >-
  Use when cleaning AI-generated code slop, redundant abstractions, unnecessary
  defensive checks, narration comments, or unsafe lint/type suppressions from a
  branch diff before commit or PR (提交前代码去噪、清理 AI 废话注释与冗余抽象).
  For read-only standards/spec review use mattpocock-code-review; for production
  risk gating use before-git-push.
---

# deslop-code

Clean AI-generated code slop, narration comments, and unsafe lint/type suppressions from the current branch diff without altering intended runtime behavior.

## 0. Scope & Clean Fast Path

1. Use the files or diff range the caller named. Otherwise inspect the current branch diff against its base branch (default `main`) plus uncommitted working-tree edits (`git diff main...HEAD`, `git diff`, `git diff --staged`).
2. If the user asks only to strip comments and suppressions, run **Comments-Only Mode** (Phase 1B + Phase 2 comment/encoding steps).
3. If the diff is empty or contains no slop, non-exempt comments, or unsafe suppressions, report `▶︎▶︎CLEAN_DIFF▶︎▶︎` and stop without cosmetic edits.

## 1. Audit the Diff

### 1A. Code Slop Targets

Scan touched hunks for patterns that add noise without earning their keep:

- **Redundant internal defensive checks:** Apply the Boundary Discipline test: *is this data crossing an external boundary (CLI, API, config, network, disk) right now?* If not, remove redundant null/type guards and abnormal `try/catch` blocks inside trusted internal code paths.
- **Unnecessary abstractions & bloated diffs (Laziness Protocol):** Collapse one-use wrappers, pass-through helpers, and repeated decision branches into one source of truth passing a simple flag. Prefer the smallest clear diff over boilerplate.
- **Deep nesting:** Flatten nested conditionals with early returns when behavior stays identical.
- **Type-system escapes:** Flag `as any`, unchecked casts, or loose fallback types added solely to silence compiler errors.
- **Local style drift:** Remove patterns inconsistent with surrounding files in the same module.

### 1B. Strict Comment Keep-List & Suppression Audit

Delete narration comments, section banners, commented-out dead code, and long workaround apologies unless a comment proves membership in one of these **five exceptions**:

1. **Legal or license headers.**
2. **External-system gotchas:** Non-obvious behavior forced by a third-party dependency, OS/platform, vendor, or wire protocol we cannot reshape. Surprises in *our own* code are not exempt — delete the apology comment and mark the symbol `MUST_FIX` to rename, extract, type, or redesign so code makes the behavior obvious.
3. **Style-only formatter/linter pragmas** (e.g., `prettier-ignore` or pedantic formatting-only suppressions).
4. **Public API contract doc comments** defining caller-visible behavior or invariants.
5. **Issue or RFC links** documenting a constraint that code cannot express.

When uncertain whether an exception holds, trace before deciding:

- **Suppressions (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `# type: ignore`, `# noqa`, `#[allow(...)]`):** Check the suppressed rule. If it protects correctness or safety rather than pure style, remove or flag the suppression as `MUST_FIX` so the underlying defect is fixed.
- **Constraint comments (`IMPORTANT`, `do not remove`, `do not change wording`, `too risky`, `fine for now`):** Read nearby code, trace the named symbol, and inspect `git log -S` / `git blame` to verify whether the claim is still live. If refuted or stale, delete it. If verified and about our own code, treat it as a candidate to **encode in structure** (type, runtime assertion, unit test, or lint rule) and then delete the prose warning.

## 2. Clean, Fix, Encode & Verify

1. **Remove non-exempt comments and trivial slop directly** (dead paths, unused parameters, redundant internal guards, pass-through helpers, nested branches -> early returns).
2. **Resolve `MUST_FIX` items cleanly:** Apply the smallest root-cause fix inside the current diff scope — never bolt on new symptom guards or widen scope into unrelated refactors. If the true root cause sits outside scope, land the smallest safe in-scope fix and report the remainder open.
3. **Offer structural encodings for verified constraint comments:** Propose the cheapest in-scope type, runtime check, test, or CI lint rule. Encode and delete the comment when already within scope or after user confirmation; otherwise record the unenforced constraint explicitly.
4. **Verify behavior is unchanged:** Run the repository's relevant typecheck, linter, and tests on the modified scope and confirm real passing output before reporting completion.

## Guardrails

- Keep runtime behavior unchanged unless fixing an explicit correctness bug exposed by a removed suppression.
- Never silently delete legal headers, live external-platform gotchas, or public API docs.
- Never rewrite untouched code outside the active diff scope.
- Do not fabricate test runs or claim "clean" without inspecting `git diff`.

## Output Contract

Keep the final report concise:

1. **Summary (1–3 sentences):** What was cleaned and what remained untouched.
2. **Cleanup Ledger:** Counts/locations for `Deleted comments`, `Slop simplifications`, `MUST_FIX root-cause fixes (and open out-of-scope items)`, and `Constraint encodings (applied vs. proposed)`.
3. **Verification:** Exact test/lint/typecheck command(s) run and observed pass/fail result.
