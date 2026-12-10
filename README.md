# polish

> Personal collection of curated, self-made, and adapted agent skills.

**English** | [中文](#中文版)

`polish` is a Claude Code, Codex CLI, Cursor CLI, and Devin CLI skill/plugin collection for selected personal and adapted skills. The repo/plugin package is named `polish`; individual skill names stay stable so existing triggers and installs do not break.

Plugin version: **0.7.0**, shared by the Devin, Codex, Claude Code, and Cursor manifests.

Each skill uses one lowercase kebab-case name for its directory, `SKILL.md` frontmatter `name`, invocation identifier, and `agents/openai.yaml` `interface.display_name`. For example, `git-commit-message` is displayed as `git-commit-message` and invoked as `$git-commit-message` (or `/polish:git-commit-message` in Claude Code and Devin CLI).

Currently included:

- `model-council` - runs blind cross-family multi-model deliberation, Track D artifact arena & cross-vendor grafting (`/arena`), niche/long-tail knowledge-distribution relay (protecting `1/N` exact anchors from majority-vote erasure), and Devin Fusion `1x` neutral Fact Pack + spec-brief handoffs (`scripts/council_runner.py`).
- `deslop-code` - strips AI-generated code slop, unnecessary internal defensive checks, narration comments (strict 5-item keep-list), and unsafe lint/type suppressions from a branch diff before commit or PR, proposing structural encodings for verified constraint comments.
- `unslop-writing` - edits human-facing English and Chinese prose, technical docs, READMEs, and PR descriptions to remove AI tells, corporate buzzwords, filler phrasing, and robotic cadence while preserving facts and tone.
- `session-ketchup` - catches you up read-only on everything that changed since your last message in an ongoing chat (including subagent work and PR/CI status), bundling every pending human decision with picks, evidence, and risks so you can act from one reply (`/ketchup`).
- `metric-hillclimb` - supervises iterative single-metric optimization loops with a frozen benchmark harness (audited via `benchmark-checklist`), gitignored `decision.tsv` log, strict keep-past-noise-or-revert discipline, and plateau-breaking pivots.
- `parallel-swarm` - fans out N concurrent workers in the current session across disjoint slices or race arms with write isolation, SHA/method provenance gating, and one consolidated status/issue report (`/swarm`).
- `codebase-onboarding` - dual-mode legacy codebase explainer combining read-only end-to-end runtime call-chain & layering walkthroughs (`/how`) with record-first git/PR/ADR decision archaeology (`/why`, separating `[RECORD]`, `[INFERRED]`, and `[UNANSWERED]`).
- `synthesizing-time-series-chronicles` - turns timestamped corpora (event logs, changelogs, incident histories, release archives, or literature streams) into atomic 4-slot digests, Sinkhorn mass-conserving Sankey & sub-signal velocity SVG charts, and living multi-chapter chronicles/PDFs with rollover-safe `AUTO-SYNC` slots.
- `benchmark-checklist` - checks measured throughput, latency, and speedup claims against completed work and run variability.
- `takeover-agent-sessions` - triages running, interrupted/post-reboot, waiting-for-user, and workspace-contended local sessions (`radar`) and extracts bounded 5-part Takeover Briefs across Cursor, Windsurf, Claude Code, GitHub Copilot, Codex, Kiro, OpenCode, Zed, and Devin on macOS, Windows, and Linux, reconciling against live `git status` / `git diff` to resume unfinished work.
- `managing-agent-todos` - enforces an ID-stable, delta-patchable (`set`/`patch`), evidence- and count-gated (`planned_count` vs. `done_count`) task state machine across any coding agent or custom harness, shipping a zero-dependency `stdio` MCP server, hierarchical progress-tree renderer, Subagent isolation, step-revert snapshots, and `Stop` / `PostCompaction` tail-recovery hooks (`scripts/todo_engine.py`).
- `analyzing-risk-decisions` - models uncertain options via joint state-wise net losses, CARA exponential utility ($CE_R$), and `VaR`/`ES` tail constraints, with deterministic threshold inversion ($p^*$, reservation price $P^*(R)$, indifference $R^*$) and preference calibration.
- `consistent-term-translation-polish-guard` - translates and polishes EN↔ZH content with stable primary terms, acronym bindings, ambiguity checks, and a bilingual terminology table.
- `yc-rejection-simulator` - critiques startup ideas, product loops, market assumptions, and non-code strategic decisions with evidence-grounded objections, a sharp verdict, and one validation test.
- `find-blind-spots` - surfaces unfamiliar domain/codebase idioms, unspoken engineering conventions, architectural assumptions, and post-launch verification gaps, with evidence and a minimal test.
- `prompt-polish` - turns a rough question into high-performing, ready-to-paste bilingual LLM prompts.
- `find-a-bug` - conducts exploratory, repo-reading defect audits using an evidence ledger, competing hypotheses, decision gates, and a 30s non-blocking regression-commit lookup.
- `project-bug-hunting` - explores unknown functional defects across C++, Python, and mixed projects by checking applicable contracts against source, installed artifacts, and runtime evidence.
- `file-singlify` - scans a disk/folder/mount for duplicate files and duplicate directory copies, then proposes a single-copy plan (canonical copy + duplicate-to-canonical mapping) with a read-only dry-run report.
- `before-git-push` - a final pre-push risk and blast-radius gate: reviews the real diff as a release engineer, pushes core safety facts down the L1–L5 proof ladder across grep blind spots, separates confirmed risks from `Cleared` checks, and returns a PUSH or HOLD verdict.
- `git-commit-message` - drafts and reviews commit messages using separate GitLab and GitHub conventions, with repository rules taking precedence.
- `i-have-adhd-actionable-output` - makes answers and handoffs easier to act on — including plain-language, jargon-free restatements (`/bro`) — while preserving completeness, evidence, and agent autonomy.
- `google-stitch-frontend-taste-design` - establishes or reviews evidence-backed frontend visual direction without generic AI styling or fabricated product content.
- `google-stitch-extract-frontend-design-system` - extracts a portable `DESIGN.md` from frontend source even when the app cannot build or run.
- `google-stitch-frontend-brief-enhancer` - turns vague UI requests into bounded, implementation-ready briefs with explicit assumptions and acceptance criteria.
- `google-stitch-shadcn-ui` - implements or reviews coherent, accessible, responsive shadcn/ui interfaces using the project's real tokens and primitives.
- `superpowers-using-git-worktrees` - creates or reuses an isolated workspace before feature work or plan execution.
- `superpowers-brainstorming` - refines an idea step by step into an approved written design spec and implementation plan before coding begins.
- `superpowers-test-driven-development` - enforces the red-green-refactor cycle (plus pre-agreed seams and vertical slicing) for feature and bug-fix work.
- `superpowers-systematic-debugging` - investigates surfaced bugs from logs, stack traces, or issue symptoms before proposing fixes, with a 30s non-blocking regression-commit lookup.
- `superpowers-verification-before-completion` - requires fresh evidence before success claims.
- `superpowers-writing-skills` - TDD-verifies and pressure-tests `SKILL.md` files against rationalizations using subagent scenarios.
- `mattpocock-domain-modeling` - builds and sharpens a project's domain model, `GLOSSARY.md`, and ADRs.
- `mattpocock-codebase-design` - provides shared deep-module vocabulary (`module`, `interface`, `depth`, `seam`, `adapter`) and deepening / design-it-twice guides.
- `mattpocock-grilling` - stress-tests a plan, decision, or rough idea in frontier-based rounds of design-tree questions, with optional handoff to spec planning.
- `mattpocock-prototype` - builds throwaway logic or UI prototypes to answer concrete design questions fast.
- `mattpocock-research` - delegates primary-source research to a background agent and captures cited Markdown notes in the repo.
- `mattpocock-code-review` - reviews changes since a fixed point in parallel along two separate axes: Standards and Spec.
- `mattpocock-wizard` - generates an interactive bash wizard for manual setup, credential, or migration steps only a human can perform.
- `mattpocock-writing-for-agents` - reference for structuring, sharpening, and pruning agent-consumed documents (`SKILL.md`, `AGENTS.md`, `CLAUDE.md`).
- `auditing-agent-skills` - scans and surgically polishes `SKILL.md` / `AGENTS.md` packages across plain-YAML hazards, SDO shortcuts, `#anchors`, cross-skill DAG cycles, repeated prose rules (`D9`), vague completion / reversible confirmation nags (`D8`/`D10`), and provable `--verify-against` baseline checks (`scripts/audit_skills.py`).
- `architecting-agent-context` - designs stateless LLM API loops, KV/Prompt Cache prefix invariance, provider thinking-block continuations, code-maintained Status Bars (`scripts/estimate_status_bar_cache_cost.py`), and 5-tier compression vs. subagent isolation.
- `designing-agent-tools-mcp` - designs Poka-yoke ACI tools, agent-friendly CLIs & verification control harnesses (`references/agent-friendly-cli-guide.md`), Code Mode vs. dedicated interfaces, byte/Unicode parameter fidelity, MCP supply-chain defenses, and 2-stage active tool discovery.
- `hardening-agent-harness` - scans Python/TS agent codebases for `H001`–`H007` fragility anti-patterns (`scripts/scan_agent_repo.py`) and hardens the 5-pillar Harness against silent data fabrication, hung streams, retry death spirals, non-idempotent replays, and cross-provider failover crashes.
- `orchestrating-multi-agent-workflows` - applies the New-Information Criterion across Single-Agent, Workflow, and Multi-Agent systems (`load_skill` vs. `transfer_to_agent`, Proposer–Reviewer / LoopX / MEA loops, atomic SQLite CAS settlement, 4-zone VFS, and A2A).
- `architecting-agent-memory-rag` - designs Dual-Layer User Memory (`Advanced JSON Cards` + `User as Code` + ADD-only logs), Contextual + Hybrid `BM25`/Dense RRF retrieval, `RAPTOR`/`GraphRAG`, index-level tenant ACLs, and PR-reviewed knowledge updates.
- `engineering-async-realtime-agents` - builds Unified Event Ingress (`ACK-after-append` + 3-progress split), Fast/Slow full-duplex voice handoffs, Computer Use grounding & coordinate scaling, and Generative UI + Data-Layer RLS.
- `evaluating-evolving-agents` - evaluates `Model + Harness` systems with `Pass@k` / `Pass^k`, Dual-Control verifiers, paired McNemar/bootstrap stats (`scripts/paired_eval_stats.py`), trajectory-prefix regressions, and 4-carrier / post-training routing.

## Portfolio Orthogonality & Routing

![polish v0.7.0 48-skill routing and domain ownership Sankey diagram](docs/assets/skill-routing-sankey.svg)

| Metric | Value | Notes |
| --- | --- | --- |
| Total skills | **48** | Total `description` footprint: **16,290 chars** (avg **339 chars/skill**); **48/48** start with `Use when`, **0** exceed 500 chars |
| Functional orthogonality | **~89%** (~11% adjacent boundary touch) | Zero duplicate workflows; adjacent skills differ in stage, target boundary, and output contract |
| Adjacent-pair trigger routing | **35 / 35 two-way (70 / 70 directed, 100%)** | Every identified competing or adjacent pair carries bidirectional boundary pointers in `description` |
| Standalone single-domain tools | **4 / 48 (8.3%)** | Zero core domain overlap (`file-singlify`, `synthesizing-time-series-chronicles`, `mattpocock-wizard`, `mattpocock-research`) |
| Stage-separated & complementary clusters | **44 / 48 (91.7%)** | Exact cluster breakdown (sum = 44): Debugging (3), Cleanup/Review/Verification/Release (5), Ideation/Modeling/Design (5), Execution/Worktrees (2), Benchmarking/Optimization (2), Critique/Blind-Spots/Council/Swarm/Onboarding/Risk (6), Writing/Translation/Prompting/Formatting/Catch-Up (5), Frontend UI (4), Agent Docs/Skill Governance (3), and AI Agent/Harness Engineering & Session Continuity (9) |

Key routing boundaries across adjacent skills:

- **Code cleanup, review & release gate**: strip AI code slop, filler comments, and unsafe suppressions in-place → `deslop-code`; read-only Standards + Spec diff review → `mattpocock-code-review`; pre-push production risk & L1–L5 blast-radius gate (`PUSH`/`HOLD`) → `before-git-push`.
- **Benchmarking & iterative optimization**: audit a single measured performance claim → `benchmark-checklist`; run frozen-harness hypothesis-measure-keep/revert optimization loops → `metric-hillclimb`.
- **Session continuity & plain-language output**: ongoing-chat read-only catch-up + pending human decision bundling (`/ketchup`) → `session-ketchup`; cross-window/cross-tool/post-reboot session pickup → `takeover-agent-sessions`; concise actionable formatting or jargon-free restatement (`/bro`) → `i-have-adhd-actionable-output`; human prose AI-tell removal → `unslop-writing`.
- **Codebase understanding vs. external research**: read-only subsystem call chains (`/how`) and git/PR history archaeology (`/why`) → `codebase-onboarding`; background primary-source external docs research written to repo notes → `mattpocock-research`; engineering/ops blind-spot discovery → `find-blind-spots`.
- **Multi-agent execution vs. multi-model council vs. system architecture**: concurrent slice coverage / worker races in this chat (`/swarm`) → `parallel-swarm`; live cross-model debate, niche knowledge relay, or artifact arena & grafting (`/arena`) → `model-council`; designing multi-agent software architectures & control planes → `orchestrating-multi-agent-workflows`.

- **Debugging**: surfaced logs/errors/issues → `superpowers-systematic-debugging`; exploratory repo-reading & uncertainty-gated defect audit → `find-a-bug`; full-repo C++/Python 7-contract sweep → `project-bug-hunting`.
- **Ideation**: rapid multi-question frontier stress-test → `mattpocock-grilling`; step-by-step convergence into a committed design spec & plan → `superpowers-brainstorming`.
- **Critique, blind spots, multi-model council & risk math**: product loops, market/business assumptions, and qualitative non-code critique → `yc-rejection-simulator`; unfamiliar codebase idioms, framework conventions, and engineering/ops blind spots → `find-blind-spots`; live cross-model discussion/comparison, high-stakes judgment synthesis, or obscure/long-tail knowledge-distribution relay → `model-council`; quantitative payoffs, tail constraints, CARA utility, and break-even / reservation-price / $R^*$ inversion → `analyzing-risk-decisions`.
- **Agent authoring & skill governance**: prose hierarchy, context pointers, and `AGENTS.md`/`CLAUDE.md` pruning → `mattpocock-writing-for-agents`; deterministic compiler linting (`#anchors`, YAML hazards, DAG cycles, script paths, `model-scaffolding`), 4-layer benefit funnel diagnosis, and minimal-diff surgical polishing of `SKILL.md`/`AGENTS.md` → `auditing-agent-skills`; subagent pressure-testing and loophole hardening → `superpowers-writing-skills`.
- **AI Agent & Harness engineering**: prompt/KV-cache/status-bar/compression layout → `architecting-agent-context`; ACI tool schemas, MCP security, and active discovery → `designing-agent-tools-mcp`; AST fragility scanning (`scan_agent_repo.py`), anti-fabrication, watchdogs, idempotency, and neutral failover → `hardening-agent-harness`; multi-agent codebase topologies, Loop/MEA verification, VFS locks, and A2A (vs. live question deliberation in `model-council`) → `orchestrating-multi-agent-workflows`; dual-layer user memory, Contextual/Hybrid RAG, `RAPTOR`/`GraphRAG`, and index ACLs → `architecting-agent-memory-rag`; Unified Event Ingress, fast/slow voice, Computer Use grounding, and GenUI/RLS → `engineering-async-realtime-agents`; `Pass^k`, paired McNemar/bootstrap stats, prefix regressions, and post-training/evolution routing → `evaluating-evolving-agents`.

## Upstream maintenance

In a checkout of this repository, ask your agent to run `update-and-sync` to review all documented upstream adaptations, or specify a skill, e.g. `update-and-sync google-stitch-shadcn-ui`. The [maintenance workflow](docs/update-and-sync.md) traces upstream commits and recommends a full sync, selected changes, or skipping the update.

## Install

### Claude Code - as a plugin

```text
/plugin marketplace add host452b/polish
/plugin install polish@polish
```

- Invoke the current skill with `/polish:prompt-polish`, or hand Claude a raw prompt and let the skill trigger automatically.
- Updates: Claude Code uses the explicit version in `.claude-plugin/plugin.json`. Bump all four plugin manifests together for each release; run `/plugin update` after the new version is published. See [version management](https://code.claude.com/docs/en/plugins-reference#version-management).

### Devin CLI - as a plugin

```bash
devin plugins install host452b/polish
# Or link a local checkout on this machine for live authoring:
devin plugins install --local ./polish
```

- Invoke any skill with `/polish:<skill-name>` (e.g. `/polish:analyzing-risk-decisions`), or let Devin invoke it automatically when relevant. Run `devin plugins update polish` to pull newer releases.

### Codex CLI - as a plugin

```bash
codex plugin marketplace add host452b/polish
codex plugin add polish@polish
```

Start a new Codex thread after installing so the skills in this collection are available for automatic triggering.

### Cursor CLI - as a skill

For the current `prompt-polish` skill:

```bash
git clone https://github.com/host452b/polish.git
mkdir -p ~/.cursor/skills
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.cursor/skills/prompt-polish
```

The repo also includes `.cursor-plugin/plugin.json` for Cursor plugin consumers that read Cursor plugin manifests.

### Manual skill install

For the current `prompt-polish` skill:

```bash
git clone https://github.com/host452b/polish.git
mkdir -p ~/.claude/skills ~/.agents/skills ~/.cursor/skills ~/.config/devin/skills
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.claude/skills/prompt-polish
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.agents/skills/prompt-polish
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.cursor/skills/prompt-polish
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.config/devin/skills/prompt-polish
```

Use plugin install when you want the whole collection as it grows. Use manual symlinks when you only want a specific skill in a specific tool or project.

## Skills

### `model-council`

Use it when asking for a synthesized multi-model discussion, querying how multiple models weigh in on a disputed technical or strategic question, or investigating an obscure/long-tail domain where no single model holds the full pretraining distribution and cross-model knowledge relay is needed. Designing multi-agent application architectures routes to `orchestrating-multi-agent-workflows`; quantitative payoff/CARA math routes to `analyzing-risk-decisions`.

It fuses three complementary paradigms—**Model Council** (blind Round-1 cross-family runs mapped into Convergence, Fault Lines, and Unique `1/N` surfaces), **Multiagent** (bounded Round-1.5 cross-examination across partial domain seams), and **Devin Fusion** (`1x` opinion-free Fact Pack reconnaissance, KV-cache separation, and spec-grade `Lead -> Sidekick` execution briefs with ordered fallback ladders). Backed by a zero-dependency stdlib helper (`skills/model-council/scripts/council_runner.py`), it provides secret-safe CLI/provider `probe`, allowlisted `shell=False` parallel `dispatch` (with `--dry-run` neutrality linting), and an anti-majority-vote epistemic `ledger` that flags same-family echoes (`HOMOGENEOUS_ECHO_WARNING`), shields specific `1/N` anchors (`PROTECT_1_OF_N`), and blocks fake consensus under single-model fallbacks.

Example: `Use $model-council to compare cross-family models on this obscure Amlogic CEC suspend race, verify 1/N register recalls against the driver tree, and output a Fusion execution brief.` In Claude Code and Devin CLI, invoke `/polish:model-council`.

See [the skill](skills/model-council/SKILL.md), [bilingual architecture & flowcharts](skills/model-council/README.md), and [three-paradigm synthesis, prompt contracts & schemas](skills/model-council/references/paradigm-synthesis-and-schemas.md).

### `synthesizing-time-series-chronicles`

Use it when turning timestamped records of any domain (incident postmortems, git/release histories, RFC/ADR streams, telemetry archives, market/regulatory filings, or research corpora) into longitudinal trend analyses, conservation Sankey and velocity visualizations, or living multi-chapter chronicles and textbook-style PDFs. Point-in-time speedup or latency claims route to `benchmark-checklist`.

Backed by a zero-dependency Python stdlib engine (`skills/synthesizing-time-series-chronicles/scripts/chronicle_engine.py`), it separates event-slice intensity from unique-entity landmarks, flags incomplete boundary periods (`*`), computes Sinkhorn mass-conserving inter-period flow matrices over multi-label co-occurrence, classifies micro sub-signal lifecycles (`igniting`, `peaking`, `high_plateau`, `maturing_infra`, `declining`), renders a collision-free 5-chart vector SVG suite, and updates rollover-safe `AUTO-SYNC` Markdown slots alongside a currency-safe Typst compiler helper.

Example: `Use $synthesizing-time-series-chronicles to analyze three years of incident postmortems, render quarterly Sinkhorn Sankey and sub-signal velocity SVGs, and compile a living reliability chronicle PDF.` In Claude Code and Devin CLI, invoke `/polish:synthesizing-time-series-chronicles`.

See [the skill](skills/synthesizing-time-series-chronicles/SKILL.md) and [visual grammar, schemas & Typst patterns](skills/synthesizing-time-series-chronicles/references/visual-grammar-and-typst.md).

### `takeover-agent-sessions`

Use it from any coding agent when checking which local sessions are still running, waiting on your reply, forgotten after a reboot/closed window, or colliding on the same repository, or when picking up unfinished work recorded by another coding agent (`claude`, `codex`, `cursor`, `windsurf`, `copilot`, `kiro`, `opencode`, `zed`, or `devin`) across macOS, Windows, Linux, and WSL.

Backed by a zero-dependency, strictly read-only Python extractor (`skills/takeover-agent-sessions/scripts/takeover_session.py` — including `file:...?mode=ro` SQLite snapshots, `zstd` rollout/thread decompression, NIST AES-256-GCM + `CortexTrajectory` protobuf decoding for Windsurf `.pb`, VS Code delta-log reduction, and automatic secret redaction), it provides a zero-dual-write `radar` triage command (deriving `running`, `interrupted`, `waiting_for_user`, and `repo_contention` across linked Git worktrees, touched repositories, PID locks, and built-in `todo_write` / `TodoWrite` / `update_plan` checklists) alongside a bounded 5-part Takeover Brief reconciled against live `git status` / `git diff` and in-repo Git checkpoints.

Example: `Use $takeover-agent-sessions to run a cross-agent session radar for unfinished or waiting sessions, inspect my latest session for this repo, and finish the remaining tests.` In Claude Code and Devin CLI, invoke `/polish:takeover-agent-sessions`.

See [the skill](skills/takeover-agent-sessions/SKILL.md) and [storage paths & parsing pitfalls](skills/takeover-agent-sessions/references/storage-and-pitfalls.md).

### `analyzing-risk-decisions`

Use it when comparing options under uncertain losses or payoffs (insurance/warranties, cloud SLA/DR, QA/CI gating, AI model/tool tiers, capex lease-vs-buy, staged R&D pilots), inverting switching thresholds, or calibrating risk tolerance. Every input is tagged as `fact`, `estimate`, `assumption`, or `preference` so stress assumptions are never disguised as empirical odds, and portfolio increments respect deductibles, coinsurance, caps, prior compensation, and forward-looking NPV (charging today's exit value while excluding sunk costs).

Backed by a stdlib-only deterministic engine (`skills/analyzing-risk-decisions/scripts/decision_engine.py`), it provides `compare` (EV, incremental RTP, `VaR`/`ES`, buffer-breach probability, CARA certainty-equivalent loss $CE_R$, strict dominance), `invert` (`break_even_probability` $p^*$, closed-form `reservation_price` $P^*(R)$, `indifference_r` $R^*$ regimes, `budget_tail_frontier`), `calibrate` (consistent $[R_{\min}, R_{\max}]$ bounds and conflict detection), and `cashflow`.

Example: `Use $analyzing-risk-decisions to compare single-AZ, multi-AZ, and multi-region failover under correlated outage states, invert the minimum budget for a 0.5% breach limit, and report switching boundaries.` In Claude Code, invoke `/polish:analyzing-risk-decisions`.

See [the skill](skills/analyzing-risk-decisions/SKILL.md) and [JSON schemas & domain patterns](skills/analyzing-risk-decisions/references/schemas-and-patterns.md).

### `consistent-term-translation-polish-guard`

Use it for English–Chinese translation, bilingual summaries, and translation polishing involving professional terms, proper names, jargon, or acronyms. It locks one primary translation per concept and sense, keeps related concepts distinct, binds known acronym expansions, and asks about unresolved core terminology. EN→ZH first mentions may include the source term and aliases; later prose stays consistent. ZH→EN uses natural English with the selected terms.

By default, it appends a five-column terminology table. Explicit output formats and requests for translation only take precedence. Visible series glossaries carry forward; fresh sessions need an available glossary rather than a promise of permanent memory. Source formatting and code are preserved.

Example: `Use $consistent-term-translation-polish-guard to translate this technical report into Chinese, reuse the attached glossary, and keep terminology consistent.` In Claude Code, invoke `/polish:consistent-term-translation-polish-guard`.

See [the skill](skills/consistent-term-translation-polish-guard/SKILL.md).

### `yc-rejection-simulator`

Submit a startup idea, pitch, business plan, or YC application for a sharp independent simulation. The skill distinguishes `explicit`, `inference`, and `missing` evidence bases, selects `reject`, `insufficient_evidence`, or `continue`, and gives at most three grounded objections plus one concrete validation test. New evidence can weaken or withdraw earlier objections. It does not represent YC or predict admission outcomes.

The self-contained skill uses Chinese action instructions and English professional concepts, criteria, and output fields. It runs in one response without external services or agent orchestration.

Example: `Use $yc-rejection-simulator to critique this startup application. Be sharp, ground every objection in the material, and identify one test that would change the verdict.` In Claude Code, invoke `/polish:yc-rejection-simulator`.

Additional trigger: use it as a sharp devil's-advocate sounding board for product ideas, product loops, market/buyer assumptions, business models, and non-code strategic decisions when you want help poking holes in the logic. Unfamiliar codebase idioms and engineering/architecture blind spots belong to `find-blind-spots`.

See [the skill](skills/yc-rejection-simulator/SKILL.md).

### `find-blind-spots`

Use it when entering an unfamiliar technical domain, codebase, or framework ("what idioms or unspoken engineering conventions am I missing?") as well as for architectural, technology-selection, and post-launch verification blind spots. It separates awareness, evidence, confidence, and decision impact; a known unknown is not automatically a critical assumption. It uses visible context, checks whether the concern was already addressed, and defaults to one useful finding with a minimal test, pass/fail criteria, and the resulting decision branches. Pure product/market/business-loop critique routes to `yc-rejection-simulator`.

Architecture, domain-inherent late-stage bottlenecks, technology selection, post-implementation recovery, and comparable-team practices are conditional lenses, not a mandatory production checklist. When a request omits high-importance constraints inherent to the target domain or system topology (for example inter-node latency, connection stability, and partial-failure reliability in a distributed system), it surfaces the highest-leverage `[领域隐含]` bottlenecks in `Unknown Unknowns` alongside residual-unknown safeguards without asserting user ignorance. An ASCII quadrant table is shown by default, with up to three numbered entries per quadrant ranked by importance and no invented filler. Research background remains available on demand.

Example: `Use $find-blind-spots to identify one overlooked consequence of our architecture change, explain the evidence, and give the smallest test that would change our decision.` In Claude Code, invoke `/polish:find-blind-spots`.

See [the skill](skills/find-blind-spots/SKILL.md), [knowledge model](skills/find-blind-spots/references/knowledge-model.md), [decision lenses](skills/find-blind-spots/references/decision-lenses.md), and [prompt-strategy choices and sources](skills/find-blind-spots/references/prompt-strategies.md).

### `prompt-polish`

Give it a raw question or task. It detects the task type, selects a matching combo of research-backed, text-only prompt-engineering strategies, and returns only bilingual rewritten prompts: one code block with `English Prompt` and `中文提示词`.

It builds a better prompt; it does not answer the question for you.

How it works:

1. **Classify** - reasoning, multiple-choice, professional/compliance, structured output, vague requirements, etc.
2. **Select** - pick a 2-4 strategy combo from a task-type to combo table.
3. **Rewrite** - express each strategy as concrete role lines, steps, answer anchors, and fill in the original question.
4. **Output prompts only** - a single code block containing `English Prompt` and `中文提示词`, nothing outside it.

It ships 15 text-only strategies such as `Chain-of-Thought (CoT)`, `Step-Back Prompting`, `Tree of Thoughts (ToT)`, `Self-Contrast`, `Symbolic Placeholder`, `Role-Rule Double Bind`, `Flipped Interaction`, and `Layered Prompt`. Strategies that need API/decoding control or multiple runs are deliberately excluded so the output stays copy-pasteable.

See [references/strategies.md](references/strategies.md) for full strategy templates, rationale, and sources.

### `find-a-bug`

Use it for exploratory defect testing starting from reading a repository, module contracts, or risk paths (or ambiguous failure investigations where premises remain unverified; when concrete error logs or reproducer symptoms are already supplied, prefer `superpowers-systematic-debugging`). Adapted from the user-supplied **Uncertainty-First Planning Protocol**, it separates `VERIFIED`, `USER-STATED`, `INFERRED`, and `UNKNOWN`, checks competing explanations, and tests the top 1–3 unknowns that could change the next action.

It adapts to the project's actual files, contracts, tools, and runtime. Each investigation reports a gate (`GO`, `TEST FIRST`, `ASK USER`, `LIMITED EXPERIMENT`, or `STOP`), evidence boundaries, and a checkpoint. Once a root cause is confirmed in a Git repository, it runs a **30-second countdown prompt** (`scripts/prompt-regression-commit.sh`) that defaults to tracing the introducing **regression commit** on timeout or in non-interactive/autonomous runs. Repair proceeds when requested and supported by evidence; finding no confirmed bug is a valid result.

Example: `Use $find-a-bug to audit this module's boundary handling for hidden defects, verify the top unknowns before proposing a fix, and trace any confirmed bug's regression commit.` In Claude Code, invoke `/polish:find-a-bug`.

See [skills/find-a-bug/SKILL.md](skills/find-a-bug/SKILL.md) for the workflow and report contract.

### `benchmark-checklist`

Use `$benchmark-checklist` to review a measured speedup or regression before reporting it. For example, ask whether a higher GPU submission rate supports a claim about completed requests per second. In Claude Code, invoke `/polish:benchmark-checklist`.

### `project-bug-hunting`

Use it when there is no supplied error and you want project-wide exploration of unknown functional defects. It separates contract relationships, runtime scenarios, and verification methods, then builds a project map, contract inventory, and candidate pool across seven groups: documentation/usage, interfaces/calls, configuration/dispatch, data/artifacts, state/lifecycle, versions/delivery, and tests/real behavior.

Each candidate retains its contract basis, applicability, verification, alternatives, status, and impact. Confirmed behavior errors and root-cause confidence are recorded separately. Native tracing with bpftrace, Python monitoring, and GPU observation are optional evidence sources; probe validation and coverage limits determine what they can establish. The deliverable is a findings report, reproducible evidence, and checked/uncovered scope; zero confirmed defects is a valid result.

Example: `Use $project-bug-hunting to explore this C++/Python repository for unknown functional defects within a 30-minute budget. Report evidence and coverage limits.` In Claude Code, invoke `/polish:project-bug-hunting`.

See [skills/project-bug-hunting/SKILL.md](skills/project-bug-hunting/SKILL.md), with on-demand references for [contract relationships](skills/project-bug-hunting/references/contracts.md), [runtime evidence](skills/project-bug-hunting/references/runtime-tracing.md), and the [report format](skills/project-bug-hunting/references/report-format.md).

### `file-singlify`

Point it at a disk, directory, or mount path. It detects duplicate files and whole duplicate directory copies left by repeated copying, backups, sync, and migration, then proposes a "singlify" plan: keep one canonical copy and map every duplicate to it.

- **Read-only, dry-run by default.** It never deletes, moves, overwrites, hardlinks, or symlinks. Any destructive action is a separate, human-confirmed step.
- **Directory-first.** A whole folder copied many times is the biggest space waste, so directory-level redundancy is detected and reported before per-file hashing.
- **Hash-confirmed.** Name/size/mtime only shortlist candidates; final "identical" verdicts come from content hashes (`md5`, `sha256`, or `both`).

The scan logic lives in `skills/file-singlify/scripts/scan_file_singlify.py` (markdown/json/csv output). See [skills/file-singlify/references/matching-rules.md](skills/file-singlify/references/matching-rules.md) and [skills/file-singlify/references/safety-rules.md](skills/file-singlify/references/safety-rules.md).

### `before-git-push`

Run it right before `git push`, opening a PR, or shipping. Acting as a senior release engineer / SRE, it judges **only from the real diff** and walks a fixed checklist: the most fragile line, unverified assumptions and blind spots, old-user data-compatibility risk (cache, DB schema/migration, persisted format, API contract), the failure path most likely to break prod, and whether rollback + feature toggle are ready.

- **Review, not execution.** It outputs a verdict plus reasoning; a human decides whether to push. It never runs `git push` for you.
- **Diff-grounded.** No real diff, no review — it asks for the diff instead of guessing.
- **Ends in PUSH / HOLD.** After a reverse-verification pass (3 pieces of counter-evidence, each scored), it prints `▶︎▶︎PUSH▶︎▶︎` or `▶︎▶︎HOLD▶︎▶︎`; on HOLD it names the first thing to fix. When unsure, it prefers HOLD.

See [skills/before-git-push/SKILL.md](skills/before-git-push/SKILL.md).

### Google Stitch frontend quality workflow

The four `google-stitch-*` skills are adapted from
[`google-labs-code/stitch-skills`](https://github.com/google-labs-code/stitch-skills),
but have no runtime Stitch service, MCP, project, screen, or upload dependency.
They work as independent skills and can optionally compose through repository
artifacts:

1. `google-stitch-frontend-taste-design` establishes or reviews visual direction and can produce `DESIGN.md`.
2. `google-stitch-extract-frontend-design-system` recovers an existing repository's visual language into `DESIGN.md`.
3. `google-stitch-frontend-brief-enhancer` combines a UI request with available design evidence to produce an implementation brief.
4. `google-stitch-shadcn-ui` applies the design contract and brief when implementing or reviewing a React interface.

The skills keep confirmed facts, reversible assumptions, and unresolved
decisions separate. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the
pinned source revision and Apache-2.0 attribution.

### Prefixed Superpowers workflow

The six `superpowers-*` skills form a complementary workflow:

1. `superpowers-using-git-worktrees` creates or reuses an isolated workspace.
2. `superpowers-brainstorming` refines an idea step by step into a committed design spec and implementation plan (looking up codebase facts itself rather than asking the user, and complementing `mattpocock-grilling`).
3. `superpowers-test-driven-development` drives implementation from a failing test.
4. `superpowers-systematic-debugging` investigates surfaced bugs from logs, stack traces, or issue symptoms, then prompts with a 30-second non-blocking default to trace the introducing regression commit.
5. `superpowers-verification-before-completion` checks fresh evidence before any success claim.
6. `superpowers-writing-skills` pressure-tests and TDD-hardens `SKILL.md` files against rationalizations before deployment.

These skills are adapted from [`obra/superpowers`](https://github.com/obra/superpowers). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the pinned upstream revision and MIT license.

### Prefixed Matt Pocock engineering & agent-writing skills

The eight `mattpocock-*` skills are adapted from [`mattpocock/skills`](https://github.com/mattpocock/skills) as standalone, prefixed skills:

1. `mattpocock-domain-modeling` sharpens project terminology, maintains `GLOSSARY.md` inline, and records ADRs sparingly.
2. `mattpocock-codebase-design` fixes shared deep-module vocabulary (`module`, `interface`, `depth`, `seam`, `adapter`) with `DEEPENING.md` and `DESIGN-IT-TWICE.md`.
3. `mattpocock-grilling` interviews through a design tree in frontier rounds until no silent assumptions remain.
4. `mattpocock-prototype` builds throwaway logic (`LOGIC.md`) or multi-variant UI (`UI.md`) prototypes to settle design questions quickly.
5. `mattpocock-research` investigates primary sources via a background agent and writes cited Markdown notes to the repository.
6. `mattpocock-code-review` runs parallel Standards (repo rules + Fowler smell baseline) and Spec reviews since any fixed Git ref, detecting trackers without requiring `setup-matt-pocock-skills`.
7. `mattpocock-wizard` builds an interactive bash wizard from `template.sh` for manual human-only setup or cutover steps.
8. `mattpocock-writing-for-agents` documents context pointers, information hierarchy, completion criteria, leading words, and pruning for `SKILL.md`, `AGENTS.md`, and `CLAUDE.md`.

In addition, selective high-signal supplements were cherry-picked into existing skills without duplicating triggers:

- `find-a-bug`: [references/feedback-loops.md](skills/find-a-bug/references/feedback-loops.md) and [scripts/hitl-loop.template.sh](skills/find-a-bug/scripts/hitl-loop.template.sh) (from `mattpocock/skills` `diagnosing-bugs`).
- `superpowers-test-driven-development`: [seam-and-slicing-guide.md](skills/superpowers-test-driven-development/seam-and-slicing-guide.md) (from `mattpocock/skills` `tdd`).
- `google-stitch-frontend-taste-design`: [references/quantitative-checks.md](skills/google-stitch-frontend-taste-design/references/quantitative-checks.md) (from `nextlevelbuilder/ui-ux-pro-max-skill`).

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for pinned upstream revisions and MIT licenses, and [upstream-sources.json](upstream-sources.json) for the machine-readable provenance manifest used for future `update-sync` runs.

### `git-commit-message`

Draft or review a commit message, final squash title, or MR/PR title. The skill selects the target platform from the request and repository evidence, reads the matching GitLab or GitHub profile, and applies repository contribution/CI rules first.

- **GitLab:** standard or team-approved Issue-prefixed headers; validation, risk, and traceability footers; controlled automation exceptions.
- **GitHub:** standard Conventional Commits headers, a 50-character target and 72-character maximum, with explanatory bodies and issue/migration footers.
- **Evidence-based:** uses the selected diff and known validation; reports missing facts without inventing issues or test results. Drafting does not stage, commit, push, or change Git configuration.

Invoke with `/polish:git-commit-message` in Claude Code or `$git-commit-message` where skill-name invocation is supported. Example: “Draft a GitLab commit message for the staged changes, related to PROJ-1234.”

See [skills/git-commit-message/SKILL.md](skills/git-commit-message/SKILL.md) for the workflow and platform references.

### `i-have-adhd-actionable-output`

Use it when asking for ADHD-friendly or easier-to-follow answers, a concise
actionable handoff, or a clearer response whose conclusion and progress are
hard to find. It selectively adapts the core of `ayghri/i-have-adhd` into one
task-scoped skill: answer first, bounded steps, visible progress, complete
information, and evidence-calibrated error reporting.

It preserves detailed explanations and exact output formats, lets the agent
finish authorized work, and adds a next action only when something remains
open. It does not impose a five-item cap, infer a diagnosis, or install hooks
or global session settings. Automatic discovery follows the specific request
triggers in its description; applying it does not enable a permanent mode.

Example: `Use $i-have-adhd-actionable-output to turn these work notes into a
clear handoff. Keep every item's status and distinguish tested from unverified.`
In Claude Code, invoke `/polish:i-have-adhd-actionable-output`.

See [the skill](skills/i-have-adhd-actionable-output/SKILL.md) and
[upstream attribution](THIRD_PARTY_NOTICES.md#i-have-adhd-actionable-output).

### AI Agent & Harness Engineering Suite (8 skills)

Distilled and restructured from *AI Agents in Depth* ([`bojieli/ai-agent-book`](https://github.com/bojieli/ai-agent-book) v3.0, Apache-2.0) into eight self-contained, verified skills:

1. `auditing-agent-skills` — runs zero-dependency compiler & baseline checks (`scripts/audit_skills.py`: plain-YAML hazards, SDO leaks, `#anchor` slugs, cross-skill DAG cycles, repeated prose rules, vague completion / reversible-work nags, and `--save-baseline` / `--verify-against` anti-relaxation gates), subagent heavy-output isolation, and dual-mode (`Audit` / `Polish`) surgical refactoring.
2. `architecting-agent-context` — designs KV-cache-invariant message loops, provider-specific preserved-thinking continuations, code-computed Status Bars (`scripts/estimate_status_bar_cache_cost.py`), and 5-tier compression.
3. `designing-agent-tools-mcp` — designs Poka-yoke ACI tools, agent-friendly CLIs & verification harnesses (`references/agent-friendly-cli-guide.md`), Code Mode vs. dedicated tools, byte/Unicode parameter fidelity, MCP supply-chain checks, and 2-stage active tool discovery.
4. `hardening-agent-harness` — runs AST/pattern fragility scans (`scripts/scan_agent_repo.py`) and hardens the 5-pillar Harness against silent data fabrication, hung streams, error-hook death spirals, non-idempotent retries, and cross-provider signature crashes (`SHIP_HARNESS / BLOCK_HARNESS` gate).
5. `orchestrating-multi-agent-workflows` — enforces the New-Information Criterion (`KEEP_SINGLE_AGENT` gate), `load_skill` vs. `transfer_to_agent`, Proposer–Reviewer / LoopX / MEA loops, atomic SQLite CAS winner settlement, and 4-zone virtual filesystems.
6. `architecting-agent-memory-rag` — architects Dual-Layer User Memory (`Advanced JSON Cards` + `User as Code` + ADD-only logs), Contextual + Hybrid `BM25`/Dense RRF retrieval, `RAPTOR`/`GraphRAG`, index-level tenant ACLs, and PR-reviewed knowledge updates.
7. `engineering-async-realtime-agents` — engineers Unified Event Ingress (`ACK-after-append` + 3-progress split), Fast/Slow full-duplex voice, Computer Use grounding & coordinate scaling, and Generative UI + Data-Layer RLS.
8. `evaluating-evolving-agents` — evaluates `Model + Harness` with `Pass@k` / `Pass^k`, Dual-Control verifiers, paired McNemar/bootstrap stats (`scripts/paired_eval_stats.py`), trajectory-prefix regressions, and 4-carrier / post-training routing.

## Structure

```text
polish/
├── docs/update-and-sync.md   # upstream adaptation review and sync workflow
├── references/strategies.md  # prompt-polish strategy library
├── skills/model-council/
│   ├── SKILL.md              # Fusion-enhanced multi-model deliberation, niche relay & Track D arena
│   ├── README.md             # bilingual EN/ZH architecture & execution flowcharts
│   ├── references/           # Model Council vs Multiagent vs Fusion synthesis, schemas & arena-grafting
│   ├── scripts/              # zero-dependency CLI probe, blind dispatcher & epistemic ledger
│   ├── tests/                # family diversity, secret safety & 1/N shield unit suite
│   └── agents/openai.yaml
├── skills/deslop-code/
│   ├── SKILL.md              # pre-commit AI code slop, comment keep-list & suppression cleanup
│   └── agents/openai.yaml
├── skills/unslop-writing/
│   ├── SKILL.md              # bilingual EN/ZH AI-tell & buzzword removal for human prose
│   └── agents/openai.yaml
├── skills/session-ketchup/
│   ├── SKILL.md              # read-only ongoing-chat progress catch-up & decision bundling
│   └── agents/openai.yaml
├── skills/metric-hillclimb/
│   ├── SKILL.md              # frozen-harness iterative metric optimization & decision.tsv loop
│   └── agents/openai.yaml
├── skills/parallel-swarm/
│   ├── SKILL.md              # concurrent worker partition/race fan-out & consolidated reporting
│   └── agents/openai.yaml
├── skills/codebase-onboarding/
│   ├── SKILL.md              # dual-mode /how runtime walkthroughs & /why git/PR archaeology
│   └── agents/openai.yaml
├── skills/benchmark-checklist/
│   ├── SKILL.md              # throughput/latency/speedup claim checklist
│   └── agents/openai.yaml
├── skills/takeover-agent-sessions/
│   ├── SKILL.md              # cross-agent local session takeover workflow
│   ├── references/           # 9-harness OS paths, schemas & parsing pitfalls
│   ├── scripts/              # read-only cross-OS Takeover Brief extractor
│   ├── tests/                # 9-harness + AES-GCM/zstd/SQLite unit suite
│   └── agents/openai.yaml
├── skills/analyzing-risk-decisions/
│   ├── SKILL.md              # probabilistic decision analysis & threshold inversion
│   ├── references/           # JSON schemas and domain modeling patterns
│   ├── scripts/              # deterministic stdlib decision engine
│   ├── tests/                # vertical-slice unit & CLI regression suite
│   └── agents/openai.yaml
├── skills/consistent-term-translation-polish-guard/
│   ├── SKILL.md              # EN↔ZH translation and terminology consistency
│   └── agents/openai.yaml
├── skills/yc-rejection-simulator/
│   ├── SKILL.md              # startup, product-loop, and non-code decision critique
│   └── agents/openai.yaml    # matching display and invocation name
├── skills/find-blind-spots/
│   ├── SKILL.md              # unfamiliar codebase idioms & engineering blind spots
│   ├── references/           # knowledge model, decision lenses, prompt strategies
│   └── agents/openai.yaml    # discovery and implicit-checkpoint metadata
├── skills/i-have-adhd-actionable-output/
│   ├── SKILL.md              # actionable output with completeness safeguards
│   └── agents/openai.yaml    # matching display and invocation name
├── skills/prompt-polish/
│   └── SKILL.md              # canonical prompt-polish skill contract
├── skills/find-a-bug/
│   ├── SKILL.md              # exploratory repo-reading defect audit
│   ├── references/           # tight feedback loops and debugging hygiene
│   ├── scripts/              # HITL repro template + 30s regression-commit gate
│   └── agents/openai.yaml    # discovery and invocation metadata
├── skills/project-bug-hunting/
│   ├── SKILL.md              # project-wide contract and defect exploration
│   ├── references/           # contracts, runtime evidence, report format
│   └── agents/openai.yaml    # discovery and invocation metadata
├── skills/file-singlify/
│   ├── SKILL.md              # canonical file-singlify skill contract
│   ├── scripts/              # read-only duplicate scanner
│   ├── references/           # matching + safety rules
│   └── agents/               # Codex/OpenAI agent descriptor
├── skills/git-commit-message/
│   ├── SKILL.md              # commit-message workflow and platform selection
│   ├── references/           # GitLab, GitHub, and optional tooling
│   └── agents/openai.yaml    # discovery and invocation metadata
├── skills/before-git-push/
│   ├── SKILL.md              # canonical before-git-push risk & blast-radius gate
│   └── references/           # L1-L5 blast-radius proof ladder & grep blind spots
├── skills/google-stitch-frontend-taste-design/
│   ├── SKILL.md              # contextual visual-direction workflow
│   ├── references/           # detailed taste heuristics
│   └── assets/DESIGN.md      # portable design-contract template
├── skills/google-stitch-extract-frontend-design-system/
│   ├── SKILL.md              # source-only design-system extraction
│   └── references/           # framework guides + output template
├── skills/google-stitch-frontend-brief-enhancer/
│   ├── SKILL.md              # vague request to implementation brief
│   └── references/           # UI vocabulary + brief template
├── skills/google-stitch-shadcn-ui/
│   ├── SKILL.md              # shadcn/ui implementation workflow
│   ├── references/           # setup, catalog, customization, migration
│   ├── examples/             # complete form-composition example
│   └── scripts/              # deterministic setup checker
├── skills/superpowers-using-git-worktrees/
│   └── SKILL.md              # isolated-workspace setup workflow
├── skills/superpowers-brainstorming/
│   ├── SKILL.md              # design-before-implementation workflow
│   └── scripts/              # optional visual companion runtime
├── skills/superpowers-systematic-debugging/
│   └── SKILL.md              # root-cause-first debugging workflow
├── skills/superpowers-verification-before-completion/
│   └── SKILL.md              # evidence-before-claims gate
├── skills/superpowers-test-driven-development/
│   └── SKILL.md              # red-green-refactor workflow
├── skills/superpowers-writing-skills/
│   └── SKILL.md              # test-driven skill authoring workflow
├── skills/mattpocock-domain-modeling/
│   ├── SKILL.md              # domain modeling, GLOSSARY.md, and ADR workflow
│   └── agents/openai.yaml
├── skills/mattpocock-codebase-design/
│   ├── SKILL.md              # deep-module vocabulary, deepening, design-it-twice
│   └── agents/openai.yaml
├── skills/mattpocock-grilling/
│   ├── SKILL.md              # round-based design-tree interrogation
│   └── agents/openai.yaml
├── skills/mattpocock-prototype/
│   ├── SKILL.md              # throwaway logic/UI prototyping
│   └── agents/openai.yaml
├── skills/mattpocock-research/
│   ├── SKILL.md              # primary-source background research
│   └── agents/openai.yaml
├── skills/mattpocock-code-review/
│   ├── SKILL.md              # parallel Standards + Spec diff review
│   └── agents/openai.yaml
├── skills/mattpocock-wizard/
│   ├── SKILL.md              # interactive human-step bash wizard generator
│   ├── template.sh           # reusable wizard shell library
│   └── agents/openai.yaml
├── skills/mattpocock-writing-for-agents/
│   ├── SKILL.md              # writing reference for agent-consumed docs
│   └── agents/openai.yaml
├── skills/auditing-agent-skills/
│   ├── SKILL.md              # dual-mode SKILL.md / AGENTS.md auditor & surgical polisher
│   ├── references/           # surgical refactor patterns & 22-skill v3.0 empirical audit
│   ├── scripts/              # zero-dependency audit_skills.py compiler & DAG/anchor linter
│   ├── tests/                # scanner & DAG/anchor/YAML/scaffolding unit suite
│   └── agents/openai.yaml
├── skills/architecting-agent-context/
│   ├── SKILL.md              # KV-cache context layout, thinking & compression
│   ├── references/           # provider thinking rules & compression benchmarks
│   ├── scripts/              # status-bar replace-vs-append cache cost model
│   ├── tests/                # cache cost unit suite
│   └── agents/openai.yaml
├── skills/designing-agent-tools-mcp/
│   ├── SKILL.md              # ACI tool schemas, fidelity, MCP & active discovery
│   ├── references/           # MCP primitives, file-edit & discovery playbook
│   └── agents/openai.yaml
├── skills/hardening-agent-harness/
│   ├── SKILL.md              # 5-pillar Harness reliability & security hardening
│   ├── references/           # 12-item production fragility catalog & loop skeleton
│   ├── scripts/              # AST + pattern fragility scanner (scan_agent_repo.py)
│   ├── tests/                # fragility scanner unit suite
│   └── agents/openai.yaml
├── skills/orchestrating-multi-agent-workflows/
│   ├── SKILL.md              # New-Info criterion, Loop/MEA, VFS & A2A workflows
│   ├── references/           # atomic SQLite CAS + outbox & topology patterns
│   └── agents/openai.yaml
├── skills/architecting-agent-memory-rag/
│   ├── SKILL.md              # Dual-Layer Memory, Contextual/Hybrid RAG & PR updates
│   ├── references/           # memory formats, ANNOY/HNSW & RAPTOR/GraphRAG matrix
│   └── agents/openai.yaml
├── skills/engineering-async-realtime-agents/
│   ├── SKILL.md              # Unified Event Ingress, Fast/Slow voice, GUI & GenUI
│   ├── references/           # envelope schema, M/M/1 queueing & coordinate math
│   └── agents/openai.yaml
├── skills/evaluating-evolving-agents/
│   ├── SKILL.md              # Pass^k, paired stats, prefix regressions & evolution
│   ├── references/           # 9-class attribution, post-training & sleep routine
│   ├── scripts/              # paired McNemar/bootstrap & Pass^k CLI calculator
│   ├── tests/                # paired stats unit suite
│   └── agents/openai.yaml
├── upstream-sources.json     # machine-readable upstream provenance for update-sync
├── THIRD_PARTY_NOTICES.md    # pinned upstream revisions and license notices
├── .claude-plugin/
│   ├── plugin.json           # Claude plugin manifest
│   └── marketplace.json      # self-contained marketplace catalog
├── .codex-plugin/
│   └── plugin.json           # Codex CLI plugin manifest
├── .cursor-plugin/
│   └── plugin.json           # Cursor plugin manifest
└── .devin-plugin/
    └── plugin.json           # Devin CLI / Devin Cloud plugin manifest
```

When adding skills, keep each skill name stable under `skills/<skill-name>/`. The repo/plugin package can remain `polish` while skills inside it grow independently.

---

<a name="中文版"></a>

# 中文版

> 个人精选的自制与适配 agent skills 集合。

[English](#polish) | **中文**

`polish` 是一个面向 Claude Code、Codex CLI、Cursor CLI 和 Devin CLI 的个人自制与适配 skill/plugin 集合。repo/plugin 包名叫 `polish`；里面每个 skill 的名字保持稳定，避免已有触发方式和安装路径失效。

插件版本：**0.7.0**，Devin、Codex、Claude Code 和 Cursor 四份清单使用同一版本号。

每个 skill 的目录名、`SKILL.md` frontmatter `name`、调用标识和 `agents/openai.yaml` 中的 `interface.display_name` 使用同一个小写连字符名称。例如，`git-commit-message` 的显示名就是 `git-commit-message`，调用时使用 `$git-commit-message`（Claude Code 与 Devin CLI 中为 `/polish:git-commit-message`）。

当前包含：

- `model-council` - 融合 Model Council 异构盲审、Track D 产物赛马与跨厂商盲评嫁接（`/arena`）、Multiagent 跨缝交叉核验与 Devin Fusion `1x` 中立 Fact Pack 侦察及契约式委派，支持多模型综合裁决、多模型看法对比与冷门长尾领域跨模型知识分布接力（内置 `scripts/council_runner.py` 保护 `1/N` 独有锚点免被多数票抹平，并拦截同族回声伪共识）。
- `deslop-code` - 提交/PR 前清理当前分支 diff 中的 AI 冗余抽象、可信内部多余防御检查、废话注释（严格 5 条保留白名单）以及压制真 bug 的 lint/type 抑制项，并为已验证的真实约束提供类型/测试/lint 固化方案。
- `unslop-writing` - 面向人类阅读的英文/中文文档、README、PR 说明与草稿去 AI 味：清除高频 AI 腔词、中文空洞黑话、模板句式与聊天机器人套话，严格保留事实、数字与原意。
- `session-ketchup` - 长时间挂机或子 Agent 跑完后的一键只读进度同步（`/ketchup`）：核对最新 PR/CI 与子 Agent 状态，用大白话+极简图示总结变化，并按决策形态打包所有等待人工拍板的事项（含推荐、证据与风险），单条回复即可拍板。
- `metric-hillclimb` - 单量化指标闭环爬坡优化：先冻结经 `benchmark-checklist` 验真的压测 harness 与带最小轮次下限的停止谓词，维护 gitignored `decision.tsv` 实验日志，严守一改一测、过噪全绿才 commit 否则完整回滚、连拒破平台期纪律。
- `parallel-swarm` - 当前会话内并发派发 N 个独立工蜂（`/swarm`）做分片巡检、竞速探索或混合核查：强制写路径隔离、SHA/方法回传校验与缺证重跑门禁，只回传一份聚合结果表不撑爆主上下文。
- `codebase-onboarding` - 接手旧项目双模式工具：`/how` 只读梳理端到端调用链、状态归属与模块分层心智模型；`/why` 严禁看代码猜动机，直挖 `git log`/`blame`/PR/ADR 记录，严格标注 `[RECORD]`、`[INFERRED]` 与 `[UNANSWERED]`。
- `synthesizing-time-series-chronicles` - 将任意领域的带时间戳数据流（事故复盘、版本变更、工单日志、市场/监管事件或文献库）提炼为单条四维摘要、质量守恒 Sinkhorn 桑基图与子信号速度热力图，以及带跨年安全 `AUTO-SYNC` 动态槽位的活体编年史章节与教材级矢量 PDF。
- `benchmark-checklist` - 核对延迟、吞吐和加速比的计时范围、实际完成量与波动。
- `takeover-agent-sessions` - 跨 macOS、Windows、Linux（含 WSL）只读巡检所有本地会话态势（`radar`：识别运行中、重启/关窗中断遗留、等待用户拍板及同仓库并发撞车），解析 Cursor、Windsurf、Claude Code、GitHub Copilot、Codex、Kiro、OpenCode、Zed 与 Devin 会话并提炼五要素接盘简报，与实时 `git status` / `git diff` 对账后无缝续接。
- `managing-agent-todos` - 面向任意编码 Agent 与自研 Harness 的零依赖通用任务状态机（`scripts/todo_engine.py`）：支持稳定短 ID 防误报、增量 `patch` 更新、完成证据与批量分母（`planned_count`）校验、Subagent 隔离、按步回退快照、标准 `stdio` MCP 服务以及 `Stop` 防提前收工与 `PostCompaction` 尾部失忆重注钩子。
- `analyzing-risk-decisions` - 基于联合有限状态空间、增量净损失函数、CARA 指数效用（$CE_R$）与 `VaR`/`ES` 尾部约束做概率决策分析、切换阈值反推（$p^*$、最高可接受价格 $P^*(R)$、无差异 $R^*$）及风险偏好校准。
- `consistent-term-translation-polish-guard` - 中英双向翻译与译文润色，统一主译名、绑定缩写、确认核心歧义，并默认附双向术语对照表。
- `yc-rejection-simulator` - 评审 startup 申请，并作为尖锐反方边界人审视产品逻辑闭环、市场/用户假设与非代码决策，给出最多三条有据反驳与一个最小验证测试。
- `find-blind-spots` - 识别不熟悉领域的代码习惯（idioms）、框架潜规则、行业工程惯例及架构/上线验证盲点，给出证据和最小验证动作。
- `prompt-polish` - 把粗糙问题改写成高质量、可直接粘贴使用的中英双语 LLM 提示词。
- `find-a-bug` - 偏向探索性测试：从读取 repo、模块契约与边界入手按工程管理学/不确定性门禁找 bug，确认根因后支持 30 秒倒数无阻塞查找 regression commit。
- `project-bug-hunting` - 面向 C++、Python 及混合项目主动探索未知功能缺陷，核对适用契约与源码、安装产物和运行证据。
- `file-singlify` - 扫描磁盘/目录/挂载路径，找出重复文件和重复目录副本，生成「单副本化」方案（保留一份 canonical copy + duplicate→canonical 映射），默认只读 dry-run 报告。
- `before-git-push` - push 前最后一道风险与爆炸半径闸门：以发布工程师视角从真实 diff 出发，按 L1–L5 证明阶梯核验核心安全前提与 grep 盲区，分列确认风险与 `Cleared` 已排除项，给出 PUSH 或 HOLD 建议。
- `git-commit-message` - 按 GitLab / GitHub 各自规范生成和检查提交信息，优先遵守目标仓库规则。
- `i-have-adhd-actionable-output` - 让答案和交接更易执行（含 `/bro` 去术语说人话复述），同时保留完整信息、证据边界和 agent 自主完成工作的能力。
- `google-stitch-frontend-taste-design` - 建立或审查有证据支撑的前端视觉方向，避免泛化的 AI 风格和虚构产品内容。
- `google-stitch-extract-frontend-design-system` - 即使项目无法构建或运行，也能从前端源码提取可移植的 `DESIGN.md`。
- `google-stitch-frontend-brief-enhancer` - 把模糊 UI 需求转换为边界清晰、假设透明且可验收的实施 Brief。
- `google-stitch-shadcn-ui` - 基于项目真实 token 与 primitives 实现或审查一致、无障碍、响应式的 shadcn/ui 界面。
- `superpowers-using-git-worktrees` - 在功能开发或执行计划前创建或复用隔离工作区。
- `superpowers-brainstorming` - 在写代码前一步一问把想法收敛为已批准的设计规格（spec）与实施计划。
- `superpowers-test-driven-development` - 用 red-green-refactor（含预确认 seam 与垂直切片指南）约束功能与 bugfix 实现。
- `superpowers-systematic-debugging` - 面向已出现报错日志、堆栈或 Issue 现象的根因调试，确认根因后支持 30 秒倒数无阻塞查找 regression commit。
- `superpowers-verification-before-completion` - 在声称成功前要求最新验证证据。
- `superpowers-writing-skills` - 用子 agent 压力测试与 TDD 纪律检验并加固 `SKILL.md` 防绕过能力。
- `mattpocock-domain-modeling` - 构建并打磨项目领域模型、`GLOSSARY.md` 词汇表与 ADR。
- `mattpocock-codebase-design` - 提供深模块设计共享词汇（`module`、`interface`、`depth`、`seam`、`adapter`）及深化与多方案对比指南。
- `mattpocock-grilling` - 按设计树分轮批量拷问方案、决策与想法以消除隐含假设，收敛后可按需衔接正式 spec。
- `mattpocock-prototype` - 快速构建抛弃型逻辑或 UI 原型以验证设计问题。
- `mattpocock-research` - 用后台 agent 基于一手资料调研并沉淀带引用的 Markdown 笔记。
- `mattpocock-code-review` - 基于指定 Git 基准并行执行 Standards 与 Spec 双轴评审。
- `mattpocock-wizard` - 为必须人工执行的配置、凭证或迁移步骤生成交互式 bash 向导脚本。
- `mattpocock-writing-for-agents` - 面向 agent 文档（`SKILL.md`、`AGENTS.md`、`CLAUDE.md`）的结构、指针与精简写作参考。
- `auditing-agent-skills` - 扫描并以最小 Diff 改善 `SKILL.md` / `AGENTS.md`：覆盖 YAML 裸冒号、描述剧透、`#anchor` 锚点、跨技能 DAG 环路、重复文字规则转结构（`D9`）、模糊完成条件与可逆确认打扰（`D8`/`D10`），以及基于真实产物的 `--verify-against` 防放宽闭环验证（附 `scripts/audit_skills.py`）。
- `architecting-agent-context` - 设计无状态消息循环、KV Cache 前缀不变性、各厂商思考块续接协议、代码状态栏成本计算（`scripts/estimate_status_bar_cache_cost.py`）与五层压缩/子 Agent 隔离。
- `designing-agent-tools-mcp` - 设计 ACI 防呆工具、Agent 友好型 CLI 与本地验证控制脚手架（`references/agent-friendly-cli-guide.md`）、Code Mode 取舍、Unicode 参数保真、MCP 供应链三毒防御与百级工具两阶段主动发现。
- `hardening-agent-harness` - 静态扫描 Python/TS Agent 仓库中的 `H001`–`H007` 脆弱反模式（`scripts/scan_agent_repo.py`），加固五支柱 Harness 防超时编造假数据、流式静默卡死、报错钩子死亡螺旋、非幂等重发与跨厂商签名崩溃。
- `orchestrating-multi-agent-workflows` - 基于新信息判据选型单/多 Agent 与工作流，覆盖 `load_skill` vs 换 `system`、Proposer–Reviewer / LoopX / MEA 循环、SQLite 原子 CAS 抢锁级联取消、四区虚拟文件系统与 A2A。
- `architecting-agent-memory-rag` - 设计双层用户记忆（`Advanced JSON Cards` + `User as Code` + 只增不改事件流）、上下文感知混合 `BM25`/稠密 RRF 检索、`RAPTOR`/`GraphRAG`、检索层租户权限过滤与异源 PR 知识更新。
- `engineering-async-realtime-agents` - 构建统一事件接入层（先落盘秒回 ACK + 三进度分离）、快慢双脑全双工语音、Computer Use 视觉定位与坐标反算，以及生成式 UI + 数据层 RLS。
- `evaluating-evolving-agents` - 评估与持续进化 `Model + Harness`：区分 `Pass@k` 与 `Pass^k`、双控环境、配对 McNemar/Bootstrap 显著性（`scripts/paired_eval_stats.py`）、首错轨迹前缀回归与四载体/后训练分流。

## 技能正交度与路由总览

![polish v0.7.0 48 个 Skill 路由与事务归属桑基图](docs/assets/skill-routing-sankey.svg)

| 指标 | 当前数值 | 解读 |
| --- | --- | --- |
| Skill 总数 | **48** | 全部 `description` 合计 **16,290 字符**（均值 **339 字符/个**）；**48/48** 均以 `Use when` 开头，**0** 个超过 500 字符 |
| 功能正交率（方法论/产出不重复） | **~89%**（约 11% 相邻阶段轻度接壤） | 全仓零重复造轮子；相邻 skill 在阶段、作用对象与输出契约上明确分界 |
| 相邻簇触发双向路由覆盖 | **35 / 35 双向闭合（70 / 70 有向指针，100%）** | 全仓 35 对真实相邻或潜在竞争 skill 均已在 `description` 中建立双向互排指针 |
| 绝对独立单点工具（0% 重叠） | **4 / 48（8.3%）** | 作用对象完全独立（`file-singlify`、`synthesizing-time-series-chronicles`、`mattpocock-wizard`、`mattpocock-research`） |
| 按阶段/切面正交协作簇 | **44 / 48（91.7%）** | 精确加总 = 44：缺陷排查(3)、清理/评审/验证/发布(5)、构思/建模/架构设计(5)、开发执行与工作区(2)、基准与指标爬坡(2)、挑刺/盲区/多模型会诊/并发蜂群/代码考古/概率决策(6)、写作/翻译/提示词/排版/进度同步(5)、前端 UI(4)、Agent 文档与 Skill 治理(3)、AI Agent/Harness 工程与跨会话续接(9) |

相邻 skill 的核心分流规则：

- **代码清理、评审与发布三阶段分流**：提交前直接动手清 AI 代码垃圾、废话注释与危险抑制项 → `deslop-code`；只读 Standards + Spec 双轴评审 → `mattpocock-code-review`；上线前风险与 L1–L5 爆炸半径门禁（`PUSH`/`HOLD`） → `before-git-push`。
- **基准核查与迭代优化分工**：审单次性能测试数据是否可信 → `benchmark-checklist`；冻结压测 harness 持续迭代爬坡与 keep/revert → `metric-hillclimb`。
- **会话续接与表达整理分工**：当前会话挂机回来只读对齐进度+打包待拍板事项（`/ketchup`） → `session-ketchup`；跨窗口/跨工具/重启后接盘外部历史会话 → `takeover-agent-sessions`；结构化提炼或去术语说人话（`/bro`） → `i-have-adhd-actionable-output`；面向人类文档去 AI 腔与黑话 → `unslop-writing`。
- **旧项目理解 vs 外部调研**：梳理现有代码调用链（`/how`）与考古 git/PR 决策史（`/why`） → `codebase-onboarding`；后台查外部一手资料并落盘仓库笔记 → `mattpocock-research`；查不熟领域的工程盲点 → `find-blind-spots`。
- **并发执行 vs 多模型会诊 vs 架构设计**：当前会话立刻分片/竞速并发执行并收单表（`/swarm`） → `parallel-swarm`；多模型盲审讨论、冷门知识接力或产物赛马嫁接（`/arena`） → `model-council`；设计多 Agent 应用架构与控制面 → `orchestrating-multi-agent-workflows`。

- **缺陷排查三层分流**：有报错日志 / Issue 现象 → `superpowers-systematic-debugging`；从读 repo 出发按工程管理学/不确定性门禁做探索性找 bug → `find-a-bug`；C++/Python 全仓 7 类契约盘点 → `project-bug-hunting`。
- **方案推敲双模式**：早期想法设计树分轮高密度拷问 → `mattpocock-grilling`；一步一问收敛并落盘正式设计 spec 与实施计划 → `superpowers-brainstorming`（两者互通长板）。
- **挑刺、盲点、多模型会诊与概率决策分工**：产品闭环、市场/商业假设与定性非代码决策挑刺 → `yc-rejection-simulator`；陌生领域代码习惯（idioms）、框架潜规则、行业工程惯例与架构上线盲区 → `find-blind-spots`；需要多模型讨论综合结论、询问多个模型意见，或冷门长尾领域跨模型知识分布接力 → `model-council`；明确含成本/损失分布、尾部风险约束、CARA 效用与回本概率/保留价格/$R^*$ 切换边界反推 → `analyzing-risk-decisions`。
- **Agent 文档与 Skill 治理分工**：文档信息架构、上下文指针与 `AGENTS.md`/`CLAUDE.md` 编写精简 → `mattpocock-writing-for-agents`；对现有 `SKILL.md`/`AGENTS.md` 做 YAML/`#anchor`/DAG/路径静态编译扫描、四层收益漏斗诊断与最小 Diff 外科手术改善 → `auditing-agent-skills`；子 agent 压力测试与防借口加固 → `superpowers-writing-skills`。
- **AI Agent 与 Harness 工程七件套分工**：上下文/KV Cache/状态栏/压缩 → `architecting-agent-context`；ACI 工具/参数保真/MCP/主动发现 → `designing-agent-tools-mcp`；AST 仓库脆弱扫描（`scan_agent_repo.py`）与五支柱防造假/看门狗/死循环熔断/幂等/中立接管 → `hardening-agent-harness`；多 Agent 代码拓扑/Loop 互审/原子抢锁/四区文件系统/A2A（区别于面向具体问题执行多模型会诊的 `model-council`） → `orchestrating-multi-agent-workflows`；双层用户记忆、混合/上下文感知 RAG、`RAPTOR`/`GraphRAG` 与检索层权限 → `architecting-agent-memory-rag`；统一事件接入层、快慢双脑语音、Computer Use 视觉定位与生成式 UI+RLS → `engineering-async-realtime-agents`；`Pass^k`/配对统计检验/首错前缀回归/后训练与自进化分流 → `evaluating-evolving-agents`。

## 上游维护

在本仓库里对 agent 说 `update-and-sync`，即可检查所有有明确开源上游的 skill；也可以指定一个，例如 `update-and-sync google-stitch-shadcn-ui`。默认汇总相关提交并给出同步建议；需要落地时可以直接说「分析并应用合适的更新」。详见[上游维护流程](docs/update-and-sync.md)。

## 安装

### Claude Code：作为插件安装

```text
/plugin marketplace add host452b/polish
/plugin install polish@polish
```

- 当前 skill 可用 `/polish:prompt-polish` 调用，也可以直接把原始 prompt 交给 Claude，由它按描述自动触发。
- 更新：Claude Code 使用 `.claude-plugin/plugin.json` 中的显式版本。每次发布时同步递增四份插件清单的版本号；新版本发布后运行 `/plugin update` 更新。详见[版本管理](https://code.claude.com/docs/en/plugins-reference#version-management)。

### Devin CLI：作为插件安装

```bash
devin plugins install host452b/polish
# 或在本机直接链接本地仓库以便实时调试：
devin plugins install --local ./polish
```

- 安装后可用 `/polish:<skill-name>`（例如 `/polish:analyzing-risk-decisions`）调用任意 skill，或由 Devin 按描述自动触发；后续执行 `devin plugins update polish` 拉取新版本。

### Codex CLI：作为插件安装

```bash
codex plugin marketplace add host452b/polish
codex plugin add polish@polish
```

安装后开启新的 Codex 对话，让这个集合里的 skills 进入可触发列表。

### Cursor CLI：作为 skill 安装

安装当前 `prompt-polish` skill：

```bash
git clone https://github.com/host452b/polish.git
mkdir -p ~/.cursor/skills
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.cursor/skills/prompt-polish
```

仓库也包含 `.cursor-plugin/plugin.json`，供能读取 Cursor plugin manifest 的插件消费者使用。

### 手动安装（clone + 软链）

安装当前 `prompt-polish` skill：

```bash
git clone https://github.com/host452b/polish.git
mkdir -p ~/.claude/skills ~/.agents/skills ~/.cursor/skills ~/.config/devin/skills
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.claude/skills/prompt-polish
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.agents/skills/prompt-polish
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.cursor/skills/prompt-polish
ln -s "$(pwd)/polish/skills/prompt-polish" ~/.config/devin/skills/prompt-polish
```

如果你想随着仓库扩展使用整个集合，优先用 plugin 安装；如果只想在某个工具或项目里启用单个 skill，再用手动软链。

## Skills

### `model-council`

适用于需要多模型讨论综合结果、询问多个模型对争议问题的看法，或面对冷门/长尾领域（底层寄存器/固件、生僻协议标准、跨学科边缘细节）需要跨模型预训练知识分布接力的场景。多 Agent 应用代码架构设计分流至 `orchestrating-multi-agent-workflows`；显式收益/损失概率与 CARA 数学反推分流至 `analyzing-risk-decisions`。

深度融合三种多模型范式的互补长板：**Model Council**（首轮跨模型家族零串通盲审，结构化映射共识、冲突断层与 `1/N` 独有发现）、**Multiagent**（最多 1 轮跨知识缝隙交叉核验与片段拼接）与 **Devin Fusion**（`1x` 无倾向 Fact Pack 侦察避免 $N$ 倍重复扫仓、持久缓存隔离，以及带「按序尝试保留首个通过方案」阶梯的 `Lead -> Sidekick` 执行简报）。内置零第三方依赖脚本 `skills/model-council/scripts/council_runner.py`，提供密钥脱敏的本机多模型通道探测（`probe`）、白名单 `shell=False` 并行盲审派发（`dispatch`，含 `--dry-run` 倾向性污染静态检查）以及反多数票暴政认知账本（`ledger`，自动识别同族回声 `HOMOGENEOUS_ECHO_WARNING`、保护具体 `1/N` 长尾锚点 `PROTECT_1_OF_N`，并拦截单模型降级下的伪共识）。

示例：`使用 $model-council 就这个冷门 Amlogic CEC 待机唤醒竞态组织异构多模型盲审与知识接力，核验 1/N 寄存器锚点并输出 Fusion 执行简报。` Claude Code 与 Devin CLI 中使用 `/polish:model-council`。

见 [skill 正文](skills/model-council/SKILL.md)、[中英双语技术架构与流程图](skills/model-council/README.md) 和 [三范式融合原理、提示契约与 Schema 参考](skills/model-council/references/paradigm-synthesis-and-schemas.md)。

### `synthesizing-time-series-chronicles`

适用于把任意带时间戳的数据集或事件流（故障复盘记录、Git/发布演进日志、RFC/架构决策流、工单与用户反馈、行业/监管事件归档或论文专利库）系统提炼为跨期趋势研判、桑基流向与速度热力可视化，以及可持续增量更新的多章节编年史或欧美教材风合编 PDF。单次延迟/吞吐加速比验证则交由 `benchmark-checklist`。

内置零第三方依赖的 Python 标准库引擎 `skills/synthesizing-time-series-chronicles/scripts/chronicle_engine.py`，自动区分「事件切片口径」与「唯一实体去重口径」、识别不完整首尾边界周期（`*`）、基于多标签共现计算质量守恒 Sinkhorn 跨期转移流矩阵、判定微观子信号生命周期状态（点燃、达峰、高位稳态、沉淀基建、衰退），输出零标签碰撞的 5 图正交矢量 SVG 套件，并提供跨年列动态扩展的 `AUTO-SYNC` 章节同步与金额安全的 Typst 排版转译。

示例：`使用 $synthesizing-time-series-chronicles 分析过去三年的线上故障复盘记录，生成季度 Sinkhorn 桑基流向图与子根因热力图，并合编成活体可靠性编年史 PDF。` Claude Code 与 Devin CLI 中使用 `/polish:synthesizing-time-series-chronicles`。

见 [skill 正文](skills/synthesizing-time-series-chronicles/SKILL.md) 和 [视觉语法、Schema 与 Typst 版式参考](skills/synthesizing-time-series-chronicles/references/visual-grammar-and-typst.md)。

### `takeover-agent-sessions`

适用于跨窗口排查哪些本地会话仍在运行、停在等待拍板、因重启或关窗中断遗留未完待办、或并发修改同一仓库，以及在任意 coding agent 中接手其他工具没干完的任务（支持 `claude`、`codex`、`cursor`、`windsurf`、`copilot`、`kiro`、`opencode`、`zed` 与 `devin`，覆盖 macOS、Windows、Linux 及 WSL 跨系统挂载）。

内置零第三方依赖的只读解析脚本 `skills/takeover-agent-sessions/scripts/takeover_session.py`（自动处理 SQLite `?mode=ro` 只读快照、`zstd` 压缩会话、Windsurf `.pb` AES-256-GCM 认证解密与 `CortexTrajectory` Protobuf 解析、VS Code Copilot 增量状态归约及密钥脱敏），提供零双写的 `radar` 态势巡检子命令（结合进程锁存活、尾帧状态、内置 `todo_write` / `TodoWrite` / `update_plan` 未完项及关联 `git worktree` / 触碰仓库自动分桶为运行中、中断遗留、等待回复与同仓并发占用），并提炼五要素 Takeover Brief 与仓库内 Git Checkpoint 及实时 `git status` / `git diff` 对账后继续施工。

示例：`使用 $takeover-agent-sessions 巡检本机等待处理或中断遗留的会话，读取当前仓库最近一次会话并核对磁盘改动后把剩下的测试跑完。` Claude Code 与 Devin CLI 中使用 `/polish:takeover-agent-sessions`。

见 [skill 正文](skills/takeover-agent-sessions/SKILL.md) 和 [存储路径与解析坑点参考](skills/takeover-agent-sessions/references/storage-and-pitfalls.md)。

### `analyzing-risk-decisions`

适用于存在不确定成本、收益或大额损失的多方案权衡（保险/延保配置、云服务 SLA/容灾备份、QA/CI 回归资源分配、AI 模型与工具档位选择、设备租买更新、分阶段验证投入）。强制区分 `fact`（合同与报价事实）、`estimate`（经验统计）、`assumption`（压力假设）与 `preference`（预算、承受线与风险偏好），按组合增量扣减免赔、比例、封顶及已赔余额，并在多期持有决策中计入当前退出机会成本、剔除沉没成本。

内置零外部依赖的可审计计算脚本 `skills/analyzing-risk-decisions/scripts/decision_engine.py`，支持四种子命令：`compare`（期望净损失、增量 RTP、深尾部 `VaR`/`ES`、缓冲突破概率、CARA 确定等价损失 $CE_R$ 与严格支配检测）、`invert`（反推回本概率 $p^*$、解析保留价格 $P^*(R)$、无差异风险承受参数 $R^*$ 分段与预算—尾部 Pareto 前沿）、`calibrate`（由取舍题反推一致 $[R_{\min}, R_{\max}]$ 区间并定位矛盾回答）与 `cashflow`。

示例：`使用 $analyzing-risk-decisions 在含共同故障状态的单 AZ、多 AZ 与跨区容灾方案间反推满足 0.5% 尾部突破上限的最低成本，并给出选择切换边界。` Claude Code 中使用 `/polish:analyzing-risk-decisions`。

见 [skill 正文](skills/analyzing-risk-decisions/SKILL.md) 和 [JSON Schema 与领域模式](skills/analyzing-risk-decisions/references/schemas-and-patterns.md)。

### `consistent-term-translation-polish-guard`

适用于含专业术语、专有名词、行业黑话或缩写的中英双向翻译、双语摘要与译文润色。按“源词＋义项”锁定唯一主译名，区分近义概念，绑定缩写与已知全称，并确认尚未解决的核心术语歧义。英译中首次可标注原词及别名，后文统一；中译英保持自然表达和术语一致。

默认附五列《双向术语一致性对照表》，用户指定的严格格式或纯译文要求优先。沿用当前可见的系列术语表；新会话需提供可访问的术语约定，不承诺永久记忆。保留源文结构、格式与代码。

示例：`使用 $consistent-term-translation-polish-guard 把这份技术报告译成中文，沿用附件术语表，并检查全文术语一致性。` Claude Code 中使用 `/polish:consistent-term-translation-polish-guard`。

见 [skill 正文](skills/consistent-term-translation-polish-guard/SKILL.md)。

### `yc-rejection-simulator`

提交 startup idea、pitch、business plan 或 YC application，即可获得尖锐的 independent simulation。区分 `explicit`、`inference`、`missing` 三种 evidence basis，选择 `reject`、`insufficient_evidence` 或 `continue`，给出最多三个有依据的 objections 和一个具体 validation test。补充证据后会减弱或撤回原质疑；不代表 YC，也不预测录取结果。

操作指引用中文，professional concepts、review criteria 和 output fields 使用英文。主流程集中在一个 `SKILL.md`，一次 response 完成，无需外部服务或多个 agents。

示例：`使用 $yc-rejection-simulator 评审这份 startup application，反馈要尖锐，每条 objection 都要对应材料，并给出一个能改变 verdict 的 validation test。` Claude Code 中使用 `/polish:yc-rejection-simulator`。

额外触发：当用户想对自己的产品想法、产品逻辑闭环、市场/用户假设、商业方案或非代码决策挑刺、反省（需要尖锐反方边界人协助补齐闭环）时也可使用；陌生技术领域的代码习惯、框架潜规则与工程架构盲区则交由 `find-blind-spots`。

见 [skill 正文](skills/yc-rejection-simulator/SKILL.md)。

### `find-blind-spots`

聚焦技术与工程盲区：特别适用于进入不熟悉的技术领域、语言/框架或陌生代码库时排查“我不熟的代码习惯（idioms）、框架潜规则或行业工程惯例”，也用于架构、技术选型、改造后恢复能力和同行工程实践差距审视。分别处理觉察、证据、信心和决策影响，明确“已知未知”不一定是关键假设；纯产品与非代码商业决策挑刺交由 `yc-rejection-simulator`。

默认只给一个最有价值的发现，附 ASCII 四象限表，每格按重要程度用 1、2、3 编号、最多三项，有几项列几项，无证据不凑数；随后说明依据、最小验证及通过／失败后的选择。当需求与对话完全未提及所属领域或综合系统天然绕不开的高权重规则／后期核心瓶颈（如分布式系统的通信延迟、连接稳定性与部分失败可靠性）时，会在 `Unknown Unknowns` 主动点亮 1–2 项最高价值的 `[领域隐含]` 必考项并保留残余未知兜底，客观指出方案缺口而不做“用户不懂”的心理揣测。隐式触发仅在关键决策处轻量检查，保留主任务；已处理事项不反复提醒。

示例：`使用 $find-blind-spots，基于当前聊天和项目证据，找出这次架构改造最容易遗漏的一个上线后问题，并给出最小验证和结果分支。`
Claude Code 中使用 `/polish:find-blind-spots`。

见 [skill 正文](skills/find-blind-spots/SKILL.md)、[认知模型与来源](skills/find-blind-spots/references/knowledge-model.md)、[决策视角](skills/find-blind-spots/references/decision-lenses.md) 和 [提示词策略取舍与来源](skills/find-blind-spots/references/prompt-strategies.md)。

### `prompt-polish`

输入一个原始问题或任务。它会判断任务类型，选择一组匹配的、纯文本提示词工程策略，然后只输出中英双语重构提示词：一个代码块，内含 `English Prompt` 和 `中文提示词`。

它是在帮你造更好的 prompt，不会替你回答原题。

工作流程：

1. **判类型** - 复杂推理、选择题、专业/合规、结构化输出、需求模糊等。
2. **选组合** - 按任务类型选择 2-4 个策略组合。
3. **重构** - 把策略写成具体角色句、步骤、答案锚点，并填入原始问题。
4. **只输出提示词** - 一个代码块，包含 `English Prompt` 和 `中文提示词`，块外零说明。

当前内置 15 项纯文本策略，例如 `Chain-of-Thought (CoT)`、`Step-Back Prompting`、`Tree of Thoughts (ToT)`、`Self-Contrast`、`Symbolic Placeholder`、`Role-Rule Double Bind`、`Flipped Interaction`、`Layered Prompt`。需要 API/解码控制或多次运行的策略被排除，保证输出始终可直接复制使用。

完整策略模板、原理与来源见 [references/strategies.md](references/strategies.md)。

### `find-a-bug`

偏向探索性测试：用于从读取 repo、模块边界与契约出发按工程管理学方法主动排查缺陷，或调查前提尚未核实的疑难故障（已有明确报错日志、堆栈或 Issue 现象时优先使用 `superpowers-systematic-debugging`）。改写自用户提供的 **Uncertainty-First Planning Protocol**：区分 `VERIFIED`、`USER-STATED`、`INFERRED` 和 `UNKNOWN`，保留竞争解释，优先验证最可能改变下一步动作的 1–3 个未知数。

根据项目实际文件、契约、工具和运行状态选择调查方法。每轮报告 `GO`、`TEST FIRST`、`ASK USER`、`LIMITED EXPERIMENT` 或 `STOP` 门槛，以及证据边界和下一检查点。在 Git 仓库内确认 bug 根因后，会通过 `scripts/prompt-regression-commit.sh` 提示是否继续定位引入该问题的 **regression commit**（交互终端默认倒数 30 秒，超时或全自动/非交互模式下默认不阻塞自动寻找）。已要求修复且证据充分时继续修复；本轮没有发现已确认 bug 也是有效结论。

示例：`使用 $find-a-bug 从仓库模块边界出发做探索性缺陷排查，先验证关键未知数，确认 bug 后一并定位引入它的 regression commit。` Claude Code 中可用 `/polish:find-a-bug`。

完整流程与输出契约见 [skills/find-a-bug/SKILL.md](skills/find-a-bug/SKILL.md)。

### `benchmark-checklist`

在报告加速或回退前，使用 `$benchmark-checklist` 核对测量证据。例如，“GPU 请求提交速率提高了，现有数据能支持完成吞吐提升的结论吗？” Claude Code 中使用 `/polish:benchmark-checklist`。

### `project-bug-hunting`

用于没有现成报错时的项目级未知功能缺陷探索。将契约关系、运行场景、验证手段分开组织，建立项目地图、契约清单与候选问题池，覆盖文档与使用、接口与调用、配置与分派、数据与产物、状态与生命周期、版本与交付、测试与真实行为七组关系。

每个候选独立记录契约依据、适用条件、验证过程、替代解释、状态与影响；行为错误是否确认和根因是否确定分别记录。bpftrace、Python 监控和 GPU 观测是可选取证手段，必须校验探针有效性并说明覆盖限制。交付发现报告、可复现证据、已检查与未覆盖范围；没有确认缺陷也是有效结果。

示例：`使用 $project-bug-hunting，在 30 分钟预算内探索这个 C++/Python 仓库中的未知功能缺陷，报告证据与覆盖边界。` Claude Code 中可用 `/polish:project-bug-hunting`。

入口见 [skills/project-bug-hunting/SKILL.md](skills/project-bug-hunting/SKILL.md)，按需加载[契约关系](skills/project-bug-hunting/references/contracts.md)、[运行时取证](skills/project-bug-hunting/references/runtime-tracing.md)及[报告格式](skills/project-bug-hunting/references/report-format.md)。

### `file-singlify`

把它指向某个磁盘、目录或挂载路径。它会找出因多次复制、备份、同步、迁移产生的重复文件和整目录重复副本，并生成「单副本化」方案：每组保留一份 canonical copy，其余映射到它。

- **默认只读、dry-run。** 绝不删除、移动、覆盖、改写、建硬/软链接。任何破坏性操作都是独立的、需用户明确确认的一步。
- **目录优先。** 整个目录被多次复制是最大空间浪费来源，所以先做目录级冗余检测和展示，再对候选文件做 hash。
- **hash 确认。** 文件名/大小/时间只用于筛候选；最终「相同」结论来自内容 hash（`md5`、`sha256` 或 `both`）。

扫描逻辑在 `skills/file-singlify/scripts/scan_file_singlify.py`（支持 markdown/json/csv 输出）。详见 [skills/file-singlify/references/matching-rules.md](skills/file-singlify/references/matching-rules.md) 与 [skills/file-singlify/references/safety-rules.md](skills/file-singlify/references/safety-rules.md)。

### `before-git-push`

在 `git push`、提 PR、上线之前运行。它以资深发布工程师 / SRE 视角，**只依据真实 diff** 走一遍固定清单：最发虚的一行、未验证假设与盲区、老用户数据兼容风险（缓存、数据库 schema/迁移、持久化格式、API 契约）、最可能击穿的失败路径，以及回滚 + feature toggle 是否就绪。

- **只审查、不执行。** 只产出建议与理由，是否 push 由人决定；绝不代替你执行 `git push`。
- **以 diff 为准。** 看不到真实 diff 就要求补充，绝不凭空评审。
- **结论落到 PUSH / HOLD。** 经反向验证（3 条反证并打分）后输出 `▶︎▶︎PUSH▶︎▶︎` 或 `▶︎▶︎HOLD▶︎▶︎`；HOLD 时写明第一件要修的事。没把握时倾向 HOLD。

详见 [skills/before-git-push/SKILL.md](skills/before-git-push/SKILL.md)。

### Google Stitch 前端质量工作流

四个 `google-stitch-*` skills 适配自
[`google-labs-code/stitch-skills`](https://github.com/google-labs-code/stitch-skills)，
但运行时不依赖 Stitch 服务、MCP、project、screen 或上传链。它们可以独立使用，
也可以通过仓库中的 artifact 组合：

1. `google-stitch-frontend-taste-design` 建立或审查视觉方向，并可生成 `DESIGN.md`。
2. `google-stitch-extract-frontend-design-system` 从已有仓库恢复视觉语言并写入 `DESIGN.md`。
3. `google-stitch-frontend-brief-enhancer` 结合 UI 需求与设计证据，产出实施 Brief。
4. `google-stitch-shadcn-ui` 在 React 实现或审查中应用设计契约与 Brief。

这些 skills 会区分已确认事实、可逆假设与待决问题。固定的来源版本和 Apache-2.0
归属信息见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

### Prefixed Superpowers 工作流

六个 `superpowers-*` skills 组成一套互补工作流：

1. `superpowers-using-git-worktrees` 创建或复用隔离工作区。
2. `superpowers-brainstorming` 一步一问把想法收敛为正式设计规格（spec）并衔接到实施计划（自行查证代码事实，只把取舍交给用户，与 `mattpocock-grilling` 互补）。
3. `superpowers-test-driven-development` 从失败测试开始驱动实现。
4. `superpowers-systematic-debugging` 面向已给定的报错日志、堆栈或 Issue 现象调查根因，确认根因后支持 30 秒倒数无阻塞继续定位 regression commit。
5. `superpowers-verification-before-completion` 在任何成功声明前检查最新证据。
6. `superpowers-writing-skills` 用子 agent 压力测试与 TDD 纪律验证并加固 `SKILL.md`。

这些 skills 适配自 [`obra/superpowers`](https://github.com/obra/superpowers)。固定的上游版本和 MIT license 见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

### Prefixed Matt Pocock 工程与 Agent 写作 Skills

八个 `mattpocock-*` skills 适配自 [`mattpocock/skills`](https://github.com/mattpocock/skills)，以独立、带前缀的形式运行：

1. `mattpocock-domain-modeling` 澄清项目领域术语、即时维护 `GLOSSARY.md`，并克制地记录 ADR。
2. `mattpocock-codebase-design` 统一深模块设计词汇（`module`、`interface`、`depth`、`seam`、`adapter`），附 `DEEPENING.md` 与 `DESIGN-IT-TWICE.md`。
3. `mattpocock-grilling` 按设计树 frontier 分轮追问，直到没有隐含假设。
4. `mattpocock-prototype` 用抛弃型逻辑原型（`LOGIC.md`）或多变体 UI 原型（`UI.md`）快速验证设计问题。
5. `mattpocock-research` 派发后台 agent 查证一手资料，并在仓库内沉淀带来源引用的 Markdown 笔记。
6. `mattpocock-code-review` 针对任意 Git 基准并行运行 Standards（仓库规范 + Fowler 代码坏味道基线）与 Spec 双轴评审，自动探测仓库/CLI 追踪方式，不依赖 `setup-matt-pocock-skills`。
7. `mattpocock-wizard` 基于 `template.sh` 生成交互式 bash 向导，引导人工完成只能手动执行的配置或切换步骤。
8. `mattpocock-writing-for-agents` 总结给 agent 消费文档（`SKILL.md`、`AGENTS.md`、`CLAUDE.md`）的指针、信息层级、完成条件、引导词与精简原则。

此外，在不引入重复触发的前提下，向现有 skills 隔离式补充了三组精选参考：

- `find-a-bug`：[references/feedback-loops.md](skills/find-a-bug/references/feedback-loops.md) 与 [scripts/hitl-loop.template.sh](skills/find-a-bug/scripts/hitl-loop.template.sh)（精选自 `mattpocock/skills` `diagnosing-bugs`）。
- `superpowers-test-driven-development`：[seam-and-slicing-guide.md](skills/superpowers-test-driven-development/seam-and-slicing-guide.md)（精选自 `mattpocock/skills` `tdd`）。
- `google-stitch-frontend-taste-design`：[references/quantitative-checks.md](skills/google-stitch-frontend-taste-design/references/quantitative-checks.md)（精选自 `nextlevelbuilder/ui-ux-pro-max-skill`）。

固定上游版本与 MIT 归属见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)，面向后续 `update-sync` 的机器可读来源清单见 [upstream-sources.json](upstream-sources.json)。

### `git-commit-message`

生成或检查 commit message、最终 squash 标题及 MR/PR 标题。根据用户指定目标和仓库证据选择平台，读取对应规范，优先遵守仓库 CONTRIBUTING 与 CI 规则。

- **GitLab：** 标准格式或团队约定的 Issue 前缀格式；验证、风险与追溯 footer；受控自动化提交例外。
- **GitHub：** 标准 Conventional Commits 格式；完整标题建议不超过 50 字符、硬上限 72；正文解释原因，footer 关联 Issue 或说明迁移。
- **基于证据：** 使用选定 diff 和已知验证结果，缺失信息明确说明，不虚构 Issue 或测试结果。仅生成信息不会执行暂存、提交、推送或修改 Git 配置。

Claude Code 中使用 `/polish:git-commit-message`；支持 skill 名称调用的环境中使用 `$git-commit-message`。例如：“根据暂存改动生成 GitLab 提交信息，关联 PROJ-1234。”

工作流与两套平台参考规范见 [skills/git-commit-message/SKILL.md](skills/git-commit-message/SKILL.md)。

### `i-have-adhd-actionable-output`

用于用户要求 ADHD 友好、易跟进的回答、简洁可执行的交接，或重新组织结论和进度
难以找到的回复。它精选迁移 `ayghri/i-have-adhd` 的核心内容，整合为一个按当前
任务生效的 skill：答案优先、步骤明确、进度可见、信息完整、错误陈述有据可查。

保留详细解释和精确输出格式，支持 agent 直接完成已授权工作；仅有未完成事项时
才给出下一步。不设五项硬上限，不推断诊断，不安装 hooks 或全局会话设置。
按照描述中的具体请求场景自动发现，使用一次不会开启永久模式。

示例：`使用 $i-have-adhd-actionable-output 把这些工作记录整理成清晰交接，保留每项状态，区分已验证和未验证。`
Claude Code 中使用 `/polish:i-have-adhd-actionable-output`。

见 [skill 正文](skills/i-have-adhd-actionable-output/SKILL.md) 和
[上游归属](THIRD_PARTY_NOTICES.md#i-have-adhd-actionable-output)。

### AI Agent 与 Harness 工程系列（8 个 Skills）

系统提炼与重构自《深入理解 AI Agent：设计原理与工程实践》（[`bojieli/ai-agent-book`](https://github.com/bojieli/ai-agent-book) v3.0，Apache-2.0），将全书 10 章原理、实验证据与原附带 skills 的缺陷修复整合为 8 个自包含工程包：

1. `auditing-agent-skills` — 零依赖静态编译器与基线验证器（`scripts/audit_skills.py`：YAML 裸冒号、描述剧透、`#anchor` 锚点、跨技能 DAG 环路、重复文字规则转脚本、模糊完成条件/可逆操作打扰检测，以及 `--save-baseline` / `--verify-against` 真实产物防放宽验证）、大输出子 Agent 隔离与 `Audit / Polish` 双模改善。
2. `architecting-agent-context` — 无状态 API 循环、KV Cache 前缀冻结、各厂商思考块协议、代码状态栏成本估算器与五层压缩/隔离。
3. `designing-agent-tools-mcp` — ACI 防呆工具 schema、Agent 友好型 CLI 与验证脚手架指南（`references/agent-friendly-cli-guide.md`）、Code Mode 取舍、Unicode 参数保真、MCP 供应链防御与百级工具两阶段主动发现。
4. `hardening-agent-harness` — 附零依赖 Agent 代码库静态脆弱性扫描器（`scripts/scan_agent_repo.py`）与 `SHIP_HARNESS / BLOCK_HARNESS` 门禁，拦截超时硬编码假数据、流式静默卡死、退出钩子死亡螺旋、非幂等重发与跨厂商签名崩溃。
5. `orchestrating-multi-agent-workflows` — 新信息判据（`KEEP_SINGLE_AGENT` 门禁）、`load_skill` vs 换 `system`、Proposer–Reviewer / LoopX / MEA 循环、SQLite 原子 CAS 抢锁级联取消与四区虚拟文件系统。
6. `architecting-agent-memory-rag` — 双层用户记忆（`Advanced JSON Cards` + `User as Code` + 只增不改日志）、上下文感知混合 `BM25`/稠密 RRF 检索、`RAPTOR`/`GraphRAG`、检索层权限过滤与异源 PR 审核。
7. `engineering-async-realtime-agents` — 统一事件接入层（先落盘秒回 ACK + 三进度分离）、快慢双脑实时语音、Computer Use 视觉定位与坐标反算，以及生成式 UI + 数据层 RLS。
8. `evaluating-evolving-agents` — `Pass@k` / `Pass^k`、双控环境、McNemar/Bootstrap 配对显著性计算器、首错前缀回归与四载体/后训练分流。

## 结构

```text
polish/
├── docs/update-and-sync.md   # 上游适配审查与同步工作流
├── references/strategies.md  # prompt-polish 策略库
├── skills/model-council/
│   ├── SKILL.md              # 融合 Fusion 的多模型盲审会诊、冷门知识接力与 Track D 赛马嫁接
│   ├── README.md             # 中英双语技术架构图与端到端执行流程图
│   ├── references/           # Model Council / Multiagent / Fusion 融合矩阵、Schema 与 arena-grafting
│   ├── scripts/              # 零依赖多模型探测、并行盲审派发与反多数票认知账本
│   ├── tests/                # 异构家族识别、密钥脱敏与 1/N 保护单元测试
│   └── agents/openai.yaml
├── skills/deslop-code/
│   ├── SKILL.md              # 提交前 AI 代码去噪、注释白名单与抑制项清理
│   └── agents/openai.yaml
├── skills/unslop-writing/
│   ├── SKILL.md              # 中英人类可读文档去 AI 腔与黑话润色
│   └── agents/openai.yaml
├── skills/session-ketchup/
│   ├── SKILL.md              # 同会话只读进度同步与待拍板事项打包
│   └── agents/openai.yaml
├── skills/metric-hillclimb/
│   ├── SKILL.md              # 冻结压测 harness 迭代爬坡优化与 decision.tsv 日志
│   └── agents/openai.yaml
├── skills/parallel-swarm/
│   ├── SKILL.md              # 并发工蜂分片/竞速派发与聚合汇总报告
│   └── agents/openai.yaml
├── skills/codebase-onboarding/
│   ├── SKILL.md              # 双模式 /how 调用链梳理与 /why git/PR 决策考古
│   └── agents/openai.yaml
├── skills/benchmark-checklist/
│   ├── SKILL.md              # 吞吐/延迟/加速比测量核查清单
│   └── agents/openai.yaml
├── skills/takeover-agent-sessions/
│   ├── SKILL.md              # 跨工具本地会话读取与未完任务接盘流程
│   ├── references/           # 9 套工具三端存储路径、Schema 与解析坑点
│   ├── scripts/              # 零依赖只读跨平台 Takeover Brief 提取器
│   ├── tests/                # 9 套工具 + AES-GCM/zstd/SQLite 回归测试
│   └── agents/openai.yaml
├── skills/analyzing-risk-decisions/
│   ├── SKILL.md              # 概率决策分析、尾部约束与切换阈值反推
│   ├── references/           # JSON Schema 与领域建模模式
│   ├── scripts/              # Python 标准库零依赖可审计计算引擎
│   ├── tests/                # 垂直切片单元与 CLI 回归测试
│   └── agents/openai.yaml
├── skills/consistent-term-translation-polish-guard/
│   ├── SKILL.md              # EN↔ZH translation and terminology consistency
│   └── agents/openai.yaml
├── skills/yc-rejection-simulator/
│   ├── SKILL.md              # 产品闭环、商业假设与非代码决策挑刺
│   └── agents/openai.yaml    # 一致的显示名与调用名
├── skills/find-blind-spots/
│   ├── SKILL.md              # 陌生领域代码习惯、工程惯例与架构盲点
│   ├── references/           # 认知模型、决策视角与提示词策略
│   └── agents/openai.yaml    # 发现与关键工程节点隐式检查元数据
├── skills/i-have-adhd-actionable-output/
│   ├── SKILL.md              # 可执行回答与完整性保护
│   └── agents/openai.yaml    # 一致的展示名与调用名
├── skills/prompt-polish/
│   └── SKILL.md              # prompt-polish 的主行为契约
├── skills/find-a-bug/
│   ├── SKILL.md              # 从读仓库出发的探索性缺陷排查
│   ├── references/           # 紧反馈复现阶梯与调试卫生补充
│   ├── scripts/              # HITL 复现模板 + 30s regression commit 门禁
│   └── agents/openai.yaml    # 发现与调用元数据
├── skills/project-bug-hunting/
│   ├── SKILL.md              # 项目级契约一致性与未知缺陷探索
│   ├── references/           # 契约关系、运行时取证、报告格式
│   └── agents/openai.yaml    # 发现与调用元数据
├── skills/file-singlify/
│   ├── SKILL.md              # file-singlify 的主行为契约
│   ├── scripts/              # 只读重复扫描脚本
│   ├── references/           # 匹配 + 安全规则
│   └── agents/               # Codex/OpenAI agent 描述
├── skills/git-commit-message/
│   ├── SKILL.md              # commit-message workflow and platform selection
│   ├── references/           # GitLab, GitHub, and optional tooling
│   └── agents/openai.yaml    # discovery and invocation metadata
├── skills/before-git-push/
│   ├── SKILL.md              # before-git-push 风险与爆炸半径主行为契约
│   └── references/           # L1-L5 爆炸半径证明阶梯与 grep 盲区清单
├── skills/google-stitch-frontend-taste-design/
│   ├── SKILL.md              # 基于上下文的视觉方向工作流
│   ├── references/           # 详细审美规则
│   └── assets/DESIGN.md      # 可移植设计契约模板
├── skills/google-stitch-extract-frontend-design-system/
│   ├── SKILL.md              # 只读源码的设计系统提取
│   └── references/           # 框架指南 + 输出模板
├── skills/google-stitch-frontend-brief-enhancer/
│   ├── SKILL.md              # 模糊需求转实施 Brief
│   └── references/           # UI 词汇 + Brief 模板
├── skills/google-stitch-shadcn-ui/
│   ├── SKILL.md              # shadcn/ui 实现工作流
│   ├── references/           # 设置、目录、定制、迁移指南
│   ├── examples/             # 完整表单组合示例
│   └── scripts/              # 确定性设置检查器
├── skills/superpowers-using-git-worktrees/
│   └── SKILL.md              # 隔离工作区设置流程
├── skills/superpowers-brainstorming/
│   ├── SKILL.md              # 先设计后实施工作流
│   └── scripts/              # 可选 visual companion runtime
├── skills/superpowers-systematic-debugging/
│   └── SKILL.md              # 根因优先的调试工作流
├── skills/superpowers-verification-before-completion/
│   └── SKILL.md              # 声称完成前的证据闸门
├── skills/superpowers-test-driven-development/
│   └── SKILL.md              # red-green-refactor 工作流
├── skills/superpowers-writing-skills/
│   └── SKILL.md              # 测试驱动的 skill 编写流程
├── skills/mattpocock-domain-modeling/
│   ├── SKILL.md              # 领域建模、GLOSSARY.md 与 ADR 流程
│   └── agents/openai.yaml
├── skills/mattpocock-codebase-design/
│   ├── SKILL.md              # 深模块词汇、深化与多方案对比
│   └── agents/openai.yaml
├── skills/mattpocock-grilling/
│   ├── SKILL.md              # 设计树分轮拷问
│   └── agents/openai.yaml
├── skills/mattpocock-prototype/
│   ├── SKILL.md              # 抛弃型逻辑/UI 原型验证
│   └── agents/openai.yaml
├── skills/mattpocock-research/
│   ├── SKILL.md              # 后台一手资料调研
│   └── agents/openai.yaml
├── skills/mattpocock-code-review/
│   ├── SKILL.md              # Standards + Spec 双轴并行评审
│   └── agents/openai.yaml
├── skills/mattpocock-wizard/
│   ├── SKILL.md              # 人工步骤交互式 bash 向导生成
│   ├── template.sh           # 可复用向导脚本库
│   └── agents/openai.yaml
├── skills/mattpocock-writing-for-agents/
│   ├── SKILL.md              # 面向 agent 文档的写作参考
│   └── agents/openai.yaml
├── skills/auditing-agent-skills/
│   ├── SKILL.md              # SKILL.md / AGENTS.md 双模审计与最小 Diff 重构改善
│   ├── references/           # 外科手术重构配方与 22 个上游 skill 实证审计
│   ├── scripts/              # 零依赖 audit_skills.py 静态编译器与 DAG/锚点检查
│   ├── tests/                # 扫描器、DAG/锚点/YAML/scaffolding 单元测试
│   └── agents/openai.yaml
├── skills/architecting-agent-context/
│   ├── SKILL.md              # KV Cache 上下文架构、思考块协议与压缩
│   ├── references/           # 各厂商思考回传规则与压缩实测基准
│   ├── scripts/              # 状态栏替换 vs 追加缓存成本计算器
│   ├── tests/                # 成本模型单元测试
│   └── agents/openai.yaml
├── skills/designing-agent-tools-mcp/
│   ├── SKILL.md              # ACI 工具设计、参数保真、MCP 与主动发现
│   ├── references/           # MCP 三原语、文件编辑与发现手册
│   └── agents/openai.yaml
├── skills/hardening-agent-harness/
│   ├── SKILL.md              # 五支柱 Harness 脆弱性加固与容错恢复
│   ├── references/           # 12 项生产脆弱点目录与主循环骨架
│   ├── scripts/              # Agent 仓库静态脆弱扫描器 (scan_agent_repo.py)
│   ├── tests/                # 脆弱扫描器单元测试
│   └── agents/openai.yaml
├── skills/orchestrating-multi-agent-workflows/
│   ├── SKILL.md              # 新信息判据、Loop/MEA、VFS 与 A2A 编排
│   ├── references/           # SQLite 原子 CAS 抢锁发件箱与拓扑模式
│   └── agents/openai.yaml
├── skills/architecting-agent-memory-rag/
│   ├── SKILL.md              # 双层用户记忆、上下文混合 RAG 与 PR 治理
│   ├── references/           # 记忆格式、ANNOY/HNSW 与 RAPTOR/GraphRAG 矩阵
│   └── agents/openai.yaml
├── skills/engineering-async-realtime-agents/
│   ├── SKILL.md              # 统一事件接入层、快慢语音、GUI 定位与 GenUI
│   ├── references/           # 统一信封、M/M/1 排队与坐标反算公式
│   └── agents/openai.yaml
├── skills/evaluating-evolving-agents/
│   ├── SKILL.md              # Pass^k、配对统计、前缀回归与持续进化路由
│   ├── references/           # 9 类归因、后训练矩阵与离线睡眠整理
│   ├── scripts/              # 配对 McNemar/Bootstrap 与 Pass^k 计算器
│   ├── tests/                # 统计脚本单元测试
│   └── agents/openai.yaml
├── upstream-sources.json     # 面向 update-sync 的机器可读来源清单
├── THIRD_PARTY_NOTICES.md    # 固定上游版本与第三方许可说明
├── .claude-plugin/
│   ├── plugin.json           # Claude 插件清单
│   └── marketplace.json      # 自带 marketplace 目录
├── .codex-plugin/
│   └── plugin.json           # Codex CLI 插件清单
├── .cursor-plugin/
│   └── plugin.json           # Cursor 插件清单
└── .devin-plugin/
    └── plugin.json           # Devin CLI / Devin Cloud 插件清单
```

以后新增 skills 时，把每个 skill 的稳定入口放在 `skills/<skill-name>/` 下。外层 repo/plugin 包名继续叫 `polish`，里面的 skills 可以独立增长。
