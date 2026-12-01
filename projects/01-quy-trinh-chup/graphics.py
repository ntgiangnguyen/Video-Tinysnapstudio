"""Video 01 (bản 3, mỗi cảnh 3s, 30s) — A–Z một buổi chụp ở Tiny Snap Studio (vlog, không voice, nhạc nền 120 bpm).
Chạy: python3 graphics.py <work_dir>  ->  <work_dir>/overlay.html"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

SAGE = "background:#7f9c86;color:#fffaf0"
E = []

# 0–2s  hook: hiện đủ ngay từ 0s
E.append(el(-1, 2.95, 0, 140,
            '<div class="hook"><div class="script" style="margin-left:120px">behind the scenes at</div>'
            '<div class="title" style="font-size:124px">Tiny Snap<br>Studio</div>'
            '<div style="text-align:center;margin-top:26px"><span class="label lg">a kids photoshoot, A &rarr; Z</span></div></div>',
            w=1080))

def step(t0, t1, n, text, y=150, rot=-1.5):
    E.append(el(t0, t1, 60, y, '<div class="hdr">' + star(n) + f'<div class="label lg">{text}</div></div>', rot=rot))

# mỗi cảnh 3s (6 phách)
step(3.0, 5.95, 1, "build the balloon garland")
step(6.0, 8.95, 2, "little details", rot=1.5)
E.append(el(6.6, 8.95, 600, 330, paper('<div class="hand">fairy lights</div><div class="hand">+ neon &ldquo;One&rdquo;</div>', tape=True), rot=4, w=400))
step(9.0, 11.95, 3, "test the light", rot=-1)
step(12.0, 17.95, 4, "showtime!", y=140, rot=1)
E.append(el(15.2, 17.95, 560, 300, paper('<div class="hand">bubbles</div><div class="hand big">+ giggles</div>', tape=True), rot=4, w=400))
step(18.0, 23.95, 5, "cake smash", y=140, rot=-1)
E.append(el(21.0, 23.95, 520, 290, paper('<div class="hand big">first birthday</div><div class="hand">with mom &amp; dad</div>', cls="paper torn"), rot=3, w=480))
E.append(el(24.0, 27.95, 60, 60, '<div class="hdr">' + star("&#10003;", color="#9fd6bb") + '<div class="label lg">the final photos</div></div>', rot=-1.5))

# 28–30s  kết (đặt dưới, không che mặt)
E.append(el(28.0, 30.5, 90, 1330,
            f'<div class="paper" style="{SAGE};text-align:center;padding:40px 30px 36px"><i class="tape"></i>'
            '<div class="script" style="color:#fffaf0;text-shadow:none;font-size:58px">see you at</div>'
            '<div class="title" style="font-size:112px;text-shadow:0 3px 0 rgba(0,0,0,.18)">Tiny Snap Studio</div>'
            + R(28.5, '<div class="label" style="margin-top:18px">book your little one&rsquo;s session</div>') + '</div>',
            rot=-2, w=900))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
