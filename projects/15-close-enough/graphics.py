"""Video 15: chữ hook "money can't buy happiness… close enough" hiện dần từng dòng (mẫu chủ kênh lưu 14/12), chữ cuối. Vùng an toàn Instagram.
Chạy: python3 graphics.py <work_dir> <t_end> <dur>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *
W, TE, DUR = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
T1 = 5.6   # chữ hook tắt
S = 'style="font-size:{}px;margin:0;line-height:1.05"'
Y0 = 860   # khối chữ ở nửa dưới (nền trống), không đè mặt bé
L = [(0.0, Y0, 84, "money can't buy"), (0.5, Y0 + 88, 84, "happiness"),
     (1.6, Y0 + 195, 62, "but it can buy"), (2.1, Y0 + 268, 84, "newborn photos"),
     (3.4, Y0 + 375, 62, "so…"), (3.9, Y0 + 440, 90, "close enough 🤍")]
BOX = el(-1, T1, 90, Y0 - 40, '<div style="width:900px;height:600px;border-radius:40px;background:rgba(246,240,232,.78)"></div>', cls="", w=900)
E = [BOX] + [el(t, T1, 0, y, f'<div class="ttl" {S.format(fs)}>{txt}</div>', cls="soft c ink", w=1080) for t, y, fs, txt in L]
E.append(el(TE + 0.2, DUR + 0.5, 0, 340, '<div class="ttl" style="font-size:84px;margin:0">Tiny Snaps Studio</div>'
            '<div class="caps" style="font-size:26px">DM us to book your newborn session</div>', cls="soft c ink", w=1080))
build(E, [], os.path.join(W, "overlay.html"))
