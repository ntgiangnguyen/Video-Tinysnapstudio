"""Video 03 — Christmas mini session, bản LAST CALL (20s, nhạc 120 bpm + chuông xe tuần lộc, không voice).
Ngày mở thêm cuối cùng: thứ Bảy 12/12/2026. CTA: DM "Christmas" để đặt lịch.
Chạy: python3 graphics.py <work_dir>  ->  <work_dir>/overlay.html"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

RED = "background:#b3262d;color:#fffaf0"
E = []
# 0–3,5s  hook khẩn — hiện ngay khung đầu, đặt trên tường để không che bé và chó
E.append(el(-1, 3.45, 100, 80,
            f'<div class="paper" style="{RED};text-align:center;padding:34px 30px 32px"><i class="tape"></i>'
            '<div class="label lg" style="font-size:44px;letter-spacing:4px">LAST CALL</div>'
            '<div class="title" style="font-size:100px;margin-top:18px;text-shadow:0 3px 0 rgba(0,0,0,.2)">1 final day of<br>Christmas minis</div>'
            + R(0.6, '<div class="script" style="color:#fffaf0;text-shadow:none;font-size:62px;margin-top:10px">Saturday, Dec 12</div>') + '</div>',
            rot=-2, w=880))
# 3,5–16,5s  nhãn nhắc ngày, giữ suốt video
E.append(el(3.5, 16.45, 0, 70, '<div style="text-align:center"><span class="label lg">last day &middot; Sat, Dec 12</span></div>', rot=-1.5, w=1080))
# 6,8–9s  chú chó
E.append(el(6.8, 8.95, 560, 1250, paper('<div class="hand">+ one very fluffy</div><div class="hand big">assistant</div>', tape=True), rot=4, w=430))
# 12,4–15s
E.append(el(12.4, 14.95, 120, 1300, paper('<div class="hand">your last chance</div><div class="hand big">before Christmas</div>', tape=True), rot=-3, w=470))
# 16,5–20s  CTA
E.append(el(16.5, 20.5, 80, 1250,
            f'<div class="paper" style="{RED};text-align:center;padding:40px 30px 36px"><i class="tape"></i>'
            '<div class="script" style="color:#fffaf0;text-shadow:none;font-size:60px">to grab a spot</div>'
            '<div class="title" style="font-size:112px;text-shadow:0 3px 0 rgba(0,0,0,.2)">DM &ldquo;Christmas&rdquo;</div>'
            + R(17.1, '<div class="label" style="margin-top:18px">last day &middot; Saturday, Dec 12</div>')
            + R(17.6, '<div class="script" style="color:#fffaf0;text-shadow:none;font-size:52px;margin-top:12px">Tiny Snaps Studio</div>') + '</div>',
            rot=-2, w=920))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
