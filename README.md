<div align="center">

<img src="docs/assets/banner.svg" alt="MotionBlood — MotionScript video engine written in Blood" width="100%">

# MotionBlood

**Declarative MotionScript video engine written in [Blood](https://github.com/anomalyco/blood) — MotionRust-compatible, deterministic, GPU-free, with native 3D.**

[![Release](https://img.shields.io/github/v/release/sabine33/MotionBlood?color=fb7185&label=release)](https://github.com/sabine33/MotionBlood/releases)
[![CI](https://github.com/sabine33/MotionBlood/actions/workflows/ci.yml/badge.svg)](https://github.com/sabine33/MotionBlood/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-38bdf8.svg)](LICENSE)
[![Schema](https://img.shields.io/badge/schema-motionrust%2Fv1-38bdf8.svg)](#compatibility)
[![Blood](https://img.shields.io/badge/Blood-0.0.25%2B-fb7185.svg)](https://github.com/anomalyco/blood)

</div>

MotionBlood is a **single-binary, deterministic video renderer** driven by one
declarative YAML file (`schema: motionrust/v1`). It is a clean-room fork of the
MotionRust idea written entirely in [Blood](https://github.com/anomalyco/blood):
no GPU, no browser, no Node, no imperative draw code. Compile a project to
typed IR, evaluate it at any timestamp, and rasterize 2D layers, effects,
timelines and a z-buffered native 3D pass on the CPU.

> The engine CLI binary and Blood package are named **`motionboood`**; the
> product/repository is **MotionBlood**.

```console
$ motionboood check examples/demo/video.yaml
OK: MotionBoood Demo (1 compositions, 0 timelines, 0 assets)
$ motionboood render examples/demo/video.yaml --output out --format ppm --mp4
rendered 120 frames to out in 1472ms (~12ms/frame)
wrote out/final.mp4
```

## Why MotionBlood?

- **One file → complete film.** Text, shapes, gradients, patterns, SVG paths,
  images, sprites, components, animations, expressions, effects, timelines,
  camera and 3D meshes/lights all live in one reviewable YAML document.
- **Deterministic by construction.** Identical input produces identical frames
  at every timestamp; no wall-clock state, no GPU variance.
- **Production speed on plain CPUs.** Scanline span rasterization, prebaked
  camera matrices, LUT vignette, prefix-sum blur and cached image decode deliver
  ~10–22 ms/frame at 640×360 on a 2-core VM.
- **Real 3D behind 2D.** Perspective camera, procedural primitives, materials
  (sun/earth/mars/bands/rings/rock/floor), point/directional/ambient lights,
  space sky, threshold bloom and filmic tonemapping.
- **Agent-ready.** Ships a complete [MotionBoood video skill](skills/motionboood-video/SKILL.md)
  with workflow, cheatsheet, cookbook, troubleshooting, 3D guide and full-schema
  sample.
- **MotionRust-compatible.** Real upstream MotionRust projects
  (`graphics-typography`, `full-schema`, `3d-solar-system`) compile and render
  their supported 2D/3D surface out of the box.

## Showcase

<table>
  <tr>
    <td width="50%" align="center"><img src="docs/assets/full-schema.png" alt="MotionBlood full-schema 2D sample" width="100%"><br><sub><b>Full supported 2D schema</b> — gradients, patterns, components, paths, text reveal, effects</sub></td>
    <td width="50%" align="center"><img src="docs/assets/native-3d.png" alt="MotionBlood native 3D orrery" width="100%"><br><sub><b>Native 3D pass</b> — procedural sun, earth, moon, rings, lights, sky and bloom</sub></td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="docs/assets/demo.png" alt="MotionBlood demo frame" width="66%"><br><sub><b>Demo project</b> — camera zoom, gradient orb, expression orbit, animated star, bitmap-font text reveal, vignette + grain</sub></td>
  </tr>
</table>

More runnable projects live in [`examples/`](examples/README.md).

## Quick start

Requires **[Blood](https://github.com/anomalyco/blood) 0.0.25+** and, for
`--mp4`, **`ffmpeg`** on `PATH`.

```bash
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh && sh install.sh
git clone https://github.com/sabine33/MotionBlood.git
cd MotionBlood

blood pkg fetch
blood test
blood build -o motionboood
./motionboood doctor

./motionboood check  examples/demo/video.yaml
./motionboood lint   examples/demo/video.yaml
./motionboood snapshot examples/demo/video.yaml --at "0.5s,2s,3.5s"
./motionboood render examples/demo/video.yaml --output out --format ppm --mp4
```

## Minimal project

```yaml
schema: motionrust/v1
project:
  name: "Hello MotionBlood"
  settings:
    width: 1280
    height: 720
    fps: 30
    duration: 4s
    background: "#0b1020"
    color:
      palette: {ink: "#f8fafc", sky: "#38bdf8"}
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
                  - {offset: 0.0, color: "#fbbf24"}
                  - {offset: 1.0, color: "#fb7185"}
            animations:
              - {property: y, from: 360, to: 300, start: 0s, duration: 4s, easing: ease-in-out, yoyo: true, repeat: infinite}
          - id: title
            type: text
            text: "HELLO MOTIONBLOOD"
            anchor: center
            position: [640, 560]
            text_reveal: {mode: characters, start: 0.3s, duration: 1.2s}
            style: {font_size: 42, color: "$ink", align: center, letter_spacing: 2}
```

```bash
motionboood check  hello.yaml
motionboood render hello.yaml --output out --mp4
```

## CLI

```console
motionboood check    PROJECT [--var k=v ...] [--strict|--permissive]
motionboood info     PROJECT [--var k=v ...]
motionboood assets   PROJECT [--var k=v ...]
motionboood frame    PROJECT [--time 1.5s] [--composition ID|--timeline ID]
                     [--format png|jpg|ppm] [--output out.png] [--var k=v ...]
motionboood render   PROJECT [--output DIR] [--mp4] [--format png|ppm|jpg]
                     [--composition ID|--timeline ID] [--var k=v ...]
motionboood snapshot PROJECT [--composition ID|--timeline ID]
                     [--at "0,1.5s,3s" | --range 0s,4s --samples N]
                     [--output DIR] [--format png|jpg|ppm] [--var k=v ...]
motionboood lint     PROJECT [--strict] [--json] [--var k=v ...]
motionboood doctor   [PROJECT]
motionboood docs     [schema|objects|effects|expressions|variables|camera|3d|lint|cli]
```

- `render` writes deterministic `frame_000000.<ext>` sequences and, with
  `--mp4`, `final.mp4` via `ffmpeg` (`libx264`, `yuv420p`, frame count pinned).
- `--strict` / `--permissive` override `validation:` for unknown-key handling.
- `--var name=value` overrides top-level `variables:` defaults.
- `preview`, `catalog`, `add`, `keyframes` and `--batch` return a clear `MB301`
  diagnostic (not implemented in v1).

## Features

| Area | Capabilities |
| --- | --- |
| **Schema** | `motionrust/v1` only; strict validation (`E001`) with permissive mode (`W001`); clear diagnostics `E000`–`E111`, `W031`, `W090`, `MB114`, `MB201`, `MB301` |
| **2D objects** | `rect`, `rounded-rect`, `circle`, `ellipse`, `line`, `polygon`, `star`, `path` (full SVG flattening incl. arcs), `svg` files, `text`, `image`, `sprite`, `group`, `instance` components |
| **Styling** | Solid/linear/radial gradients, checker/stripes patterns, layered strokes, dash, caps/joins, 14 blend modes, `clip_path` |
| **Text** | Embedded 8×8 bitmap font, intrinsic box measurement, spans, `characters`/`words`/`lines` reveal, curved text-on-path, word wrap, alignment |
| **Animation** | Tweens, keyframes, presets, deterministic expression language (`let`, `fn`, `if/else`, noise, hash, fbm), repeat/yoyo/reverse/delay, add/multiply composition |
| **Easings** | linear, quadratic/cubic in/out/in-out, ease-out-back, bounce-out, smoothstep, cubic-bezier, step, spring, hermite/catmull-rom |
| **Effects** | Gaussian blur, glow, vignette, grain, pixelate, exposure, contrast, hue/saturation, chromatic aberration, wave distortion; per-object shadow/glow |
| **Camera** | 2D zoom/pan/roll with animation tracks; perspective 3D camera with fov, near/far, sky, bloom, exposure |
| **Native 3D** | `mesh` primitives (sphere, box, plane, ring, disc, cylinder, cone, torus, inline), procedural materials, atmosphere/emissive, point/directional/ambient lights, starfield sky, bloom, filmic tonemap |
| **Composition** | Variables + `--var`, palette tokens, `includes:`, components + props, composition `file:`, timeline clips (offset/speed/reverse/loop/ping-pong/hold/freeze), work areas, embedded timelines |
| **Tooling** | `check`, `info`, `assets`, `frame`, `render`, `snapshot`, `lint` (JSON, strict), `doctor`, built-in `docs` |

## Full AI-agent skill

The complete skill lives at [`skills/motionboood-video/`](skills/motionboood-video/SKILL.md)
and is also installed into `.agents/skills/motionboood-video` for local agent
discovery.

| File | What it covers |
| --- | --- |
| [`SKILL.md`](skills/motionboood-video/SKILL.md) | plan-first workflow, CLI contract, coordinate rules, animation/effects/3D rules, verification |
| [`references/cheatsheet.md`](skills/motionboood-video/references/cheatsheet.md) | every supported field, default, allowed-key list, diagnostic |
| [`references/cookbook.md`](skills/motionboood-video/references/cookbook.md) | tested recipes from title cards to 3D orreries |
| [`references/troubleshooting.md`](skills/motionboood-video/references/troubleshooting.md) | diagnostic fixes, lint findings, blank-frame debugging |
| [`references/3d.md`](skills/motionboood-video/references/3d.md) | native 3D camera, primitives, materials, lights, sky, bloom |
| [`references/full-schema-example.yaml`](skills/motionboood-video/references/full-schema-example.yaml) | strict-valid self-contained sample touching the supported schema |

## Examples

| Path | Shows |
| --- | --- |
| [`examples/demo/`](examples/demo/video.yaml) | camera zoom, gradients, star, expression orbit, text reveal, vignette + grain |
| [`examples/timeline/`](examples/timeline/video.yaml) | two compositions cut on a timeline with `work_area` |
| [`examples/full-schema/`](examples/full-schema/video.yaml) | full supported 2D schema + components + variables + assets + 3D composition + timeline |
| [`examples/native-3d/`](examples/native-3d/video.yaml) | self-contained native 3D orrery: sun, earth, moon, rings, floor, sky, bloom, lights |
| [`examples/solar-system/`](examples/solar-system/video.yaml) | 2D procedural solar system |
| [`examples/walking-man/`](examples/walking-man/video.yaml) | FK-rigged procedural walk cycle with parallax |
| [`examples/motu-patlu/`](examples/motu-patlu/video.yaml) · [`motu-patlu-3d/`](examples/motu-patlu-3d/video.yaml) | 2D and 3D character duo walks |
| [`examples/3d-solar-system/`](examples/3d-solar-system/README.md) | run the upstream MotionRust 3D solar-system film through MotionBlood |

All bundled examples pass `motionboood check` and `motionboood lint --strict`.

## Compatibility with MotionRust

Only the latest schema identifier **`motionrust/v1`** is accepted (the old
dual `v1`/`v1.0` alias was removed). Supported and validated:

- root/project/settings, palette tokens, variables, `includes:`, components,
  assets, compositions (`file:`, embedded timelines), layers, 14 blend modes;
- 2D shapes/paths/SVG/text/image/sprite/group/instance, styles, animation
  engine, expression language, easings, 2D camera;
- timelines with offset/speed/reverse/loop/ping-pong/hold/freeze, layer
  filtering, nested timelines, asset/color clips;
- composition effects and per-object shadow/glow;
- native 3D meshes/materials/lights/sky/bloom via `three.blood`.

Diagnosed, not silently wrong:

- `characters`, `physics`, `composition.audio_react` → warning `MB201`, skipped;
- unsupported mesh primitives or malformed mesh/light blocks → `MB114`, skipped;
- composition-scope `motion_blur`, `displacement_map`, `directional_fade`,
  `rim_light`, `inner_shadow` → validated, not applied in v1;
- SSAA, video/audio clips, audio muxing, TTF font shaping → not in v1
  (text uses the embedded bitmap font; image sampling is nearest-neighbour).

## Architecture

```
MotionScript YAML (schema motionrust/v1)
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
main.blood     CLI: check/info/assets/frame/render/snapshot/lint/doctor/docs
        │
        ▼
PNG / JPG / PPM frames  |  ffmpeg libx264 MP4
```

| Source | Role |
| --- | --- |
| [`value.blood`](value.blood) | YAML value tree, variable substitution, includes, unit/colour parsing |
| [`model.blood`](model.blood) | MotionScript → typed IR, validation |
| [`expr.blood`](expr.blood) | easings, expressions, animation/camera evaluation |
| [`render.blood`](render.blood) | CPU rasterizer, text, images, SVG, effects, timelines |
| [`three.blood`](three.blood) | native 3D renderer |
| [`font.blood`](font.blood) | embedded public-domain 8×8 bitmap font |
| [`main.blood`](main.blood) | CLI, lint, snapshot, render orchestration |

## Performance

Measured on a 2-core VM, 640×360 @ 30 fps (120 frames):

| Scene | Per frame |
| --- | --- |
| demo (camera + gradient + star + expression orbit + text, vignette + grain, PNG) | ~22 ms |
| same, `--format ppm` | ~12 ms |
| same without effects, PNG | ~10 ms |

Speed-first choices: polygons flatten once per object-frame, solid fills write
scanline spans directly, strokes rasterize only segment bounding boxes, camera
matrices are baked into object transforms, gradients precompute parameters per
object, grain uses a precomputed 256² tile, vignette a 512-entry LUT, blur is
prefix-sum O(n), and image assets decode once per process.

## Roadmap / limits (v1)

- No `preview`, `catalog`, `add`, `keyframes`, or `--batch` (`MB301`).
- No GPU backend, SSAA, video/audio clips or audio muxing.
- No character rigs, lip-sync, Rapier physics or audio reactivity (`MB201`).
- Text is ASCII bitmap-font rendered (no TTF shaping); images nearest-neighbour.
- 3D materials are procedural approximations of MotionRust's, not bit-identical.

## Contributing

Issues and focused pull requests are welcome — see
[`CONTRIBUTING.md`](CONTRIBUTING.md). Run `blood test`, `blood build -o motionboood`,
and `motionboood check`/`lint` on examples before opening a PR.

## Credits & license

- MotionScript format + `motionrust/v1` schema: the [MotionRust](https://github.com/sabine33/MotionRust) project (MIT).
- Embedded font: public-domain `font8x8_basic` (Daniel Hepper; IBM-derived).
- Language, standard library, `yaml`/`image` packages: [Blood](https://github.com/anomalyco/blood).

Released under the [MIT License](LICENSE). See [`NOTICE.md`](NOTICE.md) for
third-party attribution. **MotionBlood v1.0.0**
