---
name: heygen-media-use
description: Use when placing existing video or audio assets and mixing narration, music, or sound effects in HyperFrames.
license: Apache-2.0
---

# Existing media and audio mixing

Adapted from [heygen-com/hyperframes](PROVENANCE.md).

Use [heygen-hyperframes-cli](../heygen-hyperframes-cli/SKILL.md) for CLI execution.
Read [mixing](references/mixing.md) for gain, fades, automation, effects, and audio buses.

## Ownership

- Reuse supplied or approved media and record its source and usage rights.
- Keep render inputs in the project. Do not fetch media during rendering.
- Use [elevenlabs-text-to-speech](../elevenlabs-text-to-speech/SKILL.md) for all teacher narration generation.
- Do not synthesize, clone, replace, or regenerate teacher narration through HyperFrames or HeyGen.
- Use the existing narration audio and its alignment for captions, highlights, and ducking.
- Keep narration, music, and effects on separate tracks.
- Preserve the original narration and alignment files.
- Recompute timeline mappings after trimming, delaying, or changing the speed of narration.
- Inspect the final mix for clipping, truncated speech, and music that masks consonants.

This port includes no paid generation, automatic transcription, or provider sign-in workflow.
For external recordings, request alignment through the speech workflow when the task requires it.
