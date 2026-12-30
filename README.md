# MotionBoood

**MotionRust-compatible YAML → video, rewritten in [Blood](https://github.com/anomalyco/blood).**

MotionBoood is a fork of the MotionRust idea — not the MotionRust codebase.
It reads the same declarative MotionScript files (`schema: motionrust/v1`,
YAML or JSON-shaped YAML) and renders deterministic PNG frames / MP4 with a
single native binary: no GPU, no browser, no Node. The engine is written
entirely in Blood (`value.blood`, `model.blood`, `expr.blood`, `render.blood`,
`font.blood`, `main.blood`, ~5k lines), using Blood's own `yaml` and `image`
packages.

```console
$ motionboood check examples/demo/video.yaml
OK: MotionBoood Demo (1 compositions, 0 timelines, 0 assets)
$ motionboood render examples/demo/video.yaml --output out --mp4
rendered 120 frames to out in 2707ms (~22ms/frame)
wrote out/final.mp4
```

Real MotionRust projects run as-is: the upstream `graphics-typography`
showcase and the `full-schema` sample both pass `check` (full-schema with
honest `MB114`/`MB201` warnings for the 3D/character/physics surface it
declares but v1 doesn't render).

## Build

Requires Blood 0.0.25+ and, for `--mp4`, `ffmpeg` on PATH.

```bash
blood pkg fetch
blood test
blood build -o motionboood
./motionboood doctor
```

## Use

```console
motionboood check    PROJECT [--var k=v ...] [--strict|--permissive]
motionboood info     PROJECT
motionboood assets   PROJECT
motionboood frame    PROJECT [--time 1.5s] [--composition ID|--timeline ID] [--output out.png]
motionboood render   PROJECT [--output DIR] [--mp4] [--format png|ppm] [--var k=v ...]
motionboood snapshot PROJECT [--at "0,1.5s,3s" | --range 0s,4s --samples N] [--output DIR] [--format png|jpg]
motionboood lint     PROJECT [--strict] [--json]
motionboood doctor   [PROJECT]
motionboood docs     [schema|expressions|variables|camera|lint|3d]
```

`render` writes `frame_000000.png` … (or `.ppm` with `--format ppm`, the
fast path when ffmpeg will encode the MP4 anyway) and, with `--mp4`,
`final.mp4` via an in-process ffmpeg subprocess. Frames are reused-image-
cache aware: image assets decode once per process.

## Compatibility with MotionRust (`motionrust/v1`)

Supported:

- Root/project/settings, palettes (`$token`), `variables:` + `${name}`
  substitution (per-scalar, after parse — comments are safe), `--var`,
  `includes:` (assets/fonts/components/compositions/timelines merge).
- Compositions (inline, `file:`, comp-local `assets/fonts/components/
  palette`, embedded `timeline:`), layers (order/opacity/blend), timelines
  (clips, offset/speed/reverse/loop/ping-pong/hold/freeze_frame, work_area).
- Objects: `rect`, `rounded-rect`, `circle`, `ellipse`, `line`, `polygon`,
  `star`, `path` (full SVG path flattening incl. arcs), `svg` (subset:
  path/rect/circle/ellipse/polygon/polyline/line documents), `text`
  (spans, reveal characters/words/lines, text-on-path, wrap, align),
  `image`, `sprite` (basic frame cycling), `group`, `instance` components
  (`{{param}}` substitution incl. timing expressions).
- Styles: solid/linear/radial gradients, checker/stripes patterns, stroke
  passes (`strokes:`), dash, caps/joins approximated by segment distance.
- Animation: tweens, keyframes, presets (fade/slide/pop/pulse/spin/
  bounce-in/shake), repeat/yoyo/reverse/delay, add/multiply composition,
  and the full expression language (`let`, `fn`, `if/else`, ternary,
  blocks, `hash/noise/fbm` deterministic builtins).
- Easings: linear, ease-in/out/in-out (+cubic), smoothstep, cubic-bezier,
  step, spring, hermite/catmull-rom (smoothstep approximation).
- 2D camera: zoom/target/position/rotation + `camera.animate`.
- Native 3D (subset): `projection: perspective` camera (animated
  position/target/fov), `mesh` primitives (sphere/ring/box/plane/disc/
  cylinder/cone/torus/inline), procedural materials (sun/earth/mars/bands
  with storm spot/noise/rock/rings + atmosphere rim + emissive), point/
  directional/ambient lights, space/stars sky, threshold bloom, filmic
  tone mapping. Z-buffered, behind the 2D pass. The upstream
  `3d-solar-system` film renders with this pass.
- Effects: gaussian blur (separable prefix-sum box), vignette, grain,
  pixelate, exposure, contrast, hue/saturation, chromatic aberration,
  wave distortion, glow; per-object drop/soft shadow + glow.
- 14 blend modes.

Not in v1 (diagnosed, not silently wrong):

- SSAA supersampling (rendered at 1×), video/audio clips, and exact
  upstream procedural-texture parity (materials are close procedural
  approximations, not bit-identical).
- Characters/rigs, lip-sync, Rapier physics, `audio_react`, audio mixing —
  warning `MB201`.
- `preview`, `catalog`, `add`, `--batch` — `MB301`.
- Composition-scope `motion_blur`, `displacement_map`, `directional_fade`,
  `rim_light`, `inner_shadow` effects.

Validation mirrors MotionRust: strict unknown-key rejection (`E001`),
missing effect params (`E090`), unknown variables (`E110`), bad camera
zoom (`E111`), unknown components (`E030`), missing required props (`E032`).

Known divergences:

- Text uses an embedded public-domain 8×8 bitmap font (no TTF shaping;
  `style.font` is accepted and ignored geometrically).
- Group `scale` propagates to child offsets (MotionRust has a quirk where
  it doesn't — use the camera for zooms).
- Per-object effects beyond shadow/glow are ignored; image sampling is
  nearest-neighbour (chosen for speed).

## Performance notes

Speed-first rasterizer: shapes flatten to polygons once per object-frame,
fills are scanline span writes (solid spans never touch the paint path),
strokes rasterize only segment bounding boxes, the camera transform is
baked into object matrices (no warp pass), gradients precompute their
parameters once per object, grain is a precomputed 256² tile, vignette is
a 512-entry squared-distance LUT, blur is prefix-sum O(n) for any radius.

Measured on a 2-core VM, 640×360 @ 30 fps (120 frames):

| scene | per frame |
| --- | --- |
| demo (camera + gradient + star + expression orbit + text, vignette+grain PNG) | ~22 ms |
| same, `--format ppm` | ~13 ms |
| same without effects, PNG | ~10 ms |

## Layout

| file | role |
| --- | --- |
| `value.blood` | YAML → owned value tree, `${var}` substitution, includes merge, colour/time/length parsing |
| `model.blood` | MotionScript → typed IR + strict validation |
| `expr.blood` | easings, expression interpreter, animation evaluation |
| `render.blood` | scanline rasterizer, shapes/text/image/SVG, effects, timelines |
| `three.blood` | native 3D pass: tessellation, materials, lights, z-buffer, sky, bloom |
| `font.blood` | embedded 8×8 bitmap font (public domain) |
| `main.blood` | CLI (`check/info/assets/frame/render/snapshot/lint/doctor/docs`) |

## Credits

- MotionScript format + `motionrust/v1` schema: the MotionRust project (MIT).
- Embedded font: public-domain `font8x8_basic` (Daniel Hepper; IBM-derived).
- Blood standard library + `yaml`/`image` packages: the Blood project.

MIT (see `LICENSE`).
