#!/usr/bin/env python3
"""Synthesize original SFX and a subtle red-themed score bed for the 30s intro."""
import os, wave
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "assets", "sfx")
SR = 48000
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(11)

def write(name, sig):
    sig = np.asarray(sig, dtype=np.float32)
    if sig.ndim == 1:
        sig = np.stack([sig, sig], axis=1)
    peak = np.max(np.abs(sig)) or 1.0
    sig = sig / peak * 0.9
    data = (sig * 32767).astype(np.int16).tobytes()
    with wave.open(os.path.join(OUT, name), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data)

def tsec(n): return np.arange(n, dtype=np.float32) / SR

def env_attack(x, a=0.01, r=0.2):
    n = len(x); e = np.ones(n, dtype=np.float32)
    ai = max(1, int(a * SR)); ri = max(1, int(r * SR))
    e[:ai] = np.linspace(0, 1, ai)
    if ri < n: e[-ri:] *= np.linspace(1, 0, ri)
    return x * e

def whoosh(dur=0.8, up=True):
    n = int(dur * SR); t = tsec(n)
    noise = rng.standard_normal(n).astype(np.float32)
    # moving bandpass via FFT mask sweep
    spec = np.fft.rfft(noise); freqs = np.fft.rfftfreq(n, 1 / SR)
    fc = np.linspace(300, 4200, n) if up else np.linspace(4200, 300, n)
    out = np.zeros(n, dtype=np.float32)
    # chunked sweep
    blocks = 32
    for i in range(blocks):
        a, b = i * n // blocks, (i + 1) * n // blocks
        c = fc[a]
        mask = np.exp(-((freqs - c) / (c * 0.7 + 80)) ** 2)
        out[a:b] = np.fft.irfft(spec * mask, n)[a:b]
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    return env_attack(out * e, 0.02, 0.15) * 0.8

def impact(dur=1.2, f0=110, f1=38):
    n = int(dur * SR); t = tsec(n)
    sweep = f0 * (f1 / f0) ** (t / dur)
    phase = 2 * np.pi * np.cumsum(sweep) / SR
    sub = np.sin(phase).astype(np.float32) * np.exp(-t * 4.5)
    click = rng.standard_normal(n).astype(np.float32) * np.exp(-t * 35) * 0.25
    return env_attack(sub + click, 0.002, 0.2)

def riser(dur=1.6):
    n = int(dur * SR); t = tsec(n)
    sweep = 140 * (10 ** (t / dur * 1.3))
    phase = 2 * np.pi * np.cumsum(sweep) / SR
    tone = np.sin(phase) * 0.35
    noise = rng.standard_normal(n).astype(np.float32)
    nf = np.fft.rfft(noise); fr = np.fft.rfftfreq(n, 1/SR)
    mask = np.clip((fr - 400) / 5000, 0, 1) * np.exp(-fr / 9000)
    air = np.fft.irfft(nf * mask, n).astype(np.float32) * 0.5
    env = (t / dur) ** 2.2
    return env_attack((tone + air) * env, 0.02, 0.05)

def blip(freq=880, dur=0.09):
    n = int(dur * SR); t = tsec(n)
    return env_attack(np.sin(2 * np.pi * freq * t) * np.exp(-t * 28), 0.002, 0.02)

def pop(freq=320, dur=0.16):
    n = int(dur * SR); t = tsec(n)
    sweep = freq * (1 + 0.8 * np.exp(-t * 22))
    return env_attack(np.sin(2 * np.pi * np.cumsum(sweep) / SR) * np.exp(-t * 18), 0.002, 0.03)

def chime(freqs=(523.25, 659.25, 987.77), dur=1.6):
    n = int(dur * SR); t = tsec(n)
    sig = np.zeros(n, dtype=np.float32)
    for i, f in enumerate(freqs):
        sig += np.sin(2 * np.pi * f * t + i) * np.exp(-t * (2.2 + i * 0.6)) * (0.5 / (i + 1))
    return env_attack(sig, 0.004, 0.3)

def tick():
    n = int(0.025 * SR); t = tsec(n)
    return env_attack(rng.standard_normal(n).astype(np.float32) * np.exp(-t * 140), 0.001, 0.005)

def music_bed(dur=30.0, bpm=120):
    n = int(dur * SR); t = tsec(n)
    beat = 60.0 / bpm
    out = np.zeros(n, dtype=np.float32)
    # dark pulsing sub bass on D minor-ish (D2=73.42)
    bass_f = 73.42
    for b in np.arange(0, dur, beat):
        s = int(b * SR); ln = int(beat * 1.4 * SR)
        if s >= n: break
        tt = tsec(min(ln, n - s))
        pulse = np.sin(2 * np.pi * bass_f * tt) * np.exp(-tt * 3.2)
        pulse += 0.35 * np.sin(2 * np.pi * bass_f * 2 * tt) * np.exp(-tt * 4.5)
        out[s:s + len(pulse)] += pulse * 0.22
    # tense pad: D minor add9 low volume
    pad = (np.sin(2*np.pi*146.83*t) + 0.5*np.sin(2*np.pi*220.0*t) + 0.35*np.sin(2*np.pi*329.63*t)) * 0.05
    pad *= 0.75 + 0.25 * np.sin(2 * np.pi * 0.1 * t)
    out += pad
    # soft hi-hat tick on offbeats
    for b in np.arange(beat / 2, dur, beat):
        s = int(b * SR); ln = int(0.04 * SR)
        if s + ln >= n: break
        tickn = rng.standard_normal(ln).astype(np.float32) * np.exp(-tsec(ln) * 90) * 0.05
        out[s:s + ln] += tickn
    return out

write("whoosh_up.wav", whoosh(0.9, True))
write("whoosh_down.wav", whoosh(0.8, False))
write("impact.wav", impact(1.3))
write("riser.wav", riser(1.7))
write("pop_hi.wav", pop(520, 0.16))
write("pop_lo.wav", pop(280, 0.18))
write("blip.wav", blip(990, 0.08))
write("blip_lo.wav", blip(440, 0.1))
write("chime.wav", chime())
write("tick.wav", tick())
write("music_bed.wav", music_bed(30.0))
print("sfx written to", OUT)
