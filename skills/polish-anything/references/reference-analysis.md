# Reference analysis

## Identify the role of each input

A subject is what you analyze or change. A quality reference shows what the user wants to match.
Evidence supports a claim. The best verified version shows whether your latest change helped.

For example, two codebases can be subjects of a comparison. A sample report can guide the presentation of that comparison.
Use only the requested qualities of the sample. Verify the technical claims against the codebases.

## Match specific qualities

For each requested quality, identify the reference evidence, the observable target, and what must stay unchanged.
Use the original work to verify those boundaries. Apply the user's constraints if examples conflict.

| Input | What to compare | What still needs evidence |
|---|---|---|
| Screenshot | Visual hierarchy, typography, spacing, optical alignment, contrast | Behavior, motion, other screen sizes |
| Interaction diagram | Actions, state transitions, recovery paths | Actual timing and runtime behavior |
| Recording | Feedback, transitions, timing, perceived latency | Unseen states and measured performance |
| Source code | Interfaces, constraints, implementation choices | Actual execution under the target configuration |

Compare equivalent states under the same conditions. Inspect both views at normal size before you magnify details.
For example, match the spacing and text hierarchy of a reference card. Keep the original brand, content, and actions.
Test with the original labels at a narrow width. A longer label may exceed the available space.

If a reference is inaccessible, identify the affected comparisons. Use other evidence for the remaining tests.
Never claim a match you could not verify.

## Compare multiple subjects

Choose common dimensions that affect the user's decision. Apply the same test to each subject where possible.
State relevant versions, workloads, platforms, and other differences that limit comparison.
Mark missing evidence as unknown. Distinguish it from evidence of absence.

For each material difference, explain the practical consequence. Separate measured results from inference.
Similar interfaces alone cannot establish shared code, common ancestry, or compatibility.
Use source history to distinguish shared code, a copy, a migration, and an independent implementation.
