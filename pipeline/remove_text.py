"""Xoá chữ đã in sẵn (đứng yên trên màn hình) khỏi video có máy di chuyển.
- Mặt nạ: chữ đứng yên còn nền chuyển động → điểm ảnh chữ có độ lệch theo thời gian thấp + màu bão hoà.
- Tô: lấy nền THẬT từ các khung lân cận (máy di chuyển nên nền sau chữ lộ ra ở khung khác), căn bằng
  homography (ORB + RANSAC, bỏ vùng chữ); chỗ nào không khung nào lộ ra thì mới dùng cv2.inpaint.
usage: python3 pipeline/remove_text.py <in> <out.mp4> <x0,y0,x1,y1> [t_end] [mask.png]
(chỉ hình, không tiếng; 1080x1920 30fps)"""
import subprocess, sys
import numpy as np, cv2

src, out, box = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3].split(",")]
tend = sys.argv[4] if len(sys.argv) > 4 else None
mask_png = sys.argv[5] if len(sys.argv) > 5 else None
W, H = 1080, 1920
x0, y0, x1, y1 = box
dec = ["ffmpeg", "-v", "error", "-i", src] + (["-t", tend] if tend else []) + \
      ["-vf", f"fps=30,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
raw = subprocess.run(dec, capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
N = len(F)

# 1) mặt nạ
R = F[::3, y0:y1, x0:x1].astype(np.float32)
std = R.std(0).mean(-1)
med = np.median(R, 0)
sat = med.max(-1) - med.min(-1)
m = ((std < 14) & (sat > 40)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
m = cv2.dilate(m, np.ones((17, 17), np.uint8))          # bao cả viền/bóng mảnh quanh chữ
mask = np.zeros((H, W), np.uint8); mask[y0:y1, x0:x1] = m * 255
if mask_png:
    cv2.imwrite(mask_png, mask)
print(f"mặt nạ: {int(m.sum())} điểm ảnh, {N} khung")

# 2) homography giữa các khung (ảnh thu nhỏ 1/2, bỏ vùng chữ)
S = 0.5
orb = cv2.ORB_create(1500)
fmask = np.full((int(H * S), int(W * S)), 255, np.uint8)
fmask[int((y0 - 30) * S):int((y1 + 30) * S), int((x0 - 30) * S):int((x1 + 30) * S)] = 0
feats = []
for f in F:
    g = cv2.cvtColor(cv2.resize(f, None, fx=S, fy=S), cv2.COLOR_BGR2GRAY)
    feats.append(orb.detectAndCompute(g, fmask))
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
Sm = np.diag([S, S, 1.0]); Si = np.diag([1 / S, 1 / S, 1.0])


def homog(i, j):
    """ánh xạ toạ độ khung j -> khung i"""
    (ki, di), (kj, dj) = feats[i], feats[j]
    if di is None or dj is None:
        return None
    ms = bf.match(dj, di)
    if len(ms) < 40:
        return None
    A = np.float32([kj[x.queryIdx].pt for x in ms]); B = np.float32([ki[x.trainIdx].pt for x in ms])
    Hm, inl = cv2.findHomography(A, B, cv2.RANSAC, 2.0)
    if Hm is None or inl.sum() < 30:
        return None
    return Si @ Hm @ Sm


pad = 24
X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)
hole0 = mask[Y0:Y1, X0:X1] > 0
ring = (cv2.dilate(hole0.astype(np.uint8), np.ones((31, 31), np.uint8)) > 0) & ~hole0   # vành quanh chữ để kiểm tra khớp
OFFS = [6, -6, 12, -12, 20, -20, 30, -30, 45, -45, 60, -60, 80, -80]
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30",
                        "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", out],
                       stdin=subprocess.PIPE)
T = np.array([[1, 0, X0], [0, 1, Y0], [0, 0, 1]], np.float64)     # toạ độ vùng -> khung
used = 0
for i in range(N):
    f = F[i].copy()
    patch = f[Y0:Y1, X0:X1].copy()
    hole = hole0.copy()
    for o in OFFS:
        j = i + o
        if not hole.any():
            break
        if j < 0 or j >= N:
            continue
        Hm = homog(i, j)
        if Hm is None:
            continue
        # lấy mẫu khung j tại vị trí tương ứng với vùng của khung i
        Hinv = np.linalg.inv(Hm) @ T
        wj = cv2.warpPerspective(F[j], Hinv, (X1 - X0), flags=cv2.WARP_INVERSE_MAP | cv2.INTER_LINEAR,
                                 dsize=(X1 - X0, Y1 - Y0)) if False else \
            cv2.warpPerspective(F[j], np.linalg.inv(Hinv), (X1 - X0, Y1 - Y0), flags=cv2.INTER_LINEAR)
        mj = cv2.warpPerspective(mask, np.linalg.inv(Hinv), (X1 - X0, Y1 - Y0), flags=cv2.INTER_NEAREST,
                                 borderValue=255)
        rv = ring & (mj == 0)
        if rv.sum() < 500:
            continue
        err = np.abs(wj[rv].astype(np.int16) - patch[rv].astype(np.int16)).mean()
        tex = patch[rv].astype(np.float32).std()
        if err > max(9, 0.45 * tex):      # căn lệch / khác cảnh (đoạn lật trang) → bỏ; nền nhiều chi tiết (lá) cho phép lệch hơn
            continue
        ok = hole & (mj == 0)
        if ok.sum() < 50:
            continue
        patch[ok] = wj[ok]
        hole &= ~ok
        used += 1
    if hole.any():
        patch = cv2.inpaint(patch, hole.astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA)
    # làm mềm mép vùng đã thay để không lộ đường viền
    a = cv2.GaussianBlur(hole0.astype(np.float32), (0, 0), 2.5)[..., None]
    a = np.clip(a * 1.6, 0, 1)
    f[Y0:Y1, X0:X1] = (patch * a + f[Y0:Y1, X0:X1] * (1 - a)).astype(np.uint8)
    enc.stdin.write(f.tobytes())
    if i % 100 == 0:
        print(f"khung {i}/{N}", flush=True)
enc.stdin.close(); enc.wait()
print(f"-> {out} ({used} lần lấy nền từ khung lân cận)")
