# Changelog

All notable changes to MotionBlood are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Cross-platform release workflow (`.github/workflows/release.yml`) that builds
  release binaries for Linux x64/arm64, macOS arm64/x64 and Windows
  x64/arm64, packages them with checksums and attaches them to GitHub
  Releases on tag/release.

### Changed
- Removed non-essential example projects (`native-3d`, `solar-system`,
  `walking-man`, `motu-patlu`, `motu-patlu-3d`); the kept examples cover the
  starter, timeline, full schema, typography, native 3D solar system,
  showcase films and intro film.

### Fixed
- Contributor attribution: added `CONTRIBUTORS.md` and credited Sabin Khanal
  (`sabin.khanal.33@gmail.com`, [@sabine33](https://github.com/sabine33)) in
  README/NOTICE/CONTRIBUTING; repository git identity now authors commits as
  Sabin Khanal.

### Added
- Native TrueType font engine (`font.blood`): pure-Blood parser/rasterizer for
  `.ttf` (`glyf` simple + compound glyphs, `cmap` 4/6/12, `hmtx`, optional
  `kern`), anti-aliased coverage rasterization with glyph caching. Embedded
  default **Hack** Regular + Bold (MIT License, subset) with Latin-1,
  punctuation, arrows, math signs and box drawing; user fonts resolve from
  `assets:` (`type: font` + `@asset`), the `fonts:` registry
  (`family`/`weight`/`asset`), `style.font`, `style.font_family`,
  `style.font_weight`. Text layout measures real font metrics, decodes UTF-8
  codepoints, and falls back to the default font for missing glyphs.
- Native audio muxing: `audio.blood` decodes RIFF/WAVE PCM (8/16/24/32-bit),
  mixes timeline audio clips / project `audio` assets with `gain_db`,
  `fade_in`/`fade_out`, and `mp4.blood` writes a PCM (`sowt`) audio track with
  `tkhd`/`smhd`/`stbl` alongside the H.264 video. New `render --audio FILE`
  override; the intro example timeline now includes its score asset.
- Native H.264/MP4 encoding (`motionblood render --mp4`) implemented in Blood
  (`mp4.blood`): H.264 Constrained Baseline all-IDR stream, 4:2:0, CAVLC,
  Intra16x16 luma/chroma prediction, transform/quantization and an ISO BMFF
  muxer. The `motionblood` binary now has zero runtime dependencies — no
  `ffmpeg` needed for MP4 output.

### Changed
- `render --mp4` no longer shells out to `ffmpeg`; `doctor` reports the native
  encoder, font engine and audio muxer instead of probing for ffmpeg. Audio
  from timeline/project WAV assets is mixed in natively (no external tool).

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
  output; native H.264 MP4 encoding with pinned frame count (no ffmpeg).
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
- Project author credited: Sabin Khanal <sabin.khanal.33@gmail.com>.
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
- No SSAA, video clips, compressed audio codec encoding, or full OpenType shaping (TrueType `.ttf` fonts, including user-supplied fonts, and WAV PCM audio muxing are supported natively).
- Composition-scope `motion_blur`, `displacement_map`, `directional_fade`,
  `rim_light`, `inner_shadow` are validated but not applied.

[1.0.0]: https://github.com/sabine33/MotionBlood/releases/tag/v1.0.0
