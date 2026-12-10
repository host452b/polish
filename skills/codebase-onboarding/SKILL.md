---
name: codebase-onboarding
description: >-
  Use when onboarding to an unfamiliar or legacy codebase to trace how a
  subsystem runs end-to-end, decide module ownership or layering, or dig through
  git commits and PR/MR history to explain why code was written that way
  (/how, /why, 接手旧项目、梳理调用链、考古历史设计原因). For external docs research
  saved as repo notes use mattpocock-research; for engineering blind-spot audits
  use find-blind-spots.
---

# codebase-onboarding

Explain an existing codebase accurately along two orthogonal axes: **`How`** (runtime call chain, architecture mental model, and layering ownership) and **`Why`** (record-backed historical rationale from git commits, PR/MR discussions, and ADRs).

## 0. Pick Mode & Scope

Infer the mode from the user's question without unnecessary back-and-forth:

- **`How` mode:** `"How does X work?"`, walkthrough before editing, or ownership/layering questions (`"where should this live?"`, `"which package owns this?"`, `"is this the right layer?"`).
- **`Why` mode:** `"Why does X work this way?"`, `"why did we pick Y?"`, threshold justification, regression archaeology, or past trade-offs.
- **Combined `How + Why` mode:** Picking up a legacy module where both current behavior and original design intent matter.

If scope is mildly ambiguous, state your interpretation in one line and proceed strictly **read-only** so the user can redirect cheaply.

## 1. `How` Mode: Runtime Call Chain & Mental Model

1. **Offload heavy exploration when possible:** If the subsystem spans multiple packages or deep call trees and the host provides a read-only subagent, spawn one read-only explorer with this goal: *write an architectural explanation for a senior engineer unfamiliar with this area so they walk away with a reliable mental model and can work in it confidently.* Present its findings cleanly without losing `file:line` citations.
2. **Trace the real execution path:** Follow entry point -> validation/parsing -> core state transitions -> external I/O / side effects -> return/output. Cite concrete `file:line` anchors instead of summarizing from filenames.
3. **Explain structure & ownership:**
   - State what owns each piece of mutable state and which invariants hold across boundaries.
   - Include a compact ASCII or Mermaid flow diagram only when control/data flow crosses 3+ modules.
   - For placement questions (`"where does this belong?"`), cite the existing module's boundary and nearby precedents before recommending a package or layer.

## 2. `Why` Mode: Record-First Decision Archaeology

**Iron Law:** *Answer from the historical record, never invent motives by reading current code alone.*

1. **Dig through primary history (read-only):**
   - Inspect introducing and modifying commits: `git log -L <start>,<end>:<file>`, `git log -S "<symbol>" --stat`, `git log --follow -p <file>`, and `git blame -M -C <file>`.
   - Inspect linked PR/MR discussions and review threads when CLIs/remotes are available (`gh pr list --search`, `gh pr view --comments`, `glab mr list`, `glab mr view --comments`).
   - Check in-repo ADRs, design docs, changelogs, and issue references cited in commits or comments.
2. **Label every claim by evidence source:**
   - **`[RECORD]`** — Directly supported by a cited commit SHA, PR/MR number, ADR, or author quote.
   - **`[INFERRED]`** — Analytical deduction connecting partial records; never presented as the author's stated intent.
   - **`[UNANSWERED]`** — Gaps the available record does not explain (e.g., squashed commits, shallow clone, missing external tracker access).

## Guardrails

- Keep all exploration strictly read-only.
- Never fabricate commit SHAs, PR numbers, callers, or author intentions.
- If a shallow clone or missing tracker token limits `Why` archaeology, state the exact visibility limit upfront.

## Output Contract

- **`How` output:** (1) High-level mental model (2–4 sentences + optional small flow diagram), (2) End-to-end call chain with `file:line`, (3) State ownership, invariants & gotchas, (4) Layering/placement answer (when asked).
- **`Why` output:** (1) Direct answer upfront, (2) Chronological decision trail citing commit SHAs / PRs / ADRs (`[RECORD]` vs. `[INFERRED]`), (3) What the record leaves `[UNANSWERED]`.
