"""Video 01 (bản 4, 12/12) — A–Z một buổi chụp ở Tiny Snap Studio: chỉ bé + hậu trường, KHÔNG mặt ba mẹ. 30s, 120 bpm.
Chữ đặt trong VÙNG AN TOÀN Instagram Reels (chủ kênh góp ý: chữ cao quá bị che):
  y từ ~330 đến ~1400 (trên: thanh tên/tiến độ; dưới: caption + nút), x từ 60 đến ~920 (phải: cột nút tim/bình luận).
Chạy: python3 graphics.py <work_dir>  ->  <work_dir>/overlay.html"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

SAGE = "background:#7f9c86;color:#fffaf0"
TOP = 380          # dòng nhãn bước
NOTE = 560         # thẻ giấy phụ
E = []

# 0–3s  hook — hiện đủ ngay từ 0s, giữa khung
E.append(el(-1, 2.95, 0, 640,
            '<div class="hook"><div class="script" style="margin-left:110px">behind the scenes at</div>'
            '<div class="title" style="font-size:120px;width:920px">Tiny Snap<br>Studio</div>'
            '<div style="width:920px;text-align:center;margin-top:26px"><span class="label lg">a kids photoshoot, A &rarr; Z</span></div></div>',
            w=920))


def step(t0, t1, n, text, rot=-1.5):
    E.append(el(t0, t1, 60, TOP, '<div class="hdr">' + star(n) + f'<div class="label lg">{text}</div></div>', rot=rot))


def note(t0, t1, x, inner, rot=4, w=380, cls="paper", tape=True):
    E.append(el(t0, t1, x, NOTE, paper(inner, tape=tape, cls=cls), rot=rot, w=w))


step(3.0, 5.95, 1, "build the balloon garland")
step(6.0, 8.95, 2, "little details", rot=1.5)
note(6.6, 8.95, 470, '<div class="hand">fairy lights</div><div class="hand">+ neon &ldquo;One&rdquo;</div>')
step(9.0, 11.95, 3, "test the light", rot=-1)
step(12.0, 14.95, 4, "showtime!", rot=1)
note(12.8, 14.95, 470, '<div class="hand">bubbles</div><div class="hand big">+ giggles</div>')
step(15.0, 20.95, 5, "behind the lens", rot=-1)
note(18.4, 20.95, 440, '<div class="hand">gentle posing,</div><div class="hand big">lots of patience</div>', rot=3, w=440, cls="paper torn", tape=False)
step(21.0, 23.95, 6, "one more giggle", rot=1)
E.append(el(24.0, 27.95, 60, TOP, '<div class="hdr">' + star("&#10003;", color="#9fd6bb") + '<div class="label lg">the final photos</div></div>', rot=-1.5))

# 28–30s  kết — đặt phần trên vùng an toàn (ảnh cuối có mặt bé ở nửa dưới)
E.append(el(28.0, 30.5, 80, 380,
            f'<div class="paper" style="{SAGE};text-align:center;padding:36px 30px 32px"><i class="tape"></i>'
            '<div class="script" style="color:#fffaf0;text-shadow:none;font-size:54px">see you at</div>'
            '<div class="title" style="font-size:100px;text-shadow:0 3px 0 rgba(0,0,0,.18)">Tiny Snap Studio</div>'
            + R(28.5, '<div class="label" style="margin-top:16px">book your little one&rsquo;s session</div>') + '</div>',
            rot=-2, w=840))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
