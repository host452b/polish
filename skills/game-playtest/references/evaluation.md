# Playtest evidence

Use the runner output as a starting point. Read the original ticket and inspect available frames or recordings.
When the user supplies only a recording, cite time offsets and mark unknown build fields.

| Question | Evidence to check | Limit |
| --- | --- | --- |
| Did the rule work? | Expected state, observed state and relevant events | One screenshot cannot establish a transition. |
| Could the player finish? | Route from launch to goal, failure recovery and restart | A completion marker alone is a report. |
| Did the player understand? | First action, hesitation, mistaken inputs and explanations | Automated input cannot establish understanding. |
| Was the choice engaging? | Alternatives, stakes, reward timing and voluntary replay | Completion alone cannot establish enjoyment. |

For each question, report observed, contradicted or unverified. Cite a file, timestamp or player statement.
Distinguish a human observation from scripted input. Preserve disagreements between the screen and game state.
Without player evidence, present a hypothesis and a test. Leave the fun score empty.
If the user requests a score, identify its source, scale and sample size. Keep unobserved dimensions separate.

## Compare runs

Check build identifiers, scenario, seed, difficulty, save, inputs and checkpoint.
The runner rejects repeated sessions and mismatched scenario names.
It returns null state differences when either state is missing or the scenes differ.
An empty object means the supplied states match. Review the raw values for units and tolerances.
Changes in event history can reflect the 32-event limit. Never infer event absence from a truncated history.
Compare outcomes across repeated attempts before attributing a change to one parameter.

## Choose one next test

Rank observed blockers by impact on the loop and strength of evidence.
Identify one change, the expected observable result and a reason to reject the change.
Classify the owner as gameplay, feedback, asset, balance or design. Leave implementation to the owner.

For example, suppose energy increases after rest while the display stays unchanged.
Inspect the next frame and ask the player what changed.
If the display stays stale, investigate the HUD update before increasing the reward.
