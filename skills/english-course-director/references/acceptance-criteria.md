# Acceptance criteria

Record output dimensions, frame rate, audio format, timing tolerance, and response windows before production.
Use task requirements when supplied. Record any necessary production assumptions.

## Source fidelity

Compare taught text, spelling, illustrations, and meaning with the original material.
Record source locations and resolve any mismatch before marking this gate as passed.

## Audio alignment

Use the saved narration audio and its actual alignment.
Check finite, ordered word times and bounds against measured audio duration.
Apply scene offsets, trims, and speed changes to every dependent cue.
Measure cue timing differences against the agreed tolerance.
Check that every answer appears after its response window.

Inspect the media streams:

```bash
ffprobe -v error -show_format -show_streams -of json lesson.mp4
ffmpeg -v error -i lesson.mp4 -f null -
```

Compare dimensions, frame rate, duration, and audio presence with the delivery specification.
A successful decode does not establish pronunciation quality or perceptual synchronization.

## Rendered video review

Inspect the final MP4 with its actual audio.
Check pronunciation, caption content, word highlights, readability, and teaching rhythm.
Check for truncated speech, masked consonants, premature answers, and interrupted explanations.
Use available video and audio inspection tools. Never claim unsupported native review capability.

Record each gate as passed, failed, or unverified with evidence and unresolved defects.
A required failed or unverified gate blocks a quality pass.
Deliver editable sources, audio, alignment, word timeline, MP4, and the review record.
Check usage rights for the textbook, voice, music, and other assets before publication.
The software licenses do not grant rights to these production assets.
