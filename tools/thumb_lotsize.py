"""Catchy 9:16 cover for the Lot Size reel (also the YouTube Shorts thumbnail). Key text inside the centre 1080x1440.

  python tools/thumb_lotsize.py reels/2026-12-04-lot-size
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402

W, H = 1080, 1920
G, R, Y = "#22e58b", "#ff3b5c", "#fbbf24"


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'P';src:url('file:///{fonts}/Poppins-ExtraBold.ttf');font-weight:900}}
@font-face{{font-family:'H';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(circle at 50% 50%,#1c0609 0%,#070707 55%,#000 100%);
 font-family:'P','H',sans-serif;position:relative;color:#fff}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 2px,transparent 2px),
 linear-gradient(90deg,#ffffff08 2px,transparent 2px);background-size:72px 72px}}
.top{{position:absolute;left:0;right:0;top:250px;text-align:center}}
.pill{{display:inline-block;padding:10px 30px;border-radius:40px;background:{Y};color:#111;font:900 40px 'P';letter-spacing:.06em}}
.l1{{font:900 104px/1.1 'H','P';margin-top:26px;text-shadow:0 6px 30px #000}}
.l2{{display:inline-block;margin-top:10px;padding:4px 40px 16px;background:{R};border-radius:26px;
 font:900 128px/1.1 'P','H';transform:rotate(-3deg);box-shadow:0 0 70px {R}aa}}
.l2 small{{font:900 92px 'H'}}
.cmp{{position:absolute;left:70px;right:70px;top:860px;display:flex;gap:36px}}
.cb{{flex:1;padding:30px 10px 26px;border-radius:36px;text-align:center}}
.bad{{background:#2a0a10;border:7px solid {R};box-shadow:0 0 60px {R}77}}
.good{{background:#0b1f17;border:7px solid {G};box-shadow:0 0 60px {G}77}}
.cl{{font:900 72px 'P'}}
.cv{{font:900 150px/1.05 'P'}}
.bad .cv{{color:{R};text-shadow:0 0 40px {R}}}
.good .cv{{color:{G};text-shadow:0 0 40px {G}}}
.tag{{font:900 34px 'P';letter-spacing:.1em;color:#ffffffaa;margin-top:6px}}
.fm{{position:absolute;left:0;right:0;top:1320px;text-align:center}}
.fm span{{display:inline-block;padding:14px 40px 20px;border-radius:24px;background:#0e0e0e;border:5px solid {Y};
 font:900 64px 'H','P';color:{Y};box-shadow:0 0 40px {Y}66}}
.ctx{{position:absolute;left:0;right:0;top:780px;text-align:center;font:900 40px 'P','H';color:#ffffffaa}}
.brand{{position:absolute;left:0;right:0;top:1560px;text-align:center;font:900 32px 'P';letter-spacing:.2em;color:#ffffff88}}
</style></head><body><div class="grid"></div>
<div class="top"><div class="pill">LOT SIZE KAISE NIKALE?</div>
<div class="l1">1 ट्रेड में</div><div class="l2">-10% <small>उड़ गया?</small></div></div>
<div class="ctx">$1,000 अकाउंट · SL 20 PIPS</div>
<div class="cmp"><div class="cb bad"><div class="cl">0.5 LOT</div><div class="cv">-10%</div><div class="tag">GALAT</div></div>
<div class="cb good"><div class="cl">0.05 LOT</div><div class="cv">-1%</div><div class="tag">SAHI</div></div></div>
<div class="fm"><span>1% रूल का फ़ॉर्मूला</span></div>
<div class="brand">TRADE WITH CAPTAIN PRAVIN</div>
</body></html>"""
    hp = os.path.join(folder, "thumb.html")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(doc)
    out = os.path.join(folder, "thumb.png")
    screenshot(hp, out, W, H)
    print("wrote", out)


if __name__ == "__main__":
    main()
