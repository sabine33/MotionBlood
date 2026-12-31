#!/bin/sh
# Render the 30s intro picture + mux the generated voice/SFX mix.
set -eu
cd "$(dirname "$0")/../.."
OUT="${1:-examples/intro/out}"
motionblood check examples/intro/video.yaml
motionblood lint  examples/intro/video.yaml --strict
motionblood render examples/intro/video.yaml --timeline film --output "$OUT" --format ppm --mp4
ffmpeg -y -i "$OUT/final.mp4" -i examples/intro/assets/intro_audio.wav \
  -c:v copy -c:a aac -b:a 192k -shortest examples/intro/intro.mp4
echo "wrote examples/intro/intro.mp4"
