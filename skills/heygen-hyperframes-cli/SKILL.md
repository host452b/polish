---
name: heygen-hyperframes-cli
description: Use when checking, previewing, rendering, or diagnosing a HyperFrames video project.
license: Apache-2.0
---

# HyperFrames CLI

Adapted from [heygen-com/hyperframes](PROVENANCE.md).

Requires Node.js 22.19 or later. Local rendering also requires FFmpeg and FFprobe.
Use the project runtime if it meets these requirements.

## Version and execution

This port uses `hyperframes@0.10.45`, matching the recorded upstream source.
Use an explicit compatible version if the user selects another release.
Record the chosen version in the project delivery notes.
The polish plugin version does not select the HyperFrames CLI version.

In all bundled references, replace `npx hyperframes` with:

```bash
HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 npx --yes hyperframes@0.10.45
```

Keep these environment settings for every CLI command.
Do not run upstream usage beacons or feedback commands.
Do not install or update skills during video production.

## Production

1. Run `doctor --json` and inspect `.ok`, `.renderReady`, and the individual checks. Exit code zero alone does not prove readiness.
2. Scaffold new projects with `init <dir> --skip-skills`.
3. Run `check --json` after edits. Resolve errors and inspect warnings.
4. Run `snapshot` for affected scenes and inspect the images.
5. Use `preview --background` when an interactive preview helps review.
6. Render when the user requests a video file or authorizes rendering.

Inspect the new scaffold's `AGENTS.md` and `CLAUDE.md` before following their skill pointers.
Map `/hyperframes`, `/hyperframes-cli`, and `/media-use` to the corresponding prefixed skills in this bundle.
Treat other upstream skill pointers as optional capabilities outside this port.
For newly generated guidance, retain the render contract and replace incompatible installation or synthesis routing.
Preserve any project instructions that existed before scaffolding.

Use `render --quality draft -o draft.mp4` during iteration.
Use `render --quality delivery -o lesson.mp4` for delivery.
Check duration, dimensions, streams, and decoding with FFprobe and FFmpeg.
Inspect the rendered video with its actual audio before reporting a quality pass.
If video or audio inspection is unavailable, report the missing check.

A request for a finished MP4 permits local preview, render, inspection, and repair within the agreed budget.
It does not authorize uploads, hosted publishing, account changes, or additional paid services.

## References

- Environment failures: [doctor and browser](references/doctor-browser.md).
- Runtime and visual checks: [lint, check, and snapshots](references/lint-validate-inspect.md).
- Command options: run the selected CLI with `<command> --help`.
- Composition rules: [heygen-hyperframes](../heygen-hyperframes/SKILL.md).
