# Changelog

All notable changes to MotionBlood are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] — 2026-12-31

First production release of the MotionBlood engine (CLI: `motionblood`).

### Added
- Deterministic CPU MotionScript renderer in Blood (`schema: motionblood/v1`).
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
- Complete AI-agent skill (`skills/motionblood-video`) with workflow,
  cheatsheet, cookbook, troubleshooting, 3D guide and full-schema sample.
- Bundled examples: demo, timeline, full-schema, native-3d, 2D solar system,
  walking man, Motu/Patlu 2D and 3D, showcase films (Lumen, Orbital, Afterglow,
  Wander), 3D Solar System (4 compositions), graphics-typography, and the
  30-second intro film with Speechify voiceover + synthesized SFX/VFX.
- Separate public skill repo `sabine33/motionblood-video` with auto-sync CI/CD.
- GitHub Actions CI (Blood install, tests, build, all examples check/lint,
  MP4 smoke render, optional instant skill-repo dispatch).
- Dynamic Next.js marketing website deployed at https://motionblood.vercel.app
  (private source repo) with AI-skill install hero, intro film, searchable
  showcase, tutorial routes, docs, sitemap, robots, JSON-LD, dynamic OG image
  and Vercel CI/CD.
- Comparison table: MotionBlood vs HyperFrames vs Remotion.
- Project author credited: Sabin Khanal.
- Vector typography pass for the 30s intro film (`examples/intro/vector_text.py`)
  using TTF outlines for clean display/body/code text.

### Changed
- Schema handling accepts **only** `motionblood/v1`; a single v1 schema with
  no legacy aliases.
- Text without explicit `size:` now receives a measured intrinsic box so
  centering/alignment anchors work as expected.
- `--strict` / `--permissive` now actually override the project validation
  mode; invalid targets, flags and formats return clear errors.
- `render --mp4` pins frame count to the current render so stale frames in an
  output directory can never be encoded.
- `lint` adds `object_offscreen` and `text_overflow` findings.

### Fixed
- Expression lexer no longer swallows `-`/`+` into numbers (`7.1-time` without
  spaces now parses correctly; fixes `clamp((7.1-time)/0.8, 0, 1)`-style scripts).
- `lint` clip-overlap check only compares clips on the same timeline track.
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
