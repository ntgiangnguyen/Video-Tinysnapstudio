"""Video 08 bản 2 — hậu trường Christmas newborn, 45s, CHỈ set đỏ Noel, từ clip dài IMG_1453 (17:44).
Chủ kênh: chữ chỉ ở mở đầu và phần ảnh final; khúc giữa không chữ. Kiểu .soft, vùng an toàn Instagram.
Chạy: python3 graphics.py <work_dir> <t_final> <dur>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

W, TF, DUR = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
E = []
# HOOK (bản 2): mở ngay bằng cận cảnh bé cười, chữ to ở vùng an toàn
E.append(el(-1, 4.5, 0, 340, '<div class="caps">first Christmas · newborn session</div>'
            '<div class="ttl" style="font-size:124px;line-height:1.02;margin:14px 0 0">she smiled<br>in her sleep 🥹</div>'
            '<div class="sub" style="margin-top:16px">wait for all her smiles…</div>', cls="soft c", w=1080))
E.append(el(TF, DUR + 0.5, 0, 330, '<div class="ttl" style="font-size:96px;margin:0">the final photos</div><div class="caps">Tiny Snap Studio</div>'
            '<div class="sub" style="margin-top:10px">DM us to book your newborn session 🎄</div>', cls="soft c", w=1080))
build(E, [], os.path.join(W, "overlay.html"))
