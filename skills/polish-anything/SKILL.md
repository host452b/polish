---
name: polish-anything
description: >-
  Use when creating or improving any substantial deliverable
  that demands exceptional quality, professional craftsmanship,
  meticulous refinement, or near-perfect execution.
  Reject “good enough.” Deliver work ready for use, release, or presentation.
metadata:
  display_name: "Polish Anything — 把任何作品打磨到 99% 完美度"
---

# Refinement and Verification Before Delivery

## Core Philosophy

Good enough is the starting point.
Treat your first completed result as a draft.
Relentlessly close the gap between good and exceptional.

Before delivery, use the final version to prove that the user can achieve their goal.

This skill applies to code, design, research, writing, presentations, animations, and other artifacts.
Use it when the user permits revisions, including hands-on testing, fixes, and final refinement.
Exclude quick drafts, simple questions, mechanical edits, and read-only reviews.

```mermaid
flowchart TD
    A[User Request] --> B[Define Acceptance Criteria]
    B --> C[Research & Reference]
    C --> D[Build Working Baseline]

    D --> E[Verify Actual Output]
    E --> F{Material Defects?}

    F -->|Yes| G[Fix Highest-Impact Issue]
    G --> H{Improved?}
    H -->|Yes| E
    H -->|Repeated Failure| I[Rethink or Rebuild]
    I --> E

    F -->|No| J[First Draft]
    J --> K[Independent Review by a New Subagent]
    K --> L[Final Refinement]
    L --> M[Verify Final Deliverable]
    M --> N[Deliver & Disclose Limitations]

    style D fill:#dbeafe,stroke:#2563eb,color:#111
    style E fill:#fef3c7,stroke:#d97706,color:#111
    style G fill:#fef3c7,stroke:#d97706,color:#111
    style J fill:#fee2e2,stroke:#dc2626,color:#111
    style K fill:#ede9fe,stroke:#7c3aed,color:#111
    style M fill:#d1fae5,stroke:#059669,color:#111
    style N fill:#d1fae5,stroke:#059669,color:#111
```

## 1. Define Success

- Identify the intended users, the context of use, and the delivery requirements.
- Study real-world references, existing work, and reliable benchmarks.
- Turn key requirements into observable, verifiable acceptance criteria.
- Specify the actions, expected results, and [verification methods](references/checks.md).

## 2. Establish a Working Baseline

- Build an initial version that works end to end as early as possible.
- Keep a baseline you can restore.
- Use quick previews to shorten the feedback cycle.
- Reserve most of your effort for inspection, corrections, and final verification.

## 3. Inspect, Prioritize and Refine

- Run, read, render, interact with, or recalculate the actual deliverable.
- Compare it with the references and acceptance criteria item by item.
- Actively seek counterexamples that could show the work is incomplete.
- Fix the issue with the greatest impact on overall quality first.
- Repeat the verification under the same conditions. Test for regressions.
- If repeated adjustments bring no improvement, reconsider your assumptions or redo the work.
- Inspect details and edge cases that are easy to miss.

## 4. Independent Review

When you think the work is complete, treat it as a first draft.

When the environment permits, start a new subagent that uses the same model you are using.
Ask the subagent to conduct an independent, read-only review from the perspective of a demanding professional.

Give the subagent only the following information.

- The original user requirements
- The acceptance criteria
- The original reference materials
- The current candidate for delivery

Avoid sharing your creative process, justifications for design choices, self-assessment, or predetermined answers.

Verify the findings. Then complete one more round of comprehensive refinement.

## 5. Final Verification

- Produce the deliverable to the final specifications.
- Open or run the actual version you will deliver.
- Verify the key requirements and fixes again. Test for possible regressions.
- Identify known shortcomings and anything you could not verify.
- Never claim that a requirement passed verification if you did not verify it.
