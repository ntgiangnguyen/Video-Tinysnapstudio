"""Video 06 — "twinkle or no twinkle?": cùng 1 ảnh newborn Noel, bản thường → quét sang bản có lấp lánh. 12s.
Ảnh đặt khung 900×1350 ở y=480 (mặt bé ~y 850); chữ trên cùng ở y 340, nhãn ở y ~1290 — trong vùng an toàn Instagram."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

E = []
PILL = ('display:inline-block;padding:12px 34px;border-radius:40px;background:rgba(20,10,10,.55);'
        'font-family:Mont;font-weight:500;font-size:36px;letter-spacing:4px;text-transform:uppercase;text-shadow:none')


def top(t0, t1, title, sub=""):
    E.append(el(t0, t1, 0, 340, f'<div class="ttl" style="font-size:76px;margin:0">{title}</div>'
                + (f'<div class="caps" style="font-size:28px;margin-top:8px">{sub}</div>' if sub else ""), cls="soft c", w=1080))


def pill(t0, t1, text):
    E.append(el(t0, t1, 0, 1290, f'<span style="{PILL}">{text}</span>', cls="soft c", w=1080))


top(-1, 9.3, "twinkle or no twinkle?", "christmas newborn &middot; the edit")
pill(-1, 2.35, "classic")
pill(3.0, 4.75, "+ twinkle ✨")
pill(5.25, 6.75, "classic")
pill(7.4, 9.3, "+ twinkle ✨")
E.append(el(9.4, 12.5, 0, 340, '<div class="ttl" style="font-size:76px;margin:0">which one is yours?</div>'
            '<div class="caps" style="font-size:28px;margin-top:8px">comment ✨ or 🤍</div>', cls="soft c", w=1080))
E.append(el(9.8, 12.5, 0, 1290, f'<span style="{PILL}">Tiny Snap Studio</span>', cls="soft c", w=1080))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
