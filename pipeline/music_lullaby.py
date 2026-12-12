"""Nhạc nền êm kiểu ru ngủ / Noel (hộp nhạc + piano + dây nền + chuông nhẹ), tự tổng hợp — không dùng mẫu có bản quyền.
Hợp video newborn. Giai điệu tự sinh trên vòng hợp âm, không chép bài hát nào.
usage: python3 pipeline/music_lullaby.py <out.wav> [giây=45] [bpm=90] [seed=1] [xmas]
Nhịp cố định => cắt cảnh nên rơi đúng phách (60/bpm giây)."""
import sys, wave
import numpy as np

SR = 44100
out = sys.argv[1]
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 45.0
BPM = float(sys.argv[3]) if len(sys.argv) > 3 else 90.0
rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
XMAS = len(sys.argv) > 5 and sys.argv[5] == "xmas"
B = 60 / BPM
N = int(SR * (DUR + 3))
mix = {k: np.zeros(N) for k in ("box", "piano", "pad", "bass", "bells")}
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def add(tr, t, s):
    i = int(t * SR)
    if i >= N: return
    s = s[: N - i]; mix[tr][i:i + len(s)] += s


def musicbox(m, vel=1.0, dur=2.2):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t * 6)
         + 0.18 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 14))
    return vel * s * np.exp(-t * 2.2) * np.minimum(1, t / 0.002)


def piano(m, vel=1.0, dur=3.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = sum((0.6 ** (k - 1)) * np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k * k)) * np.exp(-t * (1.2 + 0.9 * k)) for k in range(1, 7))
    return vel * s * np.minimum(1, t / 0.004)


def pad(ms, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * hz(m) * t * d) for m in ms for d in (0.997, 1.003)) / (2 * len(ms))
    a = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8)
    return s * np.clip(a, 0, 1)


def bass(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 1.5) * np.minimum(1, t / 0.01)


def bell(vel):
    n = int(0.25 * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) for f in (3100, 3900, 4700)) / 3 + 0.4 * rng.standard_normal(n)
    return vel * s * np.exp(-t * 28)


# vòng hợp âm C – Am – F – G (rồi C – Em – F – G), mỗi hợp âm 1 nhịp 4 phách
CH = [(60, [60, 64, 67]), (57, [57, 60, 64]), (53, [53, 57, 60]), (55, [55, 59, 62]),
      (60, [60, 64, 67]), (52, [52, 55, 59]), (53, [53, 57, 60]), (55, [55, 59, 62])]
bar = 4 * B
nb = int(DUR / bar) + 2
prev = 76
for k in range(nb):
    t0 = k * bar; root, tri = CH[k % len(CH)]
    intro = k < 2
    # hộp nhạc: rải hợp âm nốt móc đơn ở quãng cao
    arp = [tri[0] + 12, tri[1] + 12, tri[2] + 12, tri[1] + 12]
    for j in range(8):
        add("box", t0 + j * B / 2, musicbox(arp[j % 4] + 12 * (j >= 4 and k % 2), 0.32 if j % 2 else 0.42))
    if not intro:
        # giai điệu piano: đi bậc gần nốt trước, ưu tiên nốt trong hợp âm
        pool = sorted({p + o for p in tri for o in (12, 24)} | {72, 74, 76, 77, 79, 81})
        for j, d in enumerate([1.5, 0.5, 1, 1] if k % 2 == 0 else [2, 1, 1]):
            cand = [p for p in pool if abs(p - prev) <= 4] or pool
            nxt = int(rng.choice(cand)); prev = nxt
            tt = t0 + sum([1.5, 0.5, 1, 1][:j] if k % 2 == 0 else [2, 1, 1][:j]) * B
            add("piano", tt, piano(nxt, 0.55))
        add("bass", t0, bass(root - 12, bar))
        add("bass", t0 + 2 * B, bass(root - 12, 2 * B) * 0.6)
    add("pad", t0, pad([m + 12 for m in tri], bar + 0.6))
    if XMAS and not intro:
        for j in range(8):
            add("bells", t0 + j * B / 2, bell(0.5 if j % 2 == 0 else 0.25))

g = {"box": 0.30, "piano": 0.32, "pad": 0.20, "bass": 0.30, "bells": 0.08 if XMAS else 0}
y = sum(g[k] * mix[k] for k in mix)
# reverb đơn giản: vài tiếng vọng
for dly, a in ((0.031, 0.35), (0.067, 0.28), (0.113, 0.2), (0.19, 0.14), (0.29, 0.09)):
    d = int(dly * SR); y[d:] += a * y[:-d]
y = y[: int(DUR * SR)]
fade = int(1.8 * SR); y[-fade:] *= np.linspace(1, 0, fade)
y[: int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))
y = y / (np.max(np.abs(y)) + 1e-9) * 0.8
st = np.stack([y, np.roll(y, int(0.012 * SR)) * 0.96], 1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print(f"{out}: {DUR}s, {BPM} bpm, phách = {B:.3f}s, nhịp = {4*B:.3f}s")
