# update-and-sync

Use this workflow to review upstream changes to a `polish` adaptation. A request may name one or more local skills. With no names, review every entry below, fetching each repository once. Report an unlisted name as out of scope. The [third-party notices](../THIRD_PARTY_NOTICES.md) identify the original adaptation commits and licenses.

## Source directories

Paths are relative to the indicated GitHub repository at its original adaptation commit.

| Local skill | Original repository | Skill directory |
| --- | --- | --- |
| `beltsh-ai-video-generation` | `beltsh/superpowers` | `tools/video/ai-video-generation` |
| `heygen-hyperframes` | `heygen-com/hyperframes` | `skills/hyperframes` |
| `heygen-hyperframes-cli` | `heygen-com/hyperframes` | `skills/hyperframes-cli` |
| `heygen-media-use` | `heygen-com/hyperframes` | `skills/media-use` |
| `elevenlabs-text-to-speech` | `elevenlabs/skills` | `text-to-speech` |
| `prompt-polish` | `cursor/plugins` | `pstack/skills/sharpen` |
| `superpowers-brainstorming` | `obra/superpowers` | `skills/brainstorming` |
| `superpowers-systematic-debugging` | `obra/superpowers` | `skills/systematic-debugging` |
| `superpowers-test-driven-development` | `obra/superpowers` | `skills/test-driven-development` |
| `superpowers-using-git-worktrees` | `obra/superpowers` | `skills/using-git-worktrees` |
| `before-git-push` (`references/verification.md`) | `obra/superpowers` | `skills/verification-before-completion` |
| `auditing-agent-skills` (`references/pressure-testing`) | `obra/superpowers` | `skills/writing-skills` |
| `google-stitch-frontend-taste-design` | `google-labs-code/stitch-skills` | `plugins/stitch-utilities/skills/taste-design` |
| `i-have-adhd-actionable-output` | `ayghri/i-have-adhd` | `skills/i-have-adhd` |
| `benchmark-checklist` | `cursor/plugins` | `pstack/skills/benchmark-checklist` |
| `before-git-push` | `cursor/plugins` | `pstack/skills/blast-radius` |
| `find-a-bug` (`references/contracts.md`) | `cursor/plugins` | `pstack/skills/create-verification-skill` |
| `deslop-code` | `cursor/plugins` | `cursor-team-kit/skills/deslop`, `pstack/skills/no-comments`, `pstack/agents/comment-sicko.md` |
| `unslop-writing` | `cursor/plugins` | `pstack/skills/unslop` |
| `i-have-adhd-actionable-output` (`references/current-session.md`) | `cursor/plugins` | `pstack/skills/ketchup` |
| `metric-hillclimb` | `cursor/plugins` | `pstack/skills/poteto-mode/playbooks/hillclimb.md` |
| `parallel-swarm` | `cursor/plugins` | `pstack/skills/swarm` |
| `codebase-onboarding` | `cursor/plugins` | `pstack/skills/how`, `pstack/skills/why` |
| `model-council` (supplement) | `cursor/plugins` | `pstack/skills/arena` |
| `designing-agent-tools-mcp` (supplement) | `cursor/plugins` | `cli-for-agent/skills/cli-for-agents`, `pstack/skills/create-verification-skill` |
| `mattpocock-codebase-design` (supplement) | `cursor/plugins` | `pstack/skills/architect`, `pstack/skills/principle-*` |
| `superpowers-brainstorming` (supplement) | `cursor/plugins` | `pstack/skills/principle-subtract-before-you-add`, `pstack/skills/principle-foundational-thinking` |
| `superpowers-systematic-debugging` (supplement) | `cursor/plugins` | `pstack/skills/principle-fix-root-causes` |
| `before-git-push` (`references/verification.md`) (supplement) | `cursor/plugins` | `pstack/skills/principle-prove-it-works` |
| `i-have-adhd-actionable-output` (supplement) | `cursor/plugins` | `pstack/skills/bro` |
| `mattpocock-codebase-design` | `mattpocock/skills` | `skills/engineering/codebase-design` |
| `mattpocock-writing-for-agents` | `mattpocock/skills` | `skills/productivity/writing-for-agents` |
| `find-a-bug` (supplement) | `mattpocock/skills` | `skills/engineering/diagnosing-bugs` |
| `superpowers-test-driven-development` (supplement) | `mattpocock/skills` | `skills/engineering/tdd` |
| `google-stitch-frontend-taste-design` (supplement) | `nextlevelbuilder/ui-ux-pro-max-skill` | `src/ui-ux-pro-max/templates/base/quick-reference.md` |
| `takeover-agent-sessions` (supplement) | `jlreyes/agent-history-skills` | `skills` |
| `takeover-agent-sessions` (supplement) | `vshulcz/deja-vu` | `docs/registry` |
| `auditing-agent-skills` (supplement) | `nexu-io/opengame` | `scripts/check.ts` / `skills` |
| `auditing-agent-skills`, `architecting-agent-context`, `designing-agent-tools-mcp`, `hardening-agent-harness`, `orchestrating-multi-agent-workflows`, `architecting-agent-memory-rag`, `engineering-async-realtime-agents`, `evaluating-evolving-agents` | `bojieli/ai-agent-book` | `book` / `skills` |

For the three pstack integrations (`prompt-polish`, `before-git-push`, and `find-a-bug`), compare upstream changes only against the technical-investigation evidence note, the consumer check in pre-push step 6, and the documentation/API replay table respectively. For the isolated cherry-picked supplements, compare upstream changes only against `skills/find-a-bug/references/feedback-loops.md` + `scripts/hitl-loop.template.sh`, `skills/superpowers-test-driven-development/seam-and-slicing-guide.md`, `skills/google-stitch-frontend-taste-design/references/quantitative-checks.md`, `skills/takeover-agent-sessions/references/storage-and-pitfalls.md` + `scripts/takeover_session.py`, and `skills/auditing-agent-skills/references/refactor-patterns.md` + `scripts/audit_skills.py` respectively. Machine-readable provenance for all mapped entries is also maintained in [`upstream-sources.json`](../upstream-sources.json).

## Read the original and its history

1. Run `python3 scripts/check_upstream_drift.py` (optionally `--skill <name>`) first to compare each pinned SHA in `upstream-sources.json` against its current upstream `HEAD`; entries reported as `UP_TO_DATE` have zero upstream commits since their recorded pin and can be skipped without cloning. For `DRIFTED` repositories, fetch the named original repository into a separate checkout or temporary clone. Verify its remote URL and resolve its current default branch to a commit (`tip`). For each skill, use its last recorded full-sync commit as `base`, falling back to its original commit in the notices. Read the original skill and its referenced resources at both revisions, then read the local adaptation. Identify intentional local differences before evaluating updates.
2. Verify both Git objects and their ancestry. Inspect the full range since the base, including the files on which the skill depends. In the upstream checkout, start with:

   ```sh
   git merge-base --is-ancestor "$base" "$tip"
   git diff --name-status -M "$base" "$tip"
   git log --full-history --reverse --format='%h %ad %s' --date=short "$base..$tip" -- "$source_dir"
   git diff "$base" "$tip" -- "$source_dir"
   ```

   Use the unfiltered rename listing and file history to follow moves, including intermediate paths. Repeat the path-scoped history for moved paths and relevant shared files. Read candidate commit patches with `git show` for prerequisites, reversions and changes outside the skill. A commit title or repository release note alone is insufficient. If a fetch, base, ancestry or path cannot be verified, explain the gap for that skill and continue with independently verifiable entries.

## Decide per skill

Summarize the base and tip, relevant upstream commit links, what changed for users of the original skill, and which changes already exist locally. State one recommendation with reasons:

| Decision | When it fits |
| --- | --- |
| Full sync | All applicable upstream changes fit the local adaptation. Identify how to retain local behavior during the port. |
| Selective port | Only specific commits or hunks fit. Name each selected change, prerequisites, and the changes to leave upstream. |
| Skip | The history shows no relevant change, equivalent local behavior, a reverted change, or an incompatibility. Give the specific reason. |

Check Superpowers' prefixed names, explicit routing boundaries, standalone handoffs, and the 30-second regression-commit follow-up on `superpowers-systematic-debugging`; Matt Pocock skills' prefixed names and explicit routing boundaries; Stitch's independence from hosted services; and the ADHD skill's task-scoped presentation rules. Use the actual local diff to support the recommendation.

## Apply and record

A review request ends with the recommendations. When the user requests application, apply the selected changes in the local `polish` source checkout. Port mixed commits or renamed paths at file/hunk level. Use a literal Git cherry-pick only when the entire commit belongs in this repository, paths match and creating a commit is in scope. Preserve local edits and attribution.

Exercise the changed behavior and run the repository checks in [AGENTS.md](../AGENTS.md), including the applicable port validator in `scripts/`. After verifying an applied update, append an entry below with the local skill, full upstream SHA(s), selected files or behavior, and verification. For a full sync record the new base for that skill only. For a selective port keep its prior full-sync base and use the recorded patches to recognize already-applied changes on the next review. Preserve the original source pins in the notices.

## Applied updates

The initial baselines are the commits in the third-party notices.

- **2026-12-10 (`cursor/plugins` @ `86f7cdeff476dad1196e2edc7137488e68b97788`):** Added six portable skills (`deslop-code`, `unslop-writing`, `session-ketchup`, `metric-hillclimb`, `parallel-swarm`, `codebase-onboarding`) and eight selective supplements across `model-council` (Track D `arena`), `before-git-push` (full `blast-radius` proof ladder & grep blind spots), `designing-agent-tools-mcp` (`cli-for-agents` + verification control-CLI guide), `mattpocock-codebase-design` (`/architect` + design principles), `superpowers-brainstorming` (`subtract-before-you-add` + `foundational-thinking`), `superpowers-systematic-debugging` (`fix-root-causes` + `defense-in-depth` scope note), `superpowers-verification-before-completion` (`prove-it-works`), and `i-have-adhd-actionable-output` (`/bro`). Verified with JSON tool checks, `quick_validate.py` (48/48), `validate_superpowers_port.py`, `validate_google_stitch_port.py`, `audit_skills.py`, `model-council` unit tests (8/8), and `git diff --check` (`validate_plugin.py` not present on this machine).

- **2026-12-15:** Added `heygen-hyperframes`, `heygen-hyperframes-cli`, `heygen-media-use`, and `elevenlabs-text-to-speech`. See `upstream-sources.json` for source SHAs. These selective adaptations retain the composition, CLI-checking, mixing, and synthesis references listed in each PROVENANCE.md. Preserve local prefixes, sibling links, the independent CLI pin, narration ownership, and timestamp-first timing during updates. Do not restore upstream telemetry, automatic installation, or paid generation routing. `english-course-director` is a local skill and has no upstream mapping.

  Verification: 44 skills passed `quick_validate.py`. Five JSON manifests parsed. Naming and 42 local links passed checks. New local rules passed STE lint. HyperFrames 0.10.45 completed init, doctor, browser check, and a two-second render under temporary Node 22.19. FFprobe confirmed H.264/AAC at 640×360 and 30 fps. FFmpeg decoded the MP4 without errors. The documented `validate_plugin.py` is absent on this machine. Manifest paths and versions passed direct checks instead. ElevenLabs synthesis was not called.

- **2026-12-15 (`beltsh/superpowers` @ `ca81c95c6d8ec8cf99ba5114a38b89090bcf75f9`):** Added `beltsh-ai-video-generation` with model examples and source attribution. Preserve optional cloud generation, live schema checks, existing narration, and local rendering boundaries during updates. Review fixes also remove automatic onboarding from the ElevenLabs installation reference.

  Verification: 45 skills passed `quick_validate.py`. Five JSON manifests and 50 local links passed checks. New local rules passed STE lint. belt 1.30.15 help confirmed app discovery, schema inspection, generation, task status, and download commands. No authentication or paid generation was attempted. Review also removed three unbundled reference pointers and corrected the doctor Node.js requirement. The documented plugin validator remains unavailable.
