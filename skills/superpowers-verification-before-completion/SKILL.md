---
name: superpowers-verification-before-completion
description: Use when the user explicitly invokes the legacy completion check to verify a result against current evidence. Check the reported target and revision.
---

# superpowers-verification-before-completion

This name remains available during the 0.9 transition.
Use `before-git-push` in evidence only mode when available.
Otherwise, use the steps below.

Identify the exact claim, target, and revision.
Run the relevant check and inspect its exit code and output.
Reuse matching evidence while inputs remain unchanged. Rerun affected checks after changes.
Separate verified results from failed, skipped, or unavailable checks. This check never authorizes publication.
