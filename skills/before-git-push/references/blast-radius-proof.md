# Blast-Radius Proof Ladder & Grep Blind Spots

Consult this reference during `before-git-push` whenever reviewing a subtle or compatibility-sensitive diff, evaluating a small change you do not trust yet, or proving what a change could break beyond direct symbol callers.

## 1. Don't Trust Your Own Writeup — Find the One Safety Fact

A blast-radius writeup sounds convincing whether or not it is true. Instead of padding a long list of generic maybes:

1. **Name the 1–2 load-bearing facts the change is safe because of** (e.g., *"this call only evicts already-expired cache keys and never touches active sessions"*). If that fact holds, most downstream risks collapse at once; if it fails, the verdict flips immediately to `HOLD`.
2. **Push every safety-critical fact as far down the 5-level proof ladder as is cheap, and state explicitly which level you stopped at:**

| Proof Level | Meaning | Strength |
| --- | --- | --- |
| **L1 — Asserted** | "Should be fine" / prose claim only | Worthless on its own -> mark `unproven` |
| **L2 — Cited** | Pointed to exact `file:line` or pinned dependency source | Confirms static intent, not runtime behavior |
| **L3 — Traced** | Walked the failure path step-by-step and showed the bad state is unreachable | Useful static proof when execution is impossible |
| **L4 — Executed** | Ran a focused script or test importing the real shipped code/library that fails loudly if wrong | Standard proof bar for compatibility/contract risks |
| **L5 — App-Reproduced** | Exercised the exact flow inside the running app/service | Gold standard for integration, timing, or UI risks |

## 2. Look Where Grep Stops

Listing direct callers is trivial — the real blast radius hides where symbol grep returns nothing:

- **Pinned dependency internals:** Read the actual source of the pinned library version (plus any local patches/overrides), not assumptions from its docs.
- **Execution timing & lifecycle:** Microtask ordering, async flush timing, unmount/teardown races, init-order dependencies, framework lifecycle differences.
- **Data & wire contracts:** JSON fields returned by an API, database columns/migrations, cached or persisted file schemas, wire/binary formats, another language/service reading the same bytes.
- **Runtime switches & indirect consumers:** Feature flags, environment variables, omitted CLI flags using legacy defaults, code three hops downstream consuming normalized state.

## 3. Separate Confirmed Risks from Cleared Checks

- **Risks:** Only keep risks you can tie to a real `file:line` or contract, with honest likelihood, blast-radius impact, and concrete proof or cheapest repro command. Never fabricate a caller or API.
- **Cleared:** List the plausible breakages you actively investigated and ruled out, with one-line evidence (a search finding zero hits in a defined scope is valid evidence — state the scope).
- **Wide / High-Stakes Escalation:** For a broad architectural or multi-service diff where single-pass review has blind spots, run a multi-model check (`model-council`) to catch independent failure modes across model families.
