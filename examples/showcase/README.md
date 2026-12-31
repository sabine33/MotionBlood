# MotionBlood Showcase — four 8-second films, one YAML file each (+ native 3D)

Four original shorts built to exercise the upper end of MotionScript:
procedural typography, layered compositing, math-driven motion, camera moves,
vector illustration and synthesized scores. They sit alongside the 10-second
native CPU 3D **Solar System** film in [`../3d-solar-system/`](../3d-solar-system/).

Every film is a single 1280×720, 30 fps, 8-second composition plus a `film`
timeline. There is no footage and no bitmap artwork — only `path`, `circle`,
`ellipse`, `rect`, `text`, gradients, blend modes, effects and expressions.

| # | Film | Folder | What it shows |
| :-: | :-- | :-- | :-- |
| 01 | **Lumen** — a study in light & motion | [`lumen/`](lumen/video.yaml) | Gradient silk bands, screen-blended atmosphere, glossy eclipse orb, orbital rings, serif reveals, camera push, chromatic aberration + grain |
| 02 | **Orbital** — a procedural flyby | [`orbital/`](orbital/video.yaml) | Twinkling stars, nebula glows, mapped orbits, banded ringed gas giant, moon and comet driven by trig expressions, HUD callouts |
| 03 | **Afterglow** — outrun the ordinary | [`afterglow/`](afterglow/video.yaml) | Striped outrun sun, layered mountain ranges, cut-out palms, scrolling perspective grid, vector sports car, chromatic display type |
| 04 | **Wander** — a paper-cut postcard | [`wander/`](wander/video.yaml) | Four-depth parallax valley, snow-capped ranges, river, pines, hiker, hot-air balloon, clouds, birds, paper plane with dotted trail |
| 05 | **The Solar System** — native 3D orrery (10s) | [`../3d-solar-system/`](../3d-solar-system/video.yaml) | Perspective 3D camera, z-buffered procedural planets, Sun, moons, Saturn rings, orbit guides, starfield/nebula, bloom, filmic tonemap and 2D overlays |

## Render any film

```bash
motionblood check examples/showcase/orbital/video.yaml
motionblood lint  examples/showcase/orbital/video.yaml --strict
motionblood snapshot examples/showcase/orbital/video.yaml \
  --composition main --at "1.2s,3.2s,5.2s,6.8s" --output out/orbital-snaps
motionblood render examples/showcase/orbital/video.yaml --composition main \
  --output out/orbital --format ppm --mp4
```

Original synthesized scores live in each film's `assets/*.wav` and are muxed
natively into `final.mp4` (PCM audio track) when you render with `--mp4` —
no ffmpeg needed.

## Fonts

Open fonts are bundled under [`assets/fonts/`](assets/fonts/) with their SIL
Open Font License texts (Instrument Serif, Space Grotesk, Space Mono,
Unbounded). MotionBlood renders them natively via its built-in TrueType
engine; `font: '@serif'`, `@mono`, `@display`, etc. resolve through `assets:`
and the font registry. Without a font, text uses the embedded MIT Hack
default.

## Regenerating projects and scores

The committed `video.yaml` files are readable and safe to edit by hand; the
generators exist so math-heavy sections are reproducible:

```bash
python3 examples/showcase/lumen/generate.py
python3 examples/showcase/orbital/generate.py
python3 examples/showcase/afterglow/generate.py
python3 examples/showcase/wander/generate.py
python3 examples/showcase/make_soundtracks.py
```
