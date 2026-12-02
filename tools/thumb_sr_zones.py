"""Catchy 9:16 cover for the Support Resistance zones reel (also the YouTube Shorts thumbnail).

  python tools/thumb_sr_zones.py reels/2026-12-07-sr-zones
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402
from hf_reel_sr_zones import CS, SUP, LINE  # noqa: E402

W, H = 1080, 1920
G, R, Y = "#22e58b", "#ff3b5c", "#fbbf24"
P0, P1, YT, YB = 45.5, 65, 720, 1250
CX0, CSTEP, CW = 70, 34, 24


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - P0) / (P1 - P0) * (YB - YT)


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    cs = ""
    for i, (o, c, hi, lo) in enumerate(CS):
        col = G if c >= o else R
        x = px(i)
        top, bot = py(max(o, c)), py(min(o, c))
        cs += (f'<g style="filter:drop-shadow(0 0 8px {col})"><line x1="{x + CW / 2}" y1="{py(hi):.0f}" x2="{x + CW / 2}" '
               f'y2="{py(lo):.0f}" stroke="{col}" stroke-width="5"/><rect x="{x}" y="{top:.0f}" width="{CW}" '
               f'height="{max(bot - top, 5):.0f}" rx="4" fill="{col}"/></g>')
    z0, z1 = py(SUP[1]), py(SUP[0])
    svg = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">'
           f'<rect x="40" y="{z0:.0f}" width="{W - 80}" height="{z1 - z0:.0f}" rx="12" fill="{G}" opacity="0.25" stroke="{G}" '
           f'stroke-width="5" style="filter:drop-shadow(0 0 20px {G})"/>{cs}'
           f'<line x1="40" y1="{py(LINE - 0.9):.0f}" x2="{W - 40}" y2="{py(LINE - 0.9):.0f}" stroke="{R}" stroke-width="5" '
           f'stroke-dasharray="18 12"/></svg>')
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'P';src:url('file:///{fonts}/Poppins-ExtraBold.ttf');font-weight:900}}
@font-face{{font-family:'H';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(circle at 50% 55%,#0a1a24 0%,#05080c 55%,#000 100%);
 font-family:'P','H',sans-serif;position:relative;color:#fff}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 2px,transparent 2px),
 linear-gradient(90deg,#ffffff08 2px,transparent 2px);background-size:72px 72px}}
.top{{position:absolute;left:0;right:0;top:240px;text-align:center}}
.pill{{display:inline-block;padding:10px 30px;border-radius:40px;background:{Y};color:#111;font:900 40px 'P';letter-spacing:.06em}}
.l1{{font:900 84px/1.1 'H','P';margin-top:24px;text-shadow:0 6px 30px #000}}
.l2{{display:inline-block;margin-top:30px;padding:4px 40px 16px;background:{R};border-radius:26px;font:900 96px/1.1 'H','P';
 transform:rotate(-3deg);box-shadow:0 0 70px {R}aa}}
.tg{{position:absolute;padding:8px 26px 12px;border-radius:20px;font:900 56px 'P'}}
.bad{{left:60px;top:{py(LINE - 0.9) + 150:.0f}px;background:#111;color:{R};border:6px solid {R};box-shadow:0 0 40px {R}88}}
.good{{right:60px;top:{py(LINE - 0.9) + 150:.0f}px;background:{G};color:#04120b;box-shadow:0 0 40px {G}88}}
.brand{{position:absolute;left:0;right:0;top:1560px;text-align:center;font:900 32px 'P';letter-spacing:.2em;color:#ffffff88}}
</style></head><body><div class="grid"></div>{svg}
<div class="top"><div class="pill">SUPPORT RESISTANCE</div>
<div class="l1">अभी भी लाइन खींचते हो?</div><div class="l2">SL इसलिए हिट होता है?</div></div>
<div class="tg bad">LINE ✕</div><div class="tg good">ZONE ✓</div>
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
