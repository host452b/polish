# How to use polish

[Skill directory](../README.md#skills) · [中文](usage.zh-CN.md)

Choose a task below for examples and technical details. The [interactive guide](skill-routing.html) covers all workflows and their trigger conditions.

[Debug and ship](#debug-and-ship) · [Build and design](#build-and-design) · [Write and resume](#write-and-resume) · [Agent engineering](#agent-engineering) · [Analysis and collaboration](#analysis-and-collaboration) · [Lessons and video](#lessons-and-video)

## Debug and ship

### `find-a-bug`

Use `find-a-bug` to investigate reported failures or explore unknown defects in a module. Adapted from the user-supplied **Uncertainty-First Planning Protocol**, it separates `VERIFIED`, `USER-STATED`, `INFERRED`, and `UNKNOWN`, checks competing explanations, and tests the top 1–3 unknowns that could change the next action.

It adapts to the project's actual files, contracts, tools, and runtime. Each investigation reports a gate (`GO`, `TEST FIRST`, `ASK USER`, `LIMITED EXPERIMENT`, or `STOP`), evidence boundaries, and a checkpoint. Once a root cause is confirmed in a Git repository, it runs a **30-second countdown prompt** (`scripts/prompt-regression-commit.sh`) that defaults to tracing the introducing **regression commit** on timeout or in non-interactive/autonomous runs. Repair proceeds when requested and supported by evidence; finding no confirmed bug is a valid result.

Example: `Use $find-a-bug to audit this module's boundary handling for hidden defects, verify the top unknowns before proposing a fix, and trace any confirmed bug's regression commit.` In Claude Code, invoke `/polish:find-a-bug`.

See [skills/find-a-bug/SKILL.md](../skills/find-a-bug/SKILL.md) for the workflow and report contract.

### `find-a-bug` repository sweep

Use it when there is no supplied error and you want project-wide exploration of unknown functional defects. It separates contract relationships, runtime scenarios, and verification methods, then builds a project map, contract inventory, and candidate pool across seven groups: documentation/usage, interfaces/calls, configuration/dispatch, data/artifacts, state/lifecycle, versions/delivery, and tests/real behavior.

Each candidate retains its contract basis, applicability, verification, alternatives, status, and impact. Confirmed behavior errors and root-cause confidence are recorded separately. Native tracing with bpftrace, Python monitoring, and GPU observation are optional evidence sources; probe validation and coverage limits determine what they can establish. The deliverable is a findings report, reproducible evidence, and checked/uncovered scope; zero confirmed defects is a valid result.

Example: `Use $find-a-bug in repository sweep mode to explore this C++/Python repository for unknown functional defects within a 30-minute budget. Report evidence and coverage limits.` In Claude Code, invoke `/polish:find-a-bug`.

See [skills/find-a-bug/references/repository-sweep.md](../skills/find-a-bug/references/repository-sweep.md), with on-demand references for [contract relationships](../skills/find-a-bug/references/contracts.md), [runtime evidence](../skills/find-a-bug/references/runtime-tracing.md), and the [report format](../skills/find-a-bug/references/report-format.md).

### `benchmark-checklist`

Use `$benchmark-checklist` to review a measured speedup or regression before reporting it. For example, ask whether a higher GPU submission rate supports a claim about completed requests per second. In Claude Code, invoke `/polish:benchmark-checklist`.

### `security-audit`

“Compare the quarterly access review with our policy. Which remediation claims have enough evidence?”

The [security review](../skills/security-audit/SKILL.md) covers designs, access controls, and existing audit records.
A closed ticket can document a decision. Evidence from the relevant period and environment must support the actual outcome.
For machine-readable results, see the [JSON example and format checker](../skills/security-audit/references/report.md).

Use `before-git-push` for release decisions and `hardening-agent-harness` for agent runtime failures.
This review neither probes systems nor certifies compliance.

### `polish-anything`

“Prepare this deck for tomorrow’s board meeting. Export the PDF, inspect each page, and fix any defects.”

The [skill](../skills/polish-anything/SKILL.md) keeps the best verified version. It tests each change under the same conditions.
If a change causes a regression, it restores the previous version without overwriting your work.

For a [reference](../skills/polish-anything/references/reference-analysis.md), specify which qualities to match.
For example, match the spacing in a screenshot while preserving your brand and interactions.
Without a reference, the agent uses professional standards and the intended task.

For a [complex report](../skills/polish-anything/references/information-design.md), the agent leads with the main relationship and its consequences.
It traces claims to evidence and checks the actual output on each iteration.

When possible, the primary agent starts one fresh subagent with the same model for a read-only review.
Otherwise, it uses a different method for a self-review and reports that limitation.
It verifies findings before it makes changes. It skips edits that offer no meaningful improvement.

The agent opens or runs the final deliverable. After a change, it repeats the affected tests.
If it cannot resolve a material defect or verify a requirement, it reports the blocker.

Use the [domain examples](../skills/polish-anything/references/checks.md) alongside the relevant specialist skill.
Skip this workflow for rough drafts, mechanical edits, and reviews that prohibit changes.
A request for a final version does not authorize publication.

### `evaluating-deliverables`

“Compare these two reports against the brief. Which checks could miss a wrong number? Leave the drafts intact.”

The [review](../skills/evaluating-deliverables/SKILL.md) defaults to read-only work.
A check for seven category totals can accept both drafts even when one counts shared entries twice.
Test the same criterion on a valid example and a faulty one.

For standalone files, the [pair helper](../skills/evaluating-deliverables/scripts/blind_pair.py) assigns random labels.
Give the reviewer only the brief, criteria, evidence and review copies.
A reviewer on the same filesystem may still read the key. File contents and metadata can also reveal identity.
Report an open comparison if you cannot isolate the key or hide the order.
Either draft can win. A tie, two failures and insufficient evidence are distinct outcomes.
For a limited correction, preserve the winner and edit a copy within the agreed scope.
Use new random labels and a fresh reviewer for another blind comparison. Keep the qualifying baseline on a tie.

Use `polish-anything` to produce a finished revision. Use `before-git-push` for a release decision.

### `before-git-push`

Run it right before `git push`, opening a PR, or shipping. Acting as a senior release engineer / SRE, it judges **only from the real diff** and walks a fixed checklist: the most fragile line, unverified assumptions and blind spots, old-user data-compatibility risk (cache, DB schema/migration, persisted format, API contract), the failure path most likely to break prod, and whether rollback + feature toggle are ready.

- **Review, not execution.** It outputs a verdict plus reasoning; a human decides whether to push. It never runs `git push` for you.
- **Diff-grounded.** No real diff, no review — it asks for the diff instead of guessing.
- **Ends in PUSH / HOLD.** After a reverse-verification pass (3 pieces of counter-evidence, each scored), it prints `▶︎▶︎PUSH▶︎▶︎` or `▶︎▶︎HOLD▶︎▶︎`; on HOLD it names the first thing to fix. When unsure, it prefers HOLD.

See [skills/before-git-push/SKILL.md](../skills/before-git-push/SKILL.md).

### `git-commit-message`

Draft or review a commit message, final squash title, or MR/PR title. The skill selects the target platform from the request and repository evidence, reads the matching GitLab or GitHub profile, and applies repository contribution/CI rules first.

- **GitLab:** standard or team-approved Issue-prefixed headers; validation, risk, and traceability footers; controlled automation exceptions.
- **GitHub:** standard Conventional Commits headers, a 50-character target and 72-character maximum, with explanatory bodies and issue/migration footers.
- **Evidence-based:** uses the selected diff and known validation; reports missing facts without inventing issues or test results. Drafting does not stage, commit, push, or change Git configuration.

Invoke with `/polish:git-commit-message` in Claude Code or `$git-commit-message` where skill-name invocation is supported. Example: “Draft a GitLab commit message for the staged changes, related to PROJ-1234.”

See [skills/git-commit-message/SKILL.md](../skills/git-commit-message/SKILL.md) for the workflow and platform references.

## Build and design

### `game-playtest`

Try `$game-playtest Compare the two builds at the same checkpoint. Verify the energy change after a break.`

Use `verify` for the running target and `capture` for an F2 ticket.
Use `evaluate` for one observation and `compare` for two sessions.
The [Godot 4 adapter](../skills/game-playtest/references/godot.md) requires a test build with the autoload.
It records local feedback only when the runner enables it.
The [review rubric](../skills/game-playtest/references/evaluation.md) also works with existing recordings.
Keep player enjoyment unverified without player evidence.

### Google Stitch frontend taste workflow

`google-stitch-frontend-taste-design` is adapted from
[`google-labs-code/stitch-skills`](https://github.com/google-labs-code/stitch-skills)
with no runtime Stitch service, MCP, project, screen, or upload dependency. It
establishes or reviews frontend visual direction, pairs qualitative heuristics
with quantitative checks (`references/quantitative-checks.md`), and can produce
a portable `DESIGN.md` while keeping confirmed facts, reversible assumptions,
and unresolved decisions separate. See [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)
for the pinned source revision and Apache-2.0 attribution.

### Prefixed Superpowers workflow

Describe the outcome in your own words. For example, ask for a separate checkout to preserve unfinished work.
Ask to compare feature designs or reproduce a bug with a failing test before the fix.
Codex can select the relevant skill from these requests.
See [the migration table](../README.md#migration) for verification and skill testing.

These skills are adapted from [`obra/superpowers`](https://github.com/obra/superpowers). See [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) for the pinned upstream revision and MIT license.

### Matt Pocock module design

This skill adapts [`mattpocock/skills`](https://github.com/mattpocock/skills).

`mattpocock-codebase-design` fixes shared deep-module vocabulary (`module`, `interface`, `depth`, `seam`, `adapter`), pre-code `/architect` and boundary discipline, plus `DEEPENING.md` and `DESIGN-IT-TWICE.md`.

In addition, selective high-signal supplements were cherry-picked into existing skills without duplicating triggers:

- `find-a-bug`: [references/feedback-loops.md](../skills/find-a-bug/references/feedback-loops.md) and [scripts/hitl-loop.template.sh](../skills/find-a-bug/scripts/hitl-loop.template.sh) (from `mattpocock/skills` `diagnosing-bugs`).
- `superpowers-test-driven-development`: [seam-and-slicing-guide.md](../skills/superpowers-test-driven-development/seam-and-slicing-guide.md) (from `mattpocock/skills` `tdd`).
- `google-stitch-frontend-taste-design`: [references/quantitative-checks.md](../skills/google-stitch-frontend-taste-design/references/quantitative-checks.md) (from `nextlevelbuilder/ui-ux-pro-max-skill`).

See [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) for pinned upstream revisions and MIT licenses, and [upstream-sources.json](../upstream-sources.json) for the machine-readable provenance manifest used for future `update-and-sync` runs.

## Write and resume

### `prompt-polish`

Ask to improve a question or task for another model. By default, you get one code block with `English Prompt` and `中文提示词`. Each prompt stands alone. The skill leaves the task for the target model.

The rewrite keeps your intent, tone, and limits. A clear request can stay short. When necessary, the prompt tells the model which sources to check, how to verify the result, or which assumptions matter. It reserves questions for missing details that prevent progress.

See the [rewrite examples](../references/strategies.md) for tasks with multiple constraints or dependent steps.

### `consistent-term-translation-polish-guard`

Use it for English–Chinese translation, bilingual summaries, and translation polishing involving professional terms, proper names, jargon, or acronyms. It locks one primary translation per concept and sense, keeps related concepts distinct, binds known acronym expansions, and asks about unresolved core terminology. EN→ZH first mentions may include the source term and aliases; later prose stays consistent. ZH→EN uses natural English with the selected terms.

By default, it appends a five-column terminology table. Explicit output formats and requests for translation only take precedence. Visible series glossaries carry forward; fresh sessions need an available glossary rather than a promise of permanent memory. Source formatting and code are preserved.

Example: `Use $consistent-term-translation-polish-guard to translate this technical report into Chinese, reuse the attached glossary, and keep terminology consistent.` In Claude Code, invoke `/polish:consistent-term-translation-polish-guard`.

See [the skill](../skills/consistent-term-translation-polish-guard/SKILL.md).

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

See [the skill](../skills/i-have-adhd-actionable-output/SKILL.md) and
[upstream attribution](../THIRD_PARTY_NOTICES.md#i-have-adhd-actionable-output).

### `takeover-agent-sessions`

Use it from any coding agent when checking which local sessions are still running, waiting on your reply, forgotten after a reboot/closed window, or colliding on the same repository, or when picking up unfinished work recorded by another coding agent (`claude`, `codex`, `cursor`, `windsurf`, `copilot`, `kiro`, `opencode`, `zed`, or `devin`) across macOS, Windows, Linux, and WSL.

Backed by a zero-dependency, strictly read-only Python extractor (`skills/takeover-agent-sessions/scripts/takeover_session.py` — including `file:...?mode=ro` SQLite snapshots, `zstd` rollout/thread decompression, NIST AES-256-GCM + `CortexTrajectory` protobuf decoding for Windsurf `.pb`, VS Code delta-log reduction, and automatic secret redaction), it provides a zero-dual-write `radar` triage command (deriving `running`, `interrupted`, `waiting_for_user`, and `repo_contention` across linked Git worktrees, touched repositories, PID locks, and built-in `todo_write` / `TodoWrite` / `update_plan` checklists) alongside a bounded 5-part Takeover Brief reconciled against live `git status` / `git diff` and in-repo Git checkpoints.

Example: `Use $takeover-agent-sessions to run a cross-agent session radar for unfinished or waiting sessions, inspect my latest session for this repo, and finish the remaining tests.` In Claude Code and Devin CLI, invoke `/polish:takeover-agent-sessions`.

See [the skill](../skills/takeover-agent-sessions/SKILL.md) and [storage paths & parsing pitfalls](../skills/takeover-agent-sessions/references/storage-and-pitfalls.md).

## Agent engineering

### `distilling-prompt-techniques`

“Read these skills and their reviewer templates. Rank the most useful instructions and show where each one fails.”

The [skill](../skills/distilling-prompt-techniques/SKILL.md) separates source excerpts from rewrites and interpretation.
Ask what decision would change without the instruction. Try it in another domain.
Group equivalent techniques and explain when conflicting advice applies.

The [local scanner](../skills/distilling-prompt-techniques/scripts/scan.py) lists text files, finds phrases and checks excerpts against line numbers.
It does not run sample code. Distinguish search hits, files read and skills with evidence.
Matching text proves location. A claim about better behavior needs a controlled comparison.

For exhaustive reviews, list each requested skill and template separately. Explain omissions.
Use `--all-skills` for all discovered skills, including nested skills. Use `--targets` for a specific list.
For example, `["x/SKILL.md", "x/agents/grader.md"]` requires evidence from both files.

Use `auditing-agent-skills` for structural checks or trigger conflicts. Use `prompt-polish` to rewrite one request.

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

## Analysis and collaboration

### `unknown-unknowns`

“We plan to run this scheduled job on three machines instead of one. What could we miss?”

The four quadrants distinguish what you know from whether you recognize the limits of that knowledge.

Use it when entering an unfamiliar technical domain, codebase, or framework ("what idioms or unspoken engineering conventions am I missing?") as well as for architectural, technology-selection, and post-launch verification blind spots. It separates awareness, evidence, confidence, and decision impact; a known unknown is not automatically a critical assumption. It uses visible context, checks whether the concern was already addressed, and defaults to one useful finding with a minimal test, pass/fail criteria, and the resulting decision branches. Pure product/market/business-loop critique routes to `yc-rejection-simulator`.

Architecture, domain-inherent late-stage bottlenecks, technology selection, post-implementation recovery, and comparable-team practices are conditional lenses, not a mandatory production checklist. When a request omits high-importance constraints inherent to the target domain or system topology (for example inter-node latency, connection stability, and partial-failure reliability in a distributed system), it surfaces the highest-leverage `[领域隐含]` bottlenecks in `Unknown Unknowns` alongside residual-unknown safeguards without asserting user ignorance. An ASCII quadrant table is shown by default, with up to three numbered entries per quadrant ranked by importance and no invented filler. Research background remains available on demand.

Example: `Use $unknown-unknowns to identify one overlooked consequence of our architecture change, explain the evidence, and give the smallest test that would change our decision.` In Claude Code, invoke `/polish:unknown-unknowns`.

See [the skill](../skills/unknown-unknowns/SKILL.md), [knowledge model](../skills/unknown-unknowns/references/knowledge-model.md), [decision lenses](../skills/unknown-unknowns/references/decision-lenses.md), and [prompt-strategy choices and sources](../skills/unknown-unknowns/references/prompt-strategies.md).

### `analyzing-risk-decisions`

Use it when comparing options under uncertain losses or payoffs (insurance/warranties, cloud SLA/DR, QA/CI gating, AI model/tool tiers, capex lease-vs-buy, staged R&D pilots), inverting switching thresholds, or calibrating risk tolerance. Every input is tagged as `fact`, `estimate`, `assumption`, or `preference` so stress assumptions are never disguised as empirical odds, and portfolio increments respect deductibles, coinsurance, caps, prior compensation, and forward-looking NPV (charging today's exit value while excluding sunk costs).

Backed by a stdlib-only deterministic engine (`skills/analyzing-risk-decisions/scripts/decision_engine.py`), it provides `compare` (EV, incremental RTP, `VaR`/`ES`, buffer-breach probability, CARA certainty-equivalent loss $CE_R$, strict dominance), `invert` (`break_even_probability` $p^*$, closed-form `reservation_price` $P^*(R)$, `indifference_r` $R^*$ regimes, `budget_tail_frontier`), `calibrate` (consistent $[R_{\min}, R_{\max}]$ bounds and conflict detection), and `cashflow`.

Example: `Use $analyzing-risk-decisions to compare single-AZ, multi-AZ, and multi-region failover under correlated outage states, invert the minimum budget for a 0.5% breach limit, and report switching boundaries.` In Claude Code, invoke `/polish:analyzing-risk-decisions`.

See [the skill](../skills/analyzing-risk-decisions/SKILL.md) and [JSON schemas & domain patterns](../skills/analyzing-risk-decisions/references/schemas-and-patterns.md).

### `yc-rejection-simulator`

Paste a startup idea, pitch, business plan, or YC application, or attach the document. The first sentence names the main flaw, evidence gap, or remaining risk. The independent simulation gives up to three objections and one test that could change the verdict. It does not predict admission.

Chinese replies use short Chinese sentences for judgments and questions. They keep English names, technical terms, and precise metric labels.

The reviewer focuses on one question that could change the decision. For an idea, it asks about a real incident. For a prototype, it compares the same task with the current workaround. For a live product, it examines what users actually do.

- For a short review, try `Use $yc-rejection-simulator to critique this pitch.`
- Ask to `show the evidence` for the strongest case, each objection, and what could change the verdict.
- Add `include scores` for separate Problem and Solution scores on a 0–100 scale.
- Ask for `draw the unicorn vision` to replace the review with three acts about initial adoption, expansion, and scale.

In Claude Code, use `/polish:yc-rejection-simulator`. The skill also critiques product loops, market assumptions, and non-code decisions. Use `unknown-unknowns` for engineering or architecture questions.

See [the skill](../skills/yc-rejection-simulator/SKILL.md).

### `parallel-swarm`

“Use $parallel-swarm to check the API, tests, and documentation in parallel.”

The [coordinator](../skills/parallel-swarm/SKILL.md#choose-models-before-dispatch) shows each worker's task, proposed model, and reasoning effort.
It asks about missing model choices in one question and waits before starting any worker.
You can reply “Use the parent settings for everyone” or “Use model A for the API and model B for tests and documentation.”
If the host cannot apply your choice, the coordinator asks for an alternative.

“Start ten workers. Split them equally between models A and B. Use only these two models.”

Each model gets five workers across all batches. If A becomes unavailable, B cannot take its slots.
If the host cannot enforce the model choices, the coordinator starts no workers.
For nine workers, the coordinator asks which model gets the extra worker.

The [context mode](../skills/parallel-swarm/SKILL.md#choose-the-worker-context) is independent of the model choice.
By default, all ten workers start with fresh contexts, even when they use the parent model.
They receive the same goal, constraints, verified facts, and sources. Each worker also receives its own task brief.

For unrelated tasks, ask for “handoff only.” To share the parent conversation, explicitly request “full history.”
If full history conflicts with the chosen model or effort, the coordinator asks for a compatible choice before dispatch.

### `model-council`

Use it when asking for a synthesized multi-model discussion, querying how multiple models weigh in on a disputed technical or strategic question, or investigating an obscure/long-tail domain where no single model holds the full pretraining distribution and cross-model knowledge relay is needed. Designing multi-agent application architectures routes to `orchestrating-multi-agent-workflows`; quantitative payoff/CARA math routes to `analyzing-risk-decisions`.

It fuses three complementary paradigms—**Model Council** (blind Round-1 cross-family runs mapped into Convergence, Fault Lines, and Unique `1/N` surfaces), **Multiagent** (bounded Round-1.5 cross-examination across partial domain seams), and **Devin Fusion** (`1x` opinion-free Fact Pack reconnaissance, KV-cache separation, and spec-grade `Lead -> Sidekick` execution briefs with ordered fallback ladders). Backed by a zero-dependency stdlib helper (`skills/model-council/scripts/council_runner.py`), it provides secret-safe CLI/provider `probe`, allowlisted `shell=False` parallel `dispatch` (with `--dry-run` neutrality linting), and an anti-majority-vote epistemic `ledger` that flags same-family echoes (`HOMOGENEOUS_ECHO_WARNING`), shields specific `1/N` anchors (`PROTECT_1_OF_N`), and blocks fake consensus under single-model fallbacks.

Example: `Use $model-council to compare cross-family models on this obscure Amlogic CEC suspend race, verify 1/N register recalls against the driver tree, and output a Fusion execution brief.` In Claude Code and Devin CLI, invoke `/polish:model-council`.

See [the skill](../skills/model-council/SKILL.md), [bilingual architecture & flowcharts](../skills/model-council/README.md), and [three-paradigm synthesis, prompt contracts & schemas](../skills/model-council/references/paradigm-synthesis-and-schemas.md).

### `synthesizing-time-series-chronicles`

Use it when turning timestamped records of any domain (incident postmortems, git/release histories, RFC/ADR streams, telemetry archives, market/regulatory filings, or research corpora) into longitudinal trend analyses, conservation Sankey and velocity visualizations, or living multi-chapter chronicles and textbook-style PDFs. Point-in-time speedup or latency claims route to `benchmark-checklist`.

Backed by a zero-dependency Python stdlib engine (`skills/synthesizing-time-series-chronicles/scripts/chronicle_engine.py`), it separates event-slice intensity from unique-entity landmarks, flags incomplete boundary periods (`*`), computes Sinkhorn mass-conserving inter-period flow matrices over multi-label co-occurrence, classifies micro sub-signal lifecycles (`igniting`, `peaking`, `high_plateau`, `maturing_infra`, `declining`), renders a collision-free 5-chart vector SVG suite, and updates rollover-safe `AUTO-SYNC` Markdown slots alongside a currency-safe Typst compiler helper.

Example: `Use $synthesizing-time-series-chronicles to analyze three years of incident postmortems, render quarterly Sinkhorn Sankey and sub-signal velocity SVGs, and compile a living reliability chronicle PDF.` In Claude Code and Devin CLI, invoke `/polish:synthesizing-time-series-chronicles`.

See [the skill](../skills/synthesizing-time-series-chronicles/SKILL.md) and [visual grammar, schemas & Typst patterns](../skills/synthesizing-time-series-chronicles/references/visual-grammar-and-typst.md).

### `file-singlify`

Point it at a disk, directory, or mount path. It detects duplicate files and whole duplicate directory copies left by repeated copying, backups, sync, and migration, then proposes a "singlify" plan: keep one canonical copy and map every duplicate to it.

- **Read-only, dry-run by default.** It never deletes, moves, overwrites, hardlinks, or symlinks. Any destructive action is a separate, human-confirmed step.
- **Directory-first.** A whole folder copied many times is the biggest space waste, so directory-level redundancy is detected and reported before per-file hashing.
- **Hash-confirmed.** Name/size/mtime only shortlist candidates; final "identical" verdicts come from content hashes (`md5`, `sha256`, or `both`).

The scan logic lives in `skills/file-singlify/scripts/scan_file_singlify.py` (markdown/json/csv output). See [skills/file-singlify/references/matching-rules.md](../skills/file-singlify/references/matching-rules.md) and [skills/file-singlify/references/safety-rules.md](../skills/file-singlify/references/safety-rules.md).

## Lessons and video

### Narrated English video production

The `heygen-` and `elevenlabs-` prefixes identify the upstream sources.
The core four external skills are selective adaptations from two repositories.
`english-course-director` supplies the local teaching rules.

| Task | Skill |
| --- | --- |
| HTML composition and scene contract | `heygen-hyperframes` |
| Preview, checks, local rendering, and recovery | `heygen-hyperframes-cli` |
| Existing assets, mixing, and ducking | `heygen-media-use` |
| Narration and actual audio alignment | `elevenlabs-text-to-speech` |
| Teaching decisions and acceptance gates | `english-course-director` |

Invoke `$english-course-director` to produce a lesson from textbook images.
Use `/polish:english-course-director` in Claude Code.
Install the five core skills together when using individual skill installation:

```bash
npx skills add host452b/polish --skill heygen-hyperframes --skill heygen-hyperframes-cli --skill heygen-media-use --skill elevenlabs-text-to-speech --skill english-course-director
```

The CLI skill pins HyperFrames independently from the polish plugin version.
Local rendering needs Node.js 22.19+, FFmpeg, and FFprobe.
Speech generation needs an authorized ElevenLabs key, voice, and budget.
The timestamp workflow requires the with-timestamps endpoint. Audio-only examples do not provide alignment.

Optional registry and reference-reconstruction skills are not bundled.
The default workflow does not require Emil skills or Scribe transcription.
This collection includes no golden sample and makes no model-specific audio or video capability guarantee.
A missing final audio or video inspection remains unverified.

See [third-party notices](../THIRD_PARTY_NOTICES.md) and [upstream mappings](../upstream-sources.json).
