"""Cover for the "Bitcoin ~60% neeche: 3 baatein" reel (cream Market Story look).

  python tools/thumb_btc_crash.py reels/2026-12-04-btc-girawat
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402
import hf_reel_btc_crash as B  # noqa: E402

W, H = 1080, 1920
RED, INK, GRN, ORG = "#e63946", "#111111", "#16a34a", "#f7931a"


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    x0, x1, yt, yb = 60, 860, 60, 520

    def yy(p):
        return yb - (p - 40) / (135 - 40) * (yb - yt)
    path = B.walk(11, [(0, 95), (0.12, 112), (0.22, 126), (0.45, 104), (0.62, 88), (0.8, 74), (0.92, 60), (1.0, 51)])
    pts = " ".join(f"{x0 + f * (x1 - x0):.0f},{yy(p):.0f}" for f, p in path)
    area = f"{x0},{yb + 40} {pts} {x1},{yb + 40}"
    arcs = "".join(f'<circle cx="980" cy="260" r="{r}" fill="none" stroke="#e4dfd6" stroke-width="{w}"/>'
                   for r, w in [(520, 26), (610, 14), (700, 8)])
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'P';src:url('file:///{fonts}/Poppins-ExtraBold.ttf');font-weight:900}}
@font-face{{font-family:'HI';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#f2efe9;font-family:'P',sans-serif;color:{INK};position:relative}}
svg.bg{{position:absolute;left:0;top:0}}
#tb{{position:absolute;left:60px;right:60px;top:70px;display:flex;justify-content:space-between;align-items:center}}
#bl{{font:900 28px 'P';letter-spacing:.04em;position:relative}}
#bl i{{position:absolute;left:0;top:44px;width:70px;height:6px;background:{RED};border-radius:3px}}
#sr{{background:{RED};color:#fff;font:900 24px 'P';letter-spacing:.06em;padding:8px 22px;border-radius:30px}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.coin{{position:absolute;left:90px;top:200px;width:200px;height:200px;border-radius:50%;background:{ORG};color:#fff;
 font:900 130px/200px 'P';text-align:center;box-shadow:0 20px 50px #f7931a66;transform:rotate(-12deg)}}
.h1{{top:430px;font:900 140px/1.08 'HI'}}
.h1 b{{color:{RED}}}
#card{{position:absolute;left:80px;top:760px;width:920px;height:600px;background:#fff;border-radius:28px;box-shadow:0 18px 44px #0000001f;overflow:hidden}}
#card svg{{position:absolute;left:0;top:0}}
.pct{{position:absolute;left:130px;top:1160px;background:{RED};color:#fff;font:900 150px/1 'P';padding:10px 40px 26px;border-radius:30px;
 box-shadow:0 14px 40px #e6394666;transform:rotate(-6deg)}}
.tg{{position:absolute;font:900 40px 'P';color:#fff;padding:6px 20px;border-radius:14px}}
.ck{{top:1480px}}
.ck b{{display:inline-block;background:{INK};color:#fff;font:900 120px/1 'P';padding:6px 36px 18px;border-radius:26px;vertical-align:middle}}
.ck span{{display:inline-block;font:900 100px/1 'HI';margin-left:22px;vertical-align:middle}}
.sub{{top:1650px;font:900 56px 'HI'}}
.brand{{top:1800px;font:900 26px 'P';letter-spacing:.2em;color:#00000066}}
</style></head><body><svg class="bg" width="{W}" height="{H}">{arcs}</svg>
<div id="tb"><div id="bl">CAPTAIN PRAVIN<i></i></div><div id="sr">MARKET SABAK · BTC</div></div>
<div class="coin">₿</div>
<div class="c h1">सस्ता है<br>या <b>ट्रैप?</b></div>
<div id="card"><svg width="920" height="600"><polygon points="{area}" fill="{RED}" fill-opacity="0.12"/>
<polyline points="{pts}" fill="none" stroke="{ORG}" stroke-width="10" stroke-linejoin="round"/></svg></div>
<div class="tg" style="left:230px;top:790px;background:{GRN}">$126K</div>
<div class="tg" style="left:800px;top:1245px;background:{RED}">$51K</div>
<div class="pct">-59%</div>
<div class="c ck"><b>3</b><span>बातें समझो</span></div>
<div class="c sub">बिटकॉइन की बड़ी गिरावट</div>
<div class="c brand">TRADE WITH CAPTAIN PRAVIN</div>
</body></html>"""
    hp = os.path.join(folder, "thumb.html")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(doc)
    out = os.path.join(folder, "thumb.png")
    screenshot(hp, out, W, H)
    print("wrote", out)


if __name__ == "__main__":
    main()
