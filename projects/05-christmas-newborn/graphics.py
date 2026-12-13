"""Video 05 — Christmas newborn: hậu trường → ảnh final (chỉ set đỏ Noel). 20s, 120 bpm. Chữ kiểu .soft (video mẫu Turning One),
trong vùng an toàn Instagram (y ~400–720). Chạy: python3 graphics.py <work_dir>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

X, TOP = 80, 350
E = []


def chap(t0, t1, n, title, sub, emo):
    no = f'<div class="no">{n:02d}</div>' if n else ""
    E.append(el(t0, t1, X, TOP, no + f'<div class="ttl">{title}</div><div class="sub">{sub}</div>' + (f'<div class="emo">{emo}</div>' if emo else ""), cls="soft", w=900))


def center(t0, t1, y, title, caps, sub, emo):
    E.append(el(t0, t1, 0, y, f'<div class="ttl" style="font-size:108px;margin:0">{title}</div><div class="caps">{caps}</div>'
                f'<div class="rule"></div><div class="sub">{sub}</div><div class="emo">{emo}</div>', cls="soft c", w=1080))


center(-1, 2.9, 420, "first Christmas", "newborn session", "behind the scenes", "🎄🤍")
chap(3.0, 5.9, 1, "the christmas set", "red wrap, cozy bed &amp; gingerbread", "")
chap(6.0, 7.9, 2, "gentle hands", "every pose, slow &amp; soft", "")
chap(8.0, 10.4, 3, "sleepy little face", "the sweetest part of the day", "")
chap(10.5, 16.9, 0, "the final photos", "baby&rsquo;s first Christmas", "✨🎄")
center(17.0, 20.5, 340, "Tiny Snaps Studio", "newborn sessions", "DM us to book your little one", "🤍👶🤍")

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
