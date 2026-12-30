---
name: polish-anything
description: >-
  Use when the user wants a substantial deliverable ready for real use, presentation, or release and permits revisions.
  Skip rough drafts, simple questions, mechanical edits, and read-only reviews.
---

# Polish Anything — Aim for 99% Perfection

Treat the first complete result as a draft. The 99% target expresses an ambition. Never invent a quality score.
Judge success by what the user can do with the final deliverable.

## Execution flow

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
    J --> K[Fresh Independent Reviewer]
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

If you are the independent reviewer, follow only the reviewer instructions below.
For read-only requests, report findings only. Keep drafts and mechanical edits within the requested scope.

## Define acceptance criteria and select references

- Identify the audience, the task, and the exact deliverable from the request and available materials.
- Preserve the user's priorities, style, format, deadlines, and permissions. This skill grants no authority to upload, spend, publish, or destroy data.
- Express each critical requirement as a user action with an observable result. For example, a colleague must get the expected total with the documented command from the delivered ZIP file.
- Start with the user's examples, existing work, and actual conditions of use. If you need a benchmark, consult relevant examples or primary sources within the permitted scope. Identify a specific feature to compare. The user's explicit requirements take priority.
- Use specialist skills for domain methods. Read only the relevant [checks by domain](references/checks.md) as needed. Reuse evidence that still applies to the current version.

## Build a working baseline and check the output

Check the time, run limits, and cost budget. Reserve enough resources to generate and test the final version.
Spend most of the available effort on checks and corrections when possible.

1. Try the existing artifact first. For new work, complete the path from input to usable output early. Keep a recoverable copy.
2. Follow the user's actual steps. Open, run, read, render, or recalculate the result as appropriate. Check the whole task before you inspect details. Test an edge case that could expose a false assumption.
3. Compare the result with the criteria and references. Fix the defect that most impedes the user. Give correctness, data integrity, and explicit constraints priority over preferences.
4. Repeat the check under the same conditions. Check related behavior for regressions. If a change fails, examine the evidence before another attempt.
5. After repeated failures, return to the best version. Reconsider the assumption behind the fix. Try a different approach or rebuild the affected part. Protect the user's originals and existing changes.
6. Stop iterating when the result meets the critical requirements or another trial would consume the final test budget. If limits prevent further work, complete the remaining feasible checks. Keep the best usable version. Record unmet requirements.

## Review the first draft and refine it

**Author.** When the candidate first appears ready, request one independent review if the user and environment permit it.
Use a fresh subagent with no access to the creation history. Give it the reviewer instructions below.
Share only the original request, constraints, acceptance criteria, essential references, and candidate within the authorized environment.
Omit your rationale, expectations, and self-assessment.

**Reviewer.** Inspect the candidate as the intended user would. Do not edit the original, implement fixes, or delegate.
For checks that change state, use only an authorized temporary copy or isolated environment. Protect external systems from side effects.
If you lack isolation or write permission, skip those checks. Report material defects, locations, reproduction evidence, and gaps in coverage.
If you find no material defects, say so.

**Author after review.** Check each finding against the original request and the evidence. Fix the defects you can substantiate. Retest the changes yourself without another review cycle.
If isolation, sharing, or delegation rules prevent independent review, use a different method to check the result yourself.
Disclose that no independent review took place.

## Check the final deliverable and report limitations

1. Generate the deliverable to the requested specifications. Open or run the exact file, build, or page the user will receive. A preview cannot establish that the export succeeded.
2. Check the version. Repeat the critical user actions. Check fixes and related behavior for regressions. Repeat affected checks after the last change.
3. Present the deliverable first. Follow the requested format. Summarize significant tradeoffs and limitations. Distinguish passed, failed, and untested requirements. If a critical requirement remains unmet, explain the impact without claiming readiness.
