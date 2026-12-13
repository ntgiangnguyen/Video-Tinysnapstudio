"""4 bài post Instagram 4:5 (1080×1350) từ ảnh final Christmas newborn.
Chạy: python3 posts.py  ->  work/07-posts-christmas-newborn/post<N>_<k>.jpg (chụp HTML bằng Playwright)."""
import os, glob, json, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PH = os.path.join(ROOT, "work", "05-christmas-newborn", "photos")
OUT = os.path.join(ROOT, "work", "07-posts-christmas-newborn"); os.makedirs(OUT, exist_ok=True)
F = os.path.join(ROOT, ".cache", "fonts")
ff = lambda pat: "file://" + glob.glob(f"{F}/*/**/files/{pat}", recursive=True)[0]
CSS = f"""@font-face{{font-family:Playfair;font-style:italic;src:url('{ff('playfair-display-latin-400-italic.woff2')}')}}
@font-face{{font-family:Mont;font-weight:500;src:url('{ff('montserrat-latin-500-normal.woff2')}')}}
@font-face{{font-family:Dancing;font-weight:600;src:url('{ff('dancing-script-latin-600-normal.woff2')}')}}
@font-face{{font-family:Mono;src:url('{ff('ibm-plex-mono-latin-400-normal.woff2')}')}}
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#3a0d10}}
.ph{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.t{{position:absolute;left:0;right:0;text-align:center;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.45),0 0 30px rgba(0,0,0,.3)}}
.ttl{{font-family:Playfair;font-style:italic;font-size:96px;line-height:1.05}}
.caps{{font-family:Mont;font-weight:500;font-size:28px;letter-spacing:7px;text-transform:uppercase;margin-top:12px}}
.rule{{width:220px;height:2px;background:#fff;margin:22px auto}}
.sub{{font-family:Mont;font-weight:500;font-size:30px}}
.emo{{font-family:'Noto Color Emoji';font-size:38px;margin-top:12px;letter-spacing:10px;text-shadow:none}}
.pill{{display:inline-block;padding:12px 34px;border-radius:40px;background:rgba(20,10,10,.55);font-family:Mont;font-weight:500;
  font-size:34px;letter-spacing:4px;text-transform:uppercase;color:#fff;text-shadow:none}}
.shade{{position:absolute;left:0;right:0;height:520px}}"""
img = lambda name, pos="50% 40%", extra="": f'<img class="ph" src="file://{PH}/{name}.jpg" style="object-position:{pos};{extra}">'
pages = {}

# Post 1 — carousel "baby's first Christmas": bìa + 4 ảnh
pages["post1_1"] = (img("3389tw", "50% 30%") +
    '<div class="shade" style="bottom:0;background:linear-gradient(transparent,rgba(30,5,8,.75))"></div>'
    '<div class="t" style="bottom:90px"><div class="ttl">baby&rsquo;s first Christmas</div><div class="caps">newborn session &middot; Tiny Snaps Studio</div>'
    '<div class="emo">🎄🤍</div></div>')
for k, (n, pos) in enumerate([("3400", "50% 35%"), ("3402", "50% 30%"), ("3410", "50% 35%"), ("3418b", "50% 35%")], 2):
    pages[f"post1_{k}"] = img(n, pos)

# Post 2 — carousel "twinkle or no twinkle?": 2 ảnh cùng góc
for k, (n, lab) in enumerate([("3392", "classic"), ("3392tw", "+ twinkle ✨")], 1):
    pages[f"post2_{k}"] = (img(n, "50% 30%") +
        '<div class="shade" style="top:0;height:360px;background:linear-gradient(rgba(30,5,8,.6),transparent)"></div>'
        '<div class="t" style="top:70px"><div class="ttl" style="font-size:80px">twinkle or no twinkle?</div>'
        f'<div class="caps">swipe &rarr; &middot; {k}/2</div></div>'
        f'<div class="t" style="bottom:70px"><span class="pill">{lab}</span></div>')

# Post 3 — 1 bài đơn "one set, two looks": mũ len (3389tw) | vòng hoa (3410) — CHỈ set đỏ Noel
# (set gấu hồng / ảnh 3513 không phải set Noel — chủ kênh nhắc 12/12)
pages["post3_1"] = (
    f'<div style="position:absolute;left:0;top:0;width:536px;height:1350px;overflow:hidden">{img("3389tw", "50% 35%")}</div>'
    f'<div style="position:absolute;left:544px;top:0;width:536px;height:1350px;overflow:hidden">{img("3410", "45% 35%")}</div>'
    '<div style="position:absolute;left:536px;top:0;width:8px;height:1350px;background:#fff"></div>'
    '<div class="shade" style="top:0;height:380px;background:linear-gradient(rgba(30,5,8,.65),transparent)"></div>'
    '<div class="t" style="top:70px"><div class="ttl" style="font-size:78px">bonnet or flower crown?</div>'
    '<div class="caps" style="font-size:24px">one christmas set &middot; two looks</div></div>'
    '<div class="t" style="bottom:70px;left:0;right:544px"><span class="pill" style="font-size:28px">bonnet</span></div>'
    '<div class="t" style="bottom:70px;left:544px;right:0"><span class="pill" style="font-size:28px">crown</span></div>')


# Post 4 (13/12, bản 2 — chủ kênh: bản collage lưới 5 ảnh "chưa đẹp") — 2 phương án:
def cell(x, y, w, h, name, pos="50% 40%", z=1, extra=""):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;{extra}">'
            + img(name, pos, f"transform:scale({z});transform-origin:{pos}") + '</div>')
INK = "color:#6b1418;text-shadow:none"
# A — nền kem, 1 ảnh lớn + 2 ảnh nhỏ, chữ đỏ đậm phía dưới (kiểu tạp chí)
pages["post4a_1"] = ('<div style="position:absolute;inset:0;background:#f5efe6"></div>'
    + cell(56, 56, 600, 1000, "3410", "50% 35%", 1.1)
    + cell(676, 56, 348, 490, "3392tw2", "50% 30%", 1.25) + cell(676, 566, 348, 490, "3400", "40% 30%", 1.3)
    + f'<div class="t" style="top:1100px;{INK}"><div class="ttl" style="font-size:84px">baby&rsquo;s first Christmas</div>'
    '<div class="caps" style="font-size:22px;color:#8a6a5a">newborn session &middot; Tiny Snaps Studio</div></div>')
# B — 3 ảnh in viền trắng xếp chồng nghiêng trên nền đỏ mờ, chữ trắng phía trên
def prt(x, y, w, h, name, pos, rot, z=1.15):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fffaf3;padding:16px 16px 56px;'
            f'transform:rotate({rot}deg);box-shadow:0 18px 40px rgba(0,0,0,.45)">'
            f'<div style="position:relative;width:100%;height:100%;overflow:hidden">{img(name, pos, f"transform:scale({z});transform-origin:{pos}")}</div></div>')
pages["post4b_1"] = (f'<img class="ph" src="file://{PH}/3392tw2.jpg" style="object-position:50% 30%;filter:blur(30px) brightness(.72) saturate(1.25);transform:scale(1.15)">'
    + '<div class="t" style="top:70px"><div class="ttl" style="font-size:84px">baby&rsquo;s first Christmas</div>'
    '<div class="caps" style="font-size:22px">newborn session &middot; Tiny Snaps Studio</div></div>'
    + prt(70, 330, 470, 640, "3400", "40% 30%", -6) + prt(560, 360, 470, 640, "3410", "50% 32%", 5)
    + prt(300, 640, 480, 650, "3392tw2", "50% 30%", -1.5))


# Post 5 (13/12) — theo ảnh tham khảo chủ kênh gửi: ảnh lớn tràn khung + dải ảnh nhỏ / chữ viết tay / tuyết
import random
def snow(n=110, seed=3):
    r = random.Random(seed); out = ""
    for _ in range(n):
        d = r.choice([4, 5, 6, 8, 10, 14]); o = r.uniform(.45, .95); b = 0 if d < 9 else 1.5
        out += (f'<div style="position:absolute;left:{r.uniform(0,1080):.0f}px;top:{r.uniform(0,1350):.0f}px;width:{d}px;height:{d}px;'
                f'border-radius:50%;background:#fff;opacity:{o:.2f};filter:blur({b}px)"></div>')
    return out
def hero(name, pos, z=1.0, tx=0):
    return (f'<img class="ph" src="file://{PH}/{name}.jpg" style="object-position:{pos};'
            f'transform:translateX({tx}%) scale({z});transform-origin:{pos}">')
def fr(x, y, w, h, name, pos, z, extra=""):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;{extra}">'
            f'<img class="ph" src="file://{PH}/{name}.jpg" style="object-position:{pos};transform:scale({z});transform-origin:{pos}"></div>')
SCRIPT = "font-family:Dancing;font-weight:600"

# 5a — dải photobooth 4 ảnh trên ảnh lớn (tham khảo 1 & 2)
X, Y, Wd, Hf, B = 668, 236, 330, 236, 10
strip = f'<div style="position:absolute;left:{X-B}px;top:{Y-B}px;width:{Wd+2*B}px;height:{4*Hf+5*B}px;background:#1b1414;box-shadow:0 16px 40px rgba(0,0,0,.45)"></div>'
for k, (n, pos, z) in enumerate([("3392tw2", "50% 33%", 2.1), ("3400", "47% 30%", 2.2), ("3389tw", "50% 30%", 2.1), ("3418b", "54% 38%", 2.0)]):
    strip += fr(X, Y + k * (Hf + B), Wd, Hf, n, pos, z)
pages["post5a_1"] = (hero("3410", "50% 32%", 1.35, -17) + snow()
    + strip
    + f'<div style="position:absolute;left:450px;top:78px;white-space:nowrap;transform:rotate(-6deg);{SCRIPT};font-size:104px;color:#fff8ef;text-shadow:0 3px 14px rgba(0,0,0,.45)">first Christmas</div>'
    + '<div style="position:absolute;left:64px;bottom:70px;font-family:Mono;font-size:26px;color:#fff;letter-spacing:2px;text-shadow:0 2px 8px rgba(0,0,0,.5)">'
      'newborn session<br>Tiny Snaps Studio</div>')

# 5b — kiểu bìa tạp chí: chữ script lớn chạy ngang ảnh (tham khảo 4)
pages["post5b_1"] = (hero("3389tw", "50% 30%", 1.25) + snow(90, 7)
    + '<div style="position:absolute;inset:0;background:linear-gradient(rgba(20,0,0,.25),transparent 35%)"></div>'
    + '<div style="position:absolute;left:-20px;top:95px;font-family:Dancing;font-weight:600;font-size:330px;line-height:1;color:#fff;opacity:.85;'
      'transform:rotate(-8deg);text-shadow:0 6px 24px rgba(0,0,0,.35)">Merry</div>'
    + '<div class="t" style="top:52px"><span style="font-family:Playfair;font-style:italic;font-size:44px">baby&rsquo;s first Christmas</span></div>'
    + '<div class="t" style="bottom:64px"><div class="caps" style="font-size:24px">newborn session &middot; Tiny Snaps Studio</div></div>')

# 5c — scrapbook: ảnh lớn + cụm ảnh nhỏ cắt dán + lời nhắn viết tay (tham khảo 5)
def pol(x, y, w, h, name, pos, z, rot):
    return fr(x, y, w, h, name, pos, z, f"transform:rotate({rot}deg);border:10px solid #fffaf3;box-shadow:0 10px 24px rgba(0,0,0,.4)")
pages["post5c_1"] = (hero("3418b", "52% 30%", 1.2, 14) + snow(70, 11)
    + pol(60, 90, 250, 320, "3400", "40% 30%", 1.6, -5) + pol(270, 150, 250, 320, "3402", "50% 28%", 1.6, 4)
    + pol(110, 420, 220, 280, "3392tw2", "50% 32%", 1.7, -2)
    + '<div style="position:absolute;left:70px;top:770px;width:470px;font-family:Playfair;font-style:italic;font-size:44px;line-height:1.3;color:#fff8ef;'
      'text-shadow:0 2px 10px rgba(0,0,0,.5)">Dear little one,<br>may your first Christmas<br>be soft &amp; bright</div>'
    + '<div style="position:absolute;left:150px;top:1000px;font-family:Mont;font-weight:500;font-size:22px;letter-spacing:5px;text-transform:uppercase;color:#fff8ef;'
      'text-shadow:0 2px 8px rgba(0,0,0,.5)">&mdash; Tiny Snaps Studio</div>'
    + f'<div style="position:absolute;right:70px;bottom:80px;{SCRIPT};font-size:92px;color:#fff8ef;text-shadow:0 3px 12px rgba(0,0,0,.5)">Merry Christmas!</div>')


# Post 6 (13/12) — ghép basic: lưới 2×2, viền trắng mảnh, không chữ (chủ kênh: "ghép basic bình thường")
g = 10; cw, ch = (1080 - 3 * g) // 2, (1350 - 3 * g) // 2
pages["post6_1"] = ('<div style="position:absolute;inset:0;background:#fff"></div>'
    + fr(g, g, cw, ch, "3392tw2", "50% 35%", 1.1) + fr(2 * g + cw, g, cw, ch, "3410", "50% 35%", 1.1)
    + fr(g, 2 * g + ch, cw, ch, "3400", "45% 35%", 1.15) + fr(2 * g + cw, 2 * g + ch, cw, ch, "3418b", "52% 35%", 1.15))

for name, body in pages.items():
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of %s){await p.goto('file://%s/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:'%s/'+n+'.jpg',type:'jpeg',quality:92});}
await b.close();})();""" % (json.dumps(list(pages)), OUT, OUT)
subprocess.run(["node", "-e", js], check=True)
print("\n".join(f"{OUT}/{n}.jpg" for n in pages))
