# MotionBlood Examples

Every example is a complete MotionScript project (`schema: motionblood/v1`)
that you can validate, lint, snapshot and render with the `motionblood` CLI.

```bash
# Validate everything
for f in examples/*/video.yaml examples/showcase/*/video.yaml; do
  motionblood check "$f"
  motionblood lint  "$f" --strict
done
```

## 30-second intro film

[`intro/`](intro/) is the MotionBlood launch film: **1280×720, 30 fps, 30 s**,
authored entirely in [`intro/video.yaml`](intro/video.yaml) and rendered by
MotionBlood itself, with a Speechify voiceover (Carter), synthesized SFX and
a custom red-focused VFX design.

```bash
motionblood render examples/intro/video.yaml --timeline film \
  --output out/intro --format ppm --mp4
ffmpeg -y -i out/intro/final.mp4 -i examples/intro/assets/intro_audio.wav \
  -c:v copy -c:a aac -b:a 192k -shortest out/intro/intro.mp4
```

The rendered film lives at [`intro/intro.mp4`](intro/intro.mp4); the full
voice script, SFX generator and audio mix script are in `examples/intro/`.

## Showcase films

Four original 8-second 2D shorts with synthesized scores, each a single YAML
file, plus the 10-second native CPU 3D **Solar System** film.

<table width="100%">
  <tr>
    <td width="50%" valign="top" align="center">
      <img src="../docs/assets/showcase-lumen.jpg" alt="Lumen — gradient silk ribbons, glowing eclipse orb and serif typography" width="100%"><br>
      <strong>Lumen</strong> — gradient light, blend modes &amp; serif type
    </td>
    <td width="50%" valign="top" align="center">
      <img src="../docs/assets/showcase-orbital.jpg" alt="Orbital — procedural space flyby with ringed gas giant, moon and comet" width="100%"><br>
      <strong>Orbital</strong> — a procedural space flyby
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center">
      <img src="../docs/assets/showcase-afterglow.jpg" alt="Afterglow — synthwave sunset drive with striped sun, palms, perspective grid and sports car" width="100%"><br>
      <strong>Afterglow</strong> — outrun sun, scrolling grid &amp; vector car
    </td>
    <td width="50%" valign="top" align="center">
      <img src="../docs/assets/showcase-wander.jpg" alt="Wander — paper-cut travel postcard with mountains, balloon and paper plane" width="100%"><br>
      <strong>Wander</strong> — a paper-cut parallax postcard
    </td>
  </tr>
  <tr>
    <td colspan="2" width="100%" valign="top" align="center">
      <img src="../docs/assets/showcase-solar-system.jpg" alt="The Solar System — native 3D orrery with Sun, planets, moons and Saturn's rings" width="70%"><br>
      <strong>The Solar System</strong> — native CPU 3D: procedural planets, point-light Sun, Saturn's rings, starfield, bloom
    </td>
  </tr>
</table>

| Film | Folder | What it shows |
| :-- | :-- | :-- |
| **Lumen** — a study in light & motion | [`showcase/lumen/`](showcase/lumen/video.yaml) | Gradient silk bands, screen-blended atmosphere, glossy eclipse orb, orbital rings, serif reveals, camera push, chromatic aberration + grain |
| **Orbital** — a procedural flyby | [`showcase/orbital/`](showcase/orbital/video.yaml) | Twinkling stars, nebula glows, mapped orbits, banded ringed gas giant, moon and comet driven by trig expressions, HUD callouts |
| **Afterglow** — outrun the ordinary | [`showcase/afterglow/`](showcase/afterglow/video.yaml) | Striped outrun sun, layered mountain ranges, cut-out palms, scrolling perspective grid, vector sports car, chromatic display type |
| **Wander** — a paper-cut postcard | [`showcase/wander/`](showcase/wander/video.yaml) | Four-depth parallax valley, snow-capped ranges, river, pines, hiker, hot-air balloon, clouds, birds, paper plane with dotted trail |
| **The Solar System** — native 3D orrery | [`3d-solar-system/`](3d-solar-system/video.yaml) | Perspective 3D camera, z-buffered procedural planets, Sun, moons, Saturn's rings, orbit guides, starfield, bloom, filmic tonemap, 2D overlays |

```bash
# Check + lint a film
motionblood check examples/showcase/orbital/video.yaml
motionblood lint  examples/showcase/orbital/video.yaml --strict

# Review stills
motionblood snapshot examples/showcase/orbital/video.yaml \
  --composition main --at "1.2s,3.2s,5.2s,6.8s" --output out/orbital-snaps

# Render picture to MP4
motionblood render examples/showcase/orbital/video.yaml --composition main \
  --output out/orbital --format ppm --mp4
```

MotionBlood renders silent MP4s; the original synthesized `.wav` score assets
are included so you can mux them with ffmpeg if you want sound.

## Feature examples

| Example | What it demonstrates |
| :-- | :-- |
| [`intro/`](intro/video.yaml) | 30 s launch film: 5 compositions on a timeline, 3D title scene, VFX stack, red brand system, voice/SFX pipeline |
| [`full-schema/`](full-schema/video.yaml) | Broad supported schema: components, variables, palette tokens, assets (PNG/SVG), all shape/text/animation kinds, 2D + 3D compositions, timeline |
| [`native-3d/`](native-3d/video.yaml) | Self-contained native 3D orrery: sun, earth, moon, rings, floor, space sky, lights, bloom |
| [`showcase/`](showcase/README.md) | Four 8-second procedural design films + shared fonts and synthesized scores |
| [`graphics-typography/`](graphics-typography/video.yaml) | Vector shapes, gradients, patterns, SVG, paths, morphing, strokes, rich text, text-on-path |
| [`3d-solar-system/`](3d-solar-system/video.yaml) | Native CPU 3D solar system with four compositions (`solar_system`, `earth_moon`, `jupiter`, `saturn`) |
| [`demo/`](demo/video.yaml) | Compact starter: camera zoom, gradient orb, rotated star, expression orbit, text reveal, vignette + grain |
| [`timeline/`](timeline/video.yaml) | Two compositions cut on a timeline with `work_area` |
| [`solar-system/`](solar-system/video.yaml) | 2D procedural solar system |
| [`walking-man/`](walking-man/video.yaml) | FK-rigged procedural walk cycle with parallax |
| [`motu-patlu/`](motu-patlu/video.yaml) · [`motu-patlu-3d/`](motu-patlu-3d/video.yaml) | 2D and 3D character duo walks |

## Quick commands

```bash
motionblood check  examples/demo/video.yaml
motionblood frame  examples/full-schema/video.yaml --composition main --time 2.5s --output /tmp/fs.png
motionblood render examples/native-3d/video.yaml --composition orbit --output out/orbit --format ppm --mp4
motionblood frame  examples/3d-solar-system/video.yaml --composition earth_moon --time 2s --output /tmp/earth.png
```
