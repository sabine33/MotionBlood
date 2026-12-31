# MotionBlood — 30-second intro film

A complete 30s horizontal launch film authored in one MotionScript file
([`video.yaml`](video.yaml), `schema: motionblood/v1`) and rendered by
MotionBlood itself (`1280×720`, 30 fps, 30 s). It uses a red-focused design
system, five scenes on a timeline, a native 3D scene, VFX (glow, grain,
chromatic aberration, vignette, reveals), a **Speechify** voiceover (Carter /
`simba-3.5`) and original synthesized SFX + score.

**Rendered film:** [`intro.mp4`](intro.mp4) (with voiceover, SFX and music).

## Scenes

| # | Composition | Time | Copy |
| :-: | :-- | :-- | :-- |
| 1 | `hook` | 0.0–4.0s | "Your next video shouldn't need a browser, a GPU, or a timeline editor." |
| 2 | `what` | 4.0–10.45s | "Meet MotionBlood. Describe your scene in YAML, and get deterministic frames, MP4s, and native 3D." |
| 3 | `features` | 10.45–17.25s | "Motion graphics, kinetic text, VFX, timelines, and procedural 3D, all in one version-controlled file." |
| 4 | `agents` | 17.25–22.5s | "Install the MotionBlood skill for your AI agents, and turn plain English into production-ready video." |
| 5 | `cta` | 22.5–30.0s | "MotionBlood. Declarative YAML. Native Blood speed. Clone it on GitHub, and render your first video in minutes." |

## Reproduce

```bash
# 1. Voiceover (Speechify, Carter / simba-3.5) — key from env or ~/.env
python3 gen_voice.py
for s in 01_hook 02_what 03_features 04_agents 05_cta; do
  ffmpeg -y -i assets/voice/$s.mp3 \
    -af "atempo=1.09,loudnorm=I=-15:TP=-1.5:LRA=11" \
    -ar 48000 -ac 2 assets/voice_wav/$s.wav
done

# 2. Original SFX + music bed, then mix
python3 gen_sfx.py
python3 build_audio.py

# 3. Render picture and mux audio (from repository root)
motionblood render examples/intro/video.yaml --timeline film \
  --output out/intro --format ppm --mp4
ffmpeg -y -i out/intro/final.mp4 -i examples/intro/assets/intro_audio.wav \
  -c:v copy -c:a aac -b:a 192k -shortest out/intro/intro.mp4
```

Or simply run [`render.sh`](render.sh) from the repository root.

Files:
- `video.yaml` — MotionScript project (edit freely; no external media required for picture)
- `narration.json` — voiceover script
- `gen_voice.py` — Speechify TTS generation
- `gen_sfx.py` — original SFX + 120 BPM score synthesis
- `build_audio.py` — final 30.0s stereo mix (`assets/intro_audio.wav`)
- `vector_text.py` — converts copy to crisp TTF vector paths (DejaVu Sans Bold display, Space Grotesk body, Space Mono code) so the film uses real typography instead of the bitmap font
- `assets/` — voice takes, WAV stems, SFX, final mix
