# loop-goal

Give the agent a result to deliver, a way to check it, and any limits.
The [standalone skill](../skills/loop-goal/SKILL.md) includes the complete English Universal Master Prompt and the rules for execution and handoff.

## Start a goal

The skill prefers the current client's native goal mode. It reuses a matching goal when possible.
The client manages continuation, pause, and completion. The skill supplies the same research, review, and verification steps in either mode.
If native mode is unavailable, the agent works in the conversation and keeps a checkpoint.
It never starts a parallel loop to bypass a pause or budget limit.
If another goal occupies the only slot, the agent leaves it intact and reports the conflict.
After a timeout, it checks whether the host started the goal before doing any work.

> Use loop-goal to fix sales.py for finance operations. Sum integer cents by exact customer name. Count duplicate rows. Test orders.csv, then replay partner.csv and compare the result with partner.json. Allow two edits. Keep the inputs intact and work offline.

For simple tasks, the agent acts and checks the result directly.
For complex tasks, it compares three approaches, builds a working version, tests it, and reviews the result.
It uses the actual date for research and treats 2030 as a design exercise.
It must disclose missing tools, sources, and independent review.

For example, an agent could repair the parser, use a decimal library, or ask upstream systems to supply integer cents.
The last option changes the input contract. Here the agent must keep the original inputs.

## Combine skills as the work changes

> Turn this draft into a short illustrated guide for new users. Keep the product labels exact. Check the text and illustrations together.

The agent checks the skills available in the current session. You can describe the outcome without naming any skills.
The agent can use a different combination after each evaluation. It can also keep using a skill that still fits.

| Current need | What the agent does | What to check |
| --- | --- | --- |
| The draft hides the main action. | Use an editing skill to put the action first. | Preserve facts, exceptions, and exact labels. |
| Readers need to see the result. | Give the revised steps to an illustration planner. | Match each callout to the correct step. |
| The brief requires actual images. | Use an available image tool within the user's permissions. | Inspect the rendered image against the brief. A plan alone leaves this check open. |
| A diagram reveals a missing step. | Correct the prose and the affected illustration together. | Check the sequence, captions, and labels again. Preserve unrelated artwork. |

One controller tracks the goal and budget throughout. Specialist skills contribute methods without starting separate goal loops.
On another client, the agent checks which skills remain available. A checkpoint records prior work without granting new permissions.
If you require a specific skill and the client lacks it, the agent reports the gap and continues independent work.

## Load the skill

Install the [polish plugin](../README.md#install) or copy the single file. Choose one method per client.
From the repository root on macOS or Linux, run these commands for clients that scan the shared skills directory.
The second command stops if the destination already exists.

```sh
mkdir -p "$HOME/.agents/skills"
mkdir "$HOME/.agents/skills/loop-goal" && cp skills/loop-goal/SKILL.md "$HOME/.agents/skills/loop-goal/"
```

| Client | How to start |
| --- | --- |
| Codex | Ask `$loop-goal` to start or resume a [native goal](https://developers.openai.com/cookbook/examples/codex/goals/readme) for your task. |
| Grok Build | Run `grok inspect` to check discovery. Ask Grok to use `loop-goal`. |
| [Pi](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md) | Use `/skill:loop-goal`. For one session, run `pi --skill ./skills/loop-goal` from the repository root. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Use `/polish:loop-goal` with the plugin. For standalone use, copy the folder to `~/.claude/skills/loop-goal` and enter `/loop-goal`. |
| [OpenCode](https://opencode.ai/docs/skills) | Ask the agent to load `loop-goal`. Check skill permissions if it does not appear. |
| OpenCodex or another client | Ask the agent to read and follow the local file. If it cannot read files, paste everything after the closing frontmatter delimiter. Then append your task. |

The [Agent Skills format](https://agentskills.io/home) carries instructions. The host supplies execution, tools, permissions, and scheduling.
A chat-only client cannot verify local files without access. Closing a session can stop the work.

## Resume on another client

By default, the agent reassesses after five passes. It can continue if useful work remains within your limits. One possible allocation covers a prototype, two experiments, a blind review, and final checks.
A failed prototype counts. An edit limit applies separately.
Ask for status, pause, or stop at any time.

Before a handoff, check that the previous client no longer runs the goal.
Give the next agent access to the same artifact and inputs. Copy the checkpoint into the new session.
This example illustrates a blocked handoff.

```text
Blocked | sales.py in the orders project, revision 2 | offline, inputs read-only
Goal | Finance needs JSON totals in integer cents by exact name. Include duplicates.
Baseline | Original script failed on a quoted comma.
Pass | python3 sales.py orders.csv produced {"Li, Mei": 58, "Ada": 95}.
Pass | Name retained its comma. Both 0.29 rows counted. Values are integer cents.
Unknown | Missing partner.csv and partner.json. No external actions. Review pending.
Budget | 2 passes used, no hard pass limit. 1 of 2 edits used, 1 left.
Next | Recheck orders.csv. Run python3 sales.py partner.csv. Compare parsed JSON with partner.json.
```

> Use loop-goal to resume this checkpoint. Both partner files are now available. Keep the remaining budget.

Checkpoints support [long-running work](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents).
The next agent rechecks the [actual outcome](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) before it reports success.
Use [managing-agent-todos](../skills/managing-agent-todos/SKILL.md) for tracking alone or [metric-hillclimb](../skills/metric-hillclimb/SKILL.md) for a single metric.
