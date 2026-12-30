---
name: evaluating-deliverables
description: >-
  Use when the user wants a verdict on a finished artifact, a blind comparison of drafts, or a test of acceptance criteria.
  For production and final edits use polish-anything. 成品验收、匿名盲评、验收标准反例。
---

# Evaluate a deliverable

Default to read-only review. Preserve the originals. Respect limits on delegation, private data, cost and external actions.
If the user wants a release decision on a diff, use the release review workflow instead.

## Define the decision

Identify the intended user, their main task, the actual artifact and any mandatory conditions.
Separate mandatory conditions from preferences before seeing which draft wins.
State the observable result that would change the verdict. Resolve minor ambiguity from the brief.
Evaluate each supplied version under the same conditions. Never invent another draft to force a comparison.

## Test the test

Choose the most consequential way a defective result could pass.
Use an existing failure or change one fact in a disposable copy when safe.
Run the same check on a known good case and the faulty case.

| Observation | Action |
|---|---|
| Both pass | Add a check for the missing outcome. Repeat both cases. |
| The good case fails | Remove the simulated obstacle. Check the same account, target and setup before blaming the artifact. |
| Only the faulty case fails | Inspect the failure reason. An unrelated error invalidates the comparison. |
| A control is unavailable | Label the example hypothetical. Seek direct evidence and qualify the verdict. |

For example, a readable PDF can have a blank last page.
Keep the page count constant. Check for the required conclusion on the rendered page.
A defective check alone does not establish a defective PDF.

## Compare without revealing order

For a blind pair, assign random labels before review. Keep the key private until the reviewer records a verdict.
For two self-contained files of the same type, run this helper from the skill directory.

```sh
python3 scripts/blind_pair.py draft1.pdf draft2.pdf
```

The helper prints a new temporary directory. Share only its `review/` files with the reviewer.
Keep `key.json` outside the review context. Remove temporary copies after the decision when no longer needed.
The helper preserves file contents. Inspect visible names, embedded metadata and missing dependencies before claiming anonymity.
For linked projects, use separate working copies with equivalent data and independent mutable state.

When permitted, give a fresh independent reviewer the brief, evidence, criteria and labeled artifacts only.
Omit the change history, costs, expected winner and author comments.
Require a read-only verdict. Prohibit further delegation.
If the reviewer knows the mapping, disclose the limitation. Never describe a self-review as independent or blind.

## Decide and retest

Inspect the exact output through its normal entry point. Trace a decisive claim to its source.
For each version, record the strongest evidence for and against acceptance before comparing versions.
Name the user goal each material defect impairs. Identify consequential concerns you excluded and explain why.
Reconsider any exclusion that affects a mandatory condition.

- For one draft, accept, reject, or state which evidence prevents a verdict.
- For a pair, select either version, a tie, neither, or insufficient evidence.
- A preference cannot outweigh a failed requirement. Allow the earlier draft to win.
- Report the decisive evidence, the highest-impact correction, a regression to guard against and any untested requirements.

If the user requests another iteration, keep a recoverable baseline. Apply only authorized changes.
Repeat the decisive check and test the strengths of the previous version. Keep the better qualifying result.
Stop when no material improvement remains or the agreed budget ends. Report any unresolved blocker.
