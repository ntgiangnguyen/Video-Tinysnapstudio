"""Video 03 — Christmas mini session (20s, nhạc 120 bpm + chuông xe tuần lộc, không voice).
Chạy: python3 graphics.py <work_dir>  ->  <work_dir>/overlay.html"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

RED = "background:#8e2a2f;color:#fffaf0"
E = []
# 0–3,5s  hook — hiện ngay từ khung đầu, đặt dưới để không che mặt bé
E.append(el(-1, 3.45, 110, 90,
            f'<div class="paper" style="{RED};text-align:center;padding:34px 30px 30px"><i class="tape"></i>'
            '<div class="script" style="color:#fffaf0;text-shadow:none;font-size:60px">a tiny</div>'
            '<div class="title" style="font-size:104px;text-shadow:0 3px 0 rgba(0,0,0,.2)">Christmas<br>mini session</div></div>',
            rot=-2, w=860))
# 6,5–9s  chú chó xuất hiện cùng bé
E.append(el(6.8, 8.95, 560, 1250, paper('<div class="hand">+ one very fluffy</div><div class="hand big">assistant</div>', tape=True), rot=4, w=430))
# 12–15s  gấu bông
E.append(el(12.4, 14.95, 80, 230, '<span class="label lg">cozy little moments</span>', rot=-1.5))
# 17,5–20s  kết
E.append(el(17.4, 20.5, 90, 1330,
            f'<div class="paper" style="{RED};text-align:center;padding:40px 30px 36px"><i class="tape"></i>'
            '<div class="script" style="color:#fffaf0;text-shadow:none;font-size:62px">merry Christmas from</div>'
            '<div class="title" style="font-size:108px;text-shadow:0 3px 0 rgba(0,0,0,.2)">Tiny Snap Studio</div></div>',
            rot=-2, w=900))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
