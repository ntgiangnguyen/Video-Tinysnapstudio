"""Tạo nhạc nền vui tươi (ukulele + glockenspiel + bass + vỗ tay), tự tổng hợp — không dùng mẫu có bản quyền.
usage: python3 pipeline/music.py <out.wav> [giây=20] [bpm=120] [seed=1] [xmas]
   xmas: thêm chuông xe tuần lộc (sleigh bells) cho video Giáng sinh
Nhịp cố định => điểm cắt cảnh nên rơi đúng phách (60/bpm giây)."""
import sys, wave
import numpy as np

SR = 44100
out = sys.argv[1]
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
BPM = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0
rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
XMAS = len(sys.argv) > 5 and sys.argv[5] == "xmas"
B = 60 / BPM                      # 1 phách
N = int(SR * (DUR + 2))
mix = {k: np.zeros(N) for k in ("uke", "glock", "bass", "drum", "bells")}

hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def add(track, t, sig):
    i = int(t * SR)
    if i >= N: return
    sig = sig[: N - i]
    mix[track][i:i + len(sig)] += sig


def env(n, a=0.004, d=0.4):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def pluck(m, dur=0.9, vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = sum((0.9 ** k / k) * np.sin(2 * np.pi * f * k * t + k) * np.exp(-t * (3 + 2.2 * k)) for k in range(1, 8))
    return vel * s * np.minimum(1, t / 0.003)


def glock(m, dur=1.4, vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = (np.sin(2 * np.pi * f * t) * np.exp(-t * 2.2) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6)
         + 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12))
    return vel * s * np.minimum(1, t / 0.002)


def bass(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = np.tanh(1.6 * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)))
    return s * env(n, 0.006, dur * 0.7)


def kick():
    n = int(0.25 * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(50 + 110 * np.exp(-t * 35)) / SR
    return np.sin(ph) * np.exp(-t * 14)


def noise(n):
    return rng.standard_normal(n)


def clap():
    n = int(0.2 * SR); x = np.diff(noise(n + 1)); t = np.arange(n) / SR
    e = sum(np.exp(-np.maximum(0, t - o) * 60) * (t >= o) for o in (0, 0.011, 0.022)) + 0.6 * np.exp(-t * 18)
    return 0.5 * x * e


def sleigh(vel):
    """chuông xe tuần lộc: vài quả chuông nhỏ kim loại (partial không hài hoà) + tiếng xóc"""
    n = int(0.22 * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for _ in range(5):
        f0 = rng.uniform(2600, 4200); o = rng.uniform(0, 0.012)
        tt = np.maximum(0, t - o)
        for k, a in ((1, 1), (2.37, .5), (3.9, .3)):
            s += a * np.sin(2 * np.pi * f0 * k * tt) * np.exp(-tt * rng.uniform(18, 30)) * (t >= o)
    s += 0.6 * np.diff(noise(n + 1)) * np.exp(-t * 40)
    return vel * 0.05 * s


def shaker(vel):
    n = int(0.07 * SR); x = np.diff(np.diff(noise(n + 2)))
    return vel * 0.12 * x * env(n, 0.01, 0.025)


# C – G – Am – F, mỗi hợp âm 1 ô nhịp (4 phách)
CHORDS = [[60, 64, 67, 72], [59, 62, 67, 71], [57, 60, 64, 69], [57, 60, 65, 69]]
ROOTS = [36, 43, 45, 41]
# điệu strum: (phách, chiều xuống?, lực)
STRUM = [(0, 1, 1.0), (1, 1, .7), (1.5, 0, .55), (2.5, 0, .6), (3, 1, .8), (3.5, 0, .55)]
# giai điệu glock (phách trong 2 ô nhịp, nốt midi) — ngũ cung trưởng, nhảy nhót
MEL = [[(0, 79), (.5, 76), (1, 79), (1.5, 81), (2, 79), (3, 76), (4, 74), (4.5, 76), (5, 79), (6, 74), (7, 72)],
       [(0, 76), (.5, 79), (1, 84), (2, 81), (2.5, 79), (3, 76), (4, 77), (4.5, 76), (5, 74), (6, 72), (6.5, 74), (7, 76)]]

bars = int(np.ceil(DUR / (4 * B)))
for bar in range(bars):
    t0 = bar * 4 * B
    last = bar == bars - 1
    ch = CHORDS[bar % 4] if not last else CHORDS[0]
    full = bar >= 1                      # ô đầu: chỉ ukulele + glock (intro)
    pattern = STRUM if not last else [(0, 1, 1.0)]
    for b, down, v in pattern:
        notes = ch if down else ch[::-1]
        for k, m in enumerate(notes):
            add("uke", t0 + b * B + k * 0.012, pluck(m, 2.5 if last else 0.9, v * (0.9 + 0.2 * rng.random())))
    if full:
        add("bass", t0, bass(ROOTS[bar % 4] if not last else 36, 2 * B if not last else 1.6))
        if not last:
            add("bass", t0 + 2.5 * B, bass(ROOTS[bar % 4] + 7, B))
            add("bass", t0 + 3 * B, bass(ROOTS[bar % 4] + 12, B))
            for b in (0, 2, 2.5):
                add("drum", t0 + b * B, kick())
            for b in (1, 3):
                add("drum", t0 + b * B, clap())
            for k in range(8):
                add("drum", t0 + k * B / 2, shaker(1.0 if k % 2 else 0.6))
                if XMAS:
                    add("bells", t0 + k * B / 2, sleigh(1.0 if k in (2, 6) else 0.55))
        else:
            add("drum", t0, kick())
    if last:
        for k, m in enumerate([72, 76, 79, 84]):
            add("glock", t0 + k * B / 4, glock(m, 2.5))
    else:
        phrase = MEL[(bar // 2) % 2]
        half = 0 if bar % 2 == 0 else 4
        for b, m in phrase:
            if half <= b < half + 4:
                add("glock", t0 + (b - half) * B, glock(m, 1.2, 0.8 if bar else 0.6))

gain = {"uke": 0.30, "glock": 0.26 if XMAS else 0.22, "bass": 0.28, "drum": 0.45, "bells": 0.5}
y = sum(gain[k] * mix[k] for k in mix)
# delay nhẹ cho glock
d = int(0.375 * SR); g = np.zeros(N); g[d:] = mix["glock"][:-d] * 0.18; y += g * 0.22
y = y[: int(DUR * SR)]
fade = int(0.6 * SR); y[-fade:] *= np.linspace(1, 0, fade) ** 1.5
y = np.tanh(1.2 * y / (np.abs(y).max() + 1e-9)) * 0.89
st = np.stack([y, np.concatenate([np.zeros(int(0.008 * SR)), y[: -int(0.008 * SR)]])], 1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype("<i2").tobytes())
print(f"{out}: {DUR}s, {BPM} bpm, phách = {B:.3f}s")
