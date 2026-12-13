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


# Post 4 (13/12) — COLLAGE 1 ảnh "baby's first Christmas": 5 ảnh set đỏ (bonnet + headband cầm quà), nền đỏ đậm
def cell(x, y, w, h, name, pos="50% 40%", z=1):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden">'
            + img(name, pos, f"transform:scale({z});transform-origin:{pos}") + '</div>')
G = 12
pages["post4_1"] = ('<div class="t" style="top:58px"><div class="ttl" style="font-size:86px">baby&rsquo;s first Christmas</div>'
    '<div class="caps" style="font-size:24px">newborn session &middot; Tiny Snaps Studio</div></div>'
    + cell(G, 250, 528, 640, "3392tw2", "50% 35%", 1.15) + cell(540 + G, 250, 528, 640, "3410", "50% 35%", 1.15)
    + cell(G, 902, 345, 436, "3400", "40% 30%", 1.3) + cell(G + 357, 902, 346, 436, "3402", "50% 30%", 1.2)
    + cell(G + 715, 902, 345, 436, "3418b", "55% 30%", 1.3))

for name, body in pages.items():
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of %s){await p.goto('file://%s/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:'%s/'+n+'.jpg',type:'jpeg',quality:92});}
await b.close();})();""" % (json.dumps(list(pages)), OUT, OUT)
subprocess.run(["node", "-e", js], check=True)
print("\n".join(f"{OUT}/{n}.jpg" for n in pages))
