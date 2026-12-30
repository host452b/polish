# Third-Party Notices

## polish-anything

The following sources informed the review methods in `polish-anything`.
This repository uses its own instructions and examples.

- Anthropic — [testing the checks](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator/agents/grader.md#L75), [comparing similar briefs](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design/SKILL.md#L53), [refining existing elements](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/canvas-design/SKILL.md#L124), [blind review](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator/agents/comparator.md#L3).
- Superpowers — [handoffs](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/builder-check-prompt.md#L16), [review exclusions](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/requesting-code-review/code-reviewer.md#L45), [regression checks](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md#L84).
- Impeccable — [working memory](https://github.com/pbakaus/impeccable/blob/f957fcad206b6534c9bf89064d015ae941c4b6cf/.pi/skills/critique/reference/cognitive-load.md#L49), [repeated use](https://github.com/pbakaus/impeccable/blob/f957fcad206b6534c9bf89064d015ae941c4b6cf/.pi/skills/delight/SKILL.md#L296).
- Next.js — [failure controls](https://github.com/vercel/next.js/blob/0197fe2c843eaedd7e39cfef8f8fb9e86351842c/skills/next-cache-components-optimizer/reference/red-test-robustness.md#L10).
- Turso — [missing events](https://github.com/tursodatabase/agent-skills/blob/34ced52fd1bd32e802622126e299cfa886d68441/skills/turso-db/references/cdc.md#L69).
- Taste Skill — [studying references](https://github.com/leonxlnx/taste-skill/blob/033b4aa63209158a6a8dd90c8a20bc2e782efbca/skills/taste-skill/SKILL.md#L25).

## i-have-adhd actionable output

`i-have-adhd-actionable-output` is selectively adapted from
[`ayghri/i-have-adhd`](https://github.com/ayghri/i-have-adhd) at commit
`839872f9d1cd634fed642b4589ce7226199cc15f`, specifically
[`skills/i-have-adhd/SKILL.md`](https://github.com/ayghri/i-have-adhd/blob/839872f9d1cd634fed642b4589ce7226199cc15f/skills/i-have-adhd/SKILL.md).

The adaptation retains answer/action-first presentation, bounded steps,
visible progress, completeness safeguards, task/harness precedence, and
evidence-calibrated language. It combines these into one task-scoped skill.
It removes the presumed diagnosis, hard list-size target, mandatory time
estimates, and default session persistence. Runtime hooks, installers, platform
extensions, and the upstream Git history are not imported. This is a selective
content adaptation, not a verbatim Git cherry-pick or an upstream endorsement.

MIT License

Copyright (c) 2026 Ayoub Ghriss

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Superpowers skills

The `superpowers-*` skills in this repository are adapted from [obra/superpowers](https://github.com/obra/superpowers) at commit `d884ae04edebef577e82ff7c4e143debd0bbec99`.
The same attribution covers `auditing-agent-skills/references/pressure-testing` and `before-git-push/references/verification.md`.

MIT License

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Google Stitch frontend skills

The following skill is adapted from
[`google-labs-code/stitch-skills`](https://github.com/google-labs-code/stitch-skills)
at commit `3f64079d75d025bc5890c73669f27c26a2d80b31`:

- `google-stitch-frontend-taste-design`

The adaptation removes runtime dependencies on Google Stitch services and
renames, restructures, and revises the source material for portable agent use.

Copyright 2026 Google LLC

Licensed under the Apache License, Version 2.0 (the "License"); you may not use
these adapted materials except in compliance with the License. You may obtain a
copy of the License at:

<https://www.apache.org/licenses/LICENSE-2.0>

Unless required by applicable law or agreed to in writing, software distributed
under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
CONDITIONS OF ANY KIND, either express or implied. See the License for the
specific language governing permissions and limitations under the License.

## pstack

Initially selectively adapted from Lauren Tan's [pstack](https://github.com/cursor/plugins/blob/41e400932eca14f289e7db717a70455256b6d388/pstack/README.md) at `41e400932eca14f289e7db717a70455256b6d388`, and expanded at [`86f7cdeff476dad1196e2edc7137488e68b97788`](https://github.com/cursor/plugins/tree/86f7cdeff476dad1196e2edc7137488e68b97788/pstack):

- [benchmark-checklist](https://github.com/cursor/plugins/blob/41e400932eca14f289e7db717a70455256b6d388/pstack/skills/benchmark-checklist/SKILL.md) supplies the measurement checks for the standalone local skill.
- [blast-radius](https://github.com/cursor/plugins/blob/86f7cdeff476dad1196e2edc7137488e68b97788/pstack/skills/blast-radius/SKILL.md) supplies the decisive safety-fact proof ladder (`L1–L5`), grep blind-spot checklist, `Cleared` separation, and compatibility consumer check in `before-git-push` (`SKILL.md` and `references/blast-radius-proof.md`).
- [sharpen](https://github.com/cursor/plugins/blob/41e400932eca14f289e7db717a70455256b6d388/pstack/skills/sharpen/SKILL.md) supplies the primary-source and independent-observation prompts for technical investigations in `prompt-polish`.
- [create-verification-skill](https://github.com/cursor/plugins/blob/86f7cdeff476dad1196e2edc7137488e68b97788/pstack/skills/create-verification-skill/SKILL.md) supplies the reusable feature-to-verification mapping in `find-a-bug/references/contracts.md` and the Launch/Doctor/Seed/Cleanup verification control-CLI infrastructure patterns in `designing-agent-tools-mcp/references/agent-friendly-cli-guide.md`.
- `deslop-code` adapts comment keep-list, lint/type suppression audits, and constraint-encoding rules from `pstack/skills/no-comments`, `pstack/agents/comment-sicko.md`, `pstack/skills/principle-laziness-protocol`, and `pstack/skills/principle-boundary-discipline` (combined with `cursor-team-kit/skills/deslop` below).
- `unslop-writing` adapts AI-writing removal rules from `pstack/skills/unslop` and extends them with bilingual Chinese anti-buzzword checks.
- `i-have-adhd-actionable-output/references/current-session.md` adapts read-only session catch-up, call-shaped decision bundling, and compact visual rules from `pstack/skills/ketchup`.
- `metric-hillclimb` adapts iterative frozen-harness metric optimization, `decision.tsv` logging, plateau pivots, and simplicity tie-breakers from `pstack/skills/poteto-mode/playbooks/hillclimb.md` and `pstack/skills/principle-laziness-protocol`.
- `parallel-swarm` adapts partition/race framing, provenance-checked aggregation, and write-isolated fan-out from `pstack/skills/swarm` in a host-portable form.
- `codebase-onboarding` combines runtime walkthroughs (`pstack/skills/how`) and record-first git/PR archaeology (`pstack/skills/why`).
- Selective principle & workflow supplements integrated into existing local skills: `pstack/skills/arena` -> `model-council/references/arena-grafting.md` (Track D); `pstack/skills/architect`, `principle-foundational-thinking`, `principle-boundary-discipline`, `principle-laziness-protocol`, and `principle-subtract-before-you-add` -> `mattpocock-codebase-design` and `superpowers-brainstorming`; `principle-prove-it-works` -> `before-git-push/references/verification.md`; `pstack/skills/bro` -> `i-have-adhd-actionable-output`.

MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Cursor official plugins (`cursor-team-kit` and `cli-for-agent`)

Selectively adapted from [`cursor/plugins`](https://github.com/cursor/plugins/tree/86f7cdeff476dad1196e2edc7137488e68b97788) at commit `86f7cdeff476dad1196e2edc7137488e68b97788`:

- `cursor-team-kit/skills/deslop/SKILL.md` supplies the branch-diff AI code slop cleanup targets and behavior-preserving guardrails in `deslop-code`.
- `cli-for-agent/skills/cli-for-agents/SKILL.md` supplies the non-interactive flag-first ergonomics, layered `--help` examples, `--dry-run`/`--yes`, idempotency, recoverable errors, and structured output rules in `designing-agent-tools-mcp/references/agent-friendly-cli-guide.md`.

MIT License

Copyright (c) 2026 Cursor

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Matt Pocock skills

The following skills and selective supplements are adapted from
[`mattpocock/skills`](https://github.com/mattpocock/skills) at commit
`d65391149dbb5fe76478e76fa8d5122b2aa5a70e`:

- `mattpocock-codebase-design` (`skills/engineering/codebase-design`)

Selective cherry-picked supplements from the same commit:

- `skills/find-a-bug/references/feedback-loops.md` and `skills/find-a-bug/scripts/hitl-loop.template.sh` (adapted from `skills/engineering/diagnosing-bugs`)
- `skills/superpowers-test-driven-development/seam-and-slicing-guide.md` (adapted from `skills/engineering/tdd`)

The adaptations prefix skill names with `mattpocock-`, normalize
`agents/openai.yaml` `display_name` fields to lowercase kebab-case, and make
each skill self-contained inside `polish`. See [`upstream-sources.json`](upstream-sources.json)
for machine-readable provenance used for future upstream syncs.

MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## UI/UX Pro Max quantitative checks supplement

`skills/google-stitch-frontend-taste-design/references/quantitative-checks.md`
selectively adapts the prioritized review categories and quantitative
accessibility, touch, performance, responsive, form, navigation, and chart
baselines from [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
at commit `8db36338810d0942567b97ce439affd1619fcf31`, specifically
[`src/ui-ux-pro-max/templates/base/quick-reference.md`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8db36338810d0942567b97ce439affd1619fcf31/src/ui-ux-pro-max/templates/base/quick-reference.md).
The upstream CSV database and Python search engine are not imported.

MIT License

Copyright (c) 2024 Next Level Builder

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Session format references in `takeover-agent-sessions`

`skills/takeover-agent-sessions/references/storage-and-pitfalls.md` and the
format parsers in `skills/takeover-agent-sessions/scripts/takeover_session.py`
cross-verify multi-OS storage paths, read-only exploration patterns, and
observed session format schemas against:

- [`jlreyes/agent-history-skills`](https://github.com/jlreyes/agent-history-skills) at commit `493c49665ade4762aed523451020101b662742e6` (`skills`)
- [`vshulcz/deja-vu`](https://github.com/vshulcz/deja-vu) at commit `c97753d2ae7d3b62a45730fa2a0ce082839e14e8` (`docs/registry`)

MIT License

Copyright (c) 2026 James Reyes
Copyright (c) 2026 Vladislav Shulcz

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## AI Agents in Depth (`bojieli/ai-agent-book`)

The eight AI Agent & Harness engineering skills (`auditing-agent-skills`,
`architecting-agent-context`, `designing-agent-tools-mcp`,
`hardening-agent-harness`, `orchestrating-multi-agent-workflows`,
`architecting-agent-memory-rag`, `engineering-async-realtime-agents`, and
`evaluating-evolving-agents`) distill architectural patterns, v3.0 experimental
evidence, and reworked skill guidance from
[`bojieli/ai-agent-book`](https://github.com/bojieli/ai-agent-book) (forked at
[`joe-nv/ai-agent-book`](https://github.com/joe-nv/ai-agent-book)) at commit
`40f4ce5778e6cc93e3606c3079bf8cf13a0c4d04` (`book/` and `skills/`). All Python
helper scripts and unit tests in these skills are original implementations for
`polish`.

Copyright 2025 Bojie Li

Licensed under the Apache License, Version 2.0 (the "License"); you may obtain
a copy of the License at `http://www.apache.org/licenses/LICENSE-2.0`.
Unless required by applicable law or agreed to in writing, software distributed
under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
CONDITIONS OF ANY KIND, either express or implied.

## OpenGame / OpenMotion skill-engineering patterns (`nexu-io/opengame`)

`skills/auditing-agent-skills` (`SKILL.md`, `references/refactor-patterns.md`,
and the YAML-scalar, Markdown-anchor, 8,000-character router-budget, cross-skill
DAG, self-locating script, and `model-scaffolding` checks in
`scripts/audit_skills.py`) incorporates generalized skill-architecture and
static-verification patterns studied in
[`nexu-io/opengame`](https://github.com/nexu-io/opengame) at commit
`f17151f3cc7838ddbe13d9b94392e0f983fc341b` (`scripts/check.ts` and `skills/`).
All prose and Python implementations in `polish` are original rewrites with zero
copied runtime code or media assets.

Copyright 2026 OpenDesign (nexu-io)

Licensed under the Apache License, Version 2.0 (the "License"); you may obtain
a copy of the License at `http://www.apache.org/licenses/LICENSE-2.0`.
Unless required by applicable law or agreed to in writing, software distributed
under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
CONDITIONS OF ANY KIND, either express or implied.

## HeyGen HyperFrames

`heygen-hyperframes`, `heygen-hyperframes-cli`, and `heygen-media-use` selectively adapt
[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes/tree/b07954d2dac349ef13dd17a6084c40c128396a3d)
at `b07954d2dac349ef13dd17a6084c40c128396a3d`. Each skill includes the upstream Apache-2.0 license.
Local PROVENANCE.md files identify selected directories and changes.
The port retains composition, CLI checking, and mixing contracts.
It omits the upstream plugin launcher, telemetry instructions, automatic skill installation, and paid media generation.

## ElevenLabs text to speech

`elevenlabs-text-to-speech` adapts
[elevenlabs/skills](https://github.com/elevenlabs/skills/tree/19f67eb4da5a6f66466f2f57baf01909d137241f/text-to-speech)
at `19f67eb4da5a6f66466f2f57baf01909d137241f` under MIT. The skill includes the upstream copyright and license in its LICENSE file.
Local changes add a source prefix and a timestamp-first narration workflow.
See its PROVENANCE.md for details.
