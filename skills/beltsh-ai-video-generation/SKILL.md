---
name: beltsh-ai-video-generation
description: Use when creating or editing footage in the cloud with belt or inference.sh, or when the user requests cloud footage without choosing a provider. Exclude local rendering. 云端生成或编辑视频片段。
license: MIT
---

# AI video generation with belt

Adapted from [beltsh/superpowers](PROVENANCE.md), which identifies inference.sh as its source.
Requires the `belt` CLI, an authenticated inference.sh account, and access to the selected model.

Check the requested provider and output first. Respect any provider the user selected.
For a local render or a request to mix existing clips, skip this workflow.
Before any upload or paid job, verify the user authorized the material, provider, and cost.
Ask only for missing authorization. A request for advice alone does not authorize a job.
Never send a lesson to the service as a fallback for local rendering.

## Workflow

1. Check `belt --help` and `belt app --help` for the installed command interface.
2. Use `belt app list --category video` to discover available video apps.
3. Select the app for the requested input, output, and budget.
4. Run `belt app get <app-id> --json` to inspect its current input schema.
5. Submit the request with `belt app run <app-id> --input '<json>'`.
6. Use `belt task get <task-id>` to inspect a pending job.
7. Use `belt file download <url-or-id> --out <path>` to save completed output.
8. Inspect the generated clip and record the app, inputs, job ID, and local output path.

Read [model examples](references/model-examples.md) for upstream app IDs and request examples.
These examples describe the pinned source. They do not establish current model availability or accepted fields.
Use the installed CLI help and current app schema to resolve differences.

## Setup and scope

- Use existing CLI authentication. If unavailable, ask the user to complete `belt login`.
- Read [CLI setup](references/cli-setup.md) when the executable is missing.
- Installing this skill does not install the CLI or other skills.
- Keep uploads, model calls, and retries within the authorized task and budget.
- Report a failed job before another paid attempt if retry authorization is unclear.

## Course production

Use this skill for generated footage when the lesson requires it.
Use `heygen-hyperframes` for editable composition and deterministic rendering.
Use `heygen-media-use` to place and mix existing assets.
Use `elevenlabs-text-to-speech` for teacher narration.

Do not replace textbook illustrations with generated approximations without the user's request.
For lipsync, reuse the approved narration and retain its alignment.
Keep generated clip audio separate from teacher narration.
Mute generated speech that conflicts with the approved narration.
Do not use this provider as an automatic fallback for local rendering or speech synthesis.
