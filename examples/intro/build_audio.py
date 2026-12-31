#!/usr/bin/env python3
"""Mix Speechify voice + SFX + music bed into assets/intro_audio.wav (30.0s, 48k stereo)."""
import json, os, subprocess, wave
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
SR = 48000
DUR = 30.0
N = int(DUR * SR)
def read_wav(path):
    with wave.open(path, "rb") as w:
        assert w.getframerate() == SR and w.getnchannels() == 2 and w.getsampwidth() == 2, path
        raw = w.readframes(w.getnframes())
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32).reshape(-1, 2) / 32768.0

def place(dst, src, t, gain=1.0):
    s = int(t * SR)
    if s >= len(dst) or s + len(src) <= 0: return
    a = max(0, s); b = min(len(dst), s + len(src))
    dst[a:b] += src[a - s:b - s] * gain

def main():
    sfx = os.path.join(ROOT, "assets", "sfx")
    voice = os.path.join(ROOT, "assets", "voice_wav")
    # Voice timeline (matches narration in video.yaml scenes)
    starts = [0.15, 4.12, 10.57, 17.36, 22.60]
    names = ["01_hook", "02_what", "03_features", "04_agents", "05_cta"]
    mix = np.zeros((N, 2), dtype=np.float32)
    # music bed (duck gently under voice not needed; keep low)
    bed = read_wav(os.path.join(sfx, "music_bed.wav"))
    place(mix, bed, 0.0, 0.26)
    # voice
    for n, st in zip(names, starts):
        place(mix, read_wav(os.path.join(voice, n + ".wav")), st, 1.0)
    # scene transition whooshes
    place(mix, read_wav(os.path.join(sfx, "whoosh_down.wav")), 3.55, 0.38)
    place(mix, read_wav(os.path.join(sfx, "impact.wav")), 4.0, 0.30)
    place(mix, read_wav(os.path.join(sfx, "whoosh_up.wav")), 10.0, 0.36)
    place(mix, read_wav(os.path.join(sfx, "impact.wav")), 10.45, 0.28)
    place(mix, read_wav(os.path.join(sfx, "whoosh_down.wav")), 16.8, 0.34)
    place(mix, read_wav(os.path.join(sfx, "impact.wav")), 17.25, 0.26)
    place(mix, read_wav(os.path.join(sfx, "riser.wav")), 21.7, 0.26)
    place(mix, read_wav(os.path.join(sfx, "impact.wav")), 22.5, 0.42)
    place(mix, read_wav(os.path.join(sfx, "chime.wav")), 22.65, 0.28)
    # UI / typing ticks
    for t in np.arange(0.85, 3.4, 0.12): place(mix, read_wav(os.path.join(sfx, "tick.wav")), float(t), 0.14)
    for t in np.arange(11.65, 13.9, 0.11): place(mix, read_wav(os.path.join(sfx, "tick.wav")), float(t), 0.14)
    for t in [0.9, 2.6, 7.6, 8.4, 9.2]: place(mix, read_wav(os.path.join(sfx, "blip.wav")), t, 0.18)
    for t in [11.15, 11.55, 11.95, 12.35]: place(mix, read_wav(os.path.join(sfx, "pop_lo.wav")), t, 0.28)
    for t in [14.9, 16.2, 17.0]: place(mix, read_wav(os.path.join(sfx, "pop_hi.wav")), t, 0.22)
    for t in [18.9, 20.4, 21.5]: place(mix, read_wav(os.path.join(sfx, "blip_lo.wav")), t, 0.20)
    # fade out last 0.7s
    fade = int(0.7 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
    peak = np.max(np.abs(mix)) or 1.0
    mix = mix / peak * 0.94
    out = os.path.join(ROOT, "assets", "intro_audio.wav")
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    print("wrote", out, round(len(mix)/SR, 3), "s")

if __name__ == "__main__":
    main()
