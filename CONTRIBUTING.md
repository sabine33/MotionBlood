# Contributing to MotionBlood

Thanks for helping improve MotionBlood! This repository contains the
MotionBlood engine (CLI: `motionblood`) written in Blood.

- **Creator & maintainer:** Sabin Khanal — [sabin.khanal.33@gmail.com](mailto:sabin.khanal.33@gmail.com) · [@sabine33](https://github.com/sabine33)
- **Contributors:** see [`CONTRIBUTORS.md`](CONTRIBUTORS.md) (add yourself in your PR).

## Development setup

1. Install [Blood](https://github.com/anomalyco/blood) 0.0.25+
   (`curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh && sh install.sh`).
2. No external tools are required for rendering or MP4 output (`--mp4` uses
   the built-in H.264 encoder in `mp4.blood`).
3. From the repository root:

```bash
blood pkg fetch
blood test
blood build -o motionblood
./motionblood doctor
```

## Before opening a pull request

```bash
blood test
blood build -o motionblood
for f in examples/*/video.yaml examples/showcase/*/video.yaml skills/motionblood-video/references/full-schema-example.yaml; do
  ./motionblood check "$f" && ./motionblood lint "$f" --strict
done
```

- Add or update tests under `test "..."` blocks in the relevant `.blood` file
  when changing compiler/rendering behaviour.
- Keep strict schema compatibility: `schema: motionblood/v1` only. New
  diagnostics should use the existing `E###`/`W###`/`MB###` conventions.
- Update `README.md`, `CHANGELOG.md` and `skills/motionblood-video/` when you
  change CLI flags, supported schema fields, effects or limits.
- Do not commit the built `motionblood` binary or generated `output/` frames
  (already ignored by `.gitignore`).

## Reporting bugs

Include:
- MotionBlood version (`motionblood doctor`) and Blood version (`blood --version`);
- a minimal `video.yaml` that reproduces the issue;
- the exact command and full output/diagnostics;
- expected vs actual result (attach a small frame if visual).

## Code style

- Follow the surrounding Blood style (namespaces, `pub fn`, `needs`/`fails`,
  explicit clones where ownership requires).
- Prefer small, focused functions in the existing module (`value.blood`,
  `model.blood`, `expr.blood`, `render.blood`, `three.blood`, `font.blood`,
  `audio.blood`, `mp4.blood`, `main.blood`).
- Determinism is a hard requirement: no time/randomness/IO inside frame
  evaluation.

## License

By contributing you agree that your contributions are licensed under the
MIT License in [`LICENSE`](LICENSE).
