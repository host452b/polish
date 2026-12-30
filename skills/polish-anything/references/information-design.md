# Information design for complex work

## Build a mental model

Start with the decision or relationship the reader needs to understand. State the scope and the most consequential uncertainty.
Use progressive disclosure to control cognitive load. Move from the system to its parts, then to evidence.

- Show the main path first. Group secondary paths by responsibility or user task.
- Keep one level of abstraction per view. Separate system dependencies from individual function calls.
- Use visual hierarchy to make the main finding easy to find at reading size.
- Keep exceptions that change the decision beside the claim. Put supporting detail in a linked section if necessary.

## Choose a representation

| Reader's question | Useful representation | Detail to preserve |
|---|---|---|
| Who depends on whom? | Small dependency diagram | Arrow direction, dependency type, optional paths |
| Where do implementations differ? | Comparison matrix | Same dimensions, missing evidence, practical consequences |
| What happens during execution? | Call sequence or data flow diagram | Entry point, state changes, external effects |
| How did this change? | Timeline | Version, date, source, uncertainty |

Use the smallest view that answers the question. Split crowded diagrams by subsystem.
Use prose when one sentence explains the relationship.

## Compress without losing evidence

Use an established term when it replaces a longer explanation accurately. Define unfamiliar terms briefly on first use.
Keep names consistent. Remove repetition before you remove evidence, conditions, or exceptions.

For example, “A uses B” omits the platform and condition.
“On Windows, A loads B only for previews” preserves both.
Attach the original trace or source location to that claim.

## Test readability

Read the opening in isolation. Can the intended reader identify the main relationship and its consequence?
Trace every claim that affects the decision to its original evidence from the reader's view.
Give each such claim a source location or a short key to an evidence table.
Include the version and conditions that affect the claim. Mark unsupported conclusions as uncertain or remove them.
Verify that the summary preserves direction, scope, and uncertainty.
Inspect diagrams and tables at the intended size. Revise crowded labels, ambiguous arrows, and comparisons that require repeated scrolling.
