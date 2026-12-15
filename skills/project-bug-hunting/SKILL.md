---
name: project-bug-hunting
description: Use when the user explicitly invokes the legacy project-bug-hunting entry for a repository contract sweep. Scope includes C++, Python, and mixed projects.
---

# project-bug-hunting

This name remains available during the 0.9 transition.
Use `find-a-bug` in repository sweep mode when available.
Otherwise, use the steps below.

1. Record the revision, scope, supported environments, and time budget.
2. Check documentation, calls, configuration, artifacts, lifecycle, versions, and tests against observable behavior.
3. Trace each reachable mismatch to its contract. Test alternative explanations.
4. Report confirmed impact, evidence, reproduction steps, open hypotheses, and coverage gaps separately.
