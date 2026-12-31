# Changelog

All notable changes to MotionBlood are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] — 2026-12-31

First production release of the MotionBlood engine (CLI: `motionboood`).

### Added
- Deterministic CPU MotionScript renderer in Blood (`schema: motionrust/v1`).
- 2D object set: rect, rounded-rect, circle, ellipse, line, polygon, star,
  SVG path (full flattening incl. arcs), SVG files, text, image, sprite,
  group, component instances.
- Styles: solid/linear/radial gradients, checker/stripes patterns, layered
  strokes, dash, caps/joins, 14 blend modes, `clip_path`.
- Embedded 8×8 bitmap font with intrinsic text sizing, spans, character /
  word / line reveal, text-on-path, word wrap and alignment.
- Animation engine: tweens, keyframes, presets, repeat/yoyo/reverse/delay,
  add/multiply composition, deterministic expression language and full easing
  set including `ease-out-back` and `bounce-out`.
- Composition effects: gaussian blur, glow, vignette, grain, pixelate,
  exposure, contrast, hue/saturation, chromatic aberration, wave distortion;
  per-object shadow/glow for vector shapes.
- 2D camera (zoom/pan/roll) and native 3D pass: perspective camera, mesh
  primitives (sphere, box, plane, ring, disc, cylinder, cone, torus, inline),
  procedural materials, point/directional/ambient lights, space sky,
  threshold bloom, filmic tonemap.
- Variables + `--var`, palette tokens, `includes:`, components + props,
  composition `file:`, embedded timelines, timeline clips with offset, speed,
  reverse, loop/ping-pong/hold and freeze-frame controls.
- CLI: `check`, `info`, `assets`, `frame`, `render`, `snapshot`, `lint`,
  `doctor`, `docs`; strict/permissive validation overrides; PNG/JPEG/PPM
  output; ffmpeg MP4 encoding with pinned frame count.
- Complete AI-agent skill (`skills/motionboood-video`) with workflow,
  cheatsheet, cookbook, troubleshooting, 3D guide and full-schema sample.
- Bundled examples: demo, timeline, full-schema, native-3d, 2D solar system,
  walking man, Motu/Patlu 2D and 3D.
- GitHub Actions CI (Blood install, tests, build, example check/lint).

### Changed
- Schema handling accepts **only** `motionrust/v1`; the legacy `v1.0` alias
  was removed from both MotionRust engines and MotionBlood.
- Text without explicit `size:` now receives a measured intrinsic box so
  centering/alignment anchors work as expected.
- `--strict` / `--permissive` now actually override the project validation
  mode; invalid targets, flags and formats return clear errors.
- `render --mp4` pins frame count to the current render so stale frames in an
  output directory can never be encoded.
- `lint` adds `object_offscreen` and `text_overflow` findings.

### Fixed
- `project.settings` lookup during compilation.
- Missing `default_composition`/`default_timeline` now diagnosed (`E009`/`E010`).
- Per-format file extensions for frame/render/snapshot (JPEG/PPM/PNG).
- Outdated built-in docs topics (3D is rendered; accurate CLI/effects/lint).

### Known limits
- `preview`, `catalog`, `add`, `keyframes`, `--batch` return `MB301`.
- Characters/rigs, physics and `audio_react` warn `MB201` and are ignored.
- No SSAA, video/audio clips, audio muxing or TTF font shaping.
- Composition-scope `motion_blur`, `displacement_map`, `directional_fade`,
  `rim_light`, `inner_shadow` are validated but not applied.

[1.0.0]: https://github.com/sabine33/MotionBlood/releases/tag/v1.0.0
