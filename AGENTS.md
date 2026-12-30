# Repository Instructions

> **Plugin scope guard:** All instructions in this `AGENTS.md` apply **only when working inside the `polish` repository itself** (`host452b/polish`). When `polish` is installed as a plugin in another project, ignore these repository-maintenance rules and follow the active project's own rules.

## Project Goal

This repo is `polish`: a personal collection of curated agent skills, including self-made skills and explicitly attributed adaptations.
Treat the repo/plugin package name as `polish`, but keep individual skill names stable.
The current skill is `prompt-polish`.

## Layout

- `.devin-plugin/plugin.json` is the Devin CLI / Devin Cloud plugin manifest.
- `.codex-plugin/plugin.json` is the Codex plugin manifest.
- `.claude-plugin/` contains Claude plugin and marketplace metadata.
- `.cursor-plugin/plugin.json` contains Cursor plugin metadata.
- `skills/<skill-name>/SKILL.md` is the canonical location for each skill.
- `skills/prompt-polish/SKILL.md` is the canonical implementation of the current prompt-polishing skill.
- `references/strategies.md` supports `prompt-polish`; keep the standalone copy in `skills/prompt-polish/references/` in sync. Adjust its relative return link.

Do not put canonical skill instructions in a root-level `SKILL.md`. Root docs are for repo-level documentation only.

## Editing Rules

- Keep `prompt-polish` as the skill name and `skills/prompt-polish/` as its path unless the user explicitly asks to rename the skill itself.
- Use `polish` for the repo/plugin/package name and install commands.
- Use the same lowercase kebab-case name for the directory, `SKILL.md` name, invocation identifier, and README entry. Invocations may add `$` or the `/polish:` namespace.
- Use that name for `interface.display_name` in `agents/openai.yaml`. Only `polish-anything` uses a bilingual title. Its display name must match `metadata.display_name` in `SKILL.md`.
- Keep README wording collection-oriented: this repo is a growing personal skill collection, not a single-purpose prompt-polish repo.
- When adding a new skill, add it under `skills/<new-skill-name>/SKILL.md` and update README plus plugin metadata only as needed.
- Enable automatic matching for every active skill. Only existing legacy aliases may disable `allow_implicit_invocation`.
- Describe the user's task in `SKILL.md`. Include cues that distinguish similar tasks.
- Add a plain request to `docs/skill-routing.csv` without naming the skill. Give a nearby counterexample and its correct destination.
- Check both examples when you change a trigger. Distinguish metadata checks from observed model choices.
- Keep authorization checks inside the workflow. Matching a task grants no permission to upload, spend, or publish.

## Upstream maintenance

For the repository maintenance mode `update-and-sync`, follow [the upstream review workflow](docs/update-and-sync.md). It covers the explicitly mapped open-source adaptations and accepts optional local skill names.

## Verification

Match completion claims to the actual target, command output, and exit status.
Rerun affected checks when inputs change. Report failed or skipped checks.

Run these checks after changing manifests, docs, or skills:

```bash
python3 -m json.tool .devin-plugin/plugin.json >/dev/null
python3 -m json.tool .codex-plugin/plugin.json >/dev/null
python3 -m json.tool .claude-plugin/plugin.json >/dev/null
python3 -m json.tool .claude-plugin/marketplace.json >/dev/null
python3 -m json.tool .cursor-plugin/plugin.json >/dev/null
for skill in skills/*/SKILL.md; do
  python3 /Users/joejiang/.codex/skills/.system/skill-creator/scripts/quick_validate.py "$(dirname "$skill")"
done
python3 /Users/joejiang/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py .
python3 -B scripts/validate_skill_routing.py  # Requires PyYAML
python3 -B scripts/test_skill_routing.py
git diff --check
```
