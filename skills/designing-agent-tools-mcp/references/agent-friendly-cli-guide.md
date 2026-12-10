# Agent-Friendly CLI Design & Verification Control Harness Guide

Consult this reference when designing, building, or auditing a CLI used by coding agents — including general automation CLIs and repo-local verification control CLIs (e.g., `control-<app>.mjs` or `verify-<app>` helpers).

## Six Iron Laws of Agent-Friendly CLIs

| Dimension | Concrete Implementation | Why It Matters for Agents |
| --- | --- | --- |
| **1. Deep-Module Interface** | Follow Ousterhout's Deep Module philosophy (see `mattpocock-codebase-design`): small, composable task-level commands with a predictable `resource verb` grammar (`mycli service list`, `mycli deploy list`). | Minimizes multi-step call-chain errors and keeps command surfaces easy to recall and compose. |
| **2. Progressive Disclosure (`--help`)** | Expose capabilities hierarchically via subcommands (`mycli`, then `mycli deploy --help`). Every subcommand owns its `--help` and includes **copy-pasteable `Examples`**. | Prevents dumping an entire manual into context; lets agents inspect only the subcommand they need and pattern-match from real examples. |
| **3. Non-Interactive First & Pipes** | Every input must be passable via flags or `--stdin`; fall back to interactive prompts **only** when flags are omitted, never block on arrow-key menus or timed prompts. Support pipeline chaining (`--output tag-only`, `cat cfg.json \| mycli import --stdin`). | Interactive TTY prompts hang headless agents; flag + stdin composability unlocks reliable scripting. |
| **4. Safety Guardrails & Idempotency** | Require `--dry-run` on every command with destructive or external side effects (and confirm `--dry-run` truly skips network/mutations). Pair safe human defaults with explicit `--yes` / `--force` confirmation bypasses. Make retries idempotent (safe no-op or `"already done"`). | Lets agents preview execution plans before mutating state and survive automatic retries without duplicating side effects. |
| **5. Recoverable Fail-Fast Errors** | Fail immediately on missing flags or bad state; print **what failed** plus the **exact corrected command invocation** and discovery command to run next. | Turns failures into deterministic self-correction instead of blind retry loops. |
| **6. Machine-Readable Output** | Return structured output (`--json` or clean `key: value` lines with IDs, URLs, counts, durations) instead of decorative ASCII tables, spinners, or ANSI art. | Eliminates fragile regex scraping and cuts wasted output tokens. |

### Concrete Examples

**Layered `--help` with real invocations:**

```text
Options:
  --env     Target environment (staging, production)
  --tag     Image tag (default: latest)
  --dry-run Preview plan without mutating state
  --yes     Skip interactive confirmation
  --json    Emit machine-readable JSON

Examples:
  mycli deploy --env staging --dry-run --json
  mycli deploy --env production --tag v1.2.3 --yes --json
```

**Recoverable fail-fast error:**

```text
Error: Missing required flag --tag.
  Retry with: mycli deploy --env staging --tag <image-tag>
  List available tags: mycli build list --json
```

## 7. Prerequisite Infrastructure for Verification Control CLIs

A clean CLI still fails agents if the local app cannot boot cleanly. When building a verification CLI (such as `control-<app>` driving a web app, service, or TUI):

- **One-command Launch from empty state:** Boot app/server, run migrations, seed deterministic test fixtures, and provision test-account auth without manual browser clicks. Signal readiness only when actually usable (not merely when a port opens while init scripts still run).
- **Read-only `doctor` command:** One fast check answering *"is this instance worth driving?"* (process alive, expected build/version, port owned by this harness, valid auth/seed state).
- **Instance isolation & safe cleanup:** Support isolated ports/data dirs so concurrent runs do not clobber user sessions. Teardown kills only processes it started and **preserves proof artifacts** (screenshots, logs, transcripts) at a named path.

## CLI Review Checklist

Audit any existing CLI against these 10 checks:
1. Non-interactive flag path for every input (no mandatory TUI/arrow menus).
2. Layered per-subcommand `--help` (no full-manual dump).
3. Copy-pasteable `Examples` in every `--help`.
4. `stdin` / pipeline composability and consistent `resource verb` naming.
5. Fail-fast errors showing exact next/discovery commands.
6. Safe idempotent re-execution on retries.
7. `--dry-run` on all destructive actions (verified not to leak side effects).
8. `--yes` / `--force` confirmation bypass for automation.
9. Structured `--json` / `key: value` success output carrying IDs, URLs, and durations.
10. For verification CLIs: deterministic seed/auth/launch, read-only `doctor`, and proof-preserving cleanup.
