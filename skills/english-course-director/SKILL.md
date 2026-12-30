---
name: english-course-director
description: Use when producing narrated English lessons from textbook images or illustrated learning materials.
---

# English course director

Produce a complete English lesson that preserves the source material and supports the learner.

## Teaching

- Preserve source text, illustrations, spelling, and intended meaning.
- Match explanations and pacing to the learner's level.
- Provide time for repetition and active recall.
- Keep answers hidden until the learner's response window ends.

Read [teaching standards](references/teaching-standards.md) for instructional decisions.
Read [pronunciation](references/pronunciation.md) when spoken forms are ambiguous.

## Production

- Use `heygen-hyperframes` for composition.
- Use `heygen-hyperframes-cli` for local execution and rendering.
- Use `elevenlabs-text-to-speech` for narration.
- Use `heygen-media-use` for mixing existing audio.
- Use the actual narration alignment as the master clock.
- Preserve editable scene sources and original assets.

Consider `beltsh-ai-video-generation` when the user requests new AI footage for the lesson.
A request to assemble a lesson from existing assets does not request AI footage.
Respect the chosen provider and check upload and cost authorization before cloud generation.
If that optional skill is unavailable, report the missing capability when generated footage is necessary.
Keep textbook illustrations and teacher narration under the production rules above.

Use supplied samples as the visual benchmark.
Read [visual identity](references/visual-identity.md) when establishing the course style.
For a longer lesson, validate a representative 15–30 second segment before expanding the remaining scenes.
Reuse the validated voice, typography, colors, caption placement, and teaching rhythm.

## Acceptance

Apply the three gates in [acceptance criteria](references/acceptance-criteria.md).
Inspect the final MP4 with its actual audio when the available tools support this.
Report an unavailable inspection as unverified.
Do not report a quality pass while a required gate remains unverified or fails.

A request for a finished video permits local rendering, inspection, and repair within the agreed budget.
After two unsuccessful repair cycles, report unresolved defects and their affected scenes.
