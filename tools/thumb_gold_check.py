"""Cover for the "Gold trade se pehle 4 check" reel (cream Market Story look, matches hf_reel_gold_check.py).

  python tools/thumb_gold_check.py reels/2026-12-05-gold-checklist
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402
import hf_reel_gold_check as G  # noqa: E402

W, H = 1080, 1920
RED, INK, GRN, YEL = "#e63946", "#111111", "#16a34a", "#f5b700"


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    # reuse the reel's synthetic chart, scaled into a card
    ch = G.candles(G.FIRST, G.LAST) + \
        f'<polyline points="{G.line(G.E50, G.FIRST, G.LAST)}" fill="none" stroke="#2f6fd6" stroke-width="6"/>' + \
        f'<polyline points="{G.line(G.E20, G.FIRST, G.LAST)}" fill="none" stroke="{YEL}" stroke-width="6"/>'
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
.pl span{{display:inline-block;background:{INK};color:#fff;font:900 36px 'P';letter-spacing:.06em;padding:10px 30px;border-radius:30px}}
.h1{{top:290px;font:900 150px/1.05 'HI'}}
.h1 b{{color:{RED}}}
.st{{position:absolute;font:900 62px 'P';color:{RED};border:8px solid {RED};border-radius:14px;padding:4px 24px;background:#ffffffcc}}
#card{{position:absolute;left:80px;top:690px;width:920px;height:640px;background:#fff;border-radius:28px;box-shadow:0 18px 44px #0000001f;
 overflow:hidden}}
#card svg{{position:absolute;left:-40px;top:-470px}}
.ck{{top:1390px}}
.ck b{{display:inline-block;background:{RED};color:#fff;font:900 190px/1 'P';padding:6px 46px 22px;border-radius:30px;
 vertical-align:middle;box-shadow:0 14px 40px #e6394666}}
.ck span{{display:inline-block;font:900 130px/1 'P';margin-left:26px;vertical-align:middle;letter-spacing:-.03em}}
.sub{{top:1640px;font:900 64px 'HI'}}
.brand{{top:1800px;font:900 26px 'P';letter-spacing:.2em;color:#00000066}}
</style></head><body><svg class="bg" width="{W}" height="{H}">{arcs}</svg>
<div id="tb"><div id="bl">CAPTAIN PRAVIN<i></i></div><div id="sr">GOLD CHECKLIST · XAUUSD</div></div>
<div class="c pl" style="top:180px"><span>GOLD · XAUUSD</span></div>
<div class="c h1">रोज़ <b>SL हिट?</b></div>
<div id="card"><svg width="1080" height="1300">{ch}</svg></div>
<div class="st" style="left:110px;top:720px;transform:rotate(-10deg)">SL HIT</div>
<div class="st" style="left:640px;top:1180px;transform:rotate(7deg)">SL HIT</div>
<div class="c ck"><b>4</b><span>CHECK</span></div>
<div class="c sub">ट्रेड से पहले ज़रूर करो</div>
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
