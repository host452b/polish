---
name: session-ketchup
description: >-
  Use when returning to an ongoing chat after autonomous work, background runs,
  or subagents ran and needing a plain-language catch-up plus every pending
  human decision ready to resolve from one reply (/ketchup, 回来同步进度、汇总待拍板事项).
  For picking up another window/tool/rebooted session use
  takeover-agent-sessions; for simplifying one chat reply (/bro) use
  i-have-adhd-actionable-output.
---

# session-ketchup

Catch the user up on everything that changed in **this chat** since the last message they wrote, in plain language with compact visuals when helpful, and package every pending decision so the user can act from this single reply alone.

## 1. Gather State (Strictly Read-Only)

- Keep this turn **read-only**: do not edit code, launch apps or jobs, or post externally.
- Anchor on the user's last human message (ignore system notifications and subagent completions). Assume the user remembers that message and nothing after it.
- Collect everything produced since then: your own completed work, subagent results, and live status of any touched PRs/MRs, CI runs, or background tasks.
- Cross-check every number against the primary output it came from; state plainly when correcting an earlier figure.
- **Filter action items strictly:** An action item is ONLY a choice or step only the human can perform (product decision, merge/review approval, irreversible side effect, missing credentials/access). Include unresolved human blockers raised earlier in the chat. Work you can still do yourself is **not** an action item. Never invent a decision to fill space.

## 2. Write the Catch-Up

Use plain spoken language: short sentences, zero jargon (`"the tests pass"`, not `"CI is green"`). Say what changed **for the user**, not how you ran commands. Omit commit hashes, file paths, raw commands, build numbers, and test counts unless required to decide. Name PRs, branches, and tasks the way the user knows them.

- **Word budget:** Spend words on decisions, not history. Keep *What happened* under ~100 words (excluding visuals), shorter when little happened. Give each decision item ~30 words. Never replace a list of items with a count or a bare link; links add depth, while the reply alone must suffice to decide.
- **Opener:** Start with one short sentence stating what waits on the user, or stating nothing waits. If nothing changed and nothing waits, say so and stop.

### What Happened

1. **Visuals first** (only when already captured or clearer than text — see Section 3).
2. **One spoken-style bullet per user ask:** State what came of it and its real status (`done`, `still running`, `failed`, or `not checked`). Write like speech (`"Search was slow because an index was missing"`, not `"Search review: done"`). Name bugs found and fixed along the way. Never mark something `done` if it still waits on the user, and do not repeat what belongs under *Waiting on you*.
3. **Up to 3 short lines** for discoveries that change what the user knows or must decide.
4. **One line** naming remaining work you can finish yourself without blocking.

### Waiting on You (Fitted to Call Shape)

Always state the exact call (`merge`, `approve`, `pick`, `grant access`), give **your pick** (putting first-required or irreversible steps up front), and include the PR/MR/issue link or number when available. Write `"unknown"` for any required fact you do not know.

- **Single item:** One bullet containing the call, your pick, user-visible change, evidence behind your pick, and risk (even when low, e.g., `"Low risk: only button colors change"`).
- **Multiple items sharing one call** (e.g., a PR stack awaiting merge): Write the call and default pick once, then one bullet per item ordered **riskiest first**: link and name, user-visible change, evidence, and risk (state an item's pick only where it differs from the default). Mention waiting cost only when it exceeds simple delay (deadline, data loss, blocking release).
- **Choice between options:** List every option weighed with what it gains, what it costs, and the current state (if any). Because costs carry the risk, omit a separate risk line.

## 3. Visual Rules

- Visuals mean real screenshots, videos, or compact Mermaid diagrams — Markdown tables are not visuals.
- Embed existing screenshots or recordings inline for visible UI changes; if none exist yet, note `"No screenshot yet"` and describe what changed on screen in one phrase.
- Draw a Mermaid diagram only when structure is clearer visually than in prose (system flow, PR dependency stack with states, before/after fix, side-by-side options). Never draw a status list, action-item list, or disconnected boxes.
- Keep diagrams readable at a glance: **at most 6 boxes, at most 8 words per box**, using plain labels instead of tag soup. Never repeat the same fact in both diagram and prose, and never fabricate screenshots or unverified metrics.
