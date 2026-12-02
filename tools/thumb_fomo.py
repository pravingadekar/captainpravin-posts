"""Catchy 9:16 cover for the FOMO reel (also the YouTube Shorts thumbnail).

  python tools/thumb_fomo.py reels/2026-12-08-fomo
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402
from hf_reel_fomo import CS, BIG, FOMO_I, RETEST, FOMO_E, SL, TP  # noqa: E402

W, H = 1080, 1920
G, R, Y = "#22e58b", "#ff3b5c", "#fbbf24"
P0, P1, YT, YB = 49, 64, 760, 1300
CX0, CSTEP, CW = 70, 46, 32


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - P0) / (P1 - P0) * (YB - YT)


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    cs = ""
    for i, (o, c, hi, lo) in enumerate(CS[:RETEST + 1]):
        col = G if c >= o else R
        x = px(i)
        top, bot = py(max(o, c)), py(min(o, c))
        cs += (f'<g style="filter:drop-shadow(0 0 {22 if i == BIG else 8}px {col})"><line x1="{x + CW / 2}" y1="{py(hi):.0f}" '
               f'x2="{x + CW / 2}" y2="{py(lo):.0f}" stroke="{col}" stroke-width="5"/><rect x="{x}" y="{top:.0f}" width="{CW}" '
               f'height="{max(bot - top, 6):.0f}" rx="5" fill="{col}"/></g>')
    x0, x1 = px(FOMO_I), W - 40
    box = (f'<rect x="{x0}" y="{py(TP):.0f}" width="{x1 - x0}" height="{py(FOMO_E) - py(TP):.0f}" fill="{G}" opacity="0.3"/>'
           f'<rect x="{x0}" y="{py(FOMO_E):.0f}" width="{x1 - x0}" height="{py(SL) - py(FOMO_E):.0f}" fill="{R}" opacity="0.3"/>'
           f'<line x1="{x0}" y1="{py(FOMO_E):.0f}" x2="{x1}" y2="{py(FOMO_E):.0f}" stroke="#fff" stroke-width="5"/>')
    svg = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">{box}{cs}</svg>'
    bx = px(FOMO_I) + CW / 2
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'P';src:url('file:///{fonts}/Poppins-ExtraBold.ttf');font-weight:900}}
@font-face{{font-family:'H';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(circle at 50% 50%,#2a0a10 0%,#0a0506 55%,#000 100%);
 font-family:'P','H',sans-serif;position:relative;color:#fff}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 2px,transparent 2px),
 linear-gradient(90deg,#ffffff08 2px,transparent 2px);background-size:72px 72px}}
.top{{position:absolute;left:0;right:0;top:230px;text-align:center}}
.pill{{display:inline-block;padding:10px 30px;border-radius:40px;background:{Y};color:#111;font:900 40px 'P';letter-spacing:.06em}}
.l1{{font:900 110px/1.1 'H','P';margin-top:22px;text-shadow:0 6px 30px #000}}
.l2{{display:inline-block;margin-top:26px;padding:4px 44px 16px;background:{R};border-radius:26px;font:900 104px/1.1 'H','P';
 transform:rotate(-3deg);box-shadow:0 0 70px {R}aa}}
.buy{{position:absolute;left:{bx - 250:.0f}px;top:{py(CS[FOMO_I][2]) - 120:.0f}px;padding:6px 24px 10px;border-radius:18px;
 background:{Y};color:#111;font:900 50px 'H','P';box-shadow:0 0 40px {Y}88}}
.rr{{position:absolute;right:50px;top:{py(56) - 20:.0f}px;padding:6px 24px 12px;border-radius:24px;background:#0b0b0bee;
 border:6px solid {R};text-align:center;font:900 92px/1 'P';color:{R};box-shadow:0 0 50px {R}88}}
.rr i{{display:block;font:800 26px 'P';font-style:normal;letter-spacing:.2em;color:#ffffffaa;margin-top:8px}}
.brand{{position:absolute;left:0;right:0;top:1560px;text-align:center;font:900 32px 'P';letter-spacing:.2em;color:#ffffff88}}
</style></head><body><div class="grid"></div>{svg}
<div class="top"><div class="pill">FOMO TRADING</div>
<div class="l1">कैंडल छूट गई?</div><div class="l2">पीछे मत भागो!</div></div>
<div class="buy">BUY यहाँ? 😬</div>
<div class="rr"><i>RISK : REWARD</i>1 : 0.5</div>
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
