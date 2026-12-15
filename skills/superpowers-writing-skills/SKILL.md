---
name: superpowers-writing-skills
description: Use when the user explicitly invokes the legacy superpowers-writing-skills entry for skill pressure tests. Cover baseline and candidate behavior.
---

# superpowers-writing-skills

This name remains available during the 0.9 transition.
Use `auditing-agent-skills` in behavioral pressure test mode when available.
Otherwise, use the steps below.

Select a realistic failure scenario and a near miss. Record the expected behavior.
Run a control without the skill in a fresh context. Record the actual failure.
Change one instruction and repeat the same scenarios in separate fresh contexts.
Report failures and regressions. If isolated runs are unavailable, label the test plan as unexecuted.
