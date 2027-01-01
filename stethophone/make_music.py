#!/usr/bin/env python3
"""Génère une boucle chiptune Lo-Fi 8-bit (upbeat) en WAV 44,1 kHz."""
import numpy as np, wave

SR = 44100
BPM = 126
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LOOP_BARS = 8
LOOP_DUR = LOOP_BARS * BAR
TARGET = 84.0  # secondes, >= durée de la vidéo

def midi(m): return 440.0 * 2 ** ((m - 69) / 12)

# Mélodie (lead carré) — 8 mesures, croches, Am F C G
MELODY = [
    [69, 72, 76, 81, 79, 76, 72, 74],
    [76, 81, 84, 81, 79, 76, 74, 76],
    [81, 84, 81, 77, 76, 72, 74, 76],
    [77, 81, 84, 89, 88, 84, 81, 79],
    [79, 84, 88, 84, 81, 79, 76, 74],
    [76, 79, 84, 88, 86, 84, 79, 76],
    [74, 79, 83, 86, 84, 83, 79, 81],
    [83, 86, 91, 86, 83, 79, 74, 79],
]
BASS_ROOTS = [45, 41, 48, 43]  # A2 F2 C3 G2, 2 mesures chacun

def square(freq, t, duty=0.5):
    return np.where((t * freq) % 1.0 < duty, 1.0, -1.0)

def tri(freq, t):
    return 2.0 * np.abs(2.0 * ((t * freq) % 1.0) - 1.0) - 1.0

def env(n, a, d, sr=SR):
    e = np.ones(n)
    na, nd = int(a * sr), min(int(d * sr), n)
    if na > 0: e[:na] = np.linspace(0, 1, na)
    if nd > 0: e[:nd] *= np.exp(-np.arange(nd) / (nd * 0.25))
    return e

def one_loop():
    n = int(LOOP_DUR * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    # Lead
    step = BAR / 8
    for bar, notes in enumerate(MELODY):
        for i, m in enumerate(notes):
            s0 = int(bar * BAR * SR + i * step * SR)
            dur = int(step * 0.92 * SR)
            if s0 + dur >= n: dur = n - s0 - 1
            if dur <= 0: continue
            tt = np.arange(dur) / SR
            f = midi(m)
            vib = 1.0 + 0.004 * np.sin(2 * np.pi * 5.5 * tt)
            out[s0:s0+dur] += 0.30 * square(f * vib, tt) * env(dur, 0.005, 0.09)
    # Basse (triangle, blanche + saut d'octave)
    for bar in range(LOOP_BARS):
        root = BASS_ROOTS[bar // 2]
        for beat in range(4):
            s0 = int((bar * BAR + beat * BEAT) * SR)
            dur = int(BEAT * 0.95 * SR)
            if s0 + dur >= n: dur = n - s0 - 1
            if dur <= 0: continue
            tt = np.arange(dur) / SR
            f = midi(root + (12 if beat == 2 else 0))
            out[s0:s0+dur] += 0.34 * tri(f, tt) * env(dur, 0.01, 0.25)
    # Kick : sinus à hauteur décroissante sur temps 1 et 3
    for bar in range(LOOP_BARS):
        for beat in (0, 2):
            s0 = int((bar * BAR + beat * BEAT) * SR)
            dur = int(0.22 * SR)
            tt = np.arange(dur) / SR
            f = 150 * np.exp(-tt * 30) + 42
            out[s0:s0+dur] += 0.85 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 14)
    # Snare : bruit + 190 Hz sur temps 2 et 4
    rng = np.random.default_rng(69)
    for bar in range(LOOP_BARS):
        for beat in (1, 3):
            s0 = int((bar * BAR + beat * BEAT) * SR)
            dur = int(0.16 * SR)
            tt = np.arange(dur) / SR
            out[s0:s0+dur] += (0.30 * rng.standard_normal(dur) * np.exp(-tt * 30)
                                + 0.25 * np.sin(2 * np.pi * 190 * tt) * np.exp(-tt * 40))
    # Hi-hats : bruit court sur les croches, accent sur les temps faibles
    for bar in range(LOOP_BARS):
        for i in range(8):
            s0 = int((bar * BAR + i * BAR / 8) * SR)
            dur = int(0.045 * SR)
            tt = np.arange(dur) / SR
            amp = 0.16 if i % 2 else 0.09
            out[s0:s0+dur] += amp * rng.standard_normal(dur) * np.exp(-tt * 90)
    return out

loop = one_loop()
reps = int(np.ceil(TARGET / LOOP_DUR))
music = np.tile(loop, reps)[: int(TARGET * SR)]

# Effet Lo-Fi : lowpass 1 pôle, saturation douce, crépitement vinyle, souffle
alpha = 0.22
lp = np.zeros_like(music)
acc = 0.0
for i in range(0, len(music), 4096):
    pass
# lowpass vectorisé via lfilter-like (boucle python lente -> utiliser scipy-free one-pole en blocs)
from numpy import convolve
k = np.exp(-2 * np.pi * 5200 / SR)
b = np.array([1 - k]); a = np.array([1, -k])
# one-pole IIR rapide avec boucle numpy par échantillon est lent ; approximation FIR :
fir = np.array([k ** i for i in range(64)]) * (1 - k)
music = convolve(music, fir, mode="same")
music = np.tanh(1.4 * music) / np.tanh(1.4)  # saturation douce

rng = np.random.default_rng(1234)
crackle = np.zeros_like(music)
idx = rng.integers(0, len(music), size=int(len(music) / SR * 22))
crackle[idx] = rng.uniform(-0.5, 0.5, size=len(idx))
music += 0.05 * crackle
music += 0.012 * rng.standard_normal(len(music))  # souffle

# Léger chorus/détune (wow) : mix avec copie retardée lentement variable
delay = (np.sin(np.arange(len(music)) / SR * 2 * np.pi * 0.5) * 0.006 + 0.008)
out = np.zeros_like(music)
for i in range(0, len(music), 8192):
    seg = music[i:i+8192]
    d = delay[i:i+8192].astype(int)
    shifted = np.array([music[max(0, j - dd)] for j, dd in zip(range(i, min(i+8192, len(music))), d)])
    out[i:i+8192] = 0.82 * seg + 0.18 * shifted
music = out

# Normalisation + fade in/out
music = music / max(1e-9, np.max(np.abs(music))) * 0.89
fi, fo = int(1.0 * SR), int(3.5 * SR)
music[:fi] *= np.linspace(0, 1, fi)
music[-fo:] *= np.linspace(1, 0, fo)

pcm = (music * 32767).astype(np.int16)
with wave.open("/workspace/tuto/build/music_lofi_8bit.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("WAV OK, duree =", len(music) / SR, "s")
