---
name: polish-anything
description: >-
  Use when the user permits revisions and wants a polished
  deliverable ready for use, release, or presentation.
  Exclude quick drafts, simple questions, mechanical edits,
  and read-only reviews. Go beyond “good enough.”
metadata:
  display_name: "Polish Anything — 把任何作品打磨到 99% 完美度"
---

# Refinement and Verification Before Delivery

## Core Philosophy

Good enough is the starting point.
Treat your first completed result as a draft.
Relentlessly close the gap between good and exceptional.
Use expert concepts to think precisely. Use the clearest language to communicate them.

99% is an aspiration, not a self-assigned score.
Use the final version to prove that the user can achieve their goal.
Preserve the user's intent, constraints, and voice. Never manufacture work merely to demonstrate effort.

```mermaid
flowchart TD
    A[User Request] --> B[Define Criteria and Budget]
    B --> C{Quality Reference Available?}
    C -->|Yes| C1[Identify Qualities to Match]
    C -->|No| C2[Establish Quality Standards]
    C1 --> C3[Choose Domain Checks]
    C2 --> C3
    C3 --> C4[Choose a Plausible Failure]
    C4 --> D[Build a Restorable Baseline]
    D --> E[Inspect the Actual Output]
    E --> E0[Test the Checks]
    E0 --> E1[Examine Details and Compare]
    E1 --> F{Material Issue and Feasible Fix?}
    F -->|Yes| G[Fix the Highest-Impact Issue]
    G --> H{Better Without Regression?}
    H -->|Yes| I[Save the New Best Version]
    I --> E
    H -->|No| R[Restore the Best Version]
    R --> O[Reconsider the Approach]
    O --> E

    F -->|No| J[Review the Draft Once]
    J --> K{Fresh Same-Model Subagent Available?}
    K -->|Yes| Q[Independent Review of One Draft or a Blind Pair]
    K -->|No| S[Separate Self-Review]
    Q --> T[Check and Prioritize Findings]
    S --> T
    T --> U{Material Fix Feasible?}
    U -->|Yes| L[Fix and Retest per Section 3]
    U -->|No| M[Check the Final Deliverable]
    L --> M

    M --> X{Required Checks Pass and No Material Defects?}
    X -->|Yes| N[Deliver and Disclose Limitations]
    X -->|No| Y{Recovery Feasible?}
    Y -->|Yes| Z[Fix or Restore and Regenerate]
    Z --> M
    Y -->|No| W[Report Blockers and Unverified Requirements]

    style D fill:#dbeafe,stroke:#2563eb,color:#111
    style E fill:#fef3c7,stroke:#d97706,color:#111
    style R fill:#ffedd5,stroke:#ea580c,color:#111
    style Q fill:#ede9fe,stroke:#7c3aed,color:#111
    style M fill:#d1fae5,stroke:#059669,color:#111
    style N fill:#d1fae5,stroke:#059669,color:#111
    style W fill:#fee2e2,stroke:#dc2626,color:#111
```

## 1. Define Success

- Identify the intended users, context of use, and delivery requirements.
- Turn key requirements into observable actions and expected results. Read the relevant [verification methods](references/checks.md) before you start.
- Resolve ambiguity from available evidence. Ask only if a missing decision could change the goal or permissions. State minor assumptions and proceed.
- Respect existing permissions for uploads, spending, publication, and destructive actions.

### Choose the comparison

Separate the subjects you analyze from the references that define quality.
A competitor can serve both roles. Compare subjects on common dimensions even when the user supplies no quality reference.

- With a reference, identify which qualities to match and which features of the original to preserve.
- Without one, seek relevant examples and professional standards within the user's constraints. If none are reliable, use observable outcomes from the intended task.
- For references or multiple subjects, read [reference analysis](references/reference-analysis.md).
- For complex material, read [information design](references/information-design.md). Lead with the main relationship or decision. Link each decision to its evidence.

### Can the check detect the defect?

Choose a critical requirement where a plausible mistake could pass the current check.
Use an existing failure or simulate one in an isolated copy. Preserve the original and all mandatory checks.
Plan the comparison now. When safe, run the same check on a known good example and the faulty one.
If you need a working draft, run the comparison during its first inspection.

- If the faulty example passes, add a check for the missing outcome. Repeat both cases.
- If the good example fails, investigate the test setup first. Remove only the simulated obstacle if present. Can the same user reach the expected result now?
- Trust the check only if the good example passes and the faulty one fails for the intended reason.
- If you cannot run the comparison, distinguish a hypothetical failure from an observed one. Seek independent evidence.

For example, an export with a blank final page can pass a page count check.
Check that the final page shows the expected conclusion.

## 2. Establish a Working Baseline

Before you start, set a finite limit for attempts based on time, cost, and available runs.
Reserve resources for one review, final production, and final verification.
Proceed to review before another trial consumes these reserves.
Keep the same budget across retries, rebuilds, and recovery. Protect the remaining reserves after review.

- Build an initial version that works end to end as early as possible. Keep a copy you can restore.
- Use quick previews to shorten the feedback cycle. Spend most of your available time and effort on inspection, refinement, and final verification.

## 3. Inspect, Prioritize and Refine

### Every Refinement Iteration

The primary agent must perform these steps on every iteration, including fixes after review and during final verification.

1. Run, read, render, interact with, or recalculate the current version. Try the user's main task.
2. Inspect the whole result first. For visual work, render the current version and zoom in on fine details.
3. Apply the relevant domain tests. Test edge cases and seek a counterexample to the most important claim.
4. Compare each relevant quality with its reference or standard. Check the acceptance criteria. Identify the gap with the greatest user impact. Explain which user goal it impedes.

### Prioritize and check changes

- **P0** blocks the user's goal, breaks a mandatory requirement, or produces an incorrect result. Resolve it before claiming completion.
- **P1** materially impairs usability, reliability, craftsmanship, or perceived polish. Address it after P0.
- **P2** covers minor preferences. Never delay delivery or risk a regression for P2 alone.

Treat P0 and P1 as material defects. A fix is feasible only if you can make and test it within the remaining budget and permissions.
Require a meaningful expected benefit relative to cost and risk.

1. Fix the highest-impact feasible material issue first. Repeat the affected tests immediately. Compare the result with the best verified version under equivalent conditions.
2. Keep the change only if it improves the result without a regression. Preserve the new best version.
3. Otherwise, undo only your own change. Protect the user's work. Do not repeat a failed approach without new evidence.
4. After repeated failures, identify the assumption shared by the attempts. Test it against the criteria and references before another attempt. Rebuild the affected part if necessary. Never relax a requirement to pass.

## 4. Independent Review

When you think the work is complete, treat it as a first draft.
Only the primary agent can start this stage, once per deliverable. Use the best available draft if further fixes appear infeasible.
If you conduct this review as a subagent, return findings only. Do not edit, delegate, or restart this workflow.

- Start a fresh subagent with the same model and no creation history when permitted.
- Share only the original requirements, constraints, acceptance criteria, original references, and relevant drafts within the permitted scope.
- Exclude your rationale, self-assessment, and expected answers. Require a read-only review. Prohibit changes, further delegation, and recursive use of this workflow.
- If you cannot obtain that review, test each criterion for counterexamples with a different method. Disclose that you performed a self-review.

If two viable drafts exist and the choice depends on judgment, compare them during this one review.
Compare revisions of the deliverable. Keep the identities of subjects in a factual comparison when those identities matter.
Randomly label review copies A and B. Keep the mapping private until the reviewer records a verdict.
Hide version clues such as filenames and change notes without changing evidence the user needs.
Give each draft equivalent inputs and separate mutable state.
If you cannot conceal authorship or order, disclose that limit. Never call self-review blind.
With only one viable draft, review it directly.

Use these instructions for both modes.

> Assess the work and its implementation from the perspective of a demanding professional.
> Try the intended task. For complex reports, trace a key conclusion to its evidence.
> When a quality reference exists, check the requested qualities and the features the user wants to preserve.
> Identify the issue that most limits overall quality, craftsmanship, and perceived polish.
> For each finding, report its location, evidence, severity, user impact, verification method, and remaining uncertainty.
> Identify material concerns you excluded from scope and explain each exclusion.
> For a pair, assess each draft against the criteria before comparing them. Choose A, B, a tie, or neither.
> Explain which evidence determines the verdict. Flag any criterion you cannot assess.
> If you find no material defects, say so.

Check each exclusion against the original request. Test the findings yourself.
Either version can win. On a tie, keep the previous version if it still meets the criteria. If neither qualifies, address the blocking defects.
Reject any preference that conflicts with a mandatory requirement or conceals a regression.
Mark this stage complete even if a structural defect requires a rebuild.
For the final refinement pass, apply section 3 to verified material issues in order of impact. Retest fixes yourself without another review.
If no meaningful fix remains, proceed directly to final verification.

## 5. Final Verification

- Produce the deliverable to the final specifications. Open or run the exact version the user will receive. A preview cannot prove that the export succeeded.
- Any change invalidates earlier evidence for the affected parts. Repeat the affected tests, including those for dependent behavior and possible regressions.
- If a required test fails or remains unverified, assess recovery options. Apply the same rule to unresolved material defects.
- If recovery is feasible, fix the problem or restore the best version. Regenerate the deliverable as needed. Repeat final verification. Never retry an unchanged failure without new evidence.

## 6. Completion Criteria

Finish only when all mandatory criteria and tests pass, no material defects remain, and further changes offer no meaningful benefit.
Report the evidence for the final choice, remaining defects, and unverified requirements in the requested format.

If recovery is infeasible, stop. Distinguish failed requirements from unverified ones. Explain the impact and the blocker.
Provide the best usable partial result only if the user permits it. Never present it as complete.
