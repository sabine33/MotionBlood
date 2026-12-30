# Solar System (upstream MotionRust 3D scene) rendered by MotionBoood

Source: `~/personal/MotionRust-Engine/examples/3d-solar-system/video.yaml`
(schema motionrust/v1, default composition `solar_system`, 1280x720, 10s).

```bash
motionboood render ~/personal/MotionRust-Engine/examples/3d-solar-system/video.yaml \
  --composition solar_system --output out --format ppm --mp4
```

Rendered by MotionBoood's Blood 3D pass (three.blood) at ~199ms/frame on a
2-core VM. The same file's `earth_moon`, `jupiter` and `saturn`
compositions also render (`--composition earth_moon`, etc.).
