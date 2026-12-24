"""Post newborn session (tháng 12): mỗi ảnh final = 1 post, không chữ, không khung (chủ kênh thích basic).
Ảnh dọc và ảnh ngang mà bé nằm gọn giữa khung -> cắt 4:5 (1080x1350). Ảnh ngang bé nằm dài -> giữ khung ngang 3:2 (1080x720).
Chạy: python3 projects/16-posts-newborn-dec/make.py"""
import os
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "work/14-newborn-dec/photos")
OUT = os.path.join(ROOT, "work/16-posts-newborn-dec")
# (số thứ tự, ảnh, kiểu, tâm x, tâm y)  tâm = vị trí bé theo tỉ lệ khung
P = [("01", "7975", "45", .5, .5), ("02", "8009", "45", .53, .5), ("03", "8018", "45", .5, .5),
     ("04", "7992", "45", .45, .5), ("05", "7988", "45", .5, .5), ("06", "8080", "32", .5, .5),
     ("07", "8075", "32", .5, .5), ("08", "8071", "32", .5, .5), ("09", "8090", "45", .6, .5),
     ("10", "8103b", "45", .5, .5), ("11", "7969", "45", .5, .5)]
os.makedirs(OUT, exist_ok=True)
for n, f, kind, cx, cy in P:
    im = Image.open(os.path.join(SRC, f + ".jpg")).convert("RGB")
    W, H = im.size
    tw, th = (1080, 1350) if kind == "45" else (1080, 720)
    r = tw / th
    if W / H > r: cw, ch = int(H * r), H
    else: cw, ch = W, int(W / r)
    x = min(max(int(cx * W - cw / 2), 0), W - cw); y = min(max(int(cy * H - ch / 2), 0), H - ch)
    im.crop((x, y, x + cw, y + ch)).resize((tw, th), Image.LANCZOS).save(os.path.join(OUT, f"post{n}_{f}.jpg"), quality=95, subsampling=0)
    print(n, f, tw, th)
