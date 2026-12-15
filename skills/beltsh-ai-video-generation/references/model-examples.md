> Upstream excerpt from `tools/video/ai-video-generation/SKILL.md` at `ca81c95c6d8ec8cf99ba5114a38b89090bcf75f9`.
> Local change: the PixVerse example reuses approved narration and omits the built-in TTS fallback.
> App IDs, capabilities, and fields reflect that source snapshot. Verify them against the live app schema.

## Available Models

### Text-to-Video

| Model | App ID | Best For |
|-------|--------|----------|
| Veo 3.1 Fast | `google/veo-3-1-fast` | Fast, with optional audio |
| Veo 3.1 | `google/veo-3-1` | Best quality, frame interpolation |
| **P-Video 2** | `pruna/p-video-2` | Fast, economical, with audio support, up to 20s |
| **WAN-T2V** | `pruna/wan-t2v` | Economical 480p/720p |
| Wan 2.7 T2V | `alibaba/wan-2-7-t2v` | 720P/1080P, 2-15s |
| Grok Imagine Video 1.5 | `xai/grok-imagine-video-1-5` | xAI, 1-15s, with audio |
| **Seedance 2.5** | `bytedance/seedance-2-5` | Text/image/ref-to-video with sync audio, up to 1080p, 4-30s |
| Kling v4 | `klingai/video-v4` | Cinematic, up to 1080p, up to 30s |
| Runway Gen-4.5 | `runway/gen-4-5` | Runway's latest, 2-10s |
| FLUX 3 Video | `bfl/flux-3-video` | BFL, keyframes, with audio |
| **HappyHorse T2V** | `alibaba/happyhorse-1-0-t2v` | Physically realistic, up to 15s |

### Image-to-Video

| Model | App ID | Best For |
|-------|--------|----------|
| Wan 2.7 I2V | `alibaba/wan-2-7-i2v` | High quality i2v, first+last frame |
| **WAN-I2V** | `pruna/wan-i2v` | Economical 480p/720p |
| **P-Video 2** | `pruna/p-video-2` | Fast i2v with audio |
| **Seedance 2.5** | `bytedance/seedance-2-5` | Animate images with sync audio, up to 1080p |
| **HappyHorse I2V** | `alibaba/happyhorse-1-0-i2v` | Animate images, up to 1080P/15s |
| **HappyHorse R2V** | `alibaba/happyhorse-1-0-r2v` | Character-preserving from references |

### Avatar / Lipsync

| Model | App ID | Best For |
|-------|--------|----------|
| OmniHuman 1.5 | `bytedance/omnihuman-1-5` | Multi-character |
| OmniHuman 1.0 | `bytedance/omnihuman-1-0` | Single character |
| Fabric 1.0 | `falai/fabric-1-0` | Image talks with lipsync |
| PixVerse Lipsync | `falai/pixverse-lipsync` | Realistic lipsync |

### Video Editing

| Model | App ID | Best For |
|-------|--------|----------|
| HappyHorse Edit | `alibaba/happyhorse-1-0-video-edit` | Natural language video editing |

### Utilities

| Tool | App ID | Description |
|------|--------|-------------|
| MMAudio | `infsh/mmaudio` | Add sound effects to video |
| Topaz Upscaler | `falai/topaz-video-upscaler` | Upscale video quality |
| Media Merger | `infsh/media-merger` | Merge videos with transitions |

## Browse All Video Apps

```bash
belt app list --category video
```

## Examples

### Text-to-Video with Veo

```bash
belt app run google/veo-3-1-fast --input '{
  "prompt": "A timelapse of a flower blooming in a garden"
}'
```

### Grok Video

```bash
belt app run xai/grok-imagine-video-1-5 --input '{
  "prompt": "Waves crashing on a beach at sunset",
  "duration": 5
}'
```

### Image-to-Video with Wan 2.7

```bash
belt app run alibaba/wan-2-7-i2v --input '{
  "first_frame": "https://your-image.jpg",
  "prompt": "slow camera push-in"
}'
```

### AI Avatar / Talking Head

```bash
belt app run bytedance/omnihuman-1-5 --input '{
  "image": "https://portrait.jpg",
  "audio": "https://speech.mp3"
}'
```

### Fabric Lipsync

```bash
belt app run falai/fabric-1-0 --input '{
  "image": "https://face.jpg",
  "audio": "https://audio.mp3"
}'
```

### Seedance 2.5 Text-to-Video with Audio

```bash
belt app run bytedance/seedance-2-5 --input '{
  "prompt": "a jazz band performing in a dimly lit club",
  "generate_audio": true,
  "duration": 10
}'
```

### Seedance 2.5 Image-to-Video

```bash
belt app run bytedance/seedance-2-5 --input '{
  "image": "https://your-image.jpg",
  "prompt": "gentle camera movement, leaves rustling in the wind",
  "generate_audio": true
}'
```

### Seedance 2.5 Reference-to-Video

```bash
belt app run bytedance/seedance-2-5 --input '{
  "prompt": "The person in @Image1 walking through a garden",
  "reference_images": ["https://portrait.jpg"],
  "generate_audio": true
}'
```

### HappyHorse Text-to-Video

```bash
belt app run alibaba/happyhorse-1-0-t2v --input '{
  "prompt": "a golden retriever running through autumn leaves, slow motion",
  "duration": 10,
  "resolution": "1080P"
}'
```

### HappyHorse Video Editing

```bash
belt app run alibaba/happyhorse-1-0-video-edit --input '{
  "video": "https://your-video.mp4",
  "prompt": "change the background to a snowy mountain landscape"
}'
```

### PixVerse Lipsync

```bash
belt app run falai/pixverse-lipsync --input '{
  "video": "https://talking-head.mp4",
  "audio": "https://speech.mp3"
}'
```

Takes a video, not a still image. For teacher lipsync, supply the approved narration through `audio`.
Local change: this port omits the upstream built-in TTS fallback.

### Video Upscaling

```bash
belt app run falai/topaz-video-upscaler --input '{"video": "https://..."}'
```

### Add Sound Effects (Foley)

```bash
belt app run infsh/mmaudio --input '{
  "video_input": "https://silent-video.mp4",
  "prompt": "footsteps on gravel, birds chirping"
}'
```

### Merge Videos

```bash
belt app run infsh/media-merger --input '{
  "media_files": [
    {"file": "https://clip1.mp4", "transition_type": "crossfade"},
    {"file": "https://clip2.mp4"}
  ]
}'
```
