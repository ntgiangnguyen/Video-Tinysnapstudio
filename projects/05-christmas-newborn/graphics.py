"""Video 05 — Christmas newborn: hậu trường → ảnh final. 25s, 120 bpm. Chữ kiểu .soft (video mẫu Turning One),
trong vùng an toàn Instagram (y ~400–720). Chạy: python3 graphics.py <work_dir>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

X, TOP = 80, 400
E = []


def chap(t0, t1, n, title, sub, emo):
    no = f'<div class="no">{n:02d}</div>' if n else ""
    E.append(el(t0, t1, X, TOP, no + f'<div class="ttl">{title}</div><div class="sub">{sub}</div><div class="emo">{emo}</div>', cls="soft", w=900))


def center(t0, t1, y, title, caps, sub, emo):
    E.append(el(t0, t1, 0, y, f'<div class="ttl" style="font-size:108px;margin:0">{title}</div><div class="caps">{caps}</div>'
                f'<div class="rule"></div><div class="sub">{sub}</div><div class="emo">{emo}</div>', cls="soft c", w=1080))


center(-1, 2.9, 420, "first Christmas", "newborn session", "behind the scenes", "🎄🤍")
chap(3.0, 4.9, 1, "gentle hands", "every pose, slow &amp; soft", "🤍")
chap(5.0, 6.4, 0, "the final photo", "set one &middot; christmas red", "✨🎄")
chap(6.5, 8.9, 2, "set two", "soft pink &amp; teddy bears", "🧸🤍")
chap(9.0, 14.9, 3, "sleepy poses", "slept through the whole thing", "😴🤍")
chap(15.0, 17.9, 4, "the little bed", "one last cozy setup", "🎀🤍")
chap(18.0, 22.4, 0, "the final photos", "christmas newborn &middot; 2 sets", "🎄🤍")
center(22.5, 25.5, 340, "Tiny Snap Studio", "newborn sessions", "DM us to book your little one", "🤍👶🤍")

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
