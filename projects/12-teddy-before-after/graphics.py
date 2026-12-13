"""Chữ chỉ ở hook (đầu) và cuối — chủ kênh 13/12: không viết nhiều chữ. Kiểu .soft, vùng an toàn Instagram.
Chạy: python3 graphics.py <work_dir> <t_end> <dur>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *
W, TE, DUR = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
FS = 84
HOOK, HOOK_SUB = "POV: your baby's first<br>teddy bear set 🧸", ""
E = [el(-1, 2.9, 0, 380, f'<div class="ttl" style="font-size:{FS}px;margin:0;white-space:normal;line-height:1.1">{HOOK}</div>' + (f'<div class="caps">{HOOK_SUB}</div>' if HOOK_SUB else "") + '', cls="soft c ink", w=1080),
     el(TE + 0.2, DUR + 0.5, 0, 340, '<div class="ttl" style="font-size:84px;margin:0">Tiny Snaps Studio</div>'
        '<div class="caps" style="font-size:26px">DM us to book your newborn session</div>', cls="soft c", w=1080)]
build(E, [], os.path.join(W, "overlay.html"))
