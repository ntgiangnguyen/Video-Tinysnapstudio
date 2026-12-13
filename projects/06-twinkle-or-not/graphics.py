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


# Bản 4: classic → twinkle ×2, rồi 4 ảnh headband cầm quà (không chữ), kết câu hỏi
top(-1, 8.0, "twinkle or not?")
pill(-1, 2.35, "classic")
pill(3.0, 5.3, "+ twinkle ✨")
pill(5.8, 7.55, "classic")
pill(8.2, 9.7, "+ twinkle ✨")
E.append(el(8.3, 9.7, 0, 340, '<div class="ttl" style="font-size:76px;margin:0">✨ or 🤍 ?</div>', cls="soft c", w=1080))
E.append(el(13.6, 16.5, 0, 340, '<div class="ttl" style="font-size:76px;margin:0">✨ or 🤍 ?</div>', cls="soft c", w=1080))
E.append(el(13.8, 16.5, 0, 1290, f'<span style="{PILL}">Tiny Snaps Studio</span>', cls="soft c", w=1080))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
