---
name: beltsh-ai-video-generation
description: Use when users request AI video generation (ai-video-generation) from text or images, or video editing via belt or inference.sh. Skip local renders, prompt writing, and general questions. 生成 AI 视频、文生视频、图生视频。
license: MIT
---

# AI video generation with belt

Adapted from [beltsh/superpowers](PROVENANCE.md), which identifies inference.sh as its source.
Requires the `belt` CLI, an authenticated inference.sh account, and access to the selected model.

Match requests for new AI footage even when the user names no tool or cloud service.
For example, “生成 ai-video-generation，做一段海浪视频” asks for footage.
For questions about AI video generation or requests for prompts alone, answer directly and stop.
If the user chose another provider or requires local processing, skip this workflow.
If the user names no provider, explain that belt uses inference.sh before asking for authorization.
For a local render or a request to mix existing clips, skip this workflow.
Before any upload or paid job, check the user authorized the material, provider, and cost.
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

Use this workflow only for requested AI footage within the lesson.
Use `heygen-hyperframes` for editable composition and deterministic rendering.
Use `heygen-media-use` to place and mix existing assets.
Use `elevenlabs-text-to-speech` for teacher narration.

Do not replace textbook illustrations with generated approximations without the user's request.
For lipsync, reuse the approved narration and retain its alignment.
Keep generated clip audio separate from teacher narration.
Mute generated speech that conflicts with the approved narration.
Do not use this provider as an automatic fallback for local rendering or speech synthesis.
