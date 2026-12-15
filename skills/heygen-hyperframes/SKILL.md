---
name: heygen-hyperframes
description: Use when creating or editing HyperFrames HTML video compositions and deterministic scene timelines.
license: Apache-2.0
---

# HyperFrames composition

Adapted from [heygen-com/hyperframes](PROVENANCE.md).

Use [heygen-hyperframes-cli](../heygen-hyperframes-cli/SKILL.md) for execution, preview, and rendering.
Use [heygen-media-use](../heygen-media-use/SKILL.md) for existing media and audio mixing.
Use [elevenlabs-text-to-speech](../elevenlabs-text-to-speech/SKILL.md) for narration generation.

## Render contract

- Use `index.html` as the root composition.
- Put editable scenes in `compositions/` and local media in `assets/`.
- Give every timed element `class="clip"`, `data-start`, and `data-duration` in seconds.
- Treat each clip interval as `[start, start + duration)`.
- Set root `data-duration` to cover the complete audio and visual timeline.
- Register each paused timeline as `window.__timelines["<data-composition-id>"]` after its tweens.
- Make visible state a function of timeline time.
- Avoid timers, network fetches, unseeded randomness, and infinite repeats during rendering.
- Animate a clip's child instead of its `display`, `visibility`, or `autoAlpha`.
- Keep CSS transforms off elements whose transforms GSAP controls.
- Let the renderer control media playback and seeking.
- Give each audio element an `id` so the renderer includes it in the mix.
- Use separate audio elements for narration, music, and replacement sound.
- Use project-relative `assets/...` paths without a leading slash, including in sub-compositions.
- Put scene styles, markup, and scripts inside a `template` element.
- Style each scene root with `#root`.
- Use stable element IDs and editable text, color, and media variables.

## References

Read [format](references/format.md) for attributes, fonts, layout, and scene structure.
Read [runtimes](references/runtimes.md) when using GSAP, Lottie, 3D, or canvas.

The registry is optional and is not bundled. Use it only if available for the requested component.
Do not install other skills as a side effect of composition work.
