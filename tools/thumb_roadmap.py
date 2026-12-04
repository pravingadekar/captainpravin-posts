"""Cover for the "2027 Trading Roadmap: 5 steps" reel (cream Market Story look).

  python tools/thumb_roadmap.py reels/2026-12-04-roadmap-2027
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402

W, H = 1080, 1920
RED, INK, GRN = "#e63946", "#111111", "#16a34a"
STEPS = [("1", "DEMO", 150, 1500), ("2", "CAPITAL", 330, 1380), ("3", "RISK 1%", 560, 1360), ("4", "1:2", 760, 1240), ("5", "LIMIT", 930, 1200)]


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    arcs = "".join(f'<circle cx="980" cy="260" r="{r}" fill="none" stroke="#e4dfd6" stroke-width="{w}"/>'
                   for r, w in [(520, 26), (610, 14), (700, 8)])
    road = (f'<path d="M150 1500 C 250 1420, 260 1380, 330 1380 S 480 1390, 560 1360 S 700 1250, 760 1240 S 880 1200, 930 1200" '
            f'fill="none" stroke="#cfc8bb" stroke-width="16" stroke-linecap="round"/>')
    for n, lab, x, y in STEPS:
        last = n == "5"
        road += (f'<circle cx="{x}" cy="{y}" r="46" fill="{RED if last else "#fff"}" stroke="{INK}" stroke-width="6"/>'
                 f'<text x="{x}" y="{y + 15}" text-anchor="middle" fill="{"#fff" if last else INK}" style="font:900 44px P">{n}</text>'
                 f'<text x="{x}" y="{y + 90}" text-anchor="middle" fill="{INK}" style="font:900 28px P">{lab}</text>')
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
.yr{{top:210px;font:900 330px/1 'P';color:{RED};letter-spacing:-.05em}}
.h1{{top:560px;font:900 130px/1.1 'HI'}}
.pl{{top:800px}}
.pl span{{display:inline-block;background:{INK};color:#fff;font:900 70px 'HI';padding:14px 44px 22px;border-radius:30px}}
.chips{{top:990px}}
.chips span{{display:inline-block;margin:0 12px;background:#fff;border:6px solid {GRN};color:{GRN};font:900 54px 'P';padding:8px 30px;
 border-radius:24px;box-shadow:0 14px 30px #0000001a}}
.brand{{top:1800px;font:900 26px 'P';letter-spacing:.2em;color:#00000066}}
</style></head><body><svg class="bg" width="{W}" height="{H}">{arcs}{road}</svg>
<div id="tb"><div id="bl">CAPTAIN PRAVIN<i></i></div><div id="sr">2027 ROADMAP · FOREX</div></div>
<div class="c yr">2027</div>
<div class="c h1">ट्रेडिंग रोडमैप</div>
<div class="c pl"><span>5 स्टेप · सेव करो</span></div>
<div class="c chips"><span>1% RISK</span><span>1 : 2</span></div>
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
