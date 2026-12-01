"""Video 01 — A–Z một buổi chụp ở Tiny Snap Studio (vlog, không voice, nhạc nền 120 bpm).
Chạy: python3 graphics.py <work_dir>  ->  <work_dir>/overlay.html"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

SAGE = "background:#7f9c86;color:#fffaf0"
E = []

# 0–2s  hook: hiện đủ ngay từ 0s
E.append(el(-1, 1.95, 0, 140,
            '<div class="hook"><div class="script" style="margin-left:120px">behind the scenes at</div>'
            '<div class="title" style="font-size:124px">Tiny Snap<br>Studio</div>'
            '<div style="text-align:center;margin-top:26px"><span class="label lg">a kids photoshoot, A &rarr; Z</span></div></div>',
            w=1080))

def step(t0, t1, n, text, y=150, rot=-1.5):
    E.append(el(t0, t1, 60, y, '<div class="hdr">' + star(n) + f'<div class="label lg">{text}</div></div>', rot=rot))

# các bước — đổi đúng lúc cắt cảnh (mỗi phách 0.5s)
step(2.0, 4.95, 1, "roll the backdrop + balloons")
step(5.0, 7.45, 2, "little details", rot=1.5)
E.append(el(5.6, 7.45, 600, 330, paper('<div class="hand">fairy lights</div><div class="hand">+ neon &ldquo;One&rdquo;</div>', tape=True), rot=4, w=400))
step(7.5, 10.45, 3, "test the light", rot=-1)
E.append(el(9.0, 10.45, 560, 300, paper('<div class="mono">set is ready</div><div class="tick">&#10003; all good</div>', tape=False), rot=-4, w=420))
step(10.5, 14.45, 4, "showtime!", y=140, rot=1)
E.append(el(11.2, 14.45, 520, 290, paper('<div class="hand big">first birthday</div><div class="hand">cake smash</div>', cls="paper torn"), rot=3, w=480))
step(14.5, 17.95, 5, "family moments", y=140, rot=-1)
E.append(el(15.3, 17.95, 120, 300, paper('<div class="hand">tiny steps,</div><div class="hand big">' + H(15.9, "big smiles") + '</div>', tape=True), rot=-3, w=460))

# 18–20s  kết
E.append(el(18.0, 20.5, 90, 130,
            f'<div class="paper" style="{SAGE};text-align:center;padding:40px 30px 36px"><i class="tape"></i>'
            '<div class="script" style="color:#fffaf0;text-shadow:none;font-size:58px">see you at</div>'
            '<div class="title" style="font-size:112px;text-shadow:0 3px 0 rgba(0,0,0,.18)">Tiny Snap Studio</div>'
            + R(18.6, '<div class="label" style="margin-top:18px">book your little one&rsquo;s session</div>') + '</div>',
            rot=-2, w=900))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
