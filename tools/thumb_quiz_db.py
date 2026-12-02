"""Catchy 9:16 cover for the double-bottom quiz reel (answer not shown on the cover).

  python tools/thumb_quiz_db.py reels/2026-12-09-quiz-wait
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402
from hf_reel_quiz_db import CS, QUIZ, NECK  # noqa: E402

W, H = 1080, 1920
G, R, Y = "#22e58b", "#ff3b5c", "#fbbf24"
P0, P1, YT, YB = 50.5, 67, 720, 1190
CX0, CSTEP, CW = 90, 64, 40


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - P0) / (P1 - P0) * (YB - YT)


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    cs = ""
    for i, (o, c, hi, lo) in enumerate(CS[:QUIZ + 1]):
        col = G if c >= o else R
        x = px(i)
        top, bot = py(max(o, c)), py(min(o, c))
        cs += (f'<g style="filter:drop-shadow(0 0 8px {col})"><line x1="{x + CW / 2}" y1="{py(hi):.0f}" x2="{x + CW / 2}" '
               f'y2="{py(lo):.0f}" stroke="{col}" stroke-width="6"/><rect x="{x}" y="{top:.0f}" width="{CW}" '
               f'height="{max(bot - top, 6):.0f}" rx="6" fill="{col}"/></g>')
    y = py(NECK)
    svg = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">'
           f'<line x1="40" y1="{y:.0f}" x2="{W - 40}" y2="{y:.0f}" stroke="#e2e8f0" stroke-width="5" stroke-dasharray="20 14"/>{cs}</svg>')
    qx = px(QUIZ) + CW / 2
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'P';src:url('file:///{fonts}/Poppins-ExtraBold.ttf');font-weight:900}}
@font-face{{font-family:'H';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(circle at 50% 50%,#0d2416 0%,#050806 55%,#000 100%);
 font-family:'P','H',sans-serif;position:relative;color:#fff}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 2px,transparent 2px),
 linear-gradient(90deg,#ffffff08 2px,transparent 2px);background-size:72px 72px}}
.top{{position:absolute;left:0;right:0;top:240px;text-align:center}}
.pill{{display:inline-block;padding:10px 30px;border-radius:40px;background:{Y};color:#111;font:900 40px 'P';letter-spacing:.06em}}
.l1{{font:900 124px/1.15 'H','P';margin-top:24px;text-shadow:0 6px 30px #000}}
.l1 span{{color:{G};text-shadow:0 0 40px {G}88}}
.q{{position:absolute;left:{qx - 70:.0f}px;top:{py(CS[QUIZ][2]) - 260:.0f}px;font:900 200px/1 'P';color:{Y};text-shadow:0 0 50px {Y}}}
.opts{{position:absolute;left:60px;right:60px;top:1260px;display:flex;gap:22px}}
.op{{flex:1;padding:18px 0 22px;border-radius:28px;border:5px solid #ffffff55;background:#0e0e0e;text-align:center;font:900 60px 'P'}}
.op b{{display:inline-block;width:62px;height:62px;line-height:64px;border-radius:50%;color:#111;margin-right:12px;font-size:38px;
 vertical-align:middle}}
.brand{{position:absolute;left:0;right:0;top:1560px;text-align:center;font:900 32px 'P';letter-spacing:.2em;color:#ffffff88}}
</style></head><body><div class="grid"></div>{svg}
<div class="top"><div class="pill">TRADING QUIZ · 3 SEC</div>
<div class="l1">अभी <span>BUY</span> करोगे?</div></div>
<div class="q">?</div>
<div class="opts"><div class="op"><b style="background:{G}">A</b>BUY</div><div class="op"><b style="background:{R}">B</b>SELL</div>
<div class="op"><b style="background:{Y}">C</b>WAIT</div></div>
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
