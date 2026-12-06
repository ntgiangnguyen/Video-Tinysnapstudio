"""Tạo LUT 1D (.cube) để chỉnh màu video giống một video mẫu: khớp histogram từng kênh R, G, B.
usage: python3 pipeline/match_grade.py <video_mau> <video_can_chinh> <out.cube> [độ_mạnh=0.85]
Dùng: ffmpeg ... -vf "lut1d=file=out.cube" ...
In kèm số đo trước/sau (độ sáng, màu tường trắng) để kiểm tra."""
import subprocess, sys
import numpy as np

ref, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
K = float(sys.argv[4]) if len(sys.argv) > 4 else 0.85


def frames(path, n=24, w=270, h=480):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={n / d},scale={w}:{h}",
                                   "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


A, B = frames(ref), frames(src)
x = np.arange(256)
curves = []
for c in range(3):
    ha = np.bincount(A[..., c].ravel(), minlength=256).cumsum() / A[..., c].size
    hb = np.bincount(B[..., c].ravel(), minlength=256).cumsum() / B[..., c].size
    m = np.interp(hb, ha, x)                      # giá trị nguồn -> giá trị mẫu cùng phân vị
    m = np.maximum.accumulate(m)                  # đơn điệu
    k = np.ones(15) / 15; mp = np.pad(m, 7, mode="edge"); m = np.convolve(mp, k, "valid")  # làm mượt
    curves.append(np.clip(x + K * (m - x), 0, 255) / 255)

with open(out, "w") as f:
    f.write(f"TITLE \"match {ref.split('/')[-1]}\"\nLUT_1D_SIZE 256\n")
    for i in range(256):
        f.write(f"{curves[0][i]:.6f} {curves[1][i]:.6f} {curves[2][i]:.6f}\n")


def stats(F, name):
    y = F.mean(-1)
    wall = F[y > np.percentile(y, 90)].reshape(-1, 3).mean(0)
    print(f"{name:8s} sáng TB {y.mean():5.1f} | tối p5 {np.percentile(y, 5):5.1f} | vùng trắng RGB {wall.round(1)}")


stats(A, "mẫu")
stats(B, "trước")
lut = (np.stack(curves, 1) * 255)
C = np.stack([lut[B[..., c], c] for c in range(3)], -1)
stats(C, "sau")
print("->", out)
