<div align="center">

<img src="docs/assets/banner.svg" alt="Motionblood — Declarative YAML Video-as-Code Engine Built on Blood" width="100%">

# Motionblood — Declarative YAML Video-as-Code Engine Built on Blood

**Turn version-controlled YAML specs into deterministic MP4s at native Blood speed.**

**Also a fast video rendering engine made with Blood** — 2D motion graphics, VFX, timelines and native 3D, GPU-free.

[![Release](https://img.shields.io/github/v/release/sabine33/MotionBlood?color=ff2442&label=release)](https://github.com/sabine33/MotionBlood/releases)
[![CI](https://img.shields.io/github/actions/workflow/status/sabine33/MotionBlood/ci.yml?branch=main&color=ff2442)](https://github.com/sabine33/MotionBlood/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-ff2442.svg)](LICENSE)
[![Schema](https://img.shields.io/badge/schema-motionblood%2Fv1-ff2442.svg)](#schema--compatibility)
[![Blood](https://img.shields.io/badge/Blood-0.0.25%2B-ff5c73.svg)](https://github.com/anomalyco/blood)
[![AI Agent Skill](https://img.shields.io/badge/AI%20agent%20skill-motionblood--video-ff2442.svg)](https://github.com/sabine33/motionblood-video)
[![Website](https://img.shields.io/badge/website-motionblood.vercel.app-ff2442.svg)](https://motionblood.vercel.app)

### ▶ [Watch the 30-second intro film](examples/intro/intro.mp4)

<a href="examples/intro/intro.mp4"><img src="docs/assets/intro-poster.jpg" alt="MotionBlood 30-second intro film — play video" width="86%"></a>

<sub>30s · horizontal 1280×720 · authored in one YAML file · rendered by MotionBlood itself · Speechify voiceover + original SFX/VFX</sub>

</div>

---

**MotionBlood** is a **declarative YAML video-as-code engine built on
[Blood](https://github.com/anomalyco/blood)**. It turns version-controlled
YAML specs into deterministic PNG frames, MP4s and a native CPU 3D pass — no
GPU, no browser, no Node, no imperative draw code. Compile one `video.yaml`
(`schema: motionblood/v1`) to typed IR, evaluate it at any timestamp, and
rasterize 2D layers, kinetic text, VFX, timelines, camera moves and a
z-buffered native 3D scene in milliseconds on plain CPUs.

```console
$ motionblood check examples/demo/video.yaml
OK: MotionBlood Demo (1 compositions, 0 timelines, 0 assets)
$ motionblood render examples/demo/video.yaml --output out --format ppm --mp4
rendered 120 frames to out in 1472ms (~12ms/frame)
wrote out/final.mp4
```

## Why MotionBlood?

- **Video-as-code.** Text, shapes, gradients, patterns, SVG paths, images,
  sprites, components, animations, expressions, VFX, timelines, camera and 3D
  meshes/lights all live in one reviewable, version-controlled YAML file.
- **Deterministic by construction.** Identical input produces identical frames
  at every timestamp; no wall-clock state, no GPU variance.
- **Native Blood speed on plain CPUs.** Scanline span rasterization, prebaked
  camera matrices, LUT vignette, prefix-sum blur and cached image decode deliver
  ~10–22 ms/frame at 640×360 on a 2-core VM.
- **Real fonts, native.** Anti-aliased TrueType rendering with an embedded MIT
  Hack default and support for user `.ttf` fonts via `fonts:` / `assets` /
  `style.font` (no browser, no system font dependency).
- **Real 3D behind 2D.** Perspective camera, procedural primitives, materials
  (sun/earth/mars/bands/rings/rock/floor), point/directional/ambient lights,
  space sky, threshold bloom and filmic tonemapping.
- **Built for AI agents.** Ships a complete installable
  [MotionBlood agent skill](https://github.com/sabine33/motionblood-video)
  (`motionblood-video`, auto-synced from `skills/motionblood-video`) with
  workflow, cheatsheet, cookbook, troubleshooting, 3D guide and full-schema sample.
- **One schema, strict diagnostics.** `motionblood/v1` across 2D, VFX,
  timelines, camera and native 3D, with strict validation, permissive mode and
  actionable `E###` / `MB###` diagnostics.

## MotionBlood vs HyperFrames vs Remotion

| | **MotionBlood** | **HyperFrames** | **Remotion** |
| --- | --- | --- | --- |
| **Authoring model** | Declarative YAML (`schema: motionblood/v1`) — video-as-code | HTML + CSS + JS timelines (GSAP) | React / TypeScript components |
| **Engine** | Native CPU rasterizer + native 3D pass + native H.264/MP4 encoder written in **Blood** | HTML rendered frame-by-frame in a headless browser (Chromium), FFmpeg encode | React rendered frame-by-frame in headless Chromium, FFmpeg encode |
| **Runtime dependencies** | Single `motionblood` binary — MP4 encoded natively, **no ffmpeg** | Node.js + browser + FFmpeg | Node.js + Chromium + FFmpeg |
| **GPU / browser required** | No GPU, no browser, no Node runtime | Headless browser required | Headless browser required |
| **Native 3D** | Built in: perspective camera, procedural meshes/materials, lights, starfield sky, bloom, filmic tonemap | Via HTML / WebGL / Three.js inside the page | Via Three.js / WebGL React components |
| **Performance profile** | ~10–22 ms/frame at 640×360 on a 2-core CPU; render + native MP4 encode ~32 ms/frame | Browser launch + per-frame seek/capture overhead | Browser launch + per-frame React render/capture overhead |
| **Determinism** | Deterministic CPU evaluation & rasterization | Deterministic paused-timeline frame seeking | Deterministic frame-based rendering |
| **AI-agent workflow** | Installable [`motionblood-video` skill](https://github.com/sabine33/motionblood-video) with cheatsheet, cookbook, 3D guide, diagnostics | Agent skill + CLI | Agent guidance / TypeScript docs |
| **Templates / reuse** | YAML components, variables, `includes:` | HTML sub-compositions, registry blocks | React components & props |
| **License** | **MIT** | Apache-2.0 | Remotion License (company license for larger teams) |

**When to pick MotionBlood:** you want version-controlled YAML, deterministic CPU rendering, native 3D, a fast single binary and an MIT-licensed engine that AI agents can drive end-to-end.

## Showcase

Four original 8-second 2D design films, each a single YAML file with a
synthesized score, plus the 10-second native CPU 3D **Solar System** film.

<table width="100%">
  <tr>
    <td width="50%" align="center"><img src="docs/assets/showcase-lumen.jpg" alt="Lumen — gradient silk ribbons, glowing eclipse orb and serif typography" width="100%"><br><sub><b>Lumen</b> — gradient light, blend modes &amp; serif type</sub></td>
    <td width="50%" align="center"><img src="docs/assets/showcase-orbital.jpg" alt="Orbital — procedural space flyby with ringed gas giant, moon and comet" width="100%"><br><sub><b>Orbital</b> — a procedural space flyby</sub></td>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="docs/assets/showcase-afterglow.jpg" alt="Afterglow — synthwave sunset drive with striped sun, palms, grid and sports car" width="100%"><br><sub><b>Afterglow</b> — outrun sun, scrolling grid &amp; vector car</sub></td>
    <td width="50%" align="center"><img src="docs/assets/showcase-wander.jpg" alt="Wander — paper-cut travel postcard with mountains, balloon and paper plane" width="100%"><br><sub><b>Wander</b> — a paper-cut parallax postcard</sub></td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="docs/assets/showcase-solar-system.jpg" alt="The Solar System — native 3D orrery" width="72%"><br><sub><b>The Solar System</b> — native CPU 3D: procedural planets, point-light Sun, rings, starfield, bloom</sub></td>
  </tr>
</table>

More runnable projects live in [`examples/`](examples/README.md).

## Quick start

Requires **[Blood](https://github.com/anomalyco/blood) 0.0.25+** to build.
The built `motionblood` binary has **zero runtime dependencies**: PNG/JPG/PPM
frames and H.264/MP4 (`--mp4`) are produced natively — no `ffmpeg` needed.

```bash
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh && sh install.sh
git clone https://github.com/sabine33/MotionBlood.git
cd MotionBlood

blood pkg fetch
blood test
blood build -o motionblood
./motionblood doctor

./motionblood check  examples/demo/video.yaml
./motionblood lint   examples/demo/video.yaml
./motionblood snapshot examples/demo/video.yaml --at "0.5s,2s,3.5s"
./motionblood render examples/demo/video.yaml --output out --format ppm --mp4
```

## Minimal project

```yaml
schema: motionblood/v1
project:
  name: "Hello MotionBlood"
  settings:
    width: 1280
    height: 720
    fps: 30
    duration: 4s
    background: "#0b1020"
    color:
      palette: {ink: "#f8fafc", red: "#ff2442", pink: "#ffd6dc"}
compositions:
  - id: main
    camera:
      animate:
        - {property: camera.zoom, from: 1.0, to: 1.08, start: 0s, duration: 4s, easing: ease-in-out}
    layers:
      - id: stage
        objects:
          - id: orb
            type: circle
            anchor: center
            position: [640, 360]
            size: [160, 160]
            style:
              gradient:
                type: radial
                stops:
                  - {offset: 0.0, color: "#ff5c73"}
                  - {offset: 1.0, color: "#ff2442"}
            animations:
              - {property: y, from: 360, to: 300, start: 0s, duration: 4s, easing: ease-in-out, yoyo: true, repeat: infinite}
          - id: title
            type: text
            text: "HELLO MOTIONBLOOD"
            anchor: center
            position: [640, 560]
            text_reveal: {mode: characters, start: 0.3s, duration: 1.2s}
            style: {font_size: 42, color: "$red", align: center, letter_spacing: 2}
```

```bash
motionblood check  hello.yaml
motionblood render hello.yaml --output out --mp4
```

## CLI

```console
motionblood check    PROJECT [--var k=v ...] [--strict|--permissive]
motionblood info     PROJECT [--var k=v ...]
motionblood assets   PROJECT [--var k=v ...]
motionblood frame    PROJECT [--time 1.5s] [--composition ID|--timeline ID]
                     [--format png|jpg|ppm] [--output out.png] [--var k=v ...]
motionblood render   PROJECT [--output DIR] [--mp4] [--format png|ppm|jpg]
                     [--audio FILE] [--composition ID|--timeline ID] [--var k=v ...]
motionblood snapshot PROJECT [--composition ID|--timeline ID]
                     [--at "0,1.5s,3s" | --range 0s,4s --samples N]
                     [--output DIR] [--format png|jpg|ppm] [--var k=v ...]
motionblood lint     PROJECT [--strict] [--json] [--var k=v ...]
motionblood doctor   [PROJECT]
motionblood docs     [schema|objects|effects|expressions|variables|camera|3d|lint|cli]
```

- `render` writes deterministic `frame_000000.<ext>` sequences and, with
  `--mp4`, `final.mp4` via the built-in H.264 encoder (Constrained Baseline,
  `yuv420p`, CAVLC, Intra16x16 IDR every frame, BT.601 limited range; square
  all-I stream, odd canvas sizes round up to even) plus native audio muxing:
  WAV PCM audio from the active timeline's audio clips, the project's `audio`
  asset (or `--audio FILE`) is mixed and written as a PCM `sowt` track in the
  MP4 — no ffmpeg required.
- `--strict` / `--permissive` override `validation:` for unknown-key handling.
- `--var name=value` overrides top-level `variables:` defaults.
- `preview`, `catalog`, `add`, `keyframes` and `--batch` return a clear `MB301`
  diagnostic (not implemented in v1).

## Features

| Area | Capabilities |
| --- | --- |
| **Schema** | `motionblood/v1` only; strict validation (`E001`) with permissive mode (`W001`); clear diagnostics `E000`–`E111`, `W031`, `W090`, `MB114`, `MB201`, `MB301` |
| **2D objects** | `rect`, `rounded-rect`, `circle`, `ellipse`, `line`, `polygon`, `star`, `path` (full SVG flattening incl. arcs), `svg` files, `text`, `image`, `sprite`, `group`, `instance` components |
| **Styling** | Solid/linear/radial gradients, checker/stripes patterns, layered strokes, dash, caps/joins, 14 blend modes, `clip_path` |
| **Text & fonts** | Native TrueType engine (no libraries): embedded **Hack** (MIT) default + bold, or any user `.ttf` via `fonts:` registry / `assets` (`type: font`) / `style.font` / `font_family` + `font_weight`; anti-aliased vector rasterization, kerning, Unicode (Latin-1/punctuation/etc.), intrinsic metric measurement, spans, reveal, curved text-on-path, wrap, alignment |
| **Animation** | Tweens, keyframes, presets, deterministic expression language (`let`, `fn`, `if/else`, noise, hash, fbm), repeat/yoyo/reverse/delay, add/multiply composition |
| **Easings** | linear, quadratic/cubic in/out/in-out, ease-out-back, bounce-out, smoothstep, cubic-bezier, step, spring, hermite/catmull-rom |
| **Effects** | Gaussian blur, glow, vignette, grain, pixelate, exposure, contrast, hue/saturation, chromatic aberration, wave distortion; per-object shadow/glow |
| **Camera** | 2D zoom/pan/roll with animation tracks; perspective 3D camera with fov, near/far, sky, bloom, exposure |
| **Native 3D** | `mesh` primitives (sphere, box, plane, ring, disc, cylinder, cone, torus, inline), procedural materials, atmosphere/emissive, point/directional/ambient lights, starfield sky, bloom, filmic tonemap |
| **Composition** | Variables + `--var`, palette tokens, `includes:`, components + props, composition `file:`, timeline clips (offset/speed/reverse/loop/ping-pong/hold/freeze), work areas, embedded timelines |
| **Audio** | Native WAV PCM decode (8/16/24/32-bit, mono/multi-channel), timeline/asset mixing, gain/fade metadata, 48 kHz-safe nearest resampling, muxed into MP4 as `sowt` PCM — no ffmpeg |
| **Tooling** | `check`, `info`, `assets`, `frame`, `render`, `snapshot`, `lint` (JSON, strict), `doctor`, built-in `docs` |

## Website

Live at **[motionblood.vercel.app](https://motionblood.vercel.app)** — a dynamic
Next.js site featuring the AI-skill install as the primary hero action, the
30-second intro film, searchable Made with MotionBlood examples, tutorial
pages, docs, sitemap, robots, JSON-LD and dynamic Open Graph image. The site
source lives in a separate private repository and deploys to Vercel via CI/CD.

## Full AI-agent skill

The complete skill lives at [`skills/motionblood-video/`](skills/motionblood-video/SKILL.md)
and is auto-synced to the public installable repo
[**sabine33/motionblood-video**](https://github.com/sabine33/motionblood-video)
for AI agents (OpenCode, Claude Code, Codex, Cursor, Gemini CLI). Install in
one command:

```bash
npx skills add sabine33/motionblood-video
```

| File | What it covers |
| --- | --- |
| [`SKILL.md`](skills/motionblood-video/SKILL.md) | plan-first workflow, CLI contract, coordinate rules, animation/effects/3D rules, verification |
| [`references/cheatsheet.md`](skills/motionblood-video/references/cheatsheet.md) | every supported field, default, allowed-key list, diagnostic |
| [`references/cookbook.md`](skills/motionblood-video/references/cookbook.md) | tested recipes from title cards to 3D orreries |
| [`references/troubleshooting.md`](skills/motionblood-video/references/troubleshooting.md) | diagnostic fixes, lint findings, blank-frame debugging |
| [`references/3d.md`](skills/motionblood-video/references/3d.md) | native 3D camera, primitives, materials, lights, sky, bloom |
| [`references/full-schema-example.yaml`](skills/motionblood-video/references/full-schema-example.yaml) | strict-valid self-contained sample touching the supported schema |

## Examples

| Path | Shows |
| --- | --- |
| [`examples/intro/`](examples/intro/video.yaml) | 30s launch film rendered with MotionBlood: 5 scenes, 3D, VFX, Speechify voiceover + generated SFX |
| [`examples/showcase/lumen/`](examples/showcase/lumen/video.yaml) | 8s light & motion film — gradient ribbons, eclipse orb, serif reveals |
| [`examples/showcase/orbital/`](examples/showcase/orbital/video.yaml) | 8s procedural space flyby — nebula, gas giant, moons, comet |
| [`examples/showcase/afterglow/`](examples/showcase/afterglow/video.yaml) | 8s synthwave sunset — striped sun, palms, scrolling grid, vector car |
| [`examples/showcase/wander/`](examples/showcase/wander/video.yaml) | 8s paper-cut postcard — parallax valley, balloon, birds, paper plane |
| [`examples/3d-solar-system/`](examples/3d-solar-system/video.yaml) | native CPU 3D solar system with four compositions |
| [`examples/graphics-typography/`](examples/graphics-typography/video.yaml) | vector shapes, gradients, patterns, SVG, morphing, rich typography |
| [`examples/full-schema/`](examples/full-schema/video.yaml) | full supported 2D schema + components + variables + assets + 3D composition + timeline |
| [`examples/native-3d/`](examples/native-3d/video.yaml) | self-contained native 3D orrery: sun, earth, moon, rings, floor, sky, bloom, lights |
| [`examples/demo/`](examples/demo/video.yaml) | camera zoom, gradients, star, expression orbit, text reveal, vignette + grain |
| [`examples/timeline/`](examples/timeline/video.yaml) | two compositions cut on a timeline with `work_area` |
| [`examples/solar-system/`](examples/solar-system/video.yaml) | 2D procedural solar system |
| [`examples/walking-man/`](examples/walking-man/video.yaml) · [`examples/motu-patlu/`](examples/motu-patlu/video.yaml) · [`motu-patlu-3d/`](examples/motu-patlu-3d/video.yaml) | rigged character walks (2D and 3D) |

All bundled examples pass `motionblood check` and `motionblood lint --strict`.

## Schema & compatibility

Only the schema identifier **`motionblood/v1`** is accepted (single v1 schema).
Supported and validated:

- root/project/settings, palette tokens, variables, `includes:`, components,
  assets, compositions (`file:`, embedded timelines), layers, 14 blend modes;
- 2D shapes/paths/SVG/text/image/sprite/group/instance, styles, animation
  engine, expression language, easings, 2D camera;
- timelines with offset/speed/reverse/loop/ping-pong/hold/freeze, layer
  filtering, nested timelines, asset/color/audio clips; native WAV audio muxing;
- composition effects and per-object shadow/glow;
- native 3D meshes/materials/lights/sky/bloom via `three.blood`.

Diagnosed, not silently wrong:

- `characters`, `physics`, `composition.audio_react` → warning `MB201`, skipped;
- unsupported mesh primitives or malformed mesh/light blocks → `MB114`, skipped;
- composition-scope `motion_blur`, `displacement_map`, `directional_fade`,
  `rim_light`, `inner_shadow` → validated, not applied in v1;
- SSAA, video clips, effects like `motion_blur` at composition scope, and
  advanced OpenType shaping (ligatures/GPOS kerning; basic `kern` is supported)
  → not in v1. TrueType `.ttf` fonts are rendered natively (user fonts and the
  embedded MIT Hack default); image sampling is nearest-neighbour.

## Architecture

```
MotionScript YAML (schema motionblood/v1)
        │
        ▼
value.blood    YAML → owned value tree, ${var} substitution, includes merge, colour/time/length parsing
        │
        ▼
model.blood    typed IR + strict/permissive validation (E001/E090/E110/E111…)
        │
        ▼
expr.blood     easings, expression VM, animation evaluation, camera evaluation
        │
        ▼
render.blood   scanline CPU rasterizer: shapes/text/image/SVG, effects, timelines
three.blood    native 3D pass: tessellation, procedural materials, lights, z-buffer, sky, bloom
        │
        ▼
font.blood     native TrueType parser + AA glyph rasterizer + embedded Hack (MIT)
audio.blood    WAV PCM decoder + clip mixer
mp4.blood      native H.264 encoder + audio muxer + ISO BMFF/MP4 writer
        │
        ▼
main.blood     CLI: check/info/assets/frame/render/snapshot/lint/doctor/docs
        │
        ▼
PNG / JPG / PPM frames  |  native H.264 + PCM audio MP4
```

| Source | Role |
| --- | --- |
| [`value.blood`](value.blood) | YAML value tree, variable substitution, includes, unit/colour parsing |
| [`model.blood`](model.blood) | MotionScript → typed IR, validation |
| [`expr.blood`](expr.blood) | easings, expressions, animation/camera evaluation |
| [`render.blood`](render.blood) | CPU rasterizer, text, images, SVG, effects, timelines |
| [`three.blood`](three.blood) | native 3D renderer |
| [`font.blood`](font.blood) | native TrueType parser/rasterizer, embedded Hack (MIT) default font |
| [`audio.blood`](audio.blood) | native WAV PCM decode/mixing for MP4 audio tracks |
| [`mp4.blood`](mp4.blood) | native H.264 Constrained Baseline encoder + audio/MP4 muxer (no ffmpeg) |
| [`main.blood`](main.blood) | CLI, lint, snapshot, render orchestration |

## Performance

Measured on a 2-core VM, 640×360 @ 30 fps (120 frames):

| Scene | Per frame |
| --- | --- |
| demo (camera + gradient + star + expression orbit + text, vignette + grain, PNG) | ~22 ms |
| same, `--format ppm` | ~12 ms |
| same without effects, PNG | ~10 ms |
| same, `--format ppm --mp4` (render + native H.264 encode + MP4 write) | ~32 ms |

Native MP4 output is H.264 Constrained Baseline (`yuv420p`, every frame an
IDR) plus optional PCM (`sowt`) audio from timeline/asset WAV clips. Example:
`examples/demo` (120 frames, 640×360 @ 30 fps) encodes to a ~1.0 MB
`final.mp4` at ~34 dB PSNR with no external tools.

Speed-first choices: polygons flatten once per object-frame, solid fills write
scanline spans directly, strokes rasterize only segment bounding boxes, camera
matrices are baked into object transforms, gradients precompute parameters per
object, grain uses a precomputed 256² tile, vignette a 512-entry LUT, blur is
prefix-sum O(n), and image assets decode once per process.

## Roadmap / limits (v1)

- No `preview`, `catalog`, `add`, `keyframes`, or `--batch` (`MB301`).
- No GPU backend, SSAA or video clips (images/sprites/audio are supported).
- No character rigs, lip-sync, Rapier physics or audio reactivity (`MB201`).
- Fonts: TrueType `.ttf` (glyf + cmap 4/12) with `kern`; OpenType CFF/OTF,
  WOFF/TTC and full shaping/ligatures are not supported. Embedded default is
  Hack (MIT), subset to Latin-1, punctuation, arrows, math signs and box
  drawing; user fonts can be any TrueType `.ttf` with Latin/Unicode coverage.
- Audio: WAV PCM (8/16/24/32-bit) mixed into MP4 as PCM `sowt`; compressed
  audio codecs (AAC/MP3/Opus) encode/passthrough is not built in.
- Images use nearest-neighbour sampling.
- 3D materials are procedural approximations, not bit-identical across renderers.

## Contributing

Issues and focused pull requests are welcome — see
[`CONTRIBUTING.md`](CONTRIBUTING.md). Run `blood test`, `blood build -o motionblood`,
and `motionblood check`/`lint` on examples before opening a PR.

## Author & contributors

MotionBlood is created and maintained by **Sabin Khanal**
([@sabine33](https://github.com/sabine33), [sabin.khanal.33@gmail.com](mailto:sabin.khanal.33@gmail.com)).
See [`CONTRIBUTORS.md`](CONTRIBUTORS.md) for the contributor list.

## Credits & license

- Embedded default font: **Hack** (MIT License, Source Foundry Authors; subset of Hack Regular + Bold) — see [`licenses/Hack-LICENSE.md`](licenses/Hack-LICENSE.md).
- Language, standard library, `yaml`/`image` packages: [Blood](https://github.com/anomalyco/blood).
- Engine, MotionScript schema `motionblood/v1`, examples and skill: Sabin Khanal and MotionBlood contributors (MIT) — see [`CONTRIBUTORS.md`](CONTRIBUTORS.md).

**Topics:** `blood-lang` · `video-as-code` · `yaml` · `video-rendering` · `cli` · `motion-graphics` · `ai-agents` · `deterministic-video`

Released under the [MIT License](LICENSE). See [`NOTICE.md`](NOTICE.md) for
third-party attribution. **MotionBlood v1.0.0**
