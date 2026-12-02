"""Catchy 9:16 cover for the Ascending Triangle reel (also works as the YouTube Shorts thumbnail).
Key text stays inside the centre 1080x1440 so the Instagram grid crop (3:4) keeps it.

  python tools/thumb_triangle.py reels/2026-12-03-ascending-triangle
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from hf_reel_triangle import BASE, HL, RES, SLOPE  # noqa: E402
from html_render import screenshot  # noqa: E402

W, H = 1080, 1920
G, R, Y = "#22e58b", "#ff3b5c", "#fbbf24"
PY0, PY1, YT, YB = 42, 66, 780, 1330
CX0, CSTEP, CW = 70, 44, 30


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - PY0) / (PY1 - PY0) * (YB - YT)


def candle(i, o, c, hi, lo, glow=8):
    col = G if c >= o else R
    x = px(i)
    top, bot = py(max(o, c)), py(min(o, c))
    return (f'<g style="filter:drop-shadow(0 0 {glow}px {col})">'
            f'<line x1="{x + CW / 2}" y1="{py(hi):.0f}" x2="{x + CW / 2}" y2="{py(lo):.0f}" stroke="{col}" stroke-width="5"/>'
            f'<rect x="{x}" y="{top:.0f}" width="{CW}" height="{max(bot - top, 6):.0f}" rx="5" fill="{col}"/></g>')


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    data = BASE + [(59.3, 61.2, 64.8, 59.0)]           # breakout candle with a long wick: real or trap?
    bo = len(BASE)
    sup = lambda i: HL[0][1] + (i - HL[0][0]) * SLOPE  # noqa: E731
    x0, xa = px(0), px(bo) + CW
    tri = f'{x0},{py(RES):.0f} {xa},{py(RES):.0f} {x0},{py(sup(0)):.0f}'
    cs = "".join(candle(i, *d, glow=22 if i == bo else 8) for i, d in enumerate(data))
    bx, by = px(bo) + CW / 2, py(62.5)
    svg = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">'
           f'<polygon points="{tri}" fill="{Y}" opacity="0.16"/>'
           f'<line x1="40" y1="{py(RES):.0f}" x2="{W - 40}" y2="{py(RES):.0f}" stroke="#e2e8f0" stroke-width="6" stroke-dasharray="20 14"/>'
           f'<line x1="{x0}" y1="{py(sup(0)):.0f}" x2="{xa}" y2="{py(sup(bo + 1)):.0f}" stroke="{Y}" stroke-width="9" '
           f'stroke-linecap="round" style="filter:drop-shadow(0 0 14px {Y})"/>'
           f'{cs}'
           f'<circle cx="{bx}" cy="{by:.0f}" r="92" fill="none" stroke="{R}" stroke-width="10" stroke-dasharray="26 14" '
           f'style="filter:drop-shadow(0 0 16px {R})"/>'
           f'</svg>')
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'P';src:url('file:///{fonts}/Poppins-ExtraBold.ttf');font-weight:900}}
@font-face{{font-family:'H';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(circle at 50% 55%,#1a1405 0%,#070707 55%,#000 100%);
 font-family:'P','H',sans-serif;position:relative}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 2px,transparent 2px),
 linear-gradient(90deg,#ffffff08 2px,transparent 2px);background-size:72px 72px}}
.top{{position:absolute;left:0;right:0;top:250px;text-align:center}}
.pill{{display:inline-block;padding:10px 30px;border-radius:40px;background:{Y};color:#111;font:900 40px 'P';letter-spacing:.06em}}
.l1{{font:900 112px/1.1 'H','P';color:#fff;margin-top:26px;text-shadow:0 6px 30px #000}}
.l2{{display:inline-block;margin-top:14px;padding:6px 40px 18px;background:{R};color:#fff;border-radius:26px;
 font:900 118px/1.1 'H','P';transform:rotate(-3deg);box-shadow:0 0 70px {R}aa}}
.q{{position:absolute;left:{bx - 250:.0f}px;top:{by - 190:.0f}px;font:900 200px/1 'P';color:{Y};text-shadow:0 0 50px {Y}}}
.vs{{position:absolute;left:0;right:0;top:1390px;text-align:center;font:900 78px 'P'}}
.vs span{{display:inline-block;padding:8px 34px 14px;border-radius:24px;margin:0 12px}}
.vs .a{{background:{G};color:#04120b;box-shadow:0 0 40px {G}88}}
.vs .b{{background:#111;color:{R};border:6px solid {R};box-shadow:0 0 40px {R}88}}
.vs i{{font-style:normal;color:#ffffffaa;font-size:56px}}
.brand{{position:absolute;left:0;right:0;top:1560px;text-align:center;font:900 32px 'P';letter-spacing:.2em;color:#ffffff88}}
</style></head><body><div class="grid"></div>{svg}
<div class="top"><div class="pill">ASCENDING TRIANGLE</div>
<div class="l1">ये पैटर्न दिखा?</div><div class="l2">तुरंत BUY मत करो!</div></div>
<div class="q">?</div>
<div class="vs"><span class="a">BREAKOUT</span><i>या</i><span class="b">TRAP</span></div>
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
