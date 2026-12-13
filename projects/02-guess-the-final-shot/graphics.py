"""Video 02 — "Guess the final shot" (14s, nhạc 120 bpm, không voice).
Theo nghiên cứu: chỉ 1 dòng hook ở 0–1,5s, không chữ bán hàng trong video; thương hiệu nhỏ ở cuối.
Chạy: python3 graphics.py <work_dir>  ->  <work_dir>/overlay.html"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

E = []
# 0–1,5s  hook — hiện ngay từ khung đầu
E.append(el(-1, 1.45, 0, 300,
            '<div class="hook"><div class="script" style="text-align:center;font-size:70px">an empty wall&hellip;</div>'
            '<div class="title" style="font-size:118px;margin-top:10px">guess the<br>final shot</div></div>',
            w=1080))
# 1,5–7,5s  câu hỏi nhỏ giữ người xem tới cuối
E.append(el(1.5, 7.45, 0, 150, '<div style="text-align:center"><span class="label lg">wait for it&hellip;</span></div>', rot=-1.5, w=1080))
# 12–14s  thương hiệu nhỏ, đặt dưới
E.append(el(12.2, 14.5, 0, 1700, '<div class="script" style="text-align:center;font-size:60px">Tiny Snaps Studio</div>', w=1080))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
