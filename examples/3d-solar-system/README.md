# 3D Solar System — native CPU 3D in MotionScript

A fully procedural 3D solar system rendered entirely by MotionBlood's native
software 3D pass (`three.blood`). Everything — planet surfaces, the Sun,
Saturn's rings, moons, starfield, nebula haze, lighting, bloom and filmic
tone mapping — comes from one MotionScript file. No GPU, no browser, no image
assets, no footage.

## Compositions

| Composition | Length | What it shows |
| :-- | :-- | :-- |
| `solar_system` | 10s | Complete orrery: Sun, eight planets, orbit guides, Earth's Moon, Galilean moons, Saturn's tilted rings, slow orbiting camera |
| `earth_moon` | 6s | Close-up of Earth (oceans, continents, cloud bands, polar ice, atmosphere limb) with the Moon in orbit |
| `jupiter` | 6s | Close-up of Jupiter with sheared cloud bands, the Great Red Spot and Galilean moons |
| `saturn` | 6s | Close-up of Saturn and its tilted ring system with Titan |

## Render

```bash
# Validate strictly
motionblood check examples/3d-solar-system/video.yaml

# Poster frames
motionblood frame examples/3d-solar-system/video.yaml --composition solar_system --time 2.5s --output solar.png
motionblood frame examples/3d-solar-system/video.yaml --composition earth_moon --time 2s --output earth.png

# Full MP4s
motionblood render examples/3d-solar-system/video.yaml --composition solar_system \
  --output examples/3d-solar-system/output --format ppm --mp4
motionblood render examples/3d-solar-system/video.yaml --composition earth_moon \
  --output examples/3d-solar-system/output --format ppm --mp4
```

`video.yaml` can be edited directly or regenerated with `generate.py`
(Python 3 + PyYAML).

## What is exercised

- Perspective camera with expression-driven orbit (`camera.projection: perspective`,
  `camera.position.x/y/z`, `camera.fov`, `near`/`far`).
- Procedural mesh primitives: spheres, rings (orbit guides, Saturn's rings).
- Procedural material patterns: `sun`, `bands` (gas giants + storm spots),
  `earth`, `mars`, `rock`, `rings`.
- Point + ambient lights, two-sided ring shading, atmospheric limb glow.
- Transparent back-to-front ring pass with z-buffer occlusion.
- Procedural starfield + nebula sky, bloom, filmic tonemapping.
- 3D transforms and expression animation (`position.x/z`, `rotation.y`) for
  orbits, spins and moons.
- 2D MotionScript typography overlaid on the 3D pass.

Font: `assets/DejaVuSans-Bold.ttf` (DejaVu Fonts license, see
`assets/DEJAVU-FONT-LICENSE.txt`; MotionBlood uses its embedded bitmap font).
