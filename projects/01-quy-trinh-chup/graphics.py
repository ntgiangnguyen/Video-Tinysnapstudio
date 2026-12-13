"""Video 01 (bản 6, 12/12) — A–Z một buổi chụp ở Tiny Snaps Studio: chỉ bé + hậu trường, KHÔNG mặt ba mẹ. 33s, 120 bpm.
Kiểu chữ theo video mẫu "Turning One Birthday Vlog" của chủ kênh (class .soft trong lib.py):
  số nhỏ "01 ——", tiêu đề Playfair nghiêng trắng, phụ đề Montserrat, emoji; hiện mờ dần, không xoay/nảy.
Vị trí trong VÙNG AN TOÀN Instagram Reels: y ~380–720, x từ 80 (tránh cột nút bên phải).
Trên ảnh thành phẩm nền trắng dùng chữ đậm (ink=True).
Chạy: python3 graphics.py <work_dir>  ->  <work_dir>/overlay.html"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline", "gfx"))
from lib import *

X, TOP = 80, 400
E = []


def chap(t0, t1, n, title, sub, emo, ink=False):
    no = f'<div class="no">{n:02d}</div>' if n else ""
    E.append(el(t0, t1, X, TOP, no + f'<div class="ttl">{title}</div><div class="sub">{sub}</div><div class="emo">{emo}</div>',
                cls="soft ink" if ink else "soft", w=900))


def center(t0, t1, y, title, caps, sub, emo, ink=False):
    E.append(el(t0, t1, 0, y, f'<div class="ttl" style="font-size:112px;margin:0">{title}</div><div class="caps">{caps}</div>'
                f'<div class="rule"></div><div class="sub">{sub}</div><div class="emo">{emo}</div>', cls="soft c ink" if ink else "soft c", w=1080))


center(-1, 2.9, 420, "turning one", "1st birthday session", "behind the scenes vlog", "🤍🎂🤍")
chap(3.0, 5.9, 1, "balloons &amp; lights", "building the set", "🎈✨")
chap(6.0, 8.9, 2, "lights on", "the neon &ldquo;one&rdquo; is glowing", "💡🤍")
chap(9.0, 11.9, 3, "light check", "getting every angle ready", "📷🤍")
chap(12.0, 17.9, 4, "showtime", "the birthday baby arrives", "👶🤍")
chap(18.0, 20.9, 5, "all smiles", "bubbles &amp; giggles", "✨🤍")
chap(21.0, 23.9, 6, "behind the lens", "gentle posing, lots of patience", "📸🤍")
chap(24.0, 28.9, 0, "the final photos", "wild one &middot; sage set", "🌿🤍")
chap(29.0, 30.9, 0, "the final photos", "first birthday &middot; cake smash", "🎂🤍", ink=True)
center(31.0, 33.5, 400, "happy birthday", "Tiny Snaps Studio", "book your little one&rsquo;s session", "🤍👣🤍", ink=True)

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
