"""Post 09 — 3 bài Instagram 4:5 (1080×1350) từ ảnh 1st birthday (Video 01): 1 collage + 2 carousel. CHỈ ảnh có bé (bỏ ảnh gia đình).
Chạy: python3 posts.py  ->  work/09-posts-cake-smash/post<N>_<k>.jpg"""
import os, glob, json, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PH = os.path.join(ROOT, "work", "01-quy-trinh-chup", "photos")
OUT = os.path.join(ROOT, "work", "09-posts-cake-smash"); os.makedirs(OUT, exist_ok=True)
F = os.path.join(ROOT, ".cache", "fonts")
ff = lambda pat: "file://" + glob.glob(f"{F}/*/**/files/{pat}", recursive=True)[0]
CSS = f"""@font-face{{font-family:Playfair;font-style:italic;src:url('{ff('playfair-display-latin-400-italic.woff2')}')}}
@font-face{{font-family:Mont;font-weight:500;src:url('{ff('montserrat-latin-500-normal.woff2')}')}}
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#f4f1ea}}
.ph{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.t{{position:absolute;left:0;right:0;text-align:center;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.45),0 0 30px rgba(0,0,0,.3)}}
.ttl{{font-family:Playfair;font-style:italic;font-size:96px;line-height:1.05}}
.caps{{font-family:Mont;font-weight:500;font-size:28px;letter-spacing:7px;text-transform:uppercase;margin-top:12px}}
.rule{{width:220px;height:2px;background:#fff;margin:22px auto}}
.sub{{font-family:Mont;font-weight:500;font-size:30px}}
.emo{{font-family:'Noto Color Emoji';font-size:38px;margin-top:12px;letter-spacing:10px;text-shadow:none}}
.pill{{display:inline-block;padding:12px 34px;border-radius:40px;background:rgba(20,10,10,.55);font-family:Mont;font-weight:500;
  font-size:34px;letter-spacing:4px;text-transform:uppercase;color:#fff;text-shadow:none}}
.shade{{position:absolute;left:0;right:0;height:520px}}
.cell{{position:absolute;overflow:hidden}}
.ink{{color:#33403a;text-shadow:none}}"""
img = lambda name, pos="50% 40%", extra="": f'<img class="ph" src="file://{PH}/193A{name}.jpg" style="object-position:{pos};{extra}">'
cell = lambda x, y, w, h, name, pos="50% 50%", z=1: f'<div class="cell" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{img(name, pos, f"transform:scale({z});transform-origin:{pos}")}</div>'
pages = {}

# Post 1 — COLLAGE 1 ảnh: "turning one" — 2 set (sage wild one + trắng cake smash), nền kem
G = 12
pages["post1_1"] = ('<div style="position:absolute;inset:0;background:#e9e2d4"></div>'
    +     '<div class="t ink" style="top:58px"><div class="ttl" style="font-size:88px">turning one</div>'
    '<div class="caps" style="font-size:24px">first birthday &middot; Tiny Snaps Studio</div></div>'
    + cell(G, 250, 528, 640, "7031", "45% 50%") + cell(540 + G, 250, 528, 640, "7290", "35% 75%", 1.3)
    + cell(G, 902, 345, 436, "6989", "45% 70%", 1.35) + cell(G + 357, 902, 346, 436, "7062", "55% 60%")
    + cell(G + 715, 902, 345, 436, "7403", "50% 75%", 1.6))

# Post 2 — carousel "first taste of cake" (set trắng)
for k, (n, pos) in enumerate([("7395", "50% 60%"), ("7403", "50% 60%"), ("7278", "35% 60%")], 1):
    pages[f"post2_{k}"] = img(n, pos) + ((
        '<div class="t ink" style="top:80px"><div class="ttl" style="font-size:84px">first taste of cake 🎂</div>'
        '<div class="caps" style="font-size:24px">cake smash &middot; Tiny Snaps Studio</div></div>') if k == 1 else "")

# Post 3 — carousel "wild one" (set sage xanh)
for k, (n, pos) in enumerate([("6989", "50% 70%"), ("7031", "45% 60%"), ("6962", "45% 60%")], 1):
    pages[f"post3_{k}"] = img(n, pos) + ((
        '<div class="shade" style="top:0;height:380px;background:linear-gradient(rgba(40,55,40,.45),transparent)"></div>'
        '<div class="t" style="top:80px"><div class="ttl" style="font-size:96px">wild one 🌿</div>'
        '<div class="caps" style="font-size:24px">first birthday &middot; Tiny Snaps Studio</div></div>') if k == 1 else "")

for name, body in pages.items():
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of %s){await p.goto('file://%s/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:'%s/'+n+'.jpg',type:'jpeg',quality:92});}
await b.close();})();""" % (json.dumps(list(pages)), OUT, OUT)
subprocess.run(["node", "-e", js], check=True)
print("\n".join(f"{OUT}/{n}.jpg" for n in pages))
