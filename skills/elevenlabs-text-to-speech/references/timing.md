# Narration timing

## New narration

Use `POST /v1/text-to-speech/{voice_id}/with-timestamps`.
Send `xi-api-key` through the request header.
Select the voice and model supported by the account and endpoint.

The response contains `audio_base64`, `alignment`, and `normalized_alignment`.
Decode the audio and retain both alignment objects when present.
Each alignment contains these parallel arrays:

```json
{
  "characters": ["H", "i"],
  "character_start_times_seconds": [0.0, 0.1],
  "character_end_times_seconds": [0.1, 0.2]
}
```

Use normalized alignment when its characters represent the spoken text needed for captions.
Keep an explicit mapping when display text differs from normalized speech.
Do not assume character indices match the original script after normalization.
Validate equal array lengths, finite nonnegative times, and nondecreasing starts and ends.
Require each start to be no later than its corresponding end.
Validate the last end against the measured audio duration with the agreed tolerance.

Word timeline example:

```json
{"id":"w0","text":"Hi","start":0.0,"end":0.2,"char_start":0,"char_end":2}
```

Keep stable IDs for repeated words. Character ranges use an exclusive end index.
Record the selected alignment field, audio filename, and any scene offset with the timeline.
Apply offsets and edits consistently to captions, highlights, and ducking.

## Existing narration

Use `POST /v1/forced-alignment` with multipart fields `file` and `text`.
Retain its character and word timing data with the original audio.
Use speech recognition only when the transcript is unknown or the user requests an independent validation.

## Official contracts

- [TTS with timestamps](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps)
- [Forced alignment](https://elevenlabs.io/docs/api-reference/forced-alignment/create)

These instructions add timing guidance to the pinned upstream skill.
They do not prove that a selected voice or model passes pronunciation review.
