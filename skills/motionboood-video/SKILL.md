---
name: motionboood-video
description: >-
  Create, edit, validate and render videos with MotionBoood, the Blood-language
  fork of MotionRust. Same MotionScript format (schema motionrust/v1, YAML),
  binary `motionboood`. Use for motionboood tasks: check/info/frame/render/
  snapshot/lint on a video.yaml, timelines, expressions, variables, camera.
  Not for upstream MotionRust 3D/physics/character features (MB114/MB201).
---

# MotionBoood video creation (Blood fork of MotionRust)

MotionBoood reads `motionrust/v1` YAML and renders deterministic PNG frames /
MP4 (`--mp4` shells to ffmpeg). No GPU/browser. The full MotionScript
language reference is the upstream MotionRust skill/schema; MotionBoood
implements the 2D core (see README compatibility matrix).

## Workflow (plan → write once → check → snapshot → render)

```bash
motionboood check    examples/demo/video.yaml
motionboood lint     examples/demo/video.yaml
motionboood snapshot examples/demo/video.yaml --at "0.5s,2s,3.5s"
motionboood render   examples/demo/video.yaml --output out --mp4
# fast internal frames for ffmpeg workflows:
motionboood render   examples/demo/video.yaml --output out --format ppm --mp4
```

## Rules that matter

- Origin top-left, +y down. `position` places the object's `anchor`
  (default `top-left`); shapes without `size` default to 160×100.
- Every effect needs ALL its params (`E090`). Colours in styles are hex or
  `$palette` tokens; effect colours are `[r,g,b,a]`.
- Unknown easing names silently become linear; use the listed easings.
- `${name}` substitutes in string scalars (declare under `variables:` or
  `--var`); unknown → `E110`. Comments are never substituted.
- Text renders in an embedded 8×8 bitmap font: `font_size` ≈ glyph cell
  size, advance = font_size + letter_spacing. Budget width accordingly.

## Engines facts

- Verbs: check/info/assets/frame/render/snapshot/lint/doctor/docs.
  `preview/catalog/add/--batch` → `MB301`.
- 3D (`mesh`/`light`/perspective), characters, physics, `audio_react` →
  warnings `MB114`/`MB201`, 2D still renders.
- Per-object effects: shadow/glow only. Composition effects: blur,
  vignette, grain, pixelate, exposure, contrast, hue/saturation, chromatic
  aberration, wave, glow.
- Expressions: `let`, `fn`, `if/else`, ternary, blocks; builtins
  `sin cos atan2 clamp hash hash2 noise noise2 fbm lerp remap ...`;
  env vars `time t duration progress fps frame iteration value`.

Validate with `check` + `lint`, judge one `snapshot` round, render once.
