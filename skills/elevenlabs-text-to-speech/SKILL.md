---
name: elevenlabs-text-to-speech
description: Use when generating narration with ElevenLabs, especially speech with alignment for captions and word highlights.
license: MIT
---

# ElevenLabs narration

Adapted from [elevenlabs/skills](PROVENANCE.md).
Requires internet access and `ELEVENLABS_API_KEY`.
Keep credentials out of source files and command output.
Use existing credentials. If credentials are unavailable, ask the user to complete provider setup.
Use an available authorized voice and a model that supports the selected endpoint.
Keep generation within the user's agreed budget.

## Timing priority

- New narration with a known script: use TTS with timestamps.
- Existing audio with an accurate script: use forced alignment.
- Unknown script or independent transcription: use speech recognition only when needed.

Read [timing](references/timing.md) before creating synchronized narration.
Save the actual audio, original response, input script, and alignment together.
Use the alignment returned for that audio as the timing source.
Do not substitute recognition output for an accurate script by default.

For English words, group contiguous non-space characters in the selected alignment.
Preserve punctuation, repeated words, character indices, and source text.
Use the first character's start and last character's end for each word.
Check numbers, letters, abbreviations, and phonetic symbols against the spoken result.
Do not invent timestamps when alignment is absent.

## References

- General synthesis examples: [upstream TTS](references/upstream-tts.md).
- SDK setup: [installation](references/installation.md).
- Voice parameters: [voice settings](references/voice-settings.md).
- Streaming, when the task requires it: [streaming](references/streaming.md).

The general examples use audio-only conversion. They do not produce alignment automatically.
